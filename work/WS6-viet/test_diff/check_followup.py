"""Check committed BG-09 follow-up counts without rerunning experiments.

The input summary and best2 outcome table were produced by the existing
analyze_diff.py and WS1 best2/tinh.py. This independently checks their
cross-file consistency; it does not reproduce mutation outcomes.
"""
from collections import Counter
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BEST2 = HERE.parents[1] / "WS1-hoang" / "bg09-best2" / "ket_qua.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_labels(rows, reported):
    labels = Counter()
    risk = Counter()
    only_api = 0
    for row in rows:
        require(bool(row["duyet_boi"].strip()), "Missing reviewer")
        codes = row["final_labels"].split(";")
        require(len(codes) == len(set(codes)), "Duplicate label")
        require(bool(codes) and set(codes) <= set(reported["labels"]), "Unknown label")
        labels.update(codes)
        only_api += codes == ["API"]
        assessment = row["final_risk_assessment"]
        if "RISK_ASSERT" in codes:
            require(assessment in reported["risk_assessment"], "Invalid risk assessment")
            require(bool(row["final_risk_basis"].strip()), "Missing risk basis")
            risk[assessment] += 1
        else:
            require(assessment == "khong_ap_dung", "Unexpected risk assessment")
    count = {
        "n": len(rows),
        "labels": {key: labels[key] for key in reported["labels"]},
        "api_only": only_api,
        "risk_assessment": {key: risk[key] for key in reported["risk_assessment"]},
    }
    require(count == reported, f"Label totals differ: {count}")
    return count


def main():
    best = read_json(BEST2)
    summary = read_json(HERE / "summary.json")
    with (HERE / "labels.tsv").open(encoding="utf-8", newline="") as f:
        labels = list(csv.DictReader(f, delimiter="\t"))
    cases = best["tung_instance"]
    rows = {row["instance_id"]: row for row in cases}
    require(len(rows) == len(cases) == best["n"] == summary["cohort_eligible"], "Cohort mismatch")
    expected_changed = {key for key, row in rows.items() if row["sua"]}
    label_ids = {row["instance_id"] for row in labels}
    require(len(label_ids) == len(labels) == summary["changed"] == summary["human_reviewed"], "Label cohort mismatch")
    require(label_ids == expected_changed, "Changed candidate IDs differ")

    totals = Counter()
    for row in cases:
        for key in ("pass_c1", "pass_c2", "C1", "C2", "G"):
            require(row[key] in (0, 1), f"Invalid binary outcome: {key}")
            totals[key] += row[key]
        b2 = row["C2"] if not row["pass_c1"] and row["pass_c2"] else row["C1"]
        upper = max(row["C1"], row["C2"])
        require(b2 == row["B2"] and upper == row["B2max"], "B2 choice mismatch")
        totals["B2"] += b2
        totals["B2max"] += upper
    require(dict(totals) == best["tong"], "B2 totals mismatch")
    token = best["token"]
    require(token["control_initial"] + token["gates_initial"] == token["hai_lan_sinh"], "Token sum mismatch")

    check_labels(labels, summary["all"])
    for key, predicate in {
        "improved": lambda delta: delta > 0,
        "unchanged": lambda delta: delta == 0,
        "worse": lambda delta: delta < 0,
    }.items():
        group = [
            row for row in labels
            if predicate(rows[row["instance_id"]]["G"] - rows[row["instance_id"]]["C1"])
        ]
        check_labels(group, summary["by_KC_delta"][key])

    # The path partition is output by analyze_diff.py from the locked receipts.
    # Check internal consistency here; rerun analyze_diff.py for full provenance.
    path_counts = list(summary["by_path"].values())
    for key in ("n", "api_only"):
        require(sum(group[key] for group in path_counts) == summary["all"][key], "Path partition mismatch")
    for field in ("labels", "risk_assessment"):
        for key, total in summary["all"][field].items():
            require(sum(group[field][key] for group in path_counts) == total, "Path partition mismatch")

    print(json.dumps({
        "n": len(rows),
        "changed": len(labels),
        "labels": summary["all"],
        "KC_delta": {key: value["n"] for key, value in summary["by_KC_delta"].items()},
        "best2": dict(totals),
        "observed_tokens": {"two_one_shot": token["hai_lan_sinh"], "gates": token["gates_tong"]},
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
