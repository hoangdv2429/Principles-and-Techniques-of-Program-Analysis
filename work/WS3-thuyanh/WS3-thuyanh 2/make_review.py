#!/usr/bin/env python3
"""Sinh bảng duyệt cho một feature: ca UT (input, expected) đặt cạnh nhãn và lý do AI đề xuất.

Chạy từ thư mục gốc repo:
    python3 work/WS3-thuyanh/make_review.py Aplus txt-parfmt-props
    python3 work/WS3-thuyanh/make_review.py Aplus v2indexerclient_paths
    python3 work/WS3-thuyanh/make_review.py Aplus2 --all     # một file cho cả thí nghiệm, ca ranh giới lên đầu
    python3 work/WS3-thuyanh/make_review.py ALL --summary    # một file gộp đủ mọi ca của mọi thí nghiệm
Ghi ra work/WS3-thuyanh/review_<feature>.md hoặc review_<thí nghiệm>.md
"""
import csv
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def esc(s):
    return s.replace("|", "\\|").replace("\n", " ")


def main(exp, feature):
    items = []
    for p in sorted(glob.glob(str(ROOT / f"results/{exp}/masterba/{feature}/json/test_ut/DOC-TEST_UT-*.json"))):
        items += json.load(open(p, encoding="utf-8"))["content"]["items"]
    with open(HERE / "ut_codes.csv", encoding="utf-8", newline="") as f:
        codes = {r["test_id"]: r for r in csv.DictReader(f) if r["thi_nghiem"] == exp and r["feature"] == feature}
    md = [f"# Bảng duyệt `{feature}` ({exp}, {len(items)} ca)", "",
          f"Kịch bản gốc: `results/{exp}/intake/{feature}.md`. Đọc input và expected, so với scenario ghi trong lý do. "
          "Đồng ý thì đánh `x` và điền `Thuỳ Anh` vào `duyet_boi` trong `ut_codes.csv`; không đồng ý thì sửa `nhan`, "
          "đổi `de_xuat_boi` thành `nguoi`.", "",
          "| test_id | input | expected | Nhãn đề xuất | Lý do | Đúng? |", "|---|---|---|---|---|---|"]
    for it in items:
        c = codes.get(it["test_id"], {"nhan": "(chưa có)", "ly_do": ""})
        md.append(f"| {it['test_id']} | {esc(it['input'])} | {esc(it['expected'])} | {c['nhan']} | {esc(c['ly_do'])} | [ ] |")
    out = HERE / f"review_{feature}.md"
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Đã ghi {out.relative_to(ROOT)}")


def main_all(exp):
    from collections import Counter
    with open(HERE / "ut_codes.csv", encoding="utf-8", newline="") as f:
        codes = {(r["feature"], r["test_id"]): r for r in csv.DictReader(f) if r["thi_nghiem"] == exp}
    feats = sorted({k[0] for k in codes})
    allitems = {}
    for feat in feats:
        for p in sorted(glob.glob(str(ROOT / f"results/{exp}/masterba/{feat}/json/test_ut/DOC-TEST_UT-*.json"))):
            for it in json.load(open(p, encoding="utf-8"))["content"]["items"]:
                allitems[(feat, it["test_id"])] = it
    cnt = Counter(r["nhan"] for r in codes.values())
    md = [f"# Bảng duyệt {exp} ({len(codes)} ca)", "",
          "Nhãn đếm từ `ut_codes.csv`: " + ", ".join(f"`{k}` {v}" for k, v in cnt.most_common()) + ".", "",
          "Đọc phần 1 trước: các ca AI thấy nằm ở ranh giới giữa hai nhãn. Đồng ý thì điền `Thuỳ Anh` vào `duyet_boi`; "
          "không đồng ý thì sửa `nhan`, đổi `de_xuat_boi` thành `nguoi`.", ""]

    def table(keys):
        out = ["| feature | test_id | input | expected | Nhãn | Lý do | Đúng? |", "|---|---|---|---|---|---|---|"]
        for k in keys:
            it, c = allitems[k], codes[k]
            out.append(f"| {k[0]} | {k[1]} | {esc(it['input'])} | {esc(it['expected'])} | {c['nhan']} | {esc(c['ly_do'])} | [ ] |")
        return out
    edge = [k for k in sorted(codes) if codes[k]["ly_do"].startswith("[ranh giới]")]
    md += [f"## 1. Ca ranh giới ({len(edge)})", ""] + table(edge) + [""]
    for feat in feats:
        keys = [k for k in sorted(codes) if k[0] == feat and k not in edge]
        if keys:
            md += [f"## {feat} ({len(keys)} ca còn lại)", "", f"Kịch bản gốc: `results/{exp}/intake/{feat}.md`.", ""] + table(keys) + [""]
    out = HERE / f"review_{exp}.md"
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Đã ghi {out.relative_to(ROOT)}")


def main_summary():
    from collections import Counter
    with open(HERE / "ut_codes.csv", encoding="utf-8", newline="") as f:
        codes = list(csv.DictReader(f))
    items = {}
    for exp in sorted({r["thi_nghiem"] for r in codes}):
        for p in sorted(glob.glob(str(ROOT / f"results/{exp}/masterba/*/json/test_ut/DOC-TEST_UT-*.json"))):
            feat = Path(p).parts[-4]
            for it in json.load(open(p, encoding="utf-8"))["content"]["items"]:
                items[(exp, feat, it["test_id"])] = it
    rev = sum(1 for r in codes if r["duyet_boi"])
    md = [f"# Toàn bộ {len(codes)} ca UT đã mã hoá", "",
          f"Đã duyệt {rev}/{len(codes)}. Sinh bởi `make_review.py ALL --summary` từ `ut_codes.csv`.", "",
          "| Thí nghiệm | Số ca | " + " | ".join(["lap_examples", "khong_kiem_duoc", "ca_bien", "mau_thuan", "ca_loi"]) + " | Đã duyệt |",
          "|---|---|---|---|---|---|---|---|"]
    for exp in sorted({r["thi_nghiem"] for r in codes}) + ["Tổng"]:
        sub = codes if exp == "Tổng" else [r for r in codes if r["thi_nghiem"] == exp]
        c = Counter(r["nhan"] for r in sub)
        md.append(f"| {exp} | {len(sub)} | " + " | ".join(str(c[k]) for k in ["lap_examples", "khong_kiem_duoc", "ca_bien", "mau_thuan", "ca_loi"])
                  + f" | {sum(1 for r in sub if r['duyet_boi'])}/{len(sub)} |")
    md.append("")
    for exp in sorted({r["thi_nghiem"] for r in codes}):
        for feat in sorted({r["feature"] for r in codes if r["thi_nghiem"] == exp}):
            rows = [r for r in codes if r["thi_nghiem"] == exp and r["feature"] == feat]
            md += [f"## {exp} · {feat} ({len(rows)} ca)", "",
                   "| test_id | input | expected | Nhãn | Lý do | Duyệt |", "|---|---|---|---|---|---|"]
            for r in rows:
                it = items[(exp, feat, r["test_id"])]
                md.append(f"| {r['test_id']} | {esc(it['input'])} | {esc(it['expected'])} | {r['nhan']} | {esc(r['ly_do'])} | "
                          f"{'[x] ' + r['duyet_boi'] if r['duyet_boi'] else '[ ]'} |")
            md.append("")
    out = HERE / "review_tat_ca.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print(f"Đã ghi {out.relative_to(ROOT)}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["ALL"]:
        main_summary()
    elif sys.argv[2] == "--all":
        main_all(sys.argv[1])
    else:
        main(sys.argv[1], sys.argv[2])
