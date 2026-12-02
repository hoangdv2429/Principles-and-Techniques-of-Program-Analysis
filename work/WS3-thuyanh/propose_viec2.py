#!/usr/bin/env python3
"""Việc 2: ghi nhãn AI đề xuất cho 62 ca pilot còn lại vào ut_codes.csv.

Nhãn dưới đây do AI (Claude) đọc từng ca và đối chiếu với intake theo codebook v2.1.
Thuỳ Anh duyệt từng dòng và điền cột `duyet_boi`.

Script cũng tự kiểm hai điều kiện máy kiểm được:
  - txt-parfmt-props: mọi giá trị kỳ vọng trong ca phải xuất hiện trong intake (không có giá trị mới);
  - v2indexerclient_paths: không ca nào nhắc tới đường dẫn / URL (cơ sở của nhãn "kiểm lệch đối tượng").
Điều kiện nào sai thì script dừng, không ghi.

Chạy từ thư mục gốc repo:  python3 work/WS3-thuyanh/propose_viec2.py
"""
import csv
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "ut_codes.csv"
COLS = ["thi_nghiem", "feature", "test_id", "nhan", "ly_do", "de_xuat_boi", "duyet_boi"]


def load(feature):
    items = []
    for p in sorted(glob.glob(str(ROOT / f"results/Aplus/masterba/{feature}/json/test_ut/DOC-TEST_UT-*.json"))):
        items += json.load(open(p, encoding="utf-8"))["content"]["items"]
    return {i["test_id"]: i for i in items}


# ---------- txt-parfmt-props: (scenario, dòng intake) cho từng cặp ca ----------
PARFMT = {
    (1, 2): "scenario Get tab stops (dòng 11)",
    (3, 4): "scenario Get paragraph alignment (dòng 16) và Set paragraph alignment (dòng 27)",
    (5, 6): "scenario Get/Set paragraph spacing (dòng 39, 51), các dòng side=before",
    (7, 8): "scenario Get/Set paragraph spacing (dòng 39, 51), các dòng side=after",
    (9, 10): "scenario Get line spacing (dòng 66), Set line spacing (dòng 78), Set line spacing rule (dòng 93)",
    (11, 12): "scenario Get/Set paragraph indents (dòng 107, 122), các dòng first_line",
    (13, 14): "scenario Get/Set paragraph indents (dòng 107, 122), các dòng left",
    (15, 16): "scenario Get/Set paragraph indents (dòng 107, 122), các dòng right",
    (17, 18): "scenario Get/Set On/Off paragraph property (dòng 140, 160), các dòng keep_together",
    (19, 20): "scenario Get/Set On/Off paragraph property (dòng 140, 160), các dòng keep_with_next",
    (21, 22): "scenario Get/Set On/Off paragraph property (dòng 140, 160), các dòng page_break_before",
    (23, 24): "scenario Get/Set On/Off paragraph property (dòng 140, 160), các dòng widow_control",
}
PARFMT_NOTE = {
    (11, 12): " Chỉ lấy 1 trong 3 dòng Set (bỏ 2 dòng gán 18 pt và -18 pt), không thêm gì mới.",
    (13, 14): " Chỉ lấy 1 trong 3 dòng Set.",
    (15, 16): " Chỉ lấy 1 trong 3 dòng Set.",
}

# ---------- v2indexerclient_paths: scenario mà ca tương ứng ----------
V2IDX = {
    (1, 2): "LookupAssetBalances path (dòng 11)",
    (3, 4): "LookupAssetTransactions path for rekey (dòng 167)",
    (5, 6): "LookupAccountTransactions path for rekey (dòng 175)",
    (7, 8): "LookupBlock path 2, header-only (dòng 337)",
    (9, 10): "LookupAccountByID path (dòng 74, 318)",
    (11, 12): "LookupAccountByID path (dòng 74, 318)",
    (13, 14): "LookupAssetByID path (dòng 83)",
    (15, 16): "SearchAccounts path (dòng 91, 104, 183, 308)",
    (17, 18): "SearchAccounts path (dòng 91, 104, 183, 308)",
    (19, 20): "SearchForTransactions path (dòng 113, 191)",
    (21, 22): "SearchForApplications path (dòng 199, 328)",
    (23, 24): "LookupApplications path (dòng 208)",
    (25, 26): "LookupApplicationBoxByIDandName path (dòng 217)",
    (27, 28): "SearchForApplicationBoxes path (dòng 229)",
    (29, 30): "LookupApplicationLogsByID path (dòng 242)",
    (31, 32): "LookupAccountAssets path (dòng 252)",
    (33, 34): "LookupAccountCreatedAssets path (dòng 266)",
    (35, 36): "LookupAccountAppLocalStates path (dòng 280)",
    (37, 38): "LookupAccountCreatedApplications path (dòng 294)",
}
V2IDX_EXTRA = {
    16: " Kỳ vọng còn tự quy chiếu (\"according to the fixture oracle\").",
    18: " Kỳ vọng dựa vào \"classification oracle\" do fixture cấp.",
}


def tid(n):
    return f"TC-UT-{n:04d}"


def check_parfmt(items):
    intake = (ROOT / "results/Aplus/intake/txt-parfmt-props.md").read_text(encoding="utf-8").replace(" ", "")
    tok = re.compile(r"WD_[A-Z_]+\.[A-Z_0-9]+|-?\d+(?:\.\d+)?|None|True|False|TabStops")
    for t, it in items.items():
        for v in tok.findall(it["expected"]):
            if v not in intake:
                sys.exit(f"DỪNG: {t} có giá trị kỳ vọng {v!r} không có trong intake; cần đọc lại.")


def check_v2idx(items):
    for t, it in items.items():
        text = " ".join([it["input"], it["expected"], " ".join(it["steps"]), it["precondition"]])
        if re.search(r"/v2|\bpath\b|\bURL\b|query string", text, re.I):
            sys.exit(f"DỪNG: {t} có nhắc tới đường dẫn; nhãn kiểm lệch đối tượng không còn đúng.")


def rows():
    out = []
    pf = load("txt-parfmt-props")
    check_parfmt(pf)
    for pair, scen in PARFMT.items():
        for n in pair:
            out.append(["Aplus", "txt-parfmt-props", tid(n), "lap_examples",
                        f"Gộp các dòng Examples của {scen}; mọi đầu vào và kỳ vọng đều có sẵn, "
                        f"không thêm giá trị mới.{PARFMT_NOTE.get(pair, '')}", "ai", ""])
    vi = load("v2indexerclient_paths")
    check_v2idx(vi)
    for pair, scen in V2IDX.items():
        for n in pair:
            out.append(["Aplus", "v2indexerclient_paths", tid(n), "khong_kiem_duoc",
                        f"Kiểm lệch đối tượng: kịch bản, scenario {scen}, kiểm đường dẫn URL "
                        f"(expect the path used to be …), còn ca kiểm nội dung trả về từ fixture; "
                        f"không nhắc tới đường dẫn nào.{V2IDX_EXTRA.get(n, '')}", "ai", ""])
    assert len(pf) == 24 and len(vi) == 38 and len(out) == 62
    return out


def main():
    new = rows()
    feats = {("Aplus", "txt-parfmt-props"), ("Aplus", "v2indexerclient_paths")}
    with open(OUT, encoding="utf-8", newline="") as f:
        old = list(csv.DictReader(f))
    reviewed = [r for r in old if (r["thi_nghiem"], r["feature"]) in feats and r["duyet_boi"]]
    if reviewed:
        sys.exit(f"DỪNG: {len(reviewed)} dòng của Việc 2 đã được duyệt; không ghi đè.")
    keep = [r for r in old if (r["thi_nghiem"], r["feature"]) not in feats]
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for r in keep:
            w.writerow([r[c] for c in COLS])
        w.writerows(new)
    print(f"Đã ghi {len(new)} dòng Việc 2; tổng {len(keep) + len(new)} dòng trong ut_codes.csv.")


if __name__ == "__main__":
    main()
