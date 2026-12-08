#!/usr/bin/env python3
"""Sinh phiếu để Thuỳ Anh tự đọc lại các ca quan trọng (07/12).

Chạy từ thư mục gốc repo:  python3 work/WS3-thuyanh/kiem_lai.py
Ghi ra work/WS3-thuyanh/kiem_lai_ca_quan_trong.md nếu file chưa có
(không ghi đè, vì cột nhận xét do Thuỳ Anh tự điền).

Chọn ca: mọi ca `ca_bien`, `mau_thuan`, `ca_loi`, và mọi ca có "[ranh giới]" trong `ly_do`.
Cột "Nhận xét của Thuỳ Anh" để trống: người điền là Thuỳ Anh, không dùng AI.
"""
import csv
import glob
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "kiem_lai_ca_quan_trong.md"


def esc(s):
    return (s or "").replace("|", "/").replace("\n", " ")


def main():
    if OUT.exists() and "--force" not in sys.argv:
        sys.exit(f"DỪNG: {OUT.name} đã có (có thể đã điền nhận xét). Dùng --force nếu thật sự muốn ghi lại.")
    items = {}
    for exp in ("Aplus", "Aplus2"):
        for p in glob.glob(str(ROOT / f"results/{exp}/masterba/*/json/test_ut/DOC-TEST_UT-*.json")):
            feat = Path(p).parts[-4]
            for it in json.load(open(p, encoding="utf-8"))["content"]["items"]:
                items[(exp, feat, it["test_id"])] = it
    rows = [r for r in csv.DictReader(open(HERE / "ut_codes.csv", encoding="utf-8"))
            if r["nhan"] in ("ca_bien", "mau_thuan", "ca_loi") or "[ranh giới]" in r["ly_do"]]
    rows.sort(key=lambda r: (r["nhan"], r["thi_nghiem"], r["feature"], r["test_id"]))
    md = ["# Tự đọc lại các ca quan trọng (Thuỳ Anh)", "",
          f"Sinh bởi `kiem_lai.py`. {len(rows)} ca: mọi ca biên, mâu thuẫn, ca lỗi, và mọi ca đánh dấu [ranh giới]. "
          "Cột cuối do Thuỳ Anh tự điền, không dùng AI: ghi **Đúng** hoặc **Sai → nhãn nào**, kèm một câu vì sao.", "",
          "Cách đọc một ca: mở kịch bản ở `results/<thí nghiệm>/intake/<feature>.md`, tìm scenario và dòng Examples được nêu trong lý do, "
          "so với Input và Expected của ca.", "",
          "| # | Thí nghiệm | Feature | Ca | Nhãn | Input | Expected | Lý do (AI đề xuất) | Nhận xét của Thuỳ Anh |",
          "|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        it = items[(r["thi_nghiem"], r["feature"], r["test_id"])]
        md.append(f"| {i} | {r['thi_nghiem']} | {r['feature']} | {r['test_id']} | {r['nhan']} | "
                  f"{esc(it.get('input'))} | {esc(it.get('expected'))} | {esc(r['ly_do'])} |  |")
    md += ["", "## Tổng kết (Thuỳ Anh điền sau khi đọc xong)", "",
           "- Số ca đồng ý: ",
           "- Số ca muốn đổi nhãn (ghi rõ ca nào, đổi thành gì): ",
           "- Nhận xét chung: ", ""]
    OUT.write_text("\n".join(md), encoding="utf-8")
    print(f"Đã ghi {OUT.name}: {len(rows)} ca")


if __name__ == "__main__":
    main()
