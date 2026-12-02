"""Quan sát sau khi xem kết quả (không có trong giao thức nào): lượt python-docx trượt trên code đúng vì test
gán context.table, thuộc tính behave dành riêng cho data table (behave đặt lại mỗi bước).

  python3 -B work/WS1-hoang/quan_sat/context_table.py     (chạy từ gốc repo)

Mỗi lượt = một dòng instances.jsonl của python-docx. "Dính" = code test có phép gán `context.table = ...`.
"Trượt do nó" = dính, outcome != pass, và bước trượt đầu tiên báo lỗi có "NoneType" hoặc nhắc tới bảng sai
("wrong table", "different table"). Chỉ đếm, không kiểm định.
"""
import glob, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ASSIGN = re.compile(r"\bcontext\.table\s*=(?!=)")
SYMPT = re.compile(r"NoneType|wrong table|different table", re.I)
GROUPS = {
    "E1 (A, B; 2 lượt)": ["results/E1/runs/*/python-docx/th", "results/E1r2/runs/*/python-docx/th"],
    "A+ (pilot, Aplus2, Aplus2r2)": ["results/Aplus/runs/*/python-docx/th", "results/Aplus2/runs/*/python-docx/th",
                                     "results/Aplus2r2/runs/*/python-docx/th"],
    "E2, E2ctrl": ["results/E2/runs/*/python-docx/th", "results/E2ctrl/runs/*/python-docx/th"],
    "y-kien-1-2": ["work/WS1-hoang/y-kien-1-2/runs/*/python-docx/th"],
    "y1-mo-rong (E2o, E2p)": ["work/WS1-hoang/y1-mo-rong/runs/Y1MR-*-python-docx/python-docx/th"],
}


def count(d):
    d = Path(d)
    code = {}
    for l in open(d / "predictions.norm.jsonl"):
        r = json.loads(l)
        code[r["instance_id"]] = "\n".join(f.get("code") or "" for f in r.get("produced_files") or [])
    ex = {}
    for l in open(d / "exec.jsonl"):
        r = json.loads(l)
        ex[r["item_id"]] = r
    n = fail = dinh = dinh_pass = do_no = 0
    for l in open(d / "instances.jsonl"):
        r = json.loads(l)
        iid, ok = r["instance_id"], r.get("outcome") == "pass"
        n += 1
        fail += not ok
        if ASSIGN.search(code.get(iid, "")):
            dinh += 1
            dinh_pass += ok
            steps = (ex.get(iid) or {}).get("per_step") or []
            bad = [s for s in steps if s.get("result") == "failed"]
            if not ok and bad and SYMPT.search(str(bad[0].get("error"))):
                do_no += 1
    return n, fail, dinh, dinh_pass, do_no


print("| Thí nghiệm | Lượt python-docx | Trượt | Code gán context.table | trong đó vẫn đạt | Trượt do context.table | % số lượt trượt |")
print("|---|---|---|---|---|---|---|")
tot = [0] * 5
for g, pats in GROUPS.items():
    s = [0] * 5
    for p in pats:
        for d in sorted(glob.glob(str(ROOT / p))):
            s = [a + b for a, b in zip(s, count(d))]
    tot = [a + b for a, b in zip(tot, s)]
    pct = f"{100 * s[4] / s[1]:.0f}%" if s[1] else "-"
    print(f"| {g} | {s[0]} | {s[1]} | {s[2]} | {s[3]} | {s[4]} | {pct} |")
print(f"| **Tổng** | {tot[0]} | {tot[1]} | {tot[2]} | {tot[3]} | {tot[4]} | {100 * tot[4] / tot[1]:.0f}% |")
