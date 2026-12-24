#!/usr/bin/env python3
"""RQ3 (chương 5.3): P(KC | pass), AUC của coverage_j và api_f1 khi dự báo KC
trong các instance đã đạt. Đọc thẳng instances.jsonl, không gọi model.

Chạy từ gốc repo:  python3 -I work/WS7-duy/bao_cao/rq3_so.py   (khoảng 1 phút)
AUC = P(điểm của instance KC > điểm của instance không KC) + 0,5 * P(bằng nhau).

Mục 5.3.4 và 5.3.5 dùng số do script của Hoàng sinh. Script này chạy lại hai script đó
(không ghi vào thư mục của Hoàng: cong4.py chạy trên bản sao trong thư mục tạm) và in số ra:
  work/WS1-hoang/phan-tich-ca/e1_dat_chua_kc.py  mục 3 (mutant sống có nằm trên dòng test chạy qua)
  work/WS1-hoang/quan_sat/cong4.py               dòng Tổng, k = 10 (tỷ lệ lượt không KC bị cảnh báo / chi phí)
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

RUN_RE = re.compile(r"^(E1r2|E1|Aplus2r2|Aplus2)-(?:(A|B)-)?")
SETS = [
    ("E1 lượt 1", "results/E1/runs"),
    ("E1 lượt 2", "results/E1r2/runs"),
    ("A+ lượt 1", "results/Aplus2/runs"),
    ("A+ lượt 2", "results/Aplus2r2/runs"),
]


def load(root):
    rows = []
    for path in sorted(glob.glob(f"{root}/*/*/th/instances.jsonl")):
        run = path.split("/")[3]
        m = RUN_RE.match(run)
        if not m or "smoke" in path:
            continue
        arm = m.group(2) or "A+"
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            r["_arm"] = arm
            rows.append(r)
    return rows


def auc(pos, neg):
    if not pos or not neg:
        return None
    s = 0.0
    for p in pos:
        for n in neg:
            s += 1.0 if p > n else 0.5 if p == n else 0.0
    return s / (len(pos) * len(neg))


def fmt(x):
    return "NA" if x is None else f"{x:.2f}".replace(".", ",")


def row(label, rs):
    ps = [r for r in rs if r.get("passed")]
    kc = [r for r in ps if r.get("kill_complete")]
    out = [label, str(len(rs)), str(len(ps)),
           f"{len(kc)}/{len(ps)} ({100 * len(kc) / len(ps):.1f}%)".replace(".", ",") if ps else "NA"]
    for key in ("coverage_j", "api_f1"):
        pos = [r[key] for r in kc if r.get(key) is not None]
        neg = [r[key] for r in ps if not r.get("kill_complete") and r.get(key) is not None]
        out.append(fmt(auc(pos, neg)))
    return "| " + " | ".join(out) + " |"


def main():
    print("| Tập | n | n pass | P(KC \\| pass) | AUC coverage J | AUC API F1|")
    print("|---|---|---|---|---|---|")
    for name, root in SETS:
        rs = load(root)
        arms = sorted({r["_arm"] for r in rs})
        for arm in arms:
            sub = [r for r in rs if r["_arm"] == arm]
            print(row(f"{name} / {arm}", sub))
            for proj in ("algorand-sdk", "python-docx"):
                print(row(f"{name} / {arm} / {proj}", [r for r in sub if r["project"] == proj]))
    # BG-09: KC_ngoài trong các test pass, từ kết quả đã chốt của Duy
    p = "work/WS7-duy/bg09/kiem_chung.json"
    if os.path.exists(p):
        d = json.load(open(p, encoding="utf-8"))
        for arm in ("control", "gates"):
            s = d["summary"][arm]
            print(f"\nBG-09 {arm}: P(KC_ngoài | pass) = {s['kc_out']}/{s['pass']}")
    rows, n_pass, n_nokc, k10 = hoang_scripts()
    print("\n5.3.4, mutant sống của test đạt chưa KC ở E1 (chạy lại `e1_dat_chua_kc.py` mục 3):\n")
    print("| Nhóm | Không chạy qua dòng chứa mutant | Đã chạy qua dòng chứa mutant nhưng chưa diệt được |\n|---|---|---|")
    print("\n".join(r.replace(".", ",") for r in rows))
    print(f"\n5.3.5, cổng 4 trên dữ liệu cũ (chạy lại `cong4.py`, dòng Tổng): {n_pass} lượt đạt, {n_nokc} không KC; "
          f"k = 10: cảnh báo / chi phí = {k10}")


def hoang_scripts():
    """Chạy lại script của Hoàng, trả về các dòng số dùng ở 5.3.4 và 5.3.5."""
    e1 = subprocess.run([sys.executable, "-B", "-E", "-s", str(ROOT / "work/WS1-hoang/phan-tich-ca/e1_dat_chua_kc.py")],
                        capture_output=True, text=True, check=True, cwd=ROOT).stdout
    sec = e1.split("## 3.")[1].split("## 4.")[0]
    rows = [l for l in sec.splitlines() if l.startswith("| ") and not l.startswith("| Nhóm")]
    assert len(rows) == 4, rows
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        q = t / "work/WS1-hoang/quan_sat"
        q.mkdir(parents=True)
        (t / "results").symlink_to(ROOT / "results")
        for d in ("y-kien-1-2", "y1-mo-rong"):
            (t / "work/WS1-hoang" / d).symlink_to(ROOT / "work/WS1-hoang" / d)
        (q / "runs").symlink_to(ROOT / "work/WS1-hoang/quan_sat/runs")
        shutil.copy(ROOT / "work/WS1-hoang/quan_sat/cong4.py", q)
        subprocess.run([sys.executable, "-B", "-E", "-s", str(q / "cong4.py")], capture_output=True, text=True,
                       check=True, cwd=t)
        c4 = (q / "cong4.md").read_text(encoding="utf-8")
    head = [l for l in c4.splitlines() if l.startswith("| Nhóm")][0].split("|")
    tot = [l for l in c4.splitlines() if l.startswith("| **Tổng**")][0].split("|")
    k10 = tot[[h.strip() for h in head].index("k = 10")].strip()
    return rows, tot[3].strip(), tot[4].strip(), k10


if __name__ == "__main__":
    main()
