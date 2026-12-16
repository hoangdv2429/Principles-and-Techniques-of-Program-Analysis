# -*- coding: utf-8 -*-
"""Tính mọi số dùng trên slide bảo vệ phần Hiền (BG-19).

Chạy từ gốc repo:
    python work/WS2-hien/bao_ve/make_data.py
Ra: bao_ve/data.json; đồng thời kiểm các số chính khớp chương 5.1.
Chỉ đọc dữ liệu có sẵn trong repo; không gọi model.
"""
import csv
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.dirname(HERE))
from ch5_1_so_lieu import cp  # noqa: E402


def pct(x):
    return round(100 * x, 2)


def main():
    sys.stdout.reconfigure(encoding="utf-8")

    # --- ch2: quy trình tìm tài liệu (đọc từ bg06_tim_kiem.md)
    bg06 = io.open(os.path.join(ROOT, "work", "WS2-hien", "bg06_tim_kiem.md"),
                   encoding="utf-8").read()

    def so_nhan(label):
        m = re.search(r"\|\s*" + label + r"\s*\|\s*\**([\d.]+)\**\s*\|", bg06)
        if not m:
            raise SystemExit(f"không đọc được {label} từ bg06_tim_kiem.md")
        return int(m.group(1).replace(".", ""))

    raw = so_nhan("Tìm được \\(6 truy vấn, thô\\)")
    unique = so_nhan("Bỏ trùng")
    selected = so_nhan("Chọn bổ sung")
    total_keep = re.search(r"\*\*Tổng giữ: (\d+) bài", bg06)
    total = int(total_keep.group(1)) if total_keep else 12
    assert (raw, unique, selected, total) == (1046, 527, 2, 12), (raw, unique, selected, total)

    # --- ch5.1 / fail_causes.csv
    rows = list(csv.DictReader(io.open(
        os.path.join(ROOT, "work", "WS2-hien", "fail_causes.csv"), encoding="utf-8-sig")))
    e1 = [r for r in rows if r["thi_nghiem"] == "E1"]
    aplus = [r for r in rows if r["thi_nghiem"] in ("Aplus", "Aplus2")]
    api = [r for r in rows if r["nhan"] == "goi_sai_api"]
    oracle = [r for r in rows if r["nhan"] == "sai_gia_tri_ky_vong"]

    def sub(pattern):
        return sum(1 for r in api if re.search(pattern, r["giai_thich"]))

    nhom = {
        "context_table": sub(r"context\.table"),
        "getRequestUrl": sub(r"getRequestUrl"),
        "setter_boolean_false": sub(r"Gọi setter của tham số"),
        "url_raw_order": sub(r"So sánh chuỗi URL thô"),
        "abi_type": sub(r"ForeignArray|addMethodArgument"),
    }
    assert sum(nhom.values()) == len(api), (nhom, len(api))
    lo, hi = cp(len(api), len(rows))
    lo_e1, hi_e1 = cp(sum(r["nhan"] == "goi_sai_api" for r in e1), len(e1))
    lo_ap, hi_ap = cp(sum(r["nhan"] == "goi_sai_api" for r in aplus), len(aplus))

    # --- κ mã hoá ca UT (file của Thuỳ Anh; hiền được nêu trong ch3.2.5)
    agr = io.open(os.path.join(ROOT, "work", "WS3-thuyanh", "agreement.md"),
                  encoding="utf-8").read()
    m = re.search(r"\|\s*Gộp\s*\|\s*cả hai\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|"
                  r"\s*([\d.]+)%\s*\|\s*[\d.]+\s*\|\s*([\d.]+)\s*\|", agr)
    if not m:
        raise SystemExit("không đọc được dòng Gộp trong agreement.md")
    kappa = {"n": int(m.group(1)), "trung": int(m.group(2)),
             "ty_le_trung": float(m.group(3)), "kappa": float(m.group(4))}
    assert (kappa["n"], kappa["kappa"]) == (51, 0.632), kappa

    # --- số ca UT được mã hoá (file WS3; chương 5.1.3 dẫn 415)
    ut_rows = list(csv.DictReader(io.open(
        os.path.join(ROOT, "work", "WS3-thuyanh", "ut_codes.csv"), encoding="utf-8-sig")))
    n_ut = len(ut_rows)
    assert n_ut == 415, n_ut

    n_assert = sum(1 for r in rows if r["outcome"] == "assertion_failure")
    assert n_assert == len(rows) == 73, (n_assert, len(rows))

    data = {
        "search": {"raw": raw, "unique": unique, "selected": selected, "total": total},
        "loi": {
            "tong": len(rows), "nhan_assertion_failure": n_assert,
            "noi": len(api), "oracle": len(oracle),
            "ty_le_noi": pct(len(api) / len(rows)),
            "kct_noi": [pct(lo), pct(hi)],
            "e1_tong": len(e1), "e1_noi": sum(r["nhan"] == "goi_sai_api" for r in e1),
            "e1_kct": [pct(lo_e1), pct(hi_e1)],
            "aplus_tong": len(aplus), "aplus_noi": sum(r["nhan"] == "goi_sai_api" for r in aplus),
            "aplus_kct": [pct(lo_ap), pct(hi_ap)],
            "nhom": nhom,
        },
        "kappa": kappa,
        "n_ut": n_ut,
    }
    out = os.path.join(HERE, "data.json")
    with io.open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(json.dumps(data, ensure_ascii=False, indent=2))
    # Kiểm các số trong ch5_1.md
    ch51 = io.open(os.path.join(ROOT, "work", "WS2-hien", "bao_cao", "ch5_1.md"),
                   encoding="utf-8").read()
    for s in ["72/73", "98,6%", "92,6; 99,97", "59 trường hợp", "14 trường hợp",
              "59/73 trường hợp toàn phạm vi", "6/73 trường hợp toàn phạm vi",
              "4/73 trường hợp toàn phạm vi"]:
        if s not in ch51:
            raise SystemExit(f"không thấy chuỗi trong ch5_1.md: {s}")
    print("khớp các số chính trong ch5_1.md")


if __name__ == "__main__":
    main()
