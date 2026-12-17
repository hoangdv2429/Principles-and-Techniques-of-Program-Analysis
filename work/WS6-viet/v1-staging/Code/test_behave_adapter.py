"""Integration and negative tests. Real pinned Behave, only synthetic fixtures."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from behave_adapter import apply_mutant, read_mutants, digest

ROOT = Path(__file__).resolve().parent
DEMO = ROOT / "demo"


class AdapterIntegration(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.project = self.root / "project"
        shutil.copytree(DEMO / "project", self.project)

    def execute(self, case="normal", manifest="mutants.json", edit=None, extra=(), trusted=True):
        tests = self.root / "tests"
        shutil.copytree(DEMO / "tests" / case, tests)
        if edit:
            edit(tests)
        out = self.root / "out"
        args = [sys.executable, "-B", str(ROOT / "run_review.py"),
                "--project", str(self.project), "--tests", str(tests),
                "--manifest", str(self.project / manifest), "--out", str(out)]
        if trusted:
            args.append("--trusted")
        before = digest(self.project)
        test_before = digest(tests)
        run = subprocess.run(args + list(extra), capture_output=True, text=True, timeout=120)
        self.assertEqual(before, digest(self.project))
        self.assertEqual(test_before, digest(tests))
        return run, out

    def check(self, case, manifest, baseline, mutation, outcomes, edit=None, extra=()):
        run, out = self.execute(case, manifest, edit, extra)
        self.assertEqual(run.returncode, 0, run.stderr)
        result = json.loads((out / "summary.json").read_text())
        self.assertEqual(result["baseline"], baseline)
        self.assertEqual(result["mutation"], mutation)
        self.assertEqual(result["outcomes"], outcomes)
        self.assertTrue((out / "review.md").is_file())
        verdicts = [json.loads(p.read_text()) for p in (out / "logs").glob("*/verdict.json")]
        self.assertEqual(len(verdicts), 1 + len(outcomes))
        if baseline != "pass":
            self.assertFalse(list((out / "logs").glob("mutant-*")))
        return out

    def test_normal_survivor_warning(self):
        self.check("normal", "mutants.json", "pass", "warning",
                   {"threshold-strict": "survived", "discount-small": "killed"})

    def test_boundary_all_killed(self):
        self.check("boundary", "mutants.json", "pass", "no_warning",
                   {"threshold-strict": "killed", "discount-small": "killed"})

    def test_runtime_error_is_unknown(self):
        self.check("unknown", "mutants-unknown.json", "pass", "inconclusive",
                   {"threshold-strict": "survived", "discount-small": "killed", "runtime-error": "unknown"})

    def test_baseline_assertion_failure_blocks_mutation(self):
        def edit(t):
            p = t / "discount.feature"
            p.write_text(p.read_text().replace("110", "111"))
        self.check("normal", "mutants.json", "fail", "blocked_by_baseline", {}, edit)

    def test_undefined_step_is_unknown(self):
        def edit(t):
            p = t / "discount.feature"
            p.write_text(p.read_text().replace("the total should be", "no step matches"))
        self.check("normal", "mutants.json", "unknown", "blocked_by_baseline", {}, edit)

    def test_no_scenarios_is_unknown(self):
        def edit(t):
            (t / "discount.feature").write_text("Feature: Empty\n")
        self.check("normal", "mutants.json", "unknown", "blocked_by_baseline", {}, edit)

    def test_unknown_mutant_hash(self):
        path = self.project / "mutants.json"
        rows = json.loads(path.read_text())
        rows["mutants"][0]["sha256"] = "0" * 64
        path.write_text(json.dumps(rows))
        self.check("normal", "mutants.json", "pass", "inconclusive",
                   {"threshold-strict": "unknown", "discount-small": "killed"})

    def test_compile_error_is_unknown(self):
        path = self.project / "mutants.json"
        rows = json.loads(path.read_text())
        rows["mutants"][0]["after"] = "subtotal >"
        path.write_text(json.dumps(rows))
        self.check("normal", "mutants.json", "pass", "inconclusive",
                   {"threshold-strict": "unknown", "discount-small": "killed"})

    def test_timeout_is_unknown(self):
        def edit(t):
            p = t / "steps" / "discount_steps.py"
            p.write_text(p.read_text().replace("assert total_after_discount", "import time\n    time.sleep(3)\n    assert total_after_discount"))
        self.check("normal", "mutants.json", "unknown", "blocked_by_baseline", {}, edit, ("--timeout", "1"))

    def test_requires_trusted_opt_in(self):
        run, out = self.execute(trusted=False)
        self.assertNotEqual(run.returncode, 0)
        self.assertFalse(out.exists())

    def test_reject_path_escape(self):
        path = self.project / "mutants.json"
        rows = json.loads(path.read_text())
        rows["mutants"][0]["path"] = "../discount.py"
        path.write_text(json.dumps(rows))
        with self.assertRaises(ValueError):
            read_mutants(path)

    def test_reject_ambiguous_patch(self):
        src = self.project / "src"
        target = src / "discount.py"
        target.write_text("x = 1\ny = 1\n")
        row = {"path": "discount.py", "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
               "before": "1", "after": "2"}
        with self.assertRaises(ValueError):
            apply_mutant(src, row)
        self.assertEqual(target.read_text(), "x = 1\ny = 1\n")

    def test_existing_output_not_overwritten(self):
        run, out = self.execute()
        self.assertEqual(run.returncode, 0, run.stderr)
        old = (out / "summary.json").read_bytes()
        cmd = [sys.executable, "-B", str(ROOT / "run_review.py"), "--trusted",
               "--project", str(self.project), "--tests", str(self.root / "tests"),
               "--manifest", str(self.project / "mutants.json"), "--out", str(out)]
        again = subprocess.run(cmd, capture_output=True, text=True)
        self.assertNotEqual(again.returncode, 0)
        self.assertEqual(old, (out / "summary.json").read_bytes())

    def test_new_local_project(self):
        target = self.project / "src" / "discount.py"
        target.unlink()
        target = self.project / "src" / "clamp.py"
        target.write_text("def clamp(n):\n    return max(0, n)\n")
        sha = hashlib.sha256(target.read_bytes()).hexdigest()
        (self.project / "mutants.json").write_text(json.dumps({
            "schema": "behave-local-mutants/1", "mutants": [
                {"id": "clamp-negative", "path": "clamp.py", "sha256": sha,
                 "before": "max(0, n)", "after": "min(0, n)"}]}))
        def edit(t):
            (t / "steps" / "discount_steps.py").write_text(
                'from behave import then\nfrom clamp import clamp\n'
                '@then("clamping {value:d} gives {expected:d}")\n'
                'def check(context, value, expected):\n    assert clamp(value) == expected\n')
            (t / "discount.feature").write_text(
                "Feature: Clamp\n Scenario: Positive value\n  Then clamping 4 gives 4\n")
        self.check("normal", "mutants.json", "pass", "no_warning",
                   {"clamp-negative": "killed"}, edit)

    def test_assertion_skips_only_later_steps(self):
        def edit(t):
            p = t / "discount.feature"
            p.write_text(p.read_text() + "    Then the total should be 110\n")
        self.check("normal", "mutants.json", "pass", "warning",
                   {"threshold-strict": "survived", "discount-small": "killed"}, edit)

    def test_hooks_are_unknown(self):
        def edit(t):
            (t / "environment.py").write_text("def before_all(context): pass\n")
        self.check("normal", "mutants.json", "unknown", "blocked_by_baseline", {}, edit)


if __name__ == "__main__":
    unittest.main()
