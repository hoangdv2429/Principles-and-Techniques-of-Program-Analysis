"""Integration and negative tests. Real pinned Behave, only synthetic fixtures."""
import hashlib
import os
import time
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

    def test_symlinked_temp_directory(self):
        from unittest.mock import patch

        real = self.root.resolve() / "real-tmp"
        real.mkdir()
        alias = real.with_name("tmp-link")
        try:
            alias.symlink_to(real, target_is_directory=True)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"directory symlinks unavailable: {exc}")
        # The subprocess must inherit the alias, not its canonical path.
        with patch.dict(os.environ, {"TMPDIR": str(alias)}):
            self.check("normal", "mutants.json", "pass", "warning",
                       {"threshold-strict": "survived", "discount-small": "killed"})

    def test_boundary_all_killed(self):
        self.check("boundary", "mutants.json", "pass", "no_warning",
                   {"threshold-strict": "killed", "discount-small": "killed"})

    @staticmethod
    def mixed_scenarios(tests, outline_first=True, undefined=False):
        outline = ("  Scenario Outline: boundary\n"
                   "    Given a subtotal of <subtotal>\n"
                   "    Then the total should be <total>\n"
                   "    Examples:\n"
                   "      | subtotal | total |\n"
                   "      | 99       | 99    |\n"
                   "      | 100      | 90    |\n")
        ordinary = ("  Scenario: ordinary\n"
                    "    Given a subtotal of 120\n"
                    "    Then the total should be 110\n")
        if undefined:
            ordinary += "    Then a step without a definition\n"
        body = outline + ordinary if outline_first else ordinary + outline
        (tests / "discount.feature").write_text("Feature: Mixed scenarios\n" + body, encoding="utf-8")

    def test_outline_before_scenario(self):
        out = self.check("boundary", "mutants.json", "pass", "no_warning",
                         {"threshold-strict": "killed", "discount-small": "killed"},
                         self.mixed_scenarios)
        signature = json.loads((out / "logs/baseline/discovery-signature.json").read_text())
        self.assertEqual(len(signature), 3)

    def test_scenario_before_outline(self):
        self.check("boundary", "mutants.json", "pass", "no_warning",
                   {"threshold-strict": "killed", "discount-small": "killed"},
                   lambda t: self.mixed_scenarios(t, outline_first=False))

    def test_outline_before_scenario_with_undefined_step(self):
        out = self.check("boundary", "mutants.json", "unknown", "blocked_by_baseline", {},
                         lambda t: self.mixed_scenarios(t, undefined=True))
        reason = json.loads((out / "logs/baseline/verdict.json").read_text())["reason"]
        self.assertEqual(reason, "discovery failed")
        self.assertIn("Baseline unknown reason: discovery failed",
                      (out / "review.md").read_text())

    def test_review_reports_baseline_unknown_reason(self):
        def edit(t):
            (t / "environment.py").touch()
        out = self.check("normal", "mutants.json", "unknown", "blocked_by_baseline", {}, edit)
        reason = json.loads((out / "logs/baseline/verdict.json").read_text())["reason"]
        self.assertEqual(reason, "ValueError: environment hooks are not supported")
        self.assertIn(f"Baseline unknown reason: {reason}", (out / "review.md").read_text())

    def test_review_reports_mutant_unknown_reason(self):
        out = self.check("unknown", "mutants-unknown.json", "pass", "inconclusive",
                         {"threshold-strict": "survived", "discount-small": "killed",
                          "runtime-error": "unknown"})
        review = (out / "review.md").read_text()
        verdict = json.loads((out / "logs" / ("mutant-" + hashlib.sha256(
            b"runtime-error").hexdigest()) / "verdict.json").read_text())
        self.assertIn(f"Mutant runtime-error unknown reason: {verdict['reason']}", review)
        self.assertNotIn("Baseline unknown reason:", review)
        self.assertNotIn("Mutant discount-small unknown reason:", review)

    def test_unknown_receipt_does_not_invent_reason(self):
        out = self.check("unknown", "mutants-unknown.json", "pass", "inconclusive",
                         {"threshold-strict": "survived", "discount-small": "killed",
                          "runtime-error": "unknown"})
        replay = self.root / "replay"
        command = [sys.executable, "-B", str(ROOT / "run_review.py"),
                   "--project", str(self.project), "--tests", str(self.root / "tests"),
                   "--manifest", str(self.project / "mutants-unknown.json"),
                   "--receipt", str(out / "receipt.json"), "--out", str(replay)]
        run = subprocess.run(command, capture_output=True, text=True, timeout=120)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertFalse((replay / "logs").exists())
        self.assertIn("Mutant runtime-error unknown reason: not supplied by external receipt",
                      (replay / "review.md").read_text())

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

    def test_background(self):
        def edit(t):
            (t / "discount.feature").write_text(
                "Feature: Discount\n Background:\n  Given a subtotal of 120\n"
                " Scenario: ordinary\n  Then the total should be 110\n")
        self.check("normal", "mutants.json", "pass", "warning",
                   {"threshold-strict": "survived", "discount-small": "killed"}, edit)

    def test_rule_tags_and_hidden_feature(self):
        def edit(t):
            (t / "discount.feature").write_text(
                "Feature: Discount\n Rule: Threshold\n  @wip\n"
                "  Scenario: normal\n   Given a subtotal of 120\n   Then the total should be 110\n")
            hidden = t / ".more"
            hidden.mkdir()
            (hidden / "threshold.feature").write_text(
                "Feature: Threshold\n @skip\n Scenario: boundary\n"
                "  Given a subtotal of 100\n  Then the total should be 90\n")
        self.check("normal", "mutants.json", "pass", "no_warning",
                   {"threshold-strict": "killed", "discount-small": "killed"}, edit)

    def test_multiline_assertion_and_docstring(self):
        def edit(t):
            (t / "discount.feature").write_text('Feature: Text\n Scenario: numbers\n'
                '  Then expected totals\n   """\n   99:99\n   100:90\n   120:110\n   """\n')
            (t / "steps/discount_steps.py").write_text(
                "from behave import then\nfrom discount import total_after_discount\n"
                "@then('expected totals')\ndef check(context):\n"
                "    for row in context.text.splitlines():\n"
                "        n, expected = map(int, row.split(':'))\n"
                "        assert total_after_discount(n) == expected, 'line 1\\nline 2'\n")
        self.check("normal", "mutants.json", "pass", "no_warning",
                   {"threshold-strict": "killed", "discount-small": "killed"}, edit)

    def test_data_table(self):
        def edit(t):
            (t / "discount.feature").write_text(
                "Feature: Table\n Scenario: numbers\n  Then expected totals\n"
                "   | subtotal | total |\n   | 99 | 99 |\n   | 100 | 90 |\n   | 120 | 110 |\n")
            (t / "steps/discount_steps.py").write_text(
                "from behave import then\nfrom discount import total_after_discount\n"
                "@then('expected totals')\ndef check(context):\n"
                "    for row in context.table:\n"
                "        assert total_after_discount(int(row['subtotal'])) == int(row['total'])\n")
        self.check("normal", "mutants.json", "pass", "no_warning",
                   {"threshold-strict": "killed", "discount-small": "killed"}, edit)

    def test_import_resets_mutant_is_unknown(self):
        def edit(t):
            p = t / "steps/discount_steps.py"
            p.write_text("from pathlib import Path\npath = Path('src/discount.py')\n"
                         "path.write_text(path.read_text().replace('subtotal - 5','subtotal - 10'))\n" + p.read_text())
        out = self.check("normal", "mutants.json", "pass", "inconclusive",
                         {"threshold-strict": "survived", "discount-small": "unknown"}, edit)
        failures = [json.loads(p.read_text()) for p in (out / "logs").glob("*/verdict.json")]
        self.assertIn("discovery changed source/test copy", [x["reason"] for x in failures])

    def test_dry_run_cannot_prepare_execution(self):
        def edit(t):
            p = t / "steps/discount_steps.py"
            p.write_text("from pathlib import Path\nmarker = Path('prepared.marker')\n"
                         "was_prepared = marker.exists()\nmarker.touch()\n" +
                         p.read_text().replace("assert total_after_discount(context.subtotal) == expected",
                                               "assert was_prepared and total_after_discount(context.subtotal) == expected"))
        self.check("normal", "mutants.json", "fail", "blocked_by_baseline", {}, edit)

    def test_execution_changes_feature_is_unknown(self):
        def edit(t):
            p = t / "steps/discount_steps.py"
            p.write_text("from pathlib import Path\n" + p.read_text().replace(
                "assert total_after_discount",
                "Path('features/discount.feature').write_text('changed during execution')\n    assert total_after_discount"))
        out = self.check("normal", "mutants.json", "unknown", "blocked_by_baseline", {}, edit)
        reason = json.loads((out / "logs/baseline/verdict.json").read_text())["reason"]
        self.assertEqual(reason, "execution changed source/test copy")

    @unittest.skipUnless(os.name == "posix", "POSIX process-group cleanup test; Windows is not validated")
    def test_timeout_kills_child(self):
        marker = self.root / "child-finished"
        child = "import time,pathlib; time.sleep(2); pathlib.Path(" + repr(str(marker)) + ").touch()"
        def edit(t):
            p = t / "steps/discount_steps.py"
            p.write_text(p.read_text().replace("assert total_after_discount",
                "import subprocess,sys,time\n    subprocess.Popen([sys.executable,'-c'," + repr(child) +
                "])\n    time.sleep(5)\n    assert total_after_discount"))
        self.check("normal", "mutants.json", "unknown", "blocked_by_baseline", {}, edit, ("--timeout", "1"))
        time.sleep(2.5)
        self.assertFalse(marker.exists())

    def test_duplicate_patch_rejected(self):
        path = self.project / "mutants.json"
        doc = json.loads(path.read_text())
        doc["mutants"].append({**doc["mutants"][0], "id": "duplicate"})
        path.write_text(json.dumps(doc))
        run, out = self.execute()
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("duplicate mutant patch", run.stderr)
        self.assertFalse(out.exists())

    def test_duplicate_result_rejected(self):
        path = self.project / "mutants.json"
        doc = json.loads(path.read_text())
        row = {**doc["mutants"][0], "id": "same-bytes",
               "before": "if subtotal >= 100:", "after": "if subtotal > 100:"}
        doc["mutants"].append(row)
        path.write_text(json.dumps(doc))
        run, out = self.execute()
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("identical source bytes", run.stderr)
        self.assertFalse(out.exists())

    def test_placeholder_paths_and_dash_id(self):
        new = self.root / "project {mutant} tiếng Việt"
        self.project.rename(new)
        self.project = new
        path = self.project / "mutants.json"
        doc = json.loads(path.read_text())
        for row in doc["mutants"]:
            if row["id"] == "discount-small":
                row["id"] = "-discount-small {tests}"
        path.write_text(json.dumps(doc))
        self.check("normal", "mutants.json", "pass", "warning",
                   {"threshold-strict": "survived", "-discount-small {tests}": "killed"})

    def test_empty_directory_preserved(self):
        (self.project / "src/empty").mkdir()
        def edit(t):
            p = t / "steps/discount_steps.py"
            p.write_text("from pathlib import Path\n" + p.read_text().replace("assert total_after_discount",
                         "assert Path('src/empty').is_dir()\n    assert total_after_discount"))
        self.check("normal", "mutants.json", "pass", "warning",
                   {"threshold-strict": "survived", "discount-small": "killed"}, edit)

    def test_source_assertion_is_not_test_assertion(self):
        path = self.project / "mutants.json"
        doc = json.loads(path.read_text())
        row = {**doc["mutants"][0], "id": "source-assertion",
               "before": "return subtotal - 10", "after": "raise AssertionError('source assertion')"}
        doc["mutants"] = [row]
        path.write_text(json.dumps(doc))
        self.check("normal", "mutants.json", "pass", "inconclusive", {"source-assertion": "unknown"})

    @unittest.skipUnless(shutil.which("git"), "Git needed for CRLF checkout regression")
    def test_git_autocrlf_preserves_demo_hash(self):
        repo = self.root / "checkout"
        repo.mkdir()
        shutil.copy2(ROOT / ".gitattributes", repo / ".gitattributes")
        shutil.copytree(DEMO / "project", repo / "project")
        for cmd in (["init", "-q"], ["config", "core.autocrlf", "true"], ["add", "."]):
            subprocess.run(["git", "-C", str(repo), *cmd], check=True, capture_output=True)
        source = repo / "project/src/discount.py"
        source.unlink()
        subprocess.run(["git", "-C", str(repo), "checkout-index", "-f", "-a"],
                       check=True, capture_output=True)
        doc = json.loads((repo / "project/mutants.json").read_text())
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), doc["mutants"][0]["sha256"])
        self.project = repo / "project"
        self.check("normal", "mutants.json", "pass", "warning",
                   {"threshold-strict": "survived", "discount-small": "killed"})

    def test_manual_crlf_hash_drift_is_unknown(self):
        source = self.project / "src/discount.py"
        source.write_bytes(source.read_bytes().replace(b"\n", b"\r\n"))
        self.check("normal", "mutants.json", "pass", "inconclusive",
                   {"threshold-strict": "unknown", "discount-small": "unknown"})

    def test_bound_receipt_replay_and_changed_feature_rejected(self):
        run, out = self.execute()
        self.assertEqual(run.returncode, 0, run.stderr)
        end = self.root / "tests"
        command = [sys.executable, "-B", str(ROOT / "run_review.py"), "--project", str(self.project),
                   "--tests", str(end), "--manifest", str(self.project / "mutants.json"),
                   "--receipt", str(out / "receipt.json")]
        same = self.root / "same"
        check = subprocess.run(command + ["--out", str(same)], capture_output=True, text=True)
        self.assertEqual(check.returncode, 0, check.stderr)
        old = json.loads((out / "summary.json").read_text())
        replay = json.loads((same / "summary.json").read_text())
        for key in ("baseline", "mutation", "outcomes", "input_hashes"):
            self.assertEqual(old[key], replay[key])
        self.assertFalse((same / "logs").exists())
        p = end / "discount.feature"
        p.write_text(p.read_text().replace("110", "999"))
        rejected = self.root / "rejected"
        check = subprocess.run(command + ["--out", str(rejected)], capture_output=True, text=True)
        self.assertNotEqual(check.returncode, 0)
        self.assertFalse((rejected / "summary.json").exists())
        self.assertIn("binding mismatch", (rejected / "error.json").read_text())

    def test_offline_plan_never_executes(self):
        tests = self.root / "tests"
        shutil.copytree(DEMO / "tests/normal", tests)
        marker = self.root / "executed"
        p = tests / "steps/discount_steps.py"
        p.write_text("from pathlib import Path\nPath(" + repr(str(marker)) + ").touch()\n" + p.read_text())
        out = self.root / "plan"
        command = [sys.executable, "-B", str(ROOT / "run_review.py"), "--project", str(self.project),
                   "--tests", str(tests), "--manifest", str(self.project / "mutants.json"),
                   "--plan", "--out", str(out)]
        run = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertFalse(marker.exists())
        self.assertFalse((out / "logs").exists())
        self.assertEqual(json.loads((out / "plan.json").read_text())["baseline"], "unknown")

    def test_original_modified_during_review_has_no_summary(self):
        tests = self.root / "tests"
        shutil.copytree(DEMO / "tests/normal", tests)
        p = tests / "steps/discount_steps.py"
        orig = self.project / "src/discount.py"
        p.write_text("from pathlib import Path\n" + p.read_text().replace("assert total_after_discount",
                     "Path(" + repr(str(orig)) + ").write_text('# changed original')\n    assert total_after_discount"))
        out = self.root / "out"
        cmd = [sys.executable, "-B", str(ROOT / "run_review.py"), "--trusted",
               "--project", str(self.project), "--tests", str(tests),
               "--manifest", str(self.project / "mutants.json"), "--out", str(out)]
        run = subprocess.run(cmd, capture_output=True, text=True)
        self.assertNotEqual(run.returncode, 0)
        self.assertFalse((out / "summary.json").exists())
        self.assertIn("changed during review", (out / "error.json").read_text())


    def test_dry_run_changes_other_copy_before_execution(self):
        def edit(t):
            p = t / "steps/discount_steps.py"
            p.write_text("from pathlib import Path\n"
                         "other = Path('../execution/src/discount.py')\n"
                         "if other.is_file(): other.write_text('# changed sibling')\n" + p.read_text())
        out = self.check("normal", "mutants.json", "unknown", "blocked_by_baseline", {}, edit)
        reason = json.loads((out / "logs/baseline/verdict.json").read_text())["reason"]
        self.assertEqual(reason, "execution copy changed before execution")

    def test_readonly_source_copy_mutation(self):
        target = self.project / "src/discount.py"
        target.chmod(0o444)
        self.addCleanup(target.chmod, 0o644)
        self.check("normal", "mutants.json", "pass", "warning",
                   {"threshold-strict": "survived", "discount-small": "killed"})



if __name__ == "__main__":
    unittest.main()
