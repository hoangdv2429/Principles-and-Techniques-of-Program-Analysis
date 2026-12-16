#!/usr/bin/env python3
"""BG-09: post-hoc descriptive repair paths, read-only, no model/harness.
Run from repo root: python3 -B work/WS6-viet/xac_nhan/repair_paths.py
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MACHINE = ROOT / "work/WS1-hoang/bg09-may-chinh/runs"
EXCLUDED = {
    "algorand-sdk/features/unit/v2algodclient_responses.feature:55",
    "algorand-sdk/features/unit/v2algodclient_responses.feature:95",
}
PATHS = ("G2_only", "G4_only", "both", "none")


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def read(p):
    return json.loads(p.read_text())


def rows(p):
    return [json.loads(line) for line in p.read_text().splitlines() if line.strip()]


def unique(items, key):
    out = {}
    for item in items:
        k = item[key]
        require(k not in out, f"duplicate {k}")
        out[k] = item
    return out


def receipt(p, wanted=None):
    d = read(p)
    require(d["rc"] == 0, f"nonzero rc {p}")
    r = unique(d["instances"], "instance_id")
    if wanted is not None:
        require(set(r) == wanted, f"instance mismatch {p}")
    return r


def recheck(prefix, stage, filename):
    result = set()
    for directory in MACHINE.glob(prefix + stage + "-*"):
        ids = set(receipt(directory / filename))
        require(not result & ids, f"duplicate repair receipt {directory}")
        result |= ids
    return result


def kc(run, wanted, pools, sample, arm, batch):
    rec = read(run / "receipt_full.json")
    require(rec["rc"] == 0 and rec["arm"] == arm and rec["batch"] == batch,
            f"full receipt {run}")
    for key, p in (("sample", HERE/"mutant_sample.json"),
                   ("pools", HERE/"effective_pools.jsonl")):
        x = rec["inputs_sha256_checked"][key]
        require(x["actual"] == x["expected"] == hashlib.sha256(p.read_bytes()).hexdigest(),
                f"hash {key} {run}")
    ir = unique(rows(run/"instances.jsonl"), "instance_id")
    mr = rows(run/"mutation.jsonl")
    require(set(ir) == wanted and len(mr) == rec["mutation_pairs_total"]
            and all(m["instance_id"] in wanted for m in mr), f"full rows {run}")
    result = {}
    for i,r in ir.items():
        require(type(r["passed"]) is bool, f"pass type {i}")
        oo = unique([x for x in mr if x["instance_id"] == i], "mutant_id")
        if not r["passed"]:
            require(not oo and r["mutation_status"] in {"not_passed","not_run"}
                    and r["outcome"] in {"assertion_failure","compile_error","binding_error",
                                         "execution_error","generation_error"}, f"nonpass {i}")
            result[i] = False
        else:
            require(r["mutation_status"] == "scored" and set(oo) == pools[i]
                    and all(x["outcome"] in {"passed","failed"} for x in oo.values())
                    and not any(r.get(k,0) for k in ("n_dropped","n_timeout_kills","n_crash_kills")),
                    f"bad pool/outcomes {i}")
            result[i] = all(oo[m]["outcome"] == "failed" for m in pools[i] - sample[i])
    return result


def main():
    p = HERE/"effective_pools.jsonl"
    doc = read(HERE/"mutant_sample.json")
    require(hashlib.sha256(p.read_bytes()).hexdigest() == doc["source_sha256"], "pool hash")
    pools = {i:set(r["mutant_ids"]) for i,r in unique(rows(p),"instance_id").items()}
    sample = {i:set(r["mutant_ids"]) for i,r in unique(doc["rows"],"instance_id").items()}
    ids = (HERE/"heldout.ids").read_text().split()
    require(len(ids) == len(set(ids)) == 40 and set(ids) == set(pools) == set(sample),
            "frozen IDs")
    require(all(len(sample[i]) == 10 and sample[i] < pools[i] for i in ids), "sample subset")
    approval = read(HERE/"bg09/receipts/owner_ba_cap_decision_20261210.json")
    require(approval["id"] == 7582074200 and approval["user"]["login"] == "hoangdv2429",
            "exclusion approval")
    expected = set(ids) - EXCLUDED
    result = {}
    for batch in read(HERE/"schedule.json"):
        name = batch["batch"]
        wanted = set(batch["instances"]) - EXCLUDED
        project = name.rsplit("-b",1)[0]
        date = "20261210" if project == "python-docx" else "20261213"
        initial = date if project == "python-docx" else "20261212"
        prefix = "BG09-"+name+"-gates-"
        g2 = receipt(MACHINE/(prefix+"initial-g2-"+initial)/"receipt_g2.json", wanted)
        require(all(r["classification"] in {"pass","test_failure"} for r in g2.values()),
                f"unknown G2 {name}")
        stage = "after-g2" if name in {"python-docx-b04","algorand-sdk-b01",
                                       "algorand-sdk-b03","algorand-sdk-b04"} else "initial"
        g4date = date if stage == "after-g2" else initial
        g4 = receipt(MACHINE/(prefix+stage+"-g4-"+g4date)/"receipt_g4.json", wanted)
        for i,r in g4.items():
            q = unique(r["pairs"],"mutant_id")
            require(r["status"] == "complete" and r["dropped"] == r["missing"] == 0
                    and set(q) == sample[i] and all(x["outcome"] in {"passed","failed"} for x in q.values())
                    and type(r["warning"]) is bool
                    and r["warning"] == any(x["outcome"] == "passed" for x in q.values()), f"bad G4 {i}")
        g2_repaired = recheck(prefix,"after-g2-g2","receipt_g2.json")
        g4_repaired = recheck(prefix,"after-g4-g4","receipt_g4.json")
        require(g2_repaired == {i for i,r in g2.items() if r["classification"] == "test_failure"},
                f"G2 trigger/recheck mismatch {name}")
        require(g4_repaired == {i for i,r in g4.items() if r["warning"]},
                f"G4 trigger/recheck mismatch {name}")
        c = kc(MACHINE/f"BG09-{name}-control-final-{date}",wanted,pools,sample,"control",name)
        g = kc(MACHINE/f"BG09-{name}-gates-final-{date}",wanted,pools,sample,"gates",name)
        for i in wanted:
            require(i not in result and i.startswith(project+"/"), f"bad ID {i}")
            a,b = i in g2_repaired,i in g4_repaired
            path = "both" if a and b else "G2_only" if a else "G4_only" if b else "none"
            result[i] = dict(instance_id=i, project=project, path=path,
                             control=int(c[i]), gates=int(g[i]), delta=int(g[i])-int(c[i]))
    require(set(result) == expected and len(result) == 38, "incomplete cohort")
    # Cross-check existing BG-10 export; do not use it to choose the path.
    with (ROOT/"work/WS4-hao/pilot/goi/cap.tsv").open(newline="") as f:
        cap = unique(list(csv.DictReader(f,delimiter="\t")),"instance_id")
    require(set(cap) == expected and all(
        int(cap[i]["kc_ngoai_control"]) == r["control"] and
        int(cap[i]["kc_ngoai_gates"]) == r["gates"] for i,r in result.items()), "BG-10 cross-check")
    def table(rr):
        return {p: {"n":sum(r["path"] == p for r in rr),
                    "improved":sum(r["path"] == p and r["delta"] == 1 for r in rr),
                    "worse":sum(r["path"] == p and r["delta"] == -1 for r in rr)}
                for p in PATHS}
    all_rows = list(result.values())
    require(Counter(r["delta"] for r in all_rows) == {1:9,0:29}, "primary delta cross-check")
    out = {"evidence":"post-hoc descriptive; no causal attribution or p-value",
           "all":table(all_rows),
           "projects":{p:table([r for r in all_rows if r["project"] == p])
                       for p in ("python-docx","algorand-sdk")},
           "rows":sorted(all_rows,key=lambda r:r["instance_id"])}
    print(json.dumps(out,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
