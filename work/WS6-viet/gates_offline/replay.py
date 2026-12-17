#!/usr/bin/env python3
"""Offline integration replay only: reads archived BG-09 data, never runs generated tests."""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
WS = ROOT / "work/WS6-viet/xac_nhan"
MACHINE = ROOT / "work/WS1-hoang/bg09-may-chinh/runs"
CLI_COMMIT = "511e0049b776d287aeca38fd4872f93843787610"
CLI_PATH = "work/WS6-viet/gates/gates.py"
CLI_BLOB = "1a9446cbea001299d5bf37f96eec2fdb3b71dd1a"
EXCLUDED = {
    "algorand-sdk/features/unit/v2algodclient_responses.feature:55",
    "algorand-sdk/features/unit/v2algodclient_responses.feature:95",
}
AFTER_G2 = {"python-docx-b04", "algorand-sdk-b01", "algorand-sdk-b03", "algorand-sdk-b04"}
PROJECTS = {"python-docx": ("behave", ".py", "reserved_context_attribute"),
            "algorand-sdk": ("cucumber", ".java", "algorand_R1")}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def index(rows, key="instance_id"):
    out = {}
    for row in rows:
        k = row[key]
        require(k not in out, f"duplicate {k}")
        out[k] = row
    return out


def repo_file(rel, digest):
    p = (ROOT / rel).resolve()
    require(p.is_relative_to(ROOT) and p.is_file(), f"missing/unsafe source {rel}")
    require(sha(p) == digest, f"hash mismatch {rel}")
    return p


def arg(argv, name):
    require(argv.count(name) == 1, f"bad receipt argv {name}")
    return argv[argv.index(name) + 1]


def json_write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def files_of(row, suffix, key="files", body="content"):
    out = {}
    for item in row[key]:
        name = item["path"]
        p = PurePosixPath(name)
        require(not p.is_absolute() and ".." not in p.parts and "\\" not in name
                and ":" not in name and p.as_posix() == name, f"unsafe path {name}")
        if p.suffix != suffix:
            continue
        require(name not in out and isinstance(item[body], str), f"invalid file {name}")
        out[name] = item[body]
    require(bool(out), f"no {suffix} files for {row['instance_id']}")
    return out


def materialize(directory, files):
    directory.mkdir()
    for name, code in files.items():
        p = directory / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(code.encode("utf-8"))


def invoke(cli, work, tests, config, output, extra=()):
    # Only the verified CLI is executed. No --run or external runner command.
    argv = [sys.executable, "-I", "-B", str(cli), "--project", str(work),
            "--tests", str(tests), "--config", str(config), "--out", str(output), *extra]
    subprocess.run(argv, cwd=work, check=True, capture_output=True, text=True, timeout=30)


def field(md, prefix):
    matches = [s[len(prefix):] for s in md.splitlines() if s.startswith(prefix)]
    require(len(matches) == 1, f"unexpected CLI report field {prefix}")
    return matches[0]


def run_one(cli, work, project, iid, initial, candidate, sample, receipt, revision):
    framework, suffix, rule = PROJECTS[project]
    work.mkdir()
    t2, t4 = work / "initial", work / "g4"
    materialize(t2, initial)
    materialize(t4, candidate)
    cfg = dict(framework=framework, static_rules=[rule], static_warning_count=1,
               project_revision=revision, k=10, seed=20261207,
               survivor_warning_fraction=0, mutant_pool=sample,
               baseline_command=None, mutant_command=None)
    config = work / "config.json"
    json_write(config, cfg)
    static = work / "static.md"
    invoke(cli, work, t2, config, static)
    static_md = static.read_text(encoding="utf-8")
    require(field(static_md, "- G2 baseline execution: ") == "not_run"
            and field(static_md, "- G4 sample mutation: ") == "not_run", "not static-only")
    status = field(static_md, "- G2 static findings: ")
    require("; status: " in status, "invalid static report")
    static_status = status.split("; status: ", 1)[1].split(" ", 1)[0]
    require(static_status in {"warning", "no_warning"}, "unexpected G2 status")

    # The archived G4 sample, not the effective pool, is the import pool.
    plan = work / "plan.json"
    invoke(cli, work, t4, config, plan, ("--plan",))
    template = read(plan)
    require(template["schema"] == "gates-review-receipt/1"
            and set(template["sample"]) == set(sample)
            and len(template["sample"]) == 10
            and template["baseline"] == "unknown", "CLI plan mismatch")
    require(receipt["exec_outcome"] == "passed" and receipt["status"] == "complete"
            and receipt["dropped"] == receipt["missing"] == 0, f"invalid G4 baseline {iid}")
    pairs = index(receipt["pairs"], "mutant_id")
    require(set(pairs) == set(sample), f"sample mismatch {iid}")
    mapping = {("kill", "failed"): "killed", ("survived", "passed"): "survived"}
    outcomes = {}
    for m, p in pairs.items():
        k = (p["verdict"], p["outcome"])
        require(k in mapping, f"unknown receipt verdict {iid}/{m}")
        outcomes[m] = mapping[k]
    require(receipt["killed"] == sum(v == "killed" for v in outcomes.values())
            and receipt["survived"] == sum(v == "survived" for v in outcomes.values())
            and type(receipt["warning"]) is bool
            and receipt["warning"] == any(v == "survived" for v in outcomes.values()), f"receipt counts {iid}")
    template.update(baseline="pass", outcomes=outcomes)
    converted = work / "receipt.json"
    json_write(converted, template)
    report = work / "review.md"
    invoke(cli, work, t4, config, report, ("--receipt", str(converted)))
    review_md = report.read_text(encoding="utf-8")
    require(field(review_md, "- G2 baseline execution: ") == "pass", "receipt baseline not imported")
    g4_status = field(review_md, "- G4 sample mutation: ")
    require(g4_status in {"warning", "no_warning", "inconclusive"}, "unexpected G4 status")
    # Compare imported outcome rows too, not just warning totals.
    marker = "## Sample outcomes"
    require(review_md.count(marker) == 1, "missing outcome section")
    imported = {}
    for line in review_md.split(marker, 1)[1].splitlines():
        if line.startswith("| ") and not line.startswith("| Mutant"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            require(len(cells) == 2 and cells[0] not in imported, "bad outcome row")
            imported[cells[0]] = cells[1]
    require(imported == outcomes, f"imported outcomes mismatch {iid}")
    return static_status, g4_status, static_md, review_md, template


def load_cli():
    # Prefer the committed CLI when present. A clean public export has no
    # historical commit; in that case use only the locked working-tree path.
    proc = subprocess.run(["git", "show", f"{CLI_COMMIT}:{CLI_PATH}"], cwd=ROOT,
                          capture_output=True, check=False)
    if proc.returncode == 0:
        cli_bytes = proc.stdout
        source = "git-commit"
    else:
        p = (ROOT / CLI_PATH).resolve()
        require(p.is_relative_to(ROOT) and p.is_file(), "missing/unsafe working-tree CLI v0.3")
        cli_bytes = p.read_bytes()
        source = "working-tree"
    # Both sources must satisfy the very same content lock before execution.
    blob = hashlib.sha1(f"blob {len(cli_bytes)}\0".encode() + cli_bytes).hexdigest()
    require(blob == CLI_BLOB, "CLI v0.3 blob mismatch")
    return cli_bytes, blob, source


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=HERE / "replay_result")
    args = ap.parse_args()
    require(sys.version_info >= (3, 10), "Python >= 3.10 required")
    out = args.out.resolve()
    require(out.is_relative_to(HERE) and out != HERE and not out.exists(), "choose a new output directory under gates_offline")
    cli_bytes, blob, cli_source = load_cli()
    frozen = read(WS / "mutant_sample.json")
    require(sha(WS / "effective_pools.jsonl") == frozen["source_sha256"], "effective pool hash")
    pools = index(jsonl(WS / "effective_pools.jsonl"))
    samples = index(frozen["rows"])
    held = (WS / "heldout.ids").read_text().split()
    require(len(held) == len(set(held)) == 40 and set(held) == set(samples) == set(pools), "heldout cohort")
    for iid in held:
        s, p = samples[iid]["mutant_ids"], pools[iid]["mutant_ids"]
        require(len(s) == len(set(s)) == 10 and set(s) < set(p), f"frozen sample {iid}")
    decision = read(WS / "bg09/receipts/owner_ba_cap_decision_20261210.json")
    require(decision["id"] == 7582074200 and decision["user"]["login"] == "hoangdv2429", "exclusion approval")
    rows, examples = [], {}
    with tempfile.TemporaryDirectory(prefix="ws6-gates-offline-") as tmp:
        tmp = Path(tmp)
        cli = tmp / "gates.py"
        cli.write_bytes(cli_bytes)
        for batch in read(WS / "schedule.json"):
            name = batch["batch"]
            project = name.rsplit("-b", 1)[0]
            suffix = PROJECTS[project][1]
            wanted = set(batch["instances"]) - EXCLUDED
            initial_date = "20261210" if project == "python-docx" else "20261212"
            stage = "after-g2" if name in AFTER_G2 else "initial"
            g4date = "20261213" if project == "algorand-sdk" and stage == "after-g2" else initial_date
            prefix = f"BG09-{name}-gates-"
            g2run = prefix + "initial-g2-" + initial_date
            g4run = prefix + stage + "-g4-" + g4date
            g2path = MACHINE / g2run / "receipt_g2.json"
            g4path = MACHINE / g4run / "receipt_g4.json"
            g2, g4 = read(g2path), read(g4path)
            require(g2["schema"] == "bg09-machine-receipt-g2/1" and g2["rc"] == 0
                    and g2["arm"] == "gates" and g2["batch"] == name
                    and g2["project"] == project and g2["run_id"] == g2run, "G2 receipt")
            require(g4["schema"] == "bg09-slice-receipt/1" and g4["rc"] == 0
                    and g4["project"] == project and g4["run_id"] == g4run, "G4 receipt")
            req = read(repo_file(g2["request"]["path"], g2["request"]["sha256"]))
            require(req["stage"] == "g2" and req["arm"] == "gates" and req["run_id"] == g2run
                    and set(req["instances"]) == wanted, "G2 request")
            inputs = {}
            for key in ("predictions", "ids", "sample", "pools", "pool_sources", "static_input", "static_output"):
                d = g2["inputs_sha256_checked"][key]
                require(d["actual"] == d["expected"] == req[key]["sha256"], f"receipt hash {key}")
                inputs[key] = repo_file(req[key]["path"], d["actual"])
            require(inputs["sample"] == WS / "mutant_sample.json" and inputs["pools"] == WS / "effective_pools.jsonl", "G2 frozen inputs")
            p4 = repo_file(arg(g4["harness_argv"], "--predictions"), g4["sha256"]["predictions"])
            ids4 = repo_file(arg(g4["harness_argv"], "--instances"), g4["sha256"]["instances"])
            require(g4["sha256"]["sample"] == sha(WS / "mutant_sample.json"), "G4 sample hash")
            require(set(inputs["ids"].read_text().split()) == set(ids4.read_text().split()) == wanted, "receipt ID lists")
            initial = index(jsonl(inputs["predictions"]))
            candidate = index(jsonl(p4))
            si, so = index(jsonl(inputs["static_input"])), index(jsonl(inputs["static_output"]))
            r2, r4 = index(g2["instances"]), index(g4["instances"])
            require(all(set(x) == wanted for x in (initial, candidate, si, so, r2, r4)), "batch cohort")
            for iid in sorted(wanted):
                f2 = files_of(initial[iid], suffix)
                f4 = files_of(candidate[iid], suffix)
                require(f2 == files_of(si[iid], suffix, "produced_files", "code"), f"static input differs from initial prediction {iid}")
                require(r2[iid]["classification"] in {"pass", "test_failure"}, "G2 unknown")
                require(r2[iid]["classification"] != "pass" or f2 == f4, f"unexpected candidate change {iid}")
                rev = f"BG09-archive:{project}:{sha(inputs['pool_sources'])}"
                g2status, g4status, smd, rmd, converted = run_one(
                    cli, tmp / f"case-{len(rows):02d}", project, iid, f2, f4,
                    samples[iid]["mutant_ids"], r4[iid], rev)
                frozen_rules = so[iid]["warnings"]
                require(isinstance(frozen_rules, list), "invalid frozen warnings")
                g2match = (g2status == "warning") == bool(frozen_rules)
                g4match = g4status == ("warning" if r4[iid]["warning"] else "no_warning")
                rows.append(dict(instance_id=iid, project=project, batch=name,
                                 g2_source=g2run, g4_source=g4run,
                                 g2_frozen_rules=";".join(frozen_rules),
                                 g2_frozen_warning=int(bool(frozen_rules)), g2_cli=g2status,
                                 g2_match=int(g2match),
                                 g4_frozen_warning=int(r4[iid]["warning"]), g4_cli=g4status,
                                 g4_match=int(g4match),
                                 initial_prediction_sha256=sha(inputs["predictions"]),
                                 g4_prediction_sha256=sha(p4), g4_receipt_sha256=sha(g4path),
                                 g4_test_sha256=converted["identity"]["test_sha256"]))
                if project not in examples or iid < examples[project][0]:
                    examples[project] = (iid, smd, rmd, converted, g2run, g4run)
        require(len(rows) == 38 and len({r["instance_id"] for r in rows}) == 38
                and {r["instance_id"] for r in rows} == set(held) - EXCLUDED, "final cohort")
        require(sum(r["g2_frozen_warning"] for r in rows) == 2
                and sum(r["g4_frozen_warning"] for r in rows) == 15, "locked reference count mismatch")
        rows.sort(key=lambda r: r["instance_id"])
        summary = {"evidence": "offline integration check, descriptive; no test or mutation execution",
                   "cli_commit": CLI_COMMIT, "cli_blob": blob, "cli_source": cli_source,
                   "python": sys.version.split()[0],
                   "cohort": len(rows), "reference": {"G2": 2, "G4": 15},
                   "replay": {"G2": sum(r["g2_cli"] == "warning" for r in rows),
                              "G4": sum(r["g4_cli"] == "warning" for r in rows)},
                   "g2_mismatch": [r["instance_id"] for r in rows if not r["g2_match"]],
                   "g4_mismatch": [r["instance_id"] for r in rows if not r["g4_match"]],
                   "g4_inconclusive": [r["instance_id"] for r in rows if r["g4_cli"] == "inconclusive"],
                   "sample_reviews": {p: v[0] for p, v in examples.items()}}
        out.mkdir(parents=True)
        json_write(out / "summary.json", summary)
        with (out / "instances.tsv").open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        for project, (iid, smd, rmd, converted, g2run, g4run) in examples.items():
            folder = out / project
            folder.mkdir()
            (folder / "review.md").write_text(
                f"# Offline sample: {iid}\n\nG2 source: {g2run}; G4 source: {g4run}.\n\n"
                "Only archived evidence; no execution.\n\n## Static-only on initial candidate\n\n"
                + smd + "\n## Receipt import on pre-G4 candidate\n\n" + rmd, encoding="utf-8")
            json_write(folder / "receipt.json", converted)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"Output: {out}")


if __name__ == "__main__":
    main()
