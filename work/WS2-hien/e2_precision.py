"""Bảng độ chính xác cho giao thức E2 (n = 30), mục 7 của e2-protocol.md.

Chỉ dùng thư viện chuẩn, không đọc dữ liệu E2. Chạy:  python work/WS2-hien/e2_precision.py

In ra:
  1. Khoảng tin cậy chính xác 95% (Clopper–Pearson) cho k/30.
  2. p của McNemar chính xác hai phía cho một số cặp (b, c) số cặp lệch.
"""
from math import comb

N = 30


def binom_cdf(k, n, p):
    if k < 0:
        return 0.0
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(0, min(k, n) + 1))


def _bisect(f, lo=0.0, hi=1.0, it=200):
    # f đơn điệu giảm theo p, tìm p sao cho f(p) = 0
    for _ in range(it):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def clopper_pearson(k, n, alpha=0.05):
    # cận dưới: P(X >= k | p) = alpha/2 ; cận trên: P(X <= k | p) = alpha/2
    lo = 0.0 if k == 0 else _bisect(lambda p: alpha / 2 - (1 - binom_cdf(k - 1, n, p)))
    hi = 1.0 if k == n else _bisect(lambda p: binom_cdf(k, n, p) - alpha / 2)
    return lo, hi


def mcnemar_exact(b, c):
    """Hai phía: p = min(1, 2 * P(X <= min(b, c))), X ~ Binom(b + c, 0.5). b + c = 0 thì p = 1."""
    m = b + c
    if m == 0:
        return 1.0
    return min(1.0, 2 * binom_cdf(min(b, c), m, 0.5))


if __name__ == "__main__":
    import sys

    sys.stdout.reconfigure(encoding="utf-8")  # Windows console mặc định cp1252
    print("k/30\ttỷ lệ %\tKTC 95% (Clopper–Pearson)\tđộ rộng (điểm %)")
    for k in [0, 1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 25, 28, 29, 30]:
        lo, hi = clopper_pearson(k, N)
        print(f"{k}/30\t{100*k/N:.1f}\t[{100*lo:.1f}; {100*hi:.1f}]\t{100*(hi-lo):.1f}")
    print()
    print("b\tc\tp McNemar chính xác hai phía")
    for b, c in [(4, 0), (5, 0), (6, 0), (7, 0), (6, 1), (7, 1), (8, 2), (9, 3)]:
        print(f"{b}\t{c}\t{mcnemar_exact(b, c):.4f}")
