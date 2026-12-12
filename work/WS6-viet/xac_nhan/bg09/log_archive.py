"""Compact BG09 log publication while retaining the live on-disk layout."""
import argparse
import contextlib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

REL = Path("work/WS6-viet/xac_nhan/bg09")
ROOT = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
HERE = ROOT / REL
LOGS = HERE / "logs"
GROUPS = ("ba", "generation", "operations")
FORBIDDEN = {"auth.json", "codex-home", ".env", ".git", ".masterba"}
PATTERNS = (rb'\bsk-[A-Za-z0-9_-]{30,}', rb'\beyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}', rb'-----BEGIN (?:OPENSSH |RSA |EC )?PRIVATE KEY-----')
CONTROL = {".gitignore", "README.md", "manifest.jsonl", "llm_calls.tsv", *(g+"_logs.zip" for g in GROUPS)}
LOCAL_ONLY = {"unattended/worker.log", "unattended/continuous.log"}

def git(*args):
    return subprocess.check_output(["git", *map(str, args)], cwd=ROOT, text=True)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def category(name):
    return name.split("/")[0] if name.startswith(("ba/", "generation/")) else "operations"

def checked(path, name):
    if path.is_symlink() or FORBIDDEN.intersection(Path(name).parts):
        raise RuntimeError("Forbidden log path: "+name)
    data = path.read_bytes()
    if any(re.search(p, data) for p in PATTERNS):
        raise RuntimeError("Credential pattern requires review: "+name+" (value omitted)")
    return data

def raw():
    for folder, dirs, files in os.walk(LOGS, followlinks=False):
        for d in dirs:
            p = Path(folder)/d
            if p.is_symlink() or d in FORBIDDEN:
                raise RuntimeError("Forbidden log directory: "+str(p.relative_to(LOGS)))
        for f in files:
            p = Path(folder)/f
            name = p.relative_to(LOGS).as_posix()
            if name in CONTROL or name in LOCAL_ONLY:
                continue
            if not p.is_file() or p.is_symlink():
                raise RuntimeError("Not a regular log: "+name)
            yield name, p

def load_manifest():
    p = LOGS/"manifest.jsonl"
    return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

def validate_rows(rows):
    seen = set()
    for r in rows:
        n = r["path"]
        p = Path(n)
        if (p.is_absolute() or ".." in p.parts or p.as_posix()!=n or "\\" in n
                or n in CONTROL or n in LOCAL_ONLY or FORBIDDEN.intersection(p.parts)
                or n in seen or r["archive"] != category(n)+"_logs.zip"):
            raise RuntimeError("Invalid archive path: "+n)
        seen.add(n)

def verify(rows, directory=None):
    directory = LOGS if directory is None else directory
    validate_rows(rows)
    for group in GROUPS:
        name = group+"_logs.zip"
        expected = {r["path"]:r for r in rows if r["archive"] == name}
        with zipfile.ZipFile(directory/name) as z:
            if len(z.namelist()) != len(expected) or set(z.namelist()) != set(expected):
                raise RuntimeError("Archive member mismatch: "+name)
            for n,r in expected.items():
                data = z.read(n)
                if len(data)!=r["bytes"] or sha(data)!=r["sha256"]:
                    raise RuntimeError("Archive hash mismatch: "+n)

def restore_baseline():
    """Recover the removed tracked files from their immutable parent commit.

    Never overwrite a local file or mix a newer archive set with older ZIPs.
    Git blob IDs and byte lengths authenticate the original tracked contents.
    """
    index = HERE/"receipts/log_archive_baseline.json"
    if not index.exists():
        return 0
    meta = json.loads(index.read_text())
    commit = meta["source_commit"]
    if meta["schema"] != "bg09-local-log-baseline/1" or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise RuntimeError("Invalid baseline reference")
    rows = meta["files"]
    archive_names = {"logs/manifest.jsonl", *("logs/"+g+"_logs.zip" for g in GROUPS)}
    archive_rows = [r for r in rows if r["path"] in archive_names]
    if len(archive_rows)!=4 or {r["path"] for r in archive_rows}!=archive_names:
        raise RuntimeError("Incomplete baseline archive index")
    def blob_id(data):
        return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    def checked_path(r):
        name=r["path"]
        p=HERE/name
        if (name not in archive_names and not re.fullmatch(r"predictions/(?:[^/]+/)+workspaces/[^/]+\.log",name)) or any(a.is_symlink() for a in (p,*p.parents)):
            raise RuntimeError("Unsafe baseline path: "+name)
        return p
    missing_archives=[r for r in archive_rows if not checked_path(r).is_file()]
    if missing_archives:
        for r in archive_rows:
            p=checked_path(r)
            if p.exists() and blob_id(p.read_bytes())!=r["git_blob_sha"]:
                raise RuntimeError("Partial archive set contains newer data; preserve it and reconcile manually")
    count=0
    for r in rows:
        p=checked_path(r)
        if p.exists():
            if not p.is_file():
                raise RuntimeError("Non-file baseline path: "+r["path"])
            continue
        data=subprocess.check_output(["git","show",commit+":"+str(REL/r["path"])],cwd=ROOT)
        if len(data)!=r["bytes"] or blob_id(data)!=r["git_blob_sha"]:
            raise RuntimeError("Baseline Git blob mismatch: "+r["path"])
        p.parent.mkdir(parents=True,exist_ok=True)
        with p.open("xb") as out:
            out.write(data)
        count+=1
    if count:
        print("Restored",count,"local baseline files from",commit)
    return count


def require_live_logs():
    """Fail closed rather than start with a missing attempt ledger or raw log."""
    if not (HERE/"receipts/log_archive_baseline.json").exists():
        return
    rows=load_manifest()
    if not rows:
        raise RuntimeError("Local archive manifest absent; run log_archive.py --restore while stopped")
    verify(rows)
    reconcile_missing(rows, sorted(raw()))
    for r in rows:
        name=r["path"]
        if name.endswith("/attempts.jsonl"):
            p=LOGS/name
            if not p.is_file():
                raise RuntimeError("Missing BA ledger: "+name)


def restore():
    restore_baseline()
    rows = load_manifest()
    if not rows:
        raise RuntimeError("Manifest missing or empty")
    verify(rows)
    count = 0
    for g in GROUPS:
        with zipfile.ZipFile(LOGS/(g+"_logs.zip")) as z:
            for r in rows:
                if r["archive"] != g+"_logs.zip":
                    continue
                p = LOGS/r["path"]
                if any(a.is_symlink() for a in (p,*p.parents) if a==LOGS or LOGS in a.parents):
                    raise RuntimeError("Symlink in restore path: "+r["path"])
                if p.exists():
                    # Local logs may have advanced; do not overwrite them.
                    continue
                p.parent.mkdir(parents=True, exist_ok=True)
                with p.open("xb") as out:
                    out.write(z.read(r["path"]))
                count += 1
    print("Restored missing log files:", count)

def reconcile_missing(old, items):
    """Allow only the exact BA halt -> resumed marker transition, byte-for-byte.

    The live halt marker must not be resurrected. All other disappeared paths
    remain hard errors; a renamed marker must be in the same feature folder.
    """
    current = dict(items)
    missing = []
    for row in old:
        name = row["path"]
        if name in current:
            continue
        p = Path(name)
        if len(p.parts)==3 and p.parts[0]=="ba" and p.name=="halt.json":
            for n, path in current.items():
                q = Path(n)
                if q.parent != p.parent or not re.fullmatch(r"halt\.(quota|infrastructure|owner-cap)-resumed-\d+\.json", q.name):
                    continue
                data = checked(path,n)
                if len(data)==row["bytes"] and sha(data)==row["sha256"]:
                    print("Preserved renamed BA halt:",name,"->",n)
                    break
            else:
                missing.append(name)
        else:
            missing.append(name)
    if missing:
        raise RuntimeError("Previously archived raw logs missing without verified rename: "+str(sorted(missing)[:5]))

def refresh():
    old = load_manifest()
    if old:
        verify(old)
    items = sorted(raw())
    reconcile_missing(old, items)
    rows = []
    with tempfile.TemporaryDirectory(prefix="bg09-archives-", dir=HERE/"runs") as tmp:
        tmp = Path(tmp)
        for g in GROUPS:
            arc = g+"_logs.zip"
            with zipfile.ZipFile(tmp/arc, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
                for n,p in items:
                    if category(n)!=g:
                        continue
                    data = checked(p,n)
                    info = zipfile.ZipInfo(n)
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.create_system = 3
                    info.external_attr = 0o100644 << 16
                    z.writestr(info,data)
                    rows.append(dict(path=n, archive=arc, bytes=len(data), sha256=sha(data)))
        verify(rows,tmp)
        # Raw logs are not removed. A failed publication is recoverable from raw bytes.
        for g in GROUPS:
            n = g+"_logs.zip"
            target = LOGS/n
            if not target.exists() or sha(target.read_bytes())!=sha((tmp/n).read_bytes()):
                os.replace(tmp/n,target)
        manifest = "".join(json.dumps(r,ensure_ascii=False,sort_keys=True)+"\n" for r in sorted(rows,key=lambda r:r["path"]))
        (tmp/"manifest.jsonl").write_text(manifest)
        os.replace(tmp/"manifest.jsonl", LOGS/"manifest.jsonl")
    verify(rows)
    print("Verified",len(rows),"raw log files in 3 archives")

README = """# BG-09 compact log publication

Three ZIPs contain raw BA, generation and operations logs with original relative paths and exact bytes. manifest.jsonl records SHA256 and size. llm_calls.tsv remains directly readable. Runtime paths are retained locally, ignored by Git, and restored from archives in a fresh checkout:

    python3 -B work/WS6-viet/xac_nhan/bg09/log_archive.py --restore

Run restore before any preflight, resume or offline audit in a fresh checkout. Existing raw files are never overwritten. The existing publisher refreshes and verifies the archives at each normal checkpoint and applies the existing credential-pattern checks to raw bytes before compression. Worker.log and continuous.log remain local-only, as before; tracked snapshots and event journals are included. Receipts, requests, runs, predictions, specifications and frozen protocol are not moved. Git history is not rewritten. No model calls are made by this utility.

AI-assisted packaging only; Viet reviews. No change to experimental protocol.
"""

IGNORE = """/*
!/.gitignore
!/README.md
!/llm_calls.tsv
"""

def install():
    if git("branch","--show-current").strip()!="ws6-viet":
        raise RuntimeError("Install only on ws6-viet")
    if not (HERE/"runs/STOP").is_file():
        raise RuntimeError("Set STOP and let the worker exit first")
    if subprocess.run(["tmux","has-session","-t","bg09-ws6-continuous"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode==0:
        raise RuntimeError("Worker tmux is still alive; do not migrate")
    with contextlib.ExitStack() as stack:
        for n in ("continuous.lock","unattended_prepare.lock"):
            fp=stack.enter_context((HERE/"runs"/n).open("a"))
            fcntl.flock(fp,fcntl.LOCK_EX|fcntl.LOCK_NB)
        if git("status","--porcelain").strip():
            raise RuntimeError("Worktree not clean; preserve and publish checkpoint before install")
        publisher = HERE/"publish.py"
        original = publisher.read_text()
        needle = "    paths=git('ls-files','--cached','--others','--exclude-standard','-z','--',str(HERE.relative_to(ROOT))).stdout.split('\\0')"
        if original.count(needle)!=1 or "log_archive import refresh" in original:
            raise RuntimeError("Publisher changed; review before migration")
        # Confirm all currently tracked raw logs exist and are represented before untracking.
        tracked = set(git("ls-files","--",REL/"logs").splitlines())
        expected = {str(REL/"logs"/n) for n,_ in raw()}|{str(REL/"logs"/"llm_calls.tsv")}
        if not tracked <= expected:
            raise RuntimeError("Unexpected tracked paths; no migration")
        refresh()
        shutil.copyfile(Path(__file__).resolve(), HERE/"log_archive.py")
        (LOGS/".gitignore").write_text(IGNORE)
        (LOGS/"README.md").write_text(README)
        publisher.write_text(original.replace(needle,"    from log_archive import refresh\n    refresh()\n"+needle))
        resume=HERE/"VAN_HANH_RESUME.md"
        with resume.open("a") as f:
            f.write("\n## Compact log publication\n\nFresh checkout: run `python3 -B work/WS6-viet/xac_nhan/bg09/log_archive.py --restore` before preflight/resume. Original raw paths remain local; publisher refreshes three archives at checkpoints. See logs/README.md. Do not remove STOP until offline checks pass.\n".replace("\\\x60","\x60"))
        git("rm","-r","--cached","--quiet","--",REL/"logs")
        git("add","--",REL/"logs",REL/"log_archive.py",REL/"publish.py",REL/"VAN_HANH_RESUME.md")
        print("Migration staged; raw logs retained. Review/test then commit and push. STOP remains set.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    a=p.add_mutually_exclusive_group(required=True)
    a.add_argument("--install",action="store_true")
    a.add_argument("--restore",action="store_true")
    a.add_argument("--verify",action="store_true")
    a.add_argument("--refresh",action="store_true",help="Repack local logs offline; worker must be stopped")
    args=p.parse_args()
    if args.install: install()
    elif args.restore:
        with contextlib.ExitStack() as stack:
            for n in ("continuous.lock","unattended_prepare.lock"):
                fp=stack.enter_context((HERE/"runs"/n).open("a"))
                fcntl.flock(fp,fcntl.LOCK_EX|fcntl.LOCK_NB)
            restore()
    elif args.refresh:
        with contextlib.ExitStack() as stack:
            for n in ("continuous.lock","unattended_prepare.lock"):
                fp=stack.enter_context((HERE/"runs"/n).open("a"))
                fcntl.flock(fp,fcntl.LOCK_EX|fcntl.LOCK_NB)
            refresh()
    else:
        rows=load_manifest()
        verify(rows)
        print("Verified",len(rows),"archived logs")
