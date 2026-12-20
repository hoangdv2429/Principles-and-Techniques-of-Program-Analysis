"""Execute the three trusted bundled demonstrations and verify expected verdicts."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CASES = {
    "normal": ("mutants.json", "warning",
               {"discount-small": "killed", "threshold-strict": "survived"}),
    "boundary": ("mutants.json", "no_warning",
                 {"discount-small": "killed", "threshold-strict": "killed"}),
    "unknown": ("mutants-unknown.json", "inconclusive",
                {"discount-small": "killed", "threshold-strict": "survived", "runtime-error": "unknown"}),
}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True, help="new directory outside the demo inputs")
    a = p.parse_args()
    out = a.out.resolve()
    if out.is_relative_to(HERE / "demo"):
        p.error("output cannot be inside demo inputs")
    out.mkdir()
    project = HERE / "demo" / "project"
    for case, (manifest, gate4, outcomes) in CASES.items():
        dest = out / case
        subprocess.run([sys.executable, "-B", str(HERE / "run_review.py"), "--trusted",
                        "--project", str(project), "--tests", str(HERE / "demo" / "tests" / case),
                        "--manifest", str(project / manifest), "--out", str(dest)], check=True)
        result = json.loads((dest / "summary.json").read_text(encoding="utf-8"))
        if (result["baseline"], result["mutation"], result["outcomes"]) != ("pass", gate4, outcomes):
            raise SystemExit(f"FAIL: {case}: {result}")
        print(f"PASS: {case}", flush=True)


if __name__ == "__main__":
    main()
