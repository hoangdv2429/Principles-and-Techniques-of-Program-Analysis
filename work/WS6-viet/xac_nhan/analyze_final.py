#!/usr/bin/env python3
"""BG-09: offline final analysis, from frozen pools and original machine receipts.
Run from repository root: python3 -B work/WS6-viet/xac_nhan/analyze_final.py
Optional --cost-export PATH reads operator's metadata export; never calls a model.
"""
import argparse
import csv
import hashlib
import io
import itertools
import json
import random
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MACHINE = ROOT / "work/WS1-hoang/bg09-may-chinh/runs"
SEED = 20261207
EXCLUDED = {"algorand-sdk/features/unit/v2algodclient_responses.feature:55",
            "algorand-sdk/features/unit/v2algodclient_responses.feature:95"}

def read(p):
    return json.loads(p.read_text())

def rows(p):
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]

def require(ok, message):
    if not ok:
        raise ValueError(message)

def main(cost_export=None):
    source = HERE / "effective_pools.jsonl"
    sample = read(HERE / "mutant_sample.json")
    require(hashlib.sha256(source.read_bytes()).hexdigest() == sample["source_sha256"], "pool hash")
    pools = {r["instance_id"]: set(r["mutant_ids"]) for r in rows(source)}
    samples = {r["instance_id"]: set(r["mutant_ids"]) for r in sample["rows"]}
    ids = (HERE / "heldout.ids").read_text().splitlines()
    require(len(ids) == len(set(ids)) == 40 and set(ids) == set(pools) == set(samples), "frozen IDs")
    for i in ids:
        expected = set(sorted(pools[i], key=lambda m: hashlib.sha256(f"{SEED}|{i}|{m}".encode()).hexdigest())[:10])
        require(samples[i] == expected and len(pools[i]) >= 15, f"sample {i}")
    proof = read(HERE / "bg09/receipts/owner_ba_cap_decision_20261210.json")
    require(proof["id"] == 7582074200 and proof["user"]["login"] == "hoangdv2429", "exclusion approval")
    ids = [i for i in ids if i not in EXCLUDED]
    require(len(ids) == 38, "effective n")
    schedule = read(HERE / "schedule.json")
    pairs = defaultdict(dict)
    machine = defaultdict(lambda: Counter())
    g2 = {}
    static = {}
    g4 = {}
    for batch in schedule:
        name = batch["batch"]
        project = name.rsplit("-b", 1)[0]
        wanted = set(batch["instances"]) - EXCLUDED
        date = "20261210" if project == "python-docx" else "20261213"
        prefix = "BG09-" + name + "-gates-"
        initial_date = date if project == "python-docx" else "20261212"
        g2doc = read(MACHINE / (prefix + "initial-g2-" + initial_date) / "receipt_g2.json")
        require(g2doc["rc"] == 0, name + " G2 rc")
        for row in g2doc["instances"]:
            require(row["instance_id"] not in g2, "duplicate G2")
            g2[row["instance_id"]] = row["classification"]
        sf = name + ("-gates-initial-static.jsonl" if name == "python-docx-b01" else "-static-initial.jsonl")
        for row in rows(HERE / "bg09/receipts" / sf):
            static[row["instance_id"]] = bool(row["warnings"])
        stage = "after-g2" if name in {"python-docx-b04","algorand-sdk-b01","algorand-sdk-b03","algorand-sdk-b04"} else "initial"
        g4date = date if stage == "after-g2" else initial_date
        doc = read(MACHINE / (prefix + stage + "-g4-" + g4date) / "receipt_g4.json")
        require(doc["rc"] == 0, name + " G4 rc")
        for row in doc["instances"]:
            i = row["instance_id"]
            require(i not in g4 and row["status"] == "complete" and row["dropped"] == row["missing"] == 0, "G4 incomplete")
            require(len(row["pairs"]) == 10 and {p["mutant_id"] for p in row["pairs"]} == samples[i], "G4 pool mismatch")
            require(all(p["outcome"] in {"passed","failed"} for p in row["pairs"]), "G4 unknown")
            warning = any(p["outcome"] == "passed" for p in row["pairs"])
            require(warning == row["warning"], "G4 warning mismatch")
            g4[i] = warning
        for arm in ("control", "gates"):
            run = MACHINE / f"BG09-{name}-{arm}-final-{date}"
            receipt = read(run / "receipt_full.json")
            require(receipt["rc"] == 0 and receipt["arm"] == arm and receipt["batch"] == name, str(run))
            require(all(v["actual"] == v["expected"] for v in receipt["inputs_sha256_checked"].values()), "receipt hashes")
            for key, path in [("sample", HERE / "mutant_sample.json"), ("pools", source)]:
                require(receipt["inputs_sha256_checked"][key]["actual"] == hashlib.sha256(path.read_bytes()).hexdigest(), key + " receipt hash")
            ir = rows(run / "instances.jsonl")
            mr = rows(run / "mutation.jsonl")
            require(len(ir) == len(wanted) and {r["instance_id"] for r in ir} == wanted, "instance set")
            require(all(r["instance_id"] in wanted for r in mr), "extra mutant row")
            require(len(mr) == receipt["mutation_pairs_total"], "receipt pair count")
            machine[arm]["full_seconds"] += receipt["seconds"]
            machine[arm]["gate_seconds"] += receipt["cost_machine_seconds"]["gates_total"]
            machine[arm]["mutation_pairs"] += len(mr)
            for r in ir:
                i = r["instance_id"]
                require(arm not in pairs[i], "duplicate candidate")
                require(type(r["passed"]) is bool and type(r["kill_complete"]) is bool, "boolean status")
                mm = [v for v in mr if v["instance_id"] == i]
                outcomes = {v["mutant_id"]: v["outcome"] for v in mm}
                outside = pools[i] - samples[i]
                if r["passed"]:
                    require(r["mutation_status"] == "scored" and len(mm) == len(outcomes) == len(pools[i]) and set(outcomes) == pools[i], "full pool mismatch")
                    require(all(v in {"passed","failed"} for v in outcomes.values()), "unknown outcome")
                    require(not any(r.get(k, 0) for k in ("n_dropped","n_timeout_kills","n_crash_kills")), "dropped/timeout/crash")
                    require(r["kill_complete"] == all(v == "failed" for v in outcomes.values()), "full KC mismatch")
                    killed = sum(outcomes[m] == "failed" for m in outside)
                    sample_warning = any(outcomes[m] == "passed" for m in samples[i])
                    recall = killed / len(outside)
                    kc = killed == len(outside)
                else:
                    require(r["outcome"] in {"assertion_failure","compile_error","binding_error","execution_error","generation_error"} and r["mutation_status"] in {"not_passed","not_run"} and not mm and not r["kill_complete"], "nonpass status")
                    kc, recall, sample_warning = False, None, None
                pairs[i][arm] = dict(passed=r["passed"], full=r["kill_complete"], kc=kc, recall=recall, sample_warning=sample_warning)
    require(set(pairs) == set(ids) == set(g2) == set(g4) == set(static) and all(set(v) == {"control","gates"} for v in pairs.values()), "incomplete pairs")
    groups = defaultdict(list)
    for i in ids:
        groups[i.rsplit(":",1)[0]].append(int(pairs[i]["gates"]["kc"]) - int(pairs[i]["control"]["kc"]))
    sums = [sum(v) for v in groups.values()]
    active = [v for v in sums if v]
    observed = abs(sum(sums))
    require(len(active) <= 20, "unexpected cluster count")
    p = sum(abs(sum(s*v for s,v in zip(signs, active))) >= observed for signs in itertools.product((-1,1), repeat=len(active))) / (2**len(active))
    strata = defaultdict(list)
    for f,v in sorted(groups.items()):
        strata[f.split("/")[0]].append(v)
    rng = random.Random(SEED)
    boot = []
    for _ in range(10000):
        picked = [rng.choice(g) for g in strata.values() for _ in g]
        boot.append(sum(map(sum,picked)) / sum(map(len,picked)))
    boot.sort()
    def summary(subset, arm):
        rs = [pairs[i][arm] for i in subset]
        rec = [r["recall"] for r in rs if r["recall"] is not None]
        good = [r for r in rs if r["passed"] and r["full"]]
        bad = [r for r in rs if r["passed"] and not r["full"]]
        return {"n":len(rs),"pass":sum(r["passed"] for r in rs),"KC_full":sum(r["full"] for r in rs),"KC_outside":sum(r["kc"] for r in rs),
                "recall_mean":sum(rec)/len(rec) if rec else None,"recall_n":len(rec),
                "sample_warnings_final":sum(r["sample_warning"] is True for r in rs),
                "final_FPR_benchmark":[sum(r["sample_warning"] is True for r in good),len(good)],
                "final_sample_sensitivity":[sum(r["sample_warning"] is True for r in bad),len(bad)]}
    out = {"n":len(ids),"clusters":len(groups),"active_clusters":len(active),"delta":sum(sums)/len(ids),"p":p,"ci95":[boot[249],boot[9749]],
           "discordant":dict(Counter(str(int(pairs[i]["gates"]["kc"])-int(pairs[i]["control"]["kc"])) for i in ids)),
           "arms":{a:summary(ids,a) for a in ("control","gates")},
           "projects":{p:{a:summary([i for i in ids if i.startswith(p+"/")],a) for a in ("control","gates")} for p in ("python-docx","algorand-sdk")},
           "machine":dict(machine),"initial_G2":dict(Counter(g2.values())),
           "initial_static_warnings":sum(static.values()),"initial_static_detected_runtime_failure":sum(static[i] and g2[i]=="test_failure" for i in ids),
           "pre_G4_repair_warnings":sum(g4.values()),"pre_repair_full_KC":None,"pre_repair_FPR_benchmark":None,"contract_FDR":None}
    ledger = list(csv.DictReader(io.StringIO((HERE/"bg09/logs/llm_calls.tsv").read_text()),delimiter="\t"))
    def ba(rs):
        return {"calls":len(rs),"status":dict(Counter(r["status"] for r in rs)),**{k:{"observed":sum(int(r[k]) for r in rs if r[k].isdigit()),"missing":sum(not r[k].isdigit() for r in rs)} for k in ("secs","in_tokens","out_tokens")}}
    out["BA"] = ba(ledger)
    out["BA"]["failed_zero_token_rows"] = sum(r["status"] != "ok" and r["in_tokens"] == r["out_tokens"] == "0" for r in ledger)
    out["BA_excluded_feature"] = ba([r for r in ledger if r["label"].startswith("algorand-sdk--v2algodclient_responses/")])
    cost_rows = list(csv.DictReader((HERE/"model_cost_observed.csv").open()))
    published = defaultdict(Counter)
    for row in cost_rows:
        c = published[row["arm"]+"_"+row["stage"]]
        for k in ("sessions","missing_token_sessions","input_tokens","output_tokens","cached_input_tokens","total_tokens"):
            c[k] += int(row[k])
        c["session_seconds"] += float(row["session_seconds"])
    out["model_cost_observed"] = dict(published)
    if cost_export:
        import re
        seen = set()
        costs = defaultdict(Counter)
        for s in read(Path(cost_export))["sessions"]:
            cwd = s["metadata"].get("cwd") or ""
            if "/bg09/predictions/" not in cwd:
                continue
            sid = s["session_id"]
            if sid in seen:
                continue
            seen.add(sid)
            m = re.search(r"(control|gates)(?:-(initial|g2|g4))?",cwd.split("/bg09/predictions/",1)[1])
            require(m is not None, "unclassified BG09 session")
            key = m[1]+"_"+(m[2] or "initial")
            c = costs[key]
            c["sessions"] += 1
            usage = s["total_token_usage"]
            c["missing_token_sessions"] += usage is None
            if usage is not None:
                for k in ("input_tokens","output_tokens","cached_input_tokens","total_tokens"):
                    c[k] += usage[k]
            c["session_seconds"] += (datetime.fromisoformat(s["last_timestamp"])-datetime.fromisoformat(s["first_timestamp"])).total_seconds()
        require({k:v["sessions"] for k,v in costs.items()} == {"control_initial":38,"gates_initial":39,"gates_g2":6,"gates_g4":15}, "session counts")
        for key, c in costs.items():
            require(all(c[k] == published[key][k] for k in ("sessions","missing_token_sessions","input_tokens","output_tokens","cached_input_tokens","total_tokens")), "cost ledger mismatch")
            require(abs(c["session_seconds"] - published[key]["session_seconds"]) < 0.01, "cost duration mismatch")
        out["model_cost_observed"] = dict(costs)
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--cost-export")
    main(parser.parse_args().cost_export)
