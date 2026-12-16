#!/usr/bin/env python3
"""BG-09: descriptive initial->final test diff; only reads archived data."""
import argparse
import csv
import difflib
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
WS = HERE.parent / "xac_nhan"
PRED = WS / "bg09/predictions"
EXCLUDED = {
    "algorand-sdk/features/unit/v2algodclient_responses.feature:55",
    "algorand-sdk/features/unit/v2algodclient_responses.feature:95",
}
TAGS = ("API", "FIXTURE", "ADD_ASSERT", "RISK_ASSERT", "OTHER")
ASSESSMENTS = ("phu_hop", "lech", "chua_du_bang_chung")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def index(rows):
    out = {}
    for row in rows:
        key = row["instance_id"]
        require(key not in out, f"duplicate instance {key}")
        out[key] = row
    return out


def files(row):
    out = {}
    for entry in row["files"]:
        name, content = entry["path"], entry["content"]
        p = PurePosixPath(name)
        require(not p.is_absolute() and ".." not in p.parts and "\\" not in name
                and p.as_posix() == name and name not in out and isinstance(content, str),
                f"unsafe or duplicate file {name}")
        out[name] = content
    return out


def digest(mapping):
    return hashlib.sha256(json.dumps(mapping, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def load_cases():
    held = index(read_jsonl(WS / "heldout.jsonl"))
    ids = set((WS / "heldout.ids").read_text().split())
    require(len(ids) == 40 and set(held) == ids, "heldout cohort mismatch")
    schedule = json.loads((WS / "schedule.json").read_text(encoding="utf-8"))
    observed, cases = set(), {}
    for batch in schedule:
        name = batch["batch"]
        initial = (PRED / "initial" / name / "gates/resolved.predictions.jsonl"
                   if name == "python-docx-b01" else PRED / "candidates" / f"{name}-initial.jsonl")
        final = PRED / "candidates" / f"{name}-final-gates.jsonl"
        a, b = index(read_jsonl(initial)), index(read_jsonl(final))
        wanted = set(batch["instances"]) - EXCLUDED
        require(set(a) == set(b) == wanted and not observed.intersection(wanted), f"cohort {name}")
        observed |= wanted
        for iid in sorted(wanted):
            before, after = files(a[iid]), files(b[iid])
            if before != after:
                cases[iid] = {"before": before, "after": after,
                              "scenario": held[iid]["scenario"]["gherkin"]}
    require(observed == ids - EXCLUDED and len(observed) == 38 and len(cases) == 21,
            "expected 38 eligible / 21 changed")
    # This previously validated analysis script reads existing receipts only.
    # No generated test or runner is executed.
    repair_raw = subprocess.check_output([sys.executable, "-B", str(WS / "repair_paths.py")])
    repair = index(json.loads(repair_raw)["rows"])
    require(set(repair) == observed, "repair paths cohort mismatch")
    changed_paths = {i for i, r in repair.items() if r["path"] != "none"}
    require(changed_paths == set(cases), "changed candidates differ from receipt repair paths")
    require(Counter(repair[i]["path"] for i in cases) == {"G2_only": 6, "G4_only": 15},
            "repair path distribution mismatch")
    return cases, repair


def print_diffs(cases):
    print("# BG-09: candidate diffs (offline; post-hoc; 21 changed / 38 eligible)\n")
    for n, (iid, c) in enumerate(sorted(cases.items()), 1):
        a, b = c["before"], c["after"]
        print(f"## {n}. {iid}\n")
        print(f"Before map SHA-256: {digest(a)}\n\nAfter map SHA-256: {digest(b)}\n")
        print("Scenario from xac_nhan/heldout.jsonl (matching instance with Examples):\n")
        print("~~~~gherkin\n" + c["scenario"] + "\n~~~~\n")
        for path in sorted(set(a) | set(b)):
            if path in a and path in b and a[path] == b[path]:
                continue
            old, new = a.get(path, ""), b.get(path, "")
            print("~~~~diff")
            print("\n".join(difflib.unified_diff(
                old.splitlines(), new.splitlines(), lineterm="",
                fromfile="initial/" + path if path in a else "/dev/null",
                tofile="final/" + path if path in b else "/dev/null",
                n=3)))
            if old.splitlines() == new.splitlines():
                print("# Content differs only in line endings or final newline; see map hashes.")
            print("~~~~\n")


def read_labels(path, cases):
    with path.open(encoding="utf-8", newline="") as f:
        labels = index(list(csv.DictReader(f, delimiter="\t")))
    require(set(labels) == set(cases), "label IDs must match all 21 changes")
    pending = [i for i, row in labels.items() if not (row.get("duyet_boi") or "").strip()
               or not (row.get("final_labels") or "").strip()]
    require(not pending, f"Human review incomplete ({len(pending)}/21 pending): " + ", ".join(pending))
    result = {}
    for i, row in labels.items():
        tags = row["final_labels"].strip().split(";")
        require(len(tags) == len(set(tags)) and all(t in TAGS for t in tags), f"invalid labels {i}")
        risk = row["final_risk_assessment"].strip()
        basis = row["final_risk_basis"].strip()
        if "RISK_ASSERT" in tags:
            require(risk in ASSESSMENTS and bool(basis), f"missing scenario assessment {i}")
        else:
            require(risk == "khong_ap_dung", f"non-risk assessment {i}")
        result[i] = (set(tags), risk)
    return result


def count(cases, repair, labels):
    def group(ids):
        risks = [labels[i][1] for i in ids if "RISK_ASSERT" in labels[i][0]]
        return {"n": len(ids), "labels": {t: sum(t in labels[i][0] for i in ids) for t in TAGS},
                "api_only": sum(labels[i][0] == {"API"} for i in ids),
                "risk_assessment": {r: risks.count(r) for r in ASSESSMENTS}}
    ids = sorted(cases)
    delta = {"improved": 1, "unchanged": 0, "worse": -1}
    paths = ("G2_only", "G4_only", "both")
    return {"evidence": "descriptive post-hoc diff; no test execution or causal attribution",
            "cohort_eligible": 38, "changed": len(ids), "human_reviewed": len(labels),
            "all": group(ids),
            "by_path": {p: group([i for i in ids if repair[i]["path"] == p]) for p in paths},
            "by_KC_delta": {d: group([i for i in ids if repair[i]["delta"] == v]) for d, v in delta.items()},
            "by_path_and_KC_delta": {p: {d: group([i for i in ids if repair[i]["path"] == p
                                      and repair[i]["delta"] == v]) for d, v in delta.items()} for p in paths}}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--count", action="store_true", help="count reviewed labels, refuse incomplete review")
    ap.add_argument("--labels", type=Path, default=HERE / "labels.tsv")
    args = ap.parse_args()
    cases, repair = load_cases()
    if args.count:
        print(json.dumps(count(cases, repair, read_labels(args.labels, cases)),
                         ensure_ascii=False, indent=2))
    else:
        print_diffs(cases)


if __name__ == "__main__":
    main()
