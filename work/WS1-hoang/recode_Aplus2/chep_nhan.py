"""Chép nhãn Hoàng gán tay trong phieu.md (dòng "Nhãn: ..." dưới mỗi ca) sang cột nhan của ut_recode_Aplus2.csv.

  python3 -B work/WS1-hoang/recode_Aplus2/chep_nhan.py     (chạy từ gốc repo)

Chỉ chép, không đổi nhãn. Dừng nếu thiếu ca hoặc một dòng không ra đúng một trong 5 nhãn của codebook.
"""
import csv, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OK = {"lap_examples", "ca_bien", "khong_kiem_duoc", "mau_thuan", "ca_loi"}
lab, cur = {}, None
for line in (HERE / "phieu.md").read_text().splitlines():
    m = re.match(r"^#+\s*([\w-]+)\s*·\s*(TC-UT-\d+)", line)
    if m:
        cur = (m.group(1), m.group(2)); continue
    m = re.match(r"^\s*\**Nhãn\**\s*:\s*(.*)$", line)
    if m and cur:
        found = {w for w in re.findall(r"[a-z_]+", m.group(1)) if w in OK}
        if len(found) != 1:
            raise SystemExit(f"{cur}: không ra đúng 1 nhãn: {m.group(1)!r}")
        lab[cur] = found.pop(); cur = None
p = HERE / "ut_recode_Aplus2.csv"
rows = list(csv.DictReader(open(p, encoding="utf-8-sig")))
miss = [(r["feature"], r["test_id"]) for r in rows if (r["feature"], r["test_id"]) not in lab]
if miss:
    raise SystemExit(f"thiếu nhãn: {miss}")
with open(p, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["thi_nghiem", "feature", "test_id", "nhan"])
    for r in rows:
        w.writerow([r["thi_nghiem"], r["feature"], r["test_id"], lab[(r["feature"], r["test_id"])]])
print(f"đã chép {len(rows)} nhãn vào {p.name}")
