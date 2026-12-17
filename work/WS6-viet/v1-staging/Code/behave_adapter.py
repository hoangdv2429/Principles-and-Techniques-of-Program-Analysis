"""Behave 1.3.3 adapter for trusted, project-local test suites.

Protocol: 0=actual pass/survivor, 10=assertion failure, 2=unknown.
A temporary copy is NOT a security sandbox. Only run trusted code.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
import tempfile

BEHAVE_VERSION = "1.3.3"
UNKNOWN = 2


def tree_files(root):
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        raise ValueError(f"not a regular directory: {root}")
    files = []
    for p in sorted(root.rglob("*")):
        if p.is_symlink():
            raise ValueError(f"symlink not supported: {p}")
        if p.is_file():
            if "__pycache__" not in p.parts and p.suffix != ".pyc":
                files.append(p)
        elif not p.is_dir():
            raise ValueError(f"nonregular input: {p}")
    return files


def digest(root):
    rows = [(p.relative_to(root).as_posix(), hashlib.sha256(p.read_bytes()).hexdigest())
            for p in tree_files(root)]
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


def copy_tree(root, target):
    target.mkdir()
    for p in tree_files(root):
        dest = target / p.relative_to(root)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, dest)


def read_mutants(path):
    doc = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(doc, dict) or doc.get("schema") != "behave-local-mutants/1":
        raise ValueError("unsupported mutant manifest")
    rows = doc.get("mutants")
    if not isinstance(rows, list) or not rows:
        raise ValueError("manifest must contain at least one mutant")
    result = {}
    for row in rows:
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str)
            for k in ("id", "path", "sha256", "before", "after")):
            raise ValueError("invalid mutant entry")
        ident = row["id"]
        rel = PurePosixPath(row["path"])
        if not ident or ident in result or rel.is_absolute() or ".." in rel.parts or "\\" in row["path"] or rel.suffix != ".py":
            raise ValueError("invalid or duplicate mutant ID/path")
        if not row["before"] or row["before"] == row["after"]:
            raise ValueError("mutant must change a nonempty exact match")
        if len(row["sha256"]) != 64 or any(c not in "0123456789abcdef" for c in row["sha256"]):
            raise ValueError("invalid original SHA-256")
        result[ident] = row
    return result


def apply_mutant(src, row):
    p = src.joinpath(*PurePosixPath(row["path"]).parts)
    if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(src.resolve()):
        raise ValueError("missing or unsafe mutant target")
    old = p.read_bytes()
    if hashlib.sha256(old).hexdigest() != row["sha256"]:
        raise ValueError("mutant original hash mismatch")
    before, after = row["before"].encode(), row["after"].encode()
    if old.count(before) != 1:
        raise ValueError("mutant requires exactly one match")
    new = old.replace(before, after, 1)
    compile(new, str(p), "exec")  # syntax errors are unknown, never kills
    p.write_bytes(new)


def run_behave(work, logs, dry, timeout):
    name = "discovery" if dry else "execution"
    output = logs / (name + ".json")
    argv = [sys.executable, "-B", "-m", "behave", "--no-color", "--no-snippets",
            "--format", "json", "--outfile", str(output)]
    if dry:
        argv.append("--dry-run")
    argv.append("features")
    # No inherited credentials, Python paths, or user-level Behave configuration.
    # PATH is retained to let a trusted interpreter operate. No network sandbox.
    env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "WINDIR", "LANG", "LC_ALL") if k in os.environ}
    env.update(PYTHONPATH=str(work / "src"), PYTHONDONTWRITEBYTECODE="1",
               PYTHONUTF8="1", HOME=str(work), USERPROFILE=str(work))
    try:
        run = subprocess.run(argv, cwd=work, env=env, capture_output=True,
                             timeout=timeout, check=False)
        (logs / (name + ".stdout")).write_bytes(run.stdout)
        (logs / (name + ".stderr")).write_bytes(run.stderr)
        return run.returncode, json.loads(output.read_text(encoding="utf-8"))
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        if isinstance(exc, subprocess.TimeoutExpired):
            (logs / (name + ".stdout")).write_bytes(exc.stdout or b"")
            (logs / (name + ".stderr")).write_bytes(exc.stderr or b"")
        (logs / (name + ".error")).write_text(str(exc), encoding="utf-8")
        return UNKNOWN, None


def scenarios(doc, dry=False):
    """Require a nonempty complete JSON report; reject unsupported element types."""
    if not isinstance(doc, list) or not doc:
        raise ValueError("missing feature report")
    result = {}
    for feature in doc:
        elements = feature["elements"]
        if not elements:
            raise ValueError("feature has no scenarios")
        if dry:
            if feature["status"] not in ("untested", "passed") or any(e["status"] != "untested" for e in elements):
                raise ValueError("incomplete discovery")
        else:
            statuses = [e["status"] for e in elements]
            if any(v not in ("passed", "failed") for v in statuses):
                raise ValueError("non-assertion scenario error or unexecuted scenario")
            if feature["status"] != ("failed" if "failed" in statuses else "passed"):
                raise ValueError("unexpected feature status")
        for scenario in elements:
            if scenario["type"] != "scenario":
                raise ValueError("unsupported feature element")
            key = (feature["location"], scenario["location"], scenario["name"])
            if key in result or not scenario["steps"]:
                raise ValueError("duplicate or empty scenario")
            result[key] = scenario
    if not result:
        raise ValueError("no scenarios")
    return result


def signature(suite):
    rows = []
    for key, scenario in sorted(suite.items()):
        steps = []
        for step in scenario["steps"]:
            match = step.get("match")
            if not isinstance(match, dict) or not match.get("location") or step.get("result", {}).get("status") != "untested":
                raise ValueError("discovery did not bind every step")
            steps.append([step["keyword"], step["name"], match["location"]])
        rows.append([list(key), steps])
    return rows


def classify(discovered, actual, rc):
    """Conservative: only fully passed scenarios or explicit assertion failures."""
    if set(discovered) != set(actual):
        return UNKNOWN, "scenario set differs from discovery"
    assertions = 0
    executed = 0
    for key, expected in discovered.items():
        scenario = actual[key]
        xs, ys = expected["steps"], scenario["steps"]
        if len(xs) != len(ys):
            return UNKNOWN, "step count differs"
        failed = False
        for x, y in zip(xs, ys):
            if (x["keyword"], x["name"]) != (y["keyword"], y["name"]):
                return UNKNOWN, "step identity differs"
            result = y.get("result") or {}
            status = result.get("status")
            if failed and status in (None, "skipped", "untested"):
                continue  # only after a confirmed assertion in the same scenario
            if failed or (y.get("match") or {}).get("location") != x["match"]["location"]:
                return UNKNOWN, "binding or execution differs"
            if status == "passed":
                executed += 1
            elif status == "failed" and str(result.get("error_message", "")).startswith("ASSERT FAILED:"):
                assertions += 1
                executed += 1
                failed = True
            else:
                return UNKNOWN, f"non-assertion or unexecuted step: {status}"
        if scenario["status"] != ("failed" if failed else "passed"):
            return UNKNOWN, "unexpected scenario status"
    if not executed:
        return UNKNOWN, "no steps executed"
    if rc == 0 and assertions == 0:
        return 0, "all discovered steps passed"
    if rc == 1 and assertions > 0:
        return 10, "confirmed assertion failure"
    return UNKNOWN, "runner exit/result mismatch"


def run_case(project, tests, manifest, logdir, baseline_log, mutant, timeout):
    import importlib.metadata
    if importlib.metadata.version("behave") != BEHAVE_VERSION:
        raise ValueError("requires behave==" + BEHAVE_VERSION)
    # Only conventional features + steps layout; hooks/config/custom runners are out of scope.
    test_files = tree_files(tests)
    if any(p.name == "environment.py" for p in test_files):
        raise ValueError("environment hooks are not supported")
    if not any(p.suffix == ".feature" for p in test_files):
        raise ValueError("no feature files")
    if not (tests / "steps").is_dir():
        raise ValueError("requires features/steps/")
    src = project / "src"
    mutants = read_mutants(manifest)
    with tempfile.TemporaryDirectory(prefix="ws6-behave-") as tmp:
        work = Path(tmp)
        copy_tree(src, work / "src")
        copy_tree(tests, work / "features")
        if mutant is not None:
            if mutant not in mutants:
                raise ValueError("unknown mutant ID")
            apply_mutant(work / "src", mutants[mutant])
        rc, report = run_behave(work, logdir, dry=True, timeout=timeout)
        if rc != 0:
            return UNKNOWN, "discovery failed"
        discovery = scenarios(report, dry=True)
        sig = signature(discovery)
        (logdir / "discovery-signature.json").write_text(json.dumps(sig, indent=2), encoding="utf-8")
        if mutant is not None:
            ref = json.loads((baseline_log / "discovery-signature.json").read_text(encoding="utf-8"))
            if sig != ref:
                return UNKNOWN, "mutant discovery differs from pristine baseline"
        rc, report = run_behave(work, logdir, dry=False, timeout=timeout)
        return classify(discovery, scenarios(report), rc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--tests", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--logs", required=True, type=Path)
    parser.add_argument("--mutant")
    parser.add_argument("--timeout", type=int, default=15)
    a = parser.parse_args()
    # Stable output names do not use untrusted IDs as filenames.
    logdir = a.logs / ("baseline" if a.mutant is None else "mutant-" + hashlib.sha256(a.mutant.encode()).hexdigest()[:16])
    logdir.mkdir()
    try:
        rc, reason = run_case(a.project, a.tests, a.manifest, logdir, a.logs / "baseline", a.mutant, a.timeout)
    except Exception as exc:
        rc, reason = UNKNOWN, f"{type(exc).__name__}: {exc}"
    (logdir / "verdict.json").write_text(json.dumps({"mutant": a.mutant, "code": rc, "reason": reason}, indent=2) + "\n", encoding="utf-8")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
