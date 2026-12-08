"""Kiểm EXPERIMENTS.md (BG-02): đường dẫn tồn tại, dòng quan_sat/ ghi 'sau khi xem số'.

Chạy từ gốc repo: python3 -I work/WS7-duy/check_experiments.py
"""
import glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
text = open(os.path.join(ROOT, "EXPERIMENTS.md"), encoding="utf-8").read()
lines = [l for l in text.splitlines() if l.startswith("|")]
i0 = next(i for i, l in enumerate(lines) if "Thư mục" in l and "Loại bằng chứng" in l)
head = lines[i0]
rows = []
for l in lines[i0 + 2:]:
    if not l.startswith("| "):
        break
    rows.append(l)
cols = [c.strip() for c in head.strip("|").split("|")]
iT, iK, iL, iS = (cols.index(x) for x in ("Thư mục", "Kết quả (file)", "Loại bằng chứng", "Trạng thái"))
ok = True
for r in rows:
    c = [x.strip() for x in r.strip().strip("|").split("|")]
    name = c[0]
    pending = c[iS].startswith(("chờ", "chưa"))  # việc chưa gộp hoặc chưa làm: đường dẫn có thể chưa có
    for idx in (iT, iK):
        for p in re.findall(r"`([^`]+)`(?! \(chưa có\))", c[idx]):
            if not pending and not glob.glob(os.path.join(ROOT, p)):
                print("THIẾU:", name, "->", p); ok = False
    if "work/WS1-hoang/quan_sat/" in c[iT] and "sau khi xem số" not in c[iL]:
        print("quan_sat không ghi 'sau khi xem số':", name); ok = False
    if c[iL] not in ("*theo giao thức*", "*mô tả*", "*sau khi xem số*", "chưa có"):
        print("Loại bằng chứng lạ:", name, c[iL]); ok = False
print(f"{len(rows)} dòng;", "ĐẠT" if ok else "CÓ LỖI")
sys.exit(0 if ok else 1)
