"""Bước 1 của phép đo UTQ-01 ngoài mẫu: chọn trước 50 ca UT (Thuỳ Anh, 15/12/2026).

Nguồn: đặc tả UT công cụ BA tạo sinh viết cho BG-09,
`work/WS6-viet/xac_nhan/bg09/specs/export/<dự án>--<feature>/<lượt>/json/test_ut/DOC-TEST_UT-*.json`.
Chỉ lấy 7 feature chưa có trong 415 ca đã gán nhãn (luật UTQ-01 được chọn trên 415 ca đó).
Chỉ lấy ca còn hiệu lực (`status` = active).

Chia 50 ca theo tỷ lệ số ca của từng feature (phần dư lớn nhất), rồi bốc ngẫu nhiên trong
từng feature bằng seed cố định. Script không đọc nhãn và không chạy luật.

Chạy từ gốc repo:  python3 work/WS3-thuyanh/utq01/ngoai_mau/chon_mau.py
Ghi: work/WS3-thuyanh/utq01/ngoai_mau/mau_50.csv
"""
import csv, glob, json, random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
EXPORT = ROOT / "work/WS6-viet/xac_nhan/bg09/specs/export"
SEED = 20261215
N = 50
# 6 feature đã có trong 415 ca (results/Aplus, results/Aplus2): loại ra.
DA_GAN_NHAN = {"cmt-mutations", "hdr-header-footer", "sct-section", "txt-parfmt-props",
               "v2algodclient_paths", "v2indexerclient_paths"}

ca = {}  # feature -> list of (du_an, feature, luot, test_id)
for d in sorted(EXPORT.iterdir()):
    du_an, feat = d.name.split("--")
    if feat in DA_GAN_NHAN:
        continue
    luot = sorted(p.name for p in d.iterdir() if p.is_dir())
    if len(luot) != 1:
        raise SystemExit(f"{d.name}: có {len(luot)} lượt xuất, cần đúng 1")
    files = sorted(glob.glob(str(d / luot[0] / "json/test_ut/DOC-TEST_UT-*.json")))
    if len(files) != 1:
        raise SystemExit(f"{d.name}: có {len(files)} file đặc tả UT, cần đúng 1")
    items = json.load(open(files[0], encoding="utf-8"))["content"]["items"]
    ca[feat] = [(du_an, feat, luot[0], it["test_id"]) for it in items
                if it.get("status", "active") == "active"]

tong = sum(len(v) for v in ca.values())
quota = {f: N * len(v) / tong for f, v in ca.items()}
so = {f: int(q) for f, q in quota.items()}
for f in sorted(quota, key=lambda f: (-(quota[f] - so[f]), f))[: N - sum(so.values())]:
    so[f] += 1

rng = random.Random(SEED)
mau = []
for f in sorted(ca):
    mau += sorted(rng.sample(ca[f], so[f]), key=lambda r: r[3])

out = HERE / "mau_50.csv"
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["stt", "du_an", "feature", "luot_xuat", "test_id"])
    for i, r in enumerate(mau, 1):
        w.writerow([i, *r])

print(f"seed {SEED}; {len(ca)} feature, {tong} ca còn hiệu lực; lấy {len(mau)} ca")
for f in sorted(ca):
    print(f"  {f}: {len(ca[f])} ca, lấy {so[f]}")
print(f"ghi {out.relative_to(ROOT)}")
