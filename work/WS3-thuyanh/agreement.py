#!/usr/bin/env python3
"""Việc 3: đo đồng thuận giữa nhãn của Thuỳ Anh và nhãn Hiền mã hoá lại.

Đầu vào:
  - work/WS3-thuyanh/ut_codes.csv            nhãn của Thuỳ Anh (chỉ lấy dòng đã có `duyet_boi`)
  - work/WS3-thuyanh/recode_sample*.csv      danh sách ca trong mẫu
  - work/WS2-hien/ut_recode.csv              nhãn Hiền mã hoá lại: thi_nghiem,feature,test_id,nhan
Đầu ra:
  - work/WS3-thuyanh/agreement.md            tỷ lệ trùng, Cohen's kappa, bảng nhầm lẫn, bảng các ca lệch

Chạy từ thư mục gốc repo:  python3 work/WS3-thuyanh/agreement.py
Script dừng nếu thiếu file của Hiền, nếu Hiền thiếu ca nào trong mẫu,
hoặc nếu một ca trong mẫu chưa được Thuỳ Anh duyệt.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
HIEN = ROOT / "work/WS2-hien/ut_recode.csv"
OUT = HERE / "agreement.md"
LABELS = ["lap_examples", "ca_bien", "ca_loi", "mau_thuan", "khong_kiem_duoc"]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return po, pe, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def section(title, rows, codes, hien):
    pairs, diff = [], []
    for r in rows:
        k = (r["thi_nghiem"], r["feature"], r["test_id"])
        a, b = codes[k]["nhan"], hien[k]["nhan"]
        pairs.append((a, b))
        if a != b:
            diff.append((k, a, b, codes[k]["ly_do"]))
    po, pe, kap = kappa(pairs)
    md = [f"## {title}", "",
          f"- Số ca: {len(pairs)}",
          f"- Tỷ lệ trùng: {po:.1%} ({len(pairs) - len(diff)}/{len(pairs)})",
          f"- Đồng thuận do ngẫu nhiên (pe): {pe:.3f}",
          f"- Cohen's kappa: {kap:.3f}" if kap == kap else "- Cohen's kappa: không tính được (cả hai chỉ dùng một nhãn, pe = 1)",
          "", "Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: Hiền):", "",
          "| | " + " | ".join(LABELS) + " |", "|---" * (len(LABELS) + 1) + "|"]
    cm = Counter(pairs)
    for a in LABELS:
        md.append(f"| {a} | " + " | ".join(str(cm[(a, b)]) for b in LABELS) + " |")
    md += ["", f"Các ca lệch ({len(diff)}):", ""]
    if diff:
        md += ["| thi_nghiem | feature | test_id | Thuỳ Anh | Hiền | Lý do của Thuỳ Anh |", "|---|---|---|---|---|---|"]
        md += [f"| {k[0]} | {k[1]} | {k[2]} | {a} | {b} | {ly.replace('|', '/')} |" for k, a, b, ly in diff]
    else:
        md.append("Không có.")
    return md + [""]


def main():
    if not HIEN.exists():
        sys.exit(f"Chưa có {HIEN.relative_to(ROOT)}: chờ Hiền mã hoá lại xong.")
    codes = {(r["thi_nghiem"], r["feature"], r["test_id"]): r for r in read(HERE / "ut_codes.csv")}
    hien = {(r["thi_nghiem"], r["feature"], r["test_id"]): r for r in read(HIEN)}
    bad = [r["nhan"] for r in hien.values() if r["nhan"] not in LABELS]
    if bad:
        sys.exit(f"DỪNG: nhãn của Hiền không có trong codebook: {sorted(set(bad))}")
    md = ["# Đồng thuận mã hoá ca UT (Việc 3)", "",
          "Sinh bởi `agreement.py`. Nhãn của Thuỳ Anh: `ut_codes.csv` (dòng đã duyệt). "
          "Nhãn của Hiền: `work/WS2-hien/ut_recode.csv`, mã hoá tay, độc lập.", ""]
    for name, title in (("recode_sample.csv", "Pilot (Aplus)"), ("recode_sample_Aplus2.csv", "A+ mẫu vừa (Aplus2)")):
        p = HERE / name
        if not p.exists():
            continue
        rows = read(p)
        keys = [(r["thi_nghiem"], r["feature"], r["test_id"]) for r in rows]
        if not any(k in hien for k in keys):
            md += [f"## {title}", "", "Hiền chưa mã hoá phần này.", ""]
            continue
        miss = [k for k in keys if k not in hien]
        unrev = [k for k in keys if not codes.get(k, {}).get("duyet_boi")]
        if miss:
            sys.exit(f"DỪNG: Hiền còn thiếu {len(miss)} ca của {name}, ví dụ {miss[0]}.")
        if unrev:
            sys.exit(f"DỪNG: {len(unrev)} ca của {name} chưa được Thuỳ Anh duyệt, ví dụ {unrev[0]}.")
        md += section(title, rows, codes, hien)
    OUT.write_text("\n".join(md), encoding="utf-8")
    print(f"Đã ghi {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
