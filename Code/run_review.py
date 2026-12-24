"""V1.0: freeze inputs, exercise trusted Behave or use a fully bound offline receipt."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import shutil
import tempfile

import behave_adapter as adapter
import gates

RECEIPT_SCHEMA = "behave-v1-review-receipt/1"


def input_hashes(project, tests, manifest):
    return {"src_sha256": adapter.digest(project / "src"),
            "tests_tree_sha256": adapter.digest(tests),
            "manifest_sha256": hashlib.sha256(manifest.read_bytes()).hexdigest()}


def write_json(path, doc):
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def bound_plan(result, inputs, k, seed):
    return {"schema": RECEIPT_SCHEMA, "input_hashes": inputs,
            "identity": result["identity"], "sample": result["planned_sample"],
            "k": k, "seed": seed, "assertion_policy": adapter.ASSERTION_POLICY,
            "baseline": "unknown", "outcomes": {}}


def to_core_receipt(plan, receipt):
    for key in ("schema", "input_hashes", "identity", "sample", "k", "seed", "assertion_policy"):
        if type(receipt.get(key)) is not type(plan[key]) or receipt.get(key) != plan[key]:
            raise ValueError("V1.0 receipt binding mismatch: " + key)
    return {"schema": "gates-review-receipt/1", "identity": plan["identity"],
            "sample": plan["sample"], "baseline": receipt.get("baseline"),
            "outcomes": receipt.get("outcomes")}


def markdown_text(value):
    """Render log text as one literal Markdown line (not markup)."""
    text = html.escape(" ".join(str(value).split()), quote=False)
    for char in ("\\", "`", "*", "_", "[", "]", "|", "~"):
        text = text.replace(char, "\\" + char)
    return text


def unknown_reasons(result, logs=None):
    """Explain unknown verdicts without implying imported receipts have logs."""
    rows = []
    if result["baseline"] == "unknown":
        rows.append(("Baseline", None))
    rows.extend((f"Mutant {markdown_text(m)}", m)
                for m, status in result["outcomes"].items() if status == "unknown")
    lines = []
    for label, mutant in rows:
        if logs is None:
            reason = "not supplied by external receipt (no local verdict log)"
        else:
            directory = "baseline" if mutant is None else "mutant-" + hashlib.sha256(mutant.encode()).hexdigest()
            verdict = adapter.load_json(logs / directory / "verdict.json")
            reason = verdict["reason"]
        lines.append(f"- {label} unknown reason: {markdown_text(reason)}")
    return "".join(line + "\n" for line in lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path, help="project containing src/")
    parser.add_argument("--tests", required=True, type=Path, help="feature directory containing steps/")
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path, help="new evidence directory outside inputs")
    parser.add_argument("--k", type=int, default=10)
    parser.add_argument("--seed", type=int, default=20261207)
    parser.add_argument("--timeout", type=int, default=15, help="seconds per Behave invocation")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--trusted", action="store_true", help="execute trusted local Python tests; not a sandbox")
    mode.add_argument("--plan", action="store_true", help="write V1.0 offline receipt template; execute nothing")
    mode.add_argument("--receipt", type=Path, help="import V1.0 offline evidence; execute nothing")
    a = parser.parse_args()
    if a.k < 1 or a.timeout < 1:
        parser.error("k and timeout must be positive")
    if any(p.is_symlink() for p in (a.project, a.tests, a.manifest)):
        parser.error("input root symlinks are not supported")
    project, tests, manifest = a.project.resolve(), a.tests.resolve(), a.manifest.resolve()
    out = a.out.resolve()
    if out.is_relative_to(project) or out.is_relative_to(tests) or a.out.is_symlink():
        parser.error("output must be a new directory outside inputs")
    # Verify the entire snapshot against the originals, including feature files and manifest.
    inputs = input_hashes(project, tests, manifest)
    with tempfile.TemporaryDirectory(prefix="ws6-v1-snapshot-") as tmp:
        root = Path(tmp).resolve()
        sp, st, sm = root / "project", root / "tests", root / "mutants.json"
        sp.mkdir()
        adapter.copy_tree(project / "src", sp / "src")
        adapter.copy_tree(tests, st)
        shutil.copy2(manifest, sm)
        if input_hashes(sp, st, sm) != inputs or input_hashes(project, tests, manifest) != inputs:
            raise RuntimeError("original inputs changed while taking snapshot")
        mutants = adapter.read_mutants(sm)
        adapter.reject_duplicate_results(sp / "src", mutants)
        cfg = {"framework": "behave", "static_rules": ["reserved_context_attribute"],
               "project_revision": inputs["src_sha256"], "k": a.k, "seed": a.seed,
               "survivor_warning_fraction": 0, "mutant_pool": list(mutants)}
        initial = gates.review(sp, st, cfg)
        plan = bound_plan(initial, inputs, a.k, a.seed)
        out.mkdir()
        try:
            write_json(out / "plan.json", plan)
            if a.plan:
                if input_hashes(project, tests, manifest) != inputs:
                    raise RuntimeError("original inputs changed during planning")
                print(out / "plan.json")
                return 0
            if a.receipt:
                receipt = adapter.load_json(a.receipt)
                if not isinstance(receipt, dict):
                    raise ValueError("receipt must be an object")
                evidence = "imported V1.0 operator receipt (not independently authenticated)"
            else:
                logs = out / "logs"
                logs.mkdir()
                rc = adapter.record_case(sp, st, sm, logs, None, a.timeout)
                baseline = {0: "pass", 10: "fail"}.get(rc, "unknown")
                outcomes = {}
                if baseline == "pass":
                    for m in plan["sample"]:
                        rc = adapter.record_case(sp, st, sm, logs, m, a.timeout)
                        outcomes[m] = {0: "survived", 10: "killed"}.get(rc, "unknown")
                receipt = {**plan, "baseline": baseline, "outcomes": outcomes}
                evidence = "trusted local Behave adapter execution, V1.0 snapshot"
            result = gates.review(sp, st, cfg, receipt=to_core_receipt(plan, receipt))
            # No valid summary if even the immutable-by-convention snapshot or the original changed.
            if input_hashes(sp, st, sm) != inputs or input_hashes(project, tests, manifest) != inputs:
                raise RuntimeError("original/snapshot inputs changed during review; discard evidence")
            result["input_hashes"] = inputs
            result["adapter"] = "behave==" + adapter.BEHAVE_VERSION if a.trusted else "external receipt"
            result["assertion_policy"] = adapter.ASSERTION_POLICY
            result["evidence"] = evidence
            result["observed_survivors"] = sum(v == "survived" for v in result["outcomes"].values())
            result["observed_unknowns"] = sum(v == "unknown" for v in result["outcomes"].values())
            write_json(out / "receipt.json", receipt)
            (out / "review.md").write_text(gates.markdown(result) + "\n## Adapter evidence\n\n"
                + "\n".join(f"- {key}: `{value}`" for key, value in inputs.items())
                + f"\n- Observed survivors: {result['observed_survivors']}; unknowns: {result['observed_unknowns']}."
                + "\n- Assertion policy: test-tree leaf AssertionError only; no sandbox.\n"
                + unknown_reasons(result, logs if a.trusted else None)
                + ("- See logs/ for discovery, execution, integrity and per-run verdicts.\n" if a.trusted else
                   "- External evidence is not independently authenticated.\n"), encoding="utf-8")
            # Summary is the completion marker; write only after all checks and other reports.
            write_json(out / "summary.json", result)
        except Exception as exc:
            write_json(out / "error.json", {"valid": False, "reason": str(exc)})
            raise
    print(f"G2={result['baseline']} G4={result['mutation']} outcomes={result['outcomes']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
