"""Tái hiện V1.0 (Code/) trên dự án Behave có environment.py. Không sửa Code/, không chấm Req2Test, không gọi model.

  python3 -I -B work/WS4-hao/gop_y_lan3/A/tai_hien_environment_py.py <thư mục tạm CHƯA có>

Cần Python 3.10+ và mạng (pip cài Code/requirements.txt, lxml, typing_extensions; tải mã nguồn python-docx 1.2.0 từ PyPI,
kiểm SHA-256). Mọi thứ nằm trong thư mục tạm; ghi bảng ra màn hình.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tarfile
import venv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CODE = ROOT / "Code"
SDIST_SHA = "7bc9d7b7d8a69c9c02ca09216118c86552704edc23bac179283f2e38f86220ce"
CHAN = ('    if any(p.name == "environment.py" for p in test_files):\n'
        '        raise ValueError("environment hooks are not supported")\n')


def manifest(path, src, rel, patches):
    b = (src / rel).read_bytes()
    assert all(b.count(x.encode()) == 1 for _, x, _ in patches)
    path.write_text(json.dumps({"schema": "behave-local-mutants/1", "mutants": [
        {"id": i, "path": rel, "sha256": hashlib.sha256(b).hexdigest(), "before": x, "after": y} for i, x, y in patches]}))
    return path


def main():
    tmp = Path(sys.argv[1]).resolve()
    tmp.mkdir(parents=True)
    venv.create(tmp / "venv", with_pip=True)
    py = str(tmp / "venv/bin/python")
    pip = [py, "-m", "pip", "-q", "--disable-pip-version-check"]
    subprocess.run(pip + ["install", "-r", str(CODE / "requirements.txt"), "lxml", "typing_extensions"], check=True)
    subprocess.run(pip + ["download", "--no-deps", "--no-binary", ":all:", "python-docx==1.2.0", "-d", str(tmp / "dl")], check=True)
    tgz = tmp / "dl/python_docx-1.2.0.tar.gz"
    assert hashlib.sha256(tgz.read_bytes()).hexdigest() == SDIST_SHA
    tarfile.open(tgz).extractall(tmp / "docx", filter="data")
    dx = tmp / "docx/python_docx-1.2.0"

    def chay(ten, project, tests, man, code=CODE):
        out = tmp / ("out-" + str(chay.n)); chay.n += 1
        p = subprocess.run([py, "-B", str(code / "run_review.py"), "--trusted", "--project", str(project), "--tests", str(tests),
                            "--manifest", str(man), "--out", str(out)], capture_output=True, text=True)
        s = json.loads((out / "summary.json").read_text())
        ly = json.loads((out / "logs/baseline/verdict.json").read_text())["reason"]
        print(f"| {ten} | {s['baseline']} | {s['mutation']} | {', '.join(f'{k}={v}' for k, v in s['outcomes'].items()) or '-'} "
              f"| {ly} | {p.returncode} |")
        return out
    chay.n = 1

    print("Python", sys.version.split()[0])
    print("| Ca | Cổng 2 (baseline) | Cổng 4 | Mutant | Lý do trong logs/baseline/verdict.json | Mã thoát |\n|---|---|---|---|---|---|")
    # 1-2: dự án mẫu của nhóm, kịch bản biên
    demo = CODE / "demo"
    chay("1. Mẫu `boundary`, nguyên bản", demo / "project", demo / "tests/boundary", demo / "project/mutants.json")
    t = tmp / "mau_env"; shutil.copytree(demo / "tests/boundary", t)
    (t / "environment.py").write_text("def before_all(context):\n    pass\n")
    chay("2. Mẫu `boundary` + `environment.py` rỗng", demo / "project", t, demo / "project/mutants.json")

    # 3-7: python-docx 1.2.0
    man = manifest(tmp / "docx.json", dx / "src", "docx/table.py", [
        ("bo-gan-width", "                tc.width = gridCol.w\n        return _Row(tr, self)", "                pass\n        return _Row(tr, self)"),
        ("tr-None", "        tr = tbl.add_tr()\n", "        tr = None\n")])
    chay("3. python-docx, đủ `features/`, giữ `environment.py`", dx, dx / "features", man)
    f1 = tmp / "f1"; f1.mkdir()
    shutil.copy2(dx / "features/tbl-add-row-or-col.feature", f1); shutil.copytree(dx / "features/steps", f1 / "steps")
    chay("4. python-docx, chỉ `tbl-add-row-or-col.feature`, bỏ `environment.py`", dx, f1, man)
    full = tmp / "full"; shutil.copytree(dx / "features", full); (full / "environment.py").unlink()
    o = chay("5. python-docx, đủ `features/`, bỏ `environment.py`", dx, full, man)
    doc = json.loads((o / "logs/baseline/discovery.json").read_text())
    hong = [f["location"].rsplit(":", 1)[0].split("/")[-1] for f in doc if f["status"] not in ("untested", "passed")]
    con = tmp / "con"; shutil.copytree(full, con)
    for h in hong:
        (con / h).unlink()
    chay(f"6. Như 5, bỏ thêm {len(hong)} feature bị Behave ghi `failed` khi dry-run", dx, con, man)

    # 7-8: bản sao của Code/ chỉ gỡ phép chặn, để xem gỡ thôi có đủ không
    proto = tmp / "proto"; shutil.copytree(CODE, proto)
    a = (proto / "behave_adapter.py").read_text(encoding="utf-8"); assert a.count(CHAN) == 1
    (proto / "behave_adapter.py").write_text(a.replace(CHAN, ""), encoding="utf-8")
    chay("7. Như 2, bản sao công cụ đã gỡ phép chặn", demo / "project", t, demo / "project/mutants.json", proto)
    shutil.copy2(dx / "features/environment.py", f1)
    chay("8. Như 4 nhưng giữ `environment.py`, bản sao đã gỡ phép chặn", dx, f1, man, proto)

    # 9-10: Scenario Outline đứng trước Scenario thường
    oo = tmp / "oo"; (oo / "src").mkdir(parents=True); (oo / "src/m.py").write_text("def f(x):\n    return x + 0\n")
    mo = manifest(oo / "mutants.json", oo / "src", "m.py", [("cong-1", "x + 0", "x + 1")])
    ol = "  Scenario Outline: bang\n    Then <a> bang <a>\n    Examples:\n      | a |\n      | 1 |\n\n"
    sc = "  Scenario: don\n    Then 2 bang 2\n\n"
    for ten, than in (("9. Một `.feature`: Scenario Outline rồi Scenario thường (không có `environment.py`)", ol + sc),
                      ("10. Như 9, đảo thứ tự: Scenario thường rồi Scenario Outline", sc + ol)):
        d = tmp / f"oo{chay.n}"; (d / "steps").mkdir(parents=True)
        (d / "a.feature").write_text("Feature: thu tu\n" + than)
        (d / "steps/s.py").write_text("from behave import then\nfrom m import f\n\n\n@then('{a:d} bang {b:d}')\n"
                                      "def step(context, a, b):\n    assert f(a) == b\n")
        chay(ten, oo, d, mo)

    print(f"\nCa 5: discovery có {len(doc)} feature, trạng thái feature {dict(Counter(f['status'] for f in doc))}, "
          f"trạng thái scenario {dict(Counter(e['status'] for f in doc for e in f['elements'] if e['type'] == 'scenario'))}.")
    p = subprocess.run([py, "-B", "-m", "behave", "--format", "progress", "--no-snippets", "features"], cwd=dx,
                       env={"PYTHONPATH": str(dx / "src"), "PATH": "/usr/bin:/bin"}, capture_output=True, text=True)
    print("Behave chạy thẳng trên python-docx nguyên bản (không qua V1.0), mã thoát", p.returncode)
    print("  " + "\n  ".join(l for l in p.stdout.splitlines() if " passed, " in l))


if __name__ == "__main__":
    main()
