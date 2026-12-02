"""M2 (chép lỗi) sau khi Hoàng duyệt nhãn trên gói ẩn nhánh (giao_thuc.md mục 6). Ghi ket_qua_m2.txt.

  python3 -B tinh_m2.py

Đọc nhan_m2/nhan_m2.csv (đã duyệt, cột duyet_boi) và nhan_m2/khoa_giai_ma.tsv. Dừng nếu còn nhãn chưa duyệt.
Mẫu số là số cặp của ket_qua.txt (320 cặp, mỗi nhánh 320 lượt).
"""
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = 320
lab = {r["ma_an"]: r for r in csv.DictReader(open(HERE / "nhan_m2/nhan_m2.csv", encoding="utf-8-sig"))}
key = {r["ma_an"]: r for r in csv.DictReader(open(HERE / "nhan_m2/khoa_giai_ma.tsv"), delimiter="\t")}
assert set(lab) == set(key), "mã ẩn trong nhãn và khoá không khớp"
chua = [m for m, r in lab.items() if not r["duyet_boi"].strip()]
if chua:
    raise SystemExit(f"còn {len(chua)} nhãn chưa duyệt")
L = ["# Ý kiến 1 mở rộng: M2 chép lỗi (sau duyệt nhãn)", "Sinh bởi tinh_m2.py. Không sửa tay.", "",
     f"Nhãn: {len(lab)} lượt trượt trên code đúng, AI đề xuất trên gói ẩn nhánh, "
     f"duyệt bởi {sorted(set(r['duyet_boi'] for r in lab.values()))}.", ""]
for arm in ("E2o", "E2p"):
    ms = [m for m in lab if key[m]["nhanh"] == arm]
    c = Counter(lab[m]["nhan"] for m in ms)
    L.append(f"- {arm}: trượt trên code đúng {len(ms)}/{N}; chep_loi {c.get('chep_loi', 0)}/{N}; "
             f"nhãn: {dict(sorted(c.items()))}")
L += ["", "Kiểm định: không (giao_thuc.md mục 6 xếp M2 vào phần mô tả)."]
(HERE / "ket_qua_m2.txt").write_text("\n".join(L) + "\n")
print("\n".join(L))
