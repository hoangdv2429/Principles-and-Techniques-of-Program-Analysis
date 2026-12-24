"""Behave 1.3.3 adapter for trusted project-local test suites.

Protocol: 0=actual pass/survivor, 10=assertion originating in tests, 2=unknown.
A temporary copy is NOT a security sandbox. Only run trusted code.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import signal
import stat
import subprocess
import sys
import tempfile

BEHAVE_VERSION = "1.3.3"
ASSERTION_POLICY = "test-tree-leaf-assertion/1"
UNKNOWN = 2


def tree_entries(root):
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        raise ValueError(f"not a regular directory: {root}")
    entries = []
    for p in sorted(root.rglob("*")):
        if p.is_symlink():
            raise ValueError(f"symlink not supported: {p}")
        if "__pycache__" in p.relative_to(root).parts or p.suffix == ".pyc":
            continue
        if p.is_file() or p.is_dir():
            entries.append(p)
        else:
            raise ValueError(f"nonregular input: {p}")
    return entries


def tree_files(root):
    return [p for p in tree_entries(root) if p.is_file()]


def digest(root):
    root = Path(root)
    rows = []
    for p in tree_entries(root):
        rel = p.relative_to(root).as_posix()
        # Include empty directories and executable bits; ignore timestamps/cache files.
        if p.is_dir():
            rows.append([rel, "dir"])
        else:
            rows.append([rel, "file", stat.S_IMODE(p.stat().st_mode) & 0o111,
                         hashlib.sha256(p.read_bytes()).hexdigest()])
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


def copy_tree(root, target):
    target.mkdir()
    dirs = []
    for p in tree_entries(root):
        dest = target / p.relative_to(root)
        if p.is_dir():
            dest.mkdir(parents=True, exist_ok=True)
            dirs.append((p, dest))
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dest)
    for p, dest in reversed(dirs):
        shutil.copystat(p, dest)


def load_json(path):
    def unique(pairs):
        result = {}
        for k, v in pairs:
            if k in result:
                raise ValueError("duplicate JSON key: " + k)
            result[k] = v
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def read_mutants(path):
    doc = load_json(path)
    if not isinstance(doc, dict) or doc.get("schema") != "behave-local-mutants/1":
        raise ValueError("unsupported mutant manifest")
    rows = doc.get("mutants")
    if not isinstance(rows, list) or not rows:
        raise ValueError("manifest must contain at least one mutant")
    result, patches = {}, set()
    for row in rows:
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str)
            for k in ("id", "path", "sha256", "before", "after")):
            raise ValueError("invalid mutant entry")
        ident = row["id"]
        rel = PurePosixPath(row["path"])
        if (not ident or ident in result or rel.is_absolute() or ".." in rel.parts
                or "\\" in row["path"] or ":" in row["path"] or "\x00" in row["path"]
                or rel.suffix != ".py"):
            raise ValueError("invalid or duplicate mutant ID/path")
        if not row["before"] or row["before"] == row["after"]:
            raise ValueError("mutant must change a nonempty exact match")
        if len(row["sha256"]) != 64 or any(c not in "0123456789abcdef" for c in row["sha256"]):
            raise ValueError("invalid original SHA-256")
        patch = (rel.as_posix(), row["before"], row["after"])
        if patch in patches:
            raise ValueError("duplicate mutant patch, even with different ID")
        patches.add(patch)
        result[ident] = {**row, "path": rel.as_posix()}
    return result


def mutant_bytes(src, row):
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
    compile(new, str(p), "exec")
    return p, new


def reject_duplicate_results(src, mutants):
    """Distinct textual patches may create byte-identical mutated source."""
    seen = set()
    for row in mutants.values():
        try:
            p, new = mutant_bytes(src, row)
        except (ValueError, OSError, SyntaxError):
            continue  # invalid selected mutants will be unknown, not counted killed
        ident = (p.relative_to(src).as_posix(), hashlib.sha256(new).hexdigest())
        if ident in seen:
            raise ValueError("two mutants produce identical source bytes")
        seen.add(ident)


def apply_mutant(src, row):
    p, new = mutant_bytes(src, row)
    mode = stat.S_IMODE(p.stat().st_mode)
    try:
        p.chmod(mode | stat.S_IWUSR)
        p.write_bytes(new)
    finally:
        p.chmod(mode)


def kill_tree(proc):
    """Kill the POSIX process group (Windows best-effort taskkill; not a sandbox)."""
    if os.name == "posix":
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    elif os.name == "nt":
        try:
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           timeout=5, check=False)
        except (OSError, subprocess.TimeoutExpired):
            pass
    if proc.poll() is None:
        proc.kill()


def run_behave(work, logs, dry, timeout):
    name = "discovery" if dry else "execution"
    output = logs / (name + ".json")
    worker = Path(__file__).with_name("behave_worker.py").resolve()
    argv = [sys.executable, "-B", str(worker), "--no-color", "--no-snippets",
            "--format", "ws6-evidence", "--outfile", str(output)]
    if dry:
        argv.append("--dry-run")
    argv.append("features")
    env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "WINDIR", "LANG", "LC_ALL") if k in os.environ}
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1",
               HOME=str(work), USERPROFILE=str(work))
    flags = {"start_new_session": True} if os.name == "posix" else (
        {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {})
    proc = None
    try:
        proc = subprocess.Popen(argv, cwd=work, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, **flags)
        stdout, stderr = proc.communicate(timeout=timeout)
        (logs / (name + ".stdout")).write_bytes(stdout)
        (logs / (name + ".stderr")).write_bytes(stderr)
        return proc.returncode, load_json(output)
    except subprocess.TimeoutExpired as exc:
        kill_tree(proc)
        try:
            stdout, stderr = proc.communicate(timeout=2)
        except subprocess.TimeoutExpired:
            stdout, stderr = exc.stdout or b"", exc.stderr or b""
            proc.stdout.close()
            proc.stderr.close()
            proc.wait(timeout=2)
        (logs / (name + ".stdout")).write_bytes(stdout)
        (logs / (name + ".stderr")).write_bytes(stderr)
        (logs / (name + ".error")).write_text("timed out; attempted process tree termination", encoding="utf-8")
        return UNKNOWN, None
    except (OSError, ValueError) as exc:
        (logs / (name + ".error")).write_text(str(exc), encoding="utf-8")
        return UNKNOWN, None
    finally:
        if proc is not None:
            # Also clean up surviving same-group children after a normal exit.
            if os.name == "posix" or proc.poll() is None:
                kill_tree(proc)
            if proc.poll() is None:
                proc.wait(timeout=2)


def scenarios(doc, dry=False, expected_features=None):
    """Background is metadata: the runner includes its steps in each scenario."""
    if not isinstance(doc, list) or not doc:
        raise ValueError("missing feature report")
    result, files = {}, set()
    for feature in doc:
        file = feature["location"].rsplit(":", 1)[0].replace("\\", "/")
        if file in files:
            raise ValueError("duplicate feature report")
        files.add(file)
        items = feature["elements"]
        if any(e.get("type") not in ("scenario", "background") for e in items):
            raise ValueError("unsupported feature element")
        elements = [e for e in items if e["type"] == "scenario"]
        if not elements:
            raise ValueError("feature has no scenarios")
        if dry:
            # Behave 1.3.3 can report a failed feature in a successful dry-run
            # when an outline precedes an ordinary scenario. The feature status
            # is an aggregate, not evidence that steps were discovered. Keep the
            # scenario checks; run_case also requires rc == 0, the full feature
            # set, and a signature with every step bound and untested.
            if any(e["status"] != "untested" for e in elements):
                raise ValueError("incomplete discovery")
        else:
            statuses = [e["status"] for e in elements]
            if any(v not in ("passed", "failed") for v in statuses):
                raise ValueError("non-assertion scenario error or unexecuted scenario")
            if feature["status"] != ("failed" if "failed" in statuses else "passed"):
                raise ValueError("unexpected feature status")
        for scenario in elements:
            key = (feature["location"], scenario["location"], scenario["name"])
            if key in result or not scenario["steps"]:
                raise ValueError("duplicate or empty scenario")
            result[key] = scenario
    if not result or (expected_features is not None and files != expected_features):
        raise ValueError("missing or unexpected feature/scenario report")
    return result


def step_identity(step):
    # Include table/docstring, source location, type and concrete step text.
    return {k: v for k, v in step.items() if k not in ("match", "result")}


def signature(suite):
    rows = []
    for key, scenario in sorted(suite.items()):
        steps = []
        for step in scenario["steps"]:
            match = step.get("match")
            if not isinstance(match, dict) or not match.get("location") or step.get("result", {}).get("status") != "untested":
                raise ValueError("discovery did not bind every step")
            steps.append([step_identity(step), match])
        rows.append([list(key), steps])
    return rows


def classify(discovered, actual, rc):
    if set(discovered) != set(actual):
        return UNKNOWN, "scenario set differs from discovery"
    assertions = executed = 0
    for key, expected in discovered.items():
        scenario = actual[key]
        xs, ys = expected["steps"], scenario["steps"]
        if len(xs) != len(ys):
            return UNKNOWN, "step count differs"
        failed = False
        for x, y in zip(xs, ys):
            if step_identity(x) != step_identity(y):
                return UNKNOWN, "step identity differs"
            result = y.get("result") or {}
            status = result.get("status")
            if failed and status in (None, "skipped", "untested"):
                continue
            if failed or y.get("match") != x["match"]:
                return UNKNOWN, "binding or execution differs"
            if status == "passed":
                executed += 1
            elif status == "failed" and result.get("assertion_origin") == "test":
                assertions += 1
                executed += 1
                failed = True
            else:
                return UNKNOWN, f"non-test assertion, error or unexecuted step: {status}/{result.get('assertion_origin')}"
        if scenario["status"] != ("failed" if failed else "passed"):
            return UNKNOWN, "unexpected scenario status"
    if not executed:
        return UNKNOWN, "no steps executed"
    if rc == 0 and assertions == 0:
        return 0, "all discovered steps passed"
    if rc == 1 and assertions > 0:
        return 10, "confirmed assertion originating in test tree"
    return UNKNOWN, "runner exit/result mismatch"


def run_case(project, tests, manifest, logdir, baseline_log, mutant, timeout):
    import importlib.metadata
    if importlib.metadata.version("behave") != BEHAVE_VERSION:
        raise ValueError("requires behave==" + BEHAVE_VERSION)
    test_files = tree_files(tests)
    if any(p.name == "environment.py" for p in test_files):
        raise ValueError("environment hooks are not supported")
    expected = {"features/" + p.relative_to(tests).as_posix() for p in test_files if p.suffix == ".feature"}
    if not expected or not (tests / "steps").is_dir():
        raise ValueError("requires feature files and features/steps/")
    src = project / "src"
    mutants = read_mutants(manifest)
    with tempfile.TemporaryDirectory(prefix="ws6-behave-") as tmp:
        # Dry-run imports steps: never reuse that worktree for actual execution.
        root = Path(tmp).resolve()
        roots = [root / "discovery", root / "execution"]
        identities = []
        for work in roots:
            work.mkdir()
            copy_tree(src, work / "src")
            copy_tree(tests, work / "features")
            if mutant is not None:
                if mutant not in mutants:
                    raise ValueError("unknown mutant ID")
                apply_mutant(work / "src", mutants[mutant])
            identities.append([digest(work / "src"), digest(work / "features")])
        if identities[0] != identities[1]:
            return UNKNOWN, "discovery/execution snapshots differ"
        for dry, work, before in zip((True, False), roots, identities):
            name = "discovery" if dry else "execution"
            current = [digest(work / "src"), digest(work / "features")]
            if current != before:
                (logdir / (name + "-integrity.json")).write_text(json.dumps(
                    {"before": before, "actual_before": current, "unchanged": False}, indent=2) + "\n", encoding="utf-8")
                return UNKNOWN, name + " copy changed before execution"
            rc, report = run_behave(work, logdir, dry=dry, timeout=timeout)
            after = [digest(work / "src"), digest(work / "features")]
            (logdir / (name + "-integrity.json")).write_text(json.dumps(
                {"before": before, "after": after, "unchanged": before == after}, indent=2) + "\n", encoding="utf-8")
            if before != after:
                return UNKNOWN, name + " changed source/test copy"
            if report is None:
                return UNKNOWN, name + " failed, timed out or produced no report"
            if dry:
                if rc != 0:
                    return UNKNOWN, "discovery failed"
                discovery = scenarios(report, dry=True, expected_features=expected)
                sig = signature(discovery)
                (logdir / "discovery-signature.json").write_text(json.dumps(sig, indent=2), encoding="utf-8")
                if mutant is not None:
                    ref = load_json(baseline_log / "discovery-signature.json")
                    if sig != ref:
                        return UNKNOWN, "mutant discovery differs from pristine baseline"
            else:
                return classify(discovery, scenarios(report, expected_features=expected), rc)
    return UNKNOWN, "no execution"


def record_case(project, tests, manifest, logs, mutant, timeout):
    logdir = logs / ("baseline" if mutant is None else "mutant-" + hashlib.sha256(mutant.encode()).hexdigest())
    logdir.mkdir()
    try:
        rc, reason = run_case(project, tests, manifest, logdir, logs / "baseline", mutant, timeout)
    except Exception as exc:
        rc, reason = UNKNOWN, f"{type(exc).__name__}: {exc}"
    (logdir / "verdict.json").write_text(json.dumps({"mutant": mutant, "code": rc, "reason": reason}, indent=2) + "\n", encoding="utf-8")
    return rc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--tests", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--logs", required=True, type=Path)
    parser.add_argument("--mutant")
    parser.add_argument("--timeout", type=int, default=15)
    parser.add_argument("--trusted", action="store_true")
    a = parser.parse_args()
    if not a.trusted or a.timeout < 1:
        parser.error("trusted opt-in and positive timeout required")
    return record_case(a.project, a.tests, a.manifest, a.logs, a.mutant, a.timeout)


if __name__ == "__main__":
    raise SystemExit(main())
