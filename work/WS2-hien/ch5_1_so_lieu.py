# -*- coding: utf-8 -*-
"""Tính lại số và KTC của chương 5.1 (RQ1) từ dữ liệu gốc.

Chạy từ gốc repo:  python work/WS2-hien/ch5_1_so_lieu.py
Chỉ đọc instances.jsonl và fail_causes.csv; không gọi model, không chấm lại.
Chỉ dùng thư viện chuẩn (không cần scipy).
"""
import csv
import glob
import io
import json
import os
import sys
from math import comb

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def binom_cdf(k, n, p):
    if k < 0:
        return 0.0
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(0, min(k, n) + 1))


def _bisect(f, lo=0.0, hi=1.0, it=200):
    # f don dieu giam theo p, tim p sao cho f(p) = 0
    for _ in range(it):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def cp(k, n, alpha=0.05):
    """Khoang tin cay Clopper-Pearson, chi dung thu vien chuan."""
    lo = 0.0 if k == 0 else _bisect(lambda p: alpha / 2 - (1 - binom_cdf(k - 1, n, p)))
    hi = 1.0 if k == n else _bisect(lambda p: binom_cdf(k, n, p) - alpha / 2)
    return lo, hi


def show(label, k, n):
    lo, hi = cp(k, n)
    print(f"{label}: {k}/{n} = {100*k/n:.2f}%  KTC95 [{100*lo:.2f}; {100*hi:.2f}]")


def e1_pass(base, prefix):
    total = passed = 0
    for p in glob.glob(os.path.join(ROOT, base, "runs", prefix + "*", "*", "th", "instances.jsonl")):
        for line in io.open(p, encoding="utf-8"):
            d = json.loads(line)
            total += 1
            passed += 1 if d.get("passed") else 0
    return passed, total


def main():
    rows = list(csv.DictReader(io.open(os.path.join(ROOT, "work", "WS2-hien", "fail_causes.csv"), encoding="utf-8-sig")))
    e1 = [r for r in rows if r["thi_nghiem"] == "E1"]
    aplus = [r for r in rows if r["thi_nghiem"] in ("Aplus", "Aplus2")]
    e1_api = sum(1 for r in e1 if r["nhan"] == "goi_sai_api")
    ap_api = sum(1 for r in aplus if r["nhan"] == "goi_sai_api")
    all_api = sum(1 for r in rows if r["nhan"] == "goi_sai_api")

    print("== E1 Pass@1 (instances.jsonl) ==")
    for base, label, prefixes in [
        ("results/E1", "lượt 1", ["E1-A-", "E1-B-"]),
        ("results/E1r2", "lượt 2", ["E1r2-A-", "E1r2-B-"]),
    ]:
        for prefix in prefixes:
            k, n = e1_pass(base, prefix)
            branch = prefix.split("-")[1]
            show(f"{label} nhánh {branch}", k, n)

    print("== Phân bố khâu (fail_causes.csv) ==")
    show("E1 nối/gọi API", e1_api, len(e1))
    show("A+ nối/gọi API", ap_api, len(aplus))
    show("Gộp nối/gọi API", all_api, len(rows))
    print(f"E1 tổng ca trượt: {len(e1)}; A+ tổng: {len(aplus)}; gộp: {len(rows)}")

    expected = {"E1": 59, "A+": 14, "gộp": 73, "E1_api": 58, "A+_api": 14, "gộp_api": 72}
    got = {"E1": len(e1), "A+": len(aplus), "gộp": len(rows), "E1_api": e1_api, "A+_api": ap_api, "gộp_api": all_api}
    bad = {k: (expected[k], got[k]) for k in expected if expected[k] != got[k]}
    if bad:
        print("SAI so với báo cáo:", bad)
        sys.exit(1)
    print("Khớp số trong bao_cao/ch5_1.md (72/73 gộp; 59 ca E1, 14 ca A+).")


if __name__ == "__main__":
    main()
