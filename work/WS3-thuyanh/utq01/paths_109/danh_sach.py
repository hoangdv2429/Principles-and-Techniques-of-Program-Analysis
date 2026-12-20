"""Bước 1 của phép đo lại UTQ-01 trên đặc tả sinh lại của hai feature `*_paths` (Thuỳ Anh, 19/12/2026).

Liệt kê mọi ca UT còn hiệu lực (`status` = active) trong đặc tả của lượt xác nhận:
`work/WS6-viet/xac_nhan/bg09/specs/export/algorand-sdk--<feature>/<lượt>/json/test_ut/DOC-TEST_UT-*.json`
cho `v2algodclient_paths` và `v2indexerclient_paths`. Lấy cả 109 ca, không lấy mẫu.

Script không đọc nhãn, không đọc kịch bản và không chạy luật.

Chạy từ gốc repo:  python3 work/WS3-thuyanh/utq01/paths_109/danh_sach.py
Ghi: work/WS3-thuyanh/utq01/paths_109/ca_109.csv
"""
import csv, glob, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
EXPORT = ROOT / "work/WS6-viet/xac_nhan/bg09/specs/export"
FEATURES = ["v2algodclient_paths", "v2indexerclient_paths"]
KY_VONG = {"v2algodclient_paths": 71, "v2indexerclient_paths": 38}  # số anh Hoàng báo ở #50

rows = []
for feat in FEATURES:
    d = EXPORT / f"algorand-sdk--{feat}"
    luot = sorted(p.name for p in d.iterdir() if p.is_dir())
    if len(luot) != 1:
        raise SystemExit(f"{d.name}: có {len(luot)} lượt xuất, cần đúng 1")
    files = sorted(glob.glob(str(d / luot[0] / "json/test_ut/DOC-TEST_UT-*.json")))
    if len(files) != 1:
        raise SystemExit(f"{d.name}: có {len(files)} file đặc tả UT, cần đúng 1")
    items = json.load(open(files[0], encoding="utf-8"))["content"]["items"]
    act = [it["test_id"] for it in items if it.get("status", "active") == "active"]
    if len(act) != KY_VONG[feat] or len(set(act)) != len(act):
        raise SystemExit(f"{feat}: {len(act)} ca còn hiệu lực, cần {KY_VONG[feat]} ca không trùng test_id")
    rows += [("algorand-sdk", feat, luot[0], t) for t in sorted(act)]

out = HERE / "ca_109.csv"
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["stt", "du_an", "feature", "luot_xuat", "test_id"])
    for i, r in enumerate(rows, 1):
        w.writerow([i, *r])

print(f"{len(rows)} ca: " + ", ".join(f"{f} {KY_VONG[f]}" for f in FEATURES))
print(f"Ghi {out.relative_to(ROOT)}")
