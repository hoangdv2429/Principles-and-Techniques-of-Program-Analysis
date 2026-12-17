#!/usr/bin/env python3
"""BG-09 / #102: descriptive post-hoc check of pre-G4 benchmark FPR.
Read only; run from any directory; no test execution, mutation or model calls.
Original BG-09 FPR before repair remains NA in its frozen analysis.
#102 has stored inputs, rc, and full-pool outcomes, not a runtime input-hash
receipt; source equality here checks the committed test files, not runtime.

"""
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MACHINE = ROOT / "work/WS1-hoang/bg09-may-chinh/runs"
B2 = ROOT / "work/WS1-hoang/bg09-best2"
EXCLUDED = {
    "algorand-sdk/features/unit/v2algodclient_responses.feature:55",
    "algorand-sdk/features/unit/v2algodclient_responses.feature:95",
}
AFTER_G2 = {"python-docx-b04", "algorand-sdk-b01", "algorand-sdk-b03", "algorand-sdk-b04"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(p):
    return json.loads(p.read_text(encoding="utf-8"))


def rows(p):
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def by(items, key):
    result = {}
    for x in items:
        k = x[key]
        require(k not in result, f"duplicate {k}")
        result[k] = x
    return result


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def outcomes(path, wanted):
    out = {i: {} for i in wanted}
    for r in rows(path):
        i, m = r["instance_id"], r["mutant_id"]
        require(i in out and m not in out[i], f"unexpected or duplicate outcome {i}/{m}")
        require(r["outcome"] in {"passed", "failed"}, f"undefined outcome {i}/{m}")
        out[i][m] = r["outcome"]
    return out


def main():
    sample_file, pool_file = HERE / "mutant_sample.json", HERE / "effective_pools.jsonl"
    sample_doc = read(sample_file)
    require(sha(pool_file) == sample_doc["source_sha256"], "pool hash")
    pools = {i: set(r["mutant_ids"]) for i, r in by(rows(pool_file), "instance_id").items()}
    samples = {i: set(r["mutant_ids"]) for i, r in by(sample_doc["rows"], "instance_id").items()}
    require(set(pools) == set(samples) and len(pools) == 40, "frozen pool IDs")
    require(all(len(samples[i]) == 10 and samples[i] < pools[i] for i in pools), "samples")
    best = by(read(B2 / "inputs/bang_initial.json"), "instance_id")
    require(set(best) == set(pools) - EXCLUDED and sum(not r["trung_gates_cuoi"] for r in best.values()) == 21,
            "#102 table")
    result = []
    for entry in read(HERE / "schedule.json"):
        batch = entry["batch"]
        ids = set(entry["instances"]) - EXCLUDED
        date = "20261210" if batch.startswith("python-docx") else "20261213"
        init_date = date if batch.startswith("python-docx") else "20261212"
        stage = "after-g2" if batch in AFTER_G2 else "initial"
        g4date = date if stage == "after-g2" else init_date
        pp = f"BG09-{batch}-gates-"
        g2 = read(MACHINE / (pp + "initial-g2-" + init_date) / "receipt_g2.json")
        g4 = read(MACHINE / (pp + stage + "-g4-" + g4date) / "receipt_g4.json")
        final = MACHINE / (pp + "final-" + date)
        initial = B2 / "runs" / f"BG09B2-{batch}-gates-initial-full-20261215"
        fr = read(final / "receipt_full.json")
        require(g2["rc"] == g4["rc"] == fr["rc"] == 0 and
                (initial / "rc.txt").read_text().strip() == "0", f"run status {batch}")
        g2rows, g4rows, frrows = (by(x["instances"], "instance_id") for x in (g2, g4, fr))
        require(set(g2rows) == set(g4rows) == set(frrows) == ids, f"receipt IDs {batch}")
        require(fr["batch"] == batch and fr["arm"] == "gates", f"final arm {batch}")
        g4path = ROOT / g4["harness_argv"][g4["harness_argv"].index("--predictions")+1]
        fpath = ROOT / fr["command"][fr["command"].index("--predictions")+1]
        require(sha(g4path) == g4["sha256"]["predictions"] and
                sha(sample_file) == g4["sha256"]["sample"], f"G4 hashes {batch}")
        for key, path in (("predictions", fpath), ("sample", sample_file), ("pools", pool_file)):
            h = fr["inputs_sha256_checked"][key]
            require(sha(path) == h["actual"] == h["expected"], f"full hash {batch}/{key}")
        pre = by(rows(g4path), "instance_id")
        fp = by(rows(fpath), "instance_id")
        ip = by(rows(B2 / "inputs" / f"{batch}-initial-khac.jsonl"), "instance_id")
        ir = by(rows(initial / "instances.jsonl"), "instance_id")
        diff_ids = {i for i in ids if not best[i]["trung_gates_cuoi"]}
        require(set(ip) == set(ir) == diff_ids and set(pre) == set(fp) == ids,
                f"prediction IDs {batch}")
        fo = outcomes(final / "mutation.jsonl", ids)
        io = outcomes(initial / "mutation.jsonl", diff_ids)
        require(sum(map(len, fo.values())) == fr["mutation_pairs_total"], f"final pairs {batch}")
        for i in ids:
            g = g4rows[i]
            pairs = by(g["pairs"], "mutant_id")
            require(g["status"] == "complete" and g["exec_outcome"] == "passed" and
                    g["missing"] == g["dropped"] == 0 and set(pairs) == samples[i],
                    f"G4 completeness {i}")
            require(all(x["outcome"] in {"passed", "failed"} for x in pairs.values()) and
                    type(g["warning"]) is bool and
                    g["warning"] == any(x["outcome"] == "passed" for x in pairs.values()), f"G4 verdict {i}")
            require(g2rows[i]["classification"] in {"pass", "test_failure"}, f"G2 unknown {i}")
            repaired_g2 = g2rows[i]["classification"] == "test_failure"
            require(not (repaired_g2 and g["warning"]), f"both repairs {i}")
            # Before G4: when G4 triggers repair the initial candidate is the
            # same because no G2 repair occurred; otherwise the final is unchanged.
            if g["warning"]:
                require(i in diff_ids and pre[i]["files"] == ip[i]["files"], f"#102 candidate differs {i}")
                row, out, source = ir[i], io[i], "#102-initial"
                require(row["passed"] is True and row["mutation_status"] == "scored" and
                        not any(row.get(k, 0) for k in ("n_dropped", "n_timeout_kills", "n_crash_kills")),
                        f"#102 pass/scoring {i}")
                reported_kc = row["kill_complete"]
            else:
                require(pre[i]["files"] == fp[i]["files"], f"final candidate differs {i}")
                row, out, source = frrows[i], fo[i], "BG09-final"
                require(row["passed"] is True and row["mutation_pairs"] == len(pools[i]) and
                        row["pairs_in_S_i"] == row["S_i_size"] == len(samples[i]), f"final completeness {i}")
                reported_kc = row["kill_complete_full_pool"]
            require(set(out) == pools[i], f"incomplete effective pool {i}")
            mismatch = sum(out[m] != pairs[m]["outcome"] for m in samples[i])
            kc = all(v == "failed" for v in out.values())
            require(type(reported_kc) is bool and kc == reported_kc, f"full KC mismatch {i}")
            result.append({"instance_id": i, "source": source, "warning": g["warning"],
                           "full_kc": kc, "sample_full_mismatches": mismatch})
    require(len(result) == len({r["instance_id"] for r in result}) == 38 and
            {r["instance_id"] for r in result} == set(best), "cohort")
    require(Counter(r["source"] for r in result) == {"#102-initial": 15, "BG09-final": 23},
            "source counts")
    numerator = sum(r["warning"] and r["full_kc"] for r in result)
    denominator = sum(r["full_kc"] for r in result)
    print(json.dumps({"evidence": "post-hoc descriptive; archived outcomes only",
                      "n": len(result), "source_counts": dict(Counter(r["source"] for r in result)),
                      "warnings": sum(r["warning"] for r in result),
                      "full_kc": denominator, "false_positives": numerator,
                      "FPR_benchmark_pre_G4": numerator/denominator if denominator else None,
                      "sample_pairs_compared": sum(len(samples[r["instance_id"]]) for r in result),
                      "sample_full_mismatch_instances": sum(r["sample_full_mismatches"] > 0 for r in result),
                      "sample_full_mismatch_pairs": sum(r["sample_full_mismatches"] for r in result),
                      "rows": sorted(result, key=lambda r: r["instance_id"])},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
