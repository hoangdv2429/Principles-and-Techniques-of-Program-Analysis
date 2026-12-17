"""Run v1.0 with the Behave adapter, only on authorized trusted local inputs."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import behave_adapter
import gates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path, help="project containing src/")
    parser.add_argument("--tests", required=True, type=Path, help="feature directory containing steps/")
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path, help="new evidence directory outside inputs")
    parser.add_argument("--k", type=int, default=10)
    parser.add_argument("--seed", type=int, default=20261207)
    parser.add_argument("--timeout", type=int, default=15, help="seconds per Behave invocation")
    parser.add_argument("--trusted", action="store_true", help="explicit consent to execute trusted Python tests; not a sandbox")
    a = parser.parse_args()
    if not a.trusted:
        parser.error("--trusted is required; use gates.py without --run for static analysis")
    if a.k < 1 or a.timeout < 1:
        parser.error("k and timeout must be positive")
    project, tests, manifest = a.project.resolve(), a.tests.resolve(), a.manifest.resolve()
    out = a.out.resolve()
    if out.is_relative_to(project) or out.is_relative_to(tests) or a.out.is_symlink():
        parser.error("output must be a new directory outside inputs")
    mutants = behave_adapter.read_mutants(manifest)
    inputs = {"src_sha256": behave_adapter.digest(project / "src"),
              "tests_tree_sha256": behave_adapter.digest(tests),
              "manifest_sha256": hashlib.sha256(manifest.read_bytes()).hexdigest()}
    out.mkdir()  # no overwrite, parent must exist
    logs = out / "logs"
    logs.mkdir()
    cmd = [sys.executable, "-B", str(Path(__file__).with_name("behave_adapter.py")),
           "--project", "{project}", "--tests", "{tests}", "--manifest", str(manifest),
           "--logs", str(logs), "--timeout", str(a.timeout)]
    cfg = {"framework": "behave", "static_rules": ["reserved_context_attribute"],
           "project_revision": inputs["src_sha256"], "k": a.k, "seed": a.seed,
           "timeout_seconds": 2*a.timeout + 10, "survivor_warning_fraction": 0,
           "baseline_command": cmd, "mutant_command": cmd + ["--mutant", "{mutant}"],
           "mutant_pool": list(mutants)}
    result = gates.review(project, tests, cfg, run=True)
    # Evidence is invalid if the original files were changed during execution.
    after = {"src_sha256": behave_adapter.digest(project / "src"),
             "tests_tree_sha256": behave_adapter.digest(tests),
             "manifest_sha256": hashlib.sha256(manifest.read_bytes()).hexdigest()}
    if after != inputs:
        raise RuntimeError("original inputs changed during review; do not use the evidence")
    result["input_hashes"] = inputs
    result["adapter"] = "behave==" + behave_adapter.BEHAVE_VERSION
    (out / "summary.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "review.md").write_text(gates.markdown(result) + "\n## Adapter evidence\n\n"
        + "\n".join(f"- {key}: `{value}`" for key, value in inputs.items())
        + "\n- See logs/ for discovery, execution and per-run verdicts. No sandbox; trusted test fixtures only.\n", encoding="utf-8")
    print(f"G2={result['baseline']} G4={result['mutation']} outcomes={result['outcomes']}")
    return 0  # verdicts are recorded in output, not encoded in process success


if __name__ == "__main__":
    raise SystemExit(main())
