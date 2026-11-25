"""Đường dẫn API trong đầu vào của công cụ BA tạo sinh có còn ở các tài liệu nó sinh ra không.

Đếm số lần xuất hiện "/v2/" trong intake và trong từng loại tài liệu (yêu cầu, BRD, SRS, BD, DD, đặc tả IT/ST/UT).
Chạy: python3 work/WS1-hoang/phan-tich-ca/cong_cu_ba_duong_dan.py
"""
import collections
import csv
import glob
import json
import re
from common import ROOT

CASES = [("results/Aplus", "v2indexerclient_paths"), ("results/Aplus2", "v2algodclient_paths")]
STAGES = ["brd", "srs", "basic_design", "detail_design", "test_it", "test_st", "test_ut"]
print("| Feature | intake | yêu cầu (REQ) | " + " | ".join(STAGES) + " |")
print("|---|---|---|" + "---|" * len(STAGES))
for base, feat in CASES:
    cnt = lambda files: sum(len(re.findall(r"/v2/", open(f, encoding="utf-8").read())) for f in files)
    intake = cnt([f"{ROOT}/{base}/intake/{feat}.md"])
    req = cnt(glob.glob(f"{ROOT}/{base}/masterba/{feat}/requirements/*.json"))
    st = [cnt(glob.glob(f"{ROOT}/{base}/masterba/{feat}/json/{s}/*.json")) for s in STAGES]
    print(f"| {feat} | {intake} | {req} | " + " | ".join(map(str, st)) + " |")
f = sorted(glob.glob(f"{ROOT}/results/Aplus2/masterba/v2algodclient_paths/requirements/*.json"))[0]
print("\nVí dụ yêu cầu đầu tiên của v2algodclient_paths:", json.load(open(f))["text"])

rows = list(csv.DictReader(open(f"{ROOT}/work/WS3-thuyanh/ut_codes.csv", encoding="utf-8")))
k = collections.Counter((r["feature"], "đã duyệt" if r["duyet_boi"] else "chưa duyệt")
                        for r in rows if r["nhan"] == "khong_kiem_duoc")
print("\nCa đặc tả UT nhãn khong_kiem_duoc (work/WS3-thuyanh/ut_codes.csv), theo feature:\n")
for (feat, st), n in sorted(k.items(), key=lambda x: -x[1]):
    print(f"- {feat}, {st}: {n}")
