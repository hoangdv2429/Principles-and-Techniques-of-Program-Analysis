"""Chạy lại các test python-docx của E1 có gán `context.table` trên python-docx thật:
bản gốc, rồi bản chỉ đổi `context.table` thành `context.tbl_obj`. Kèm một ví dụ behave tối giản.

Không dùng môi trường chấm của benchmark (AGENTS.md quy tắc 5): chỉ cần một bản clone python-docx
và behave cài trong venv riêng, ngoài repo. Bản python-docx dùng khi chạy lại (2025-06, e454546)
mới hơn bản benchmark ghim, nên chỉ dùng để kiểm cơ chế, không thay kết quả chấm.

Chuẩn bị (ngoài repo):
    python3 -m venv ~/ct/venv && ~/ct/venv/bin/pip install behave lxml typing_extensions
    git clone https://github.com/python-openxml/python-docx.git ~/ct/python-docx
Chạy (chia đoạn nếu cần, mỗi test chạy 2 lần):
    ~/ct/venv/bin/python work/WS1-hoang/phan-tich-ca/repro_context_table.py ~/ct/python-docx [lo hi]
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from common import ROOT, runs, produced, code, short

DOCX = os.path.abspath(sys.argv[1])
LO, HI = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 10**9)
BEHAVE = os.path.join(os.path.dirname(sys.executable), "behave")
tasks = {}
for f in glob.glob(ROOT + "/results/E1/inputs/chunks/python-docx-*.tasks.jsonl"):
    for line in open(f):
        t = json.loads(line)
        tasks[t["instance_id"]] = t


def feature_text(t):
    ft, sc = t["requirement"]["feature"], t["requirement"]["scenario"]
    s = f"Feature: {ft['title']}\n{ft.get('narrative') or ''}\n\n"
    if ft.get("background"):
        s += ft["background"] + "\n\n"
    return s + sc["gherkin"] + "\n"


def behave(wd, feature):
    r = subprocess.run([BEHAVE, "-f", "plain", "--no-capture", "--no-color", feature], cwd=wd,
                       env=dict(os.environ, PYTHONPATH="src"), capture_output=True, text=True, timeout=120)
    out = r.stdout + r.stderr
    m = re.search(r"\d+ scenarios? passed, \d+ failed[^\n]*", out)
    err = next((l.strip()[:150] for l in out.split("\n")
                if re.search(r"AttributeError|AssertionError|ASSERT FAILED|TypeError|KeyError|ValueError", l)), "")
    return (m.group(0) if m else "không có tổng kết"), err


def run_case(iid, files, rename):
    wd = tempfile.mkdtemp(prefix="ct-")
    try:
        shutil.copytree(DOCX, wd, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".git"))
        for f in glob.glob(os.path.join(wd, "features", "steps", "*.py")):
            os.remove(f)  # bỏ step gốc của lập trình viên, giữ test_files và environment.py
        for f in files:
            src = re.sub(r"context\.table\b", "context.tbl_obj", f["code"]) if rename else f["code"]
            p = os.path.join(wd, f["file_path"])
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(src)
        open(os.path.join(wd, "features", "repro.feature"), "w").write(feature_text(tasks[iid]))
        return behave(wd, "features/repro.feature")
    finally:
        shutil.rmtree(wd, ignore_errors=True)


if LO == 0:
    d = tempfile.mkdtemp(prefix="ct-mini-")
    os.makedirs(d + "/features/steps")
    open(d + "/features/t.feature", "w").write(
        "Feature: context.table\n  Scenario: giữ một đối tượng qua các step\n"
        "    Given I store an object in context.table\n     Then context.table still holds the object\n")
    open(d + "/features/steps/s.py", "w").write(
        "from behave import given, then\n"
        "@given('I store an object in context.table')\ndef g(context):\n    context.table = object()\n"
        "@then('context.table still holds the object')\ndef t(context):\n"
        "    assert context.table is not None, 'context.table is %r' % (context.table,)\n")
    print("Ví dụ tối giản:", behave(d, "features/t.feature"), "\n")
    shutil.rmtree(d, ignore_errors=True)
    print("| Lượt | Instance | Bản gốc | Lỗi bản gốc | Đổi tên biến | Lỗi sau khi đổi |")
    print("|---|---|---|---|---|---|")
k = -1
for lab in ("A1", "A2", "B1", "B2"):
    for iid, r in sorted(runs(lab).items()):
        if not iid.startswith("python-docx") or iid not in tasks or not re.search(r"context\.table\s*=", code(r)):
            continue
        k += 1
        if not (LO <= k < HI):
            continue
        files = produced(r)
        o1, e1 = run_case(iid, files, False)
        o2, e2 = run_case(iid, files, True)
        print(f"| {lab} | `{short(iid)}` | {o1} | {e1} | {o2} | {e2} |", flush=True)
