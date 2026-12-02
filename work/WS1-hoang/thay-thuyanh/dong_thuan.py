"""Đồng thuận mã hoá ca UT (Việc 3–4 của Thuỳ Anh), Hoàng làm thay ngày 02/12/2026 (DECISIONS.md).

  python3 -B work/WS1-hoang/thay-thuyanh/dong_thuan.py     (chạy từ gốc repo)

Dùng lại hàm kappa và nhãn của work/WS3-thuyanh/agreement.py (không sửa file đó); thêm nguồn mã hoá lại thứ hai.
  Người 1: work/WS3-thuyanh/ut_codes.csv, chỉ dòng có duyet_boi (AI đề xuất, Thuỳ Anh duyệt).
  Người 2: pilot   work/WS2-hien/ut_recode.csv (Hiền, tay)
           Aplus2  work/WS1-hoang/recode_Aplus2/ut_recode_Aplus2.csv (Hoàng, tay)
Ca trong mẫu mà Thuỳ Anh chưa duyệt bị loại và liệt kê. Ghi dong_thuan.md.
"""
import csv, random, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "work/WS3-thuyanh"))
from agreement import LABELS, kappa  # noqa: E402

K = lambda r: (r["thi_nghiem"], r["feature"], r["test_id"])
rd = lambda p: list(csv.DictReader(open(ROOT / p, encoding="utf-8-sig", newline="")))
codes = {K(r): r for r in rd("work/WS3-thuyanh/ut_codes.csv")}
PARTS = [("Pilot (Aplus)", "work/WS3-thuyanh/recode_sample.csv", "work/WS2-hien/ut_recode.csv", "Hiền"),
         ("A+ mẫu vừa (Aplus2)", "work/WS3-thuyanh/recode_sample_Aplus2.csv",
          "work/WS1-hoang/recode_Aplus2/ut_recode_Aplus2.csv", "Hoàng")]


def ci(pairs, reps=5000, seed=20261202):
    rng = random.Random(seed); ks = []
    for _ in range(reps):
        s = [pairs[rng.randrange(len(pairs))] for _ in pairs]
        k = kappa(s)[2]
        if k == k:
            ks.append(k)
    ks.sort()
    return ks[int(0.025 * len(ks))], ks[int(0.975 * len(ks)) - 1]


def block(title, pairs, diff, who):
    po, pe, kap = kappa(pairs)
    lo, hi = ci(pairs)
    md = [f"## {title}", "", f"- Số ca: {len(pairs)}",
          f"- Tỷ lệ trùng: {po:.1%} ({len(pairs) - len(diff)}/{len(pairs)})",
          f"- Đồng thuận do ngẫu nhiên (pe): {pe:.3f}",
          f"- Cohen's kappa: {kap:.3f} (KTC 95% bootstrap theo ca: [{lo:.2f}; {hi:.2f}])" if kap == kap
          else "- Cohen's kappa: không tính được (pe = 1)",
          "", f"Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: {who}):", "",
          "| | " + " | ".join(LABELS) + " |", "|---" * (len(LABELS) + 1) + "|"]
    cm = Counter(pairs)
    md += [f"| {a} | " + " | ".join(str(cm[(a, b)]) for b in LABELS) + " |" for a in LABELS]
    md += ["", f"Các ca lệch ({len(diff)}):", ""]
    if diff:
        md += [f"| thi_nghiem | feature | test_id | Thuỳ Anh | {who} | Lý do của Thuỳ Anh |", "|---|---|---|---|---|---|"]
        md += [f"| {k[0]} | {k[1]} | {k[2]} | {a} | {b} | {ly.replace('|', '/')} |" for k, a, b, ly, _ in diff]
    else:
        md.append("Không có.")
    return md + [""]


md = ["# Đồng thuận mã hoá ca UT", "",
      "Sinh bởi `dong_thuan.py`. Hoàng làm thay Việc 3–4 của Thuỳ Anh ngày 02/12/2026 (DECISIONS.md), AI máy chính viết script.",
      "Người 1: Thuỳ Anh (`ut_codes.csv`, AI đề xuất, Thuỳ Anh duyệt). Người 2: mã hoá tay, không AI, không xem nhãn người 1.",
      "Lưu ý: nhãn người 1 do AI đề xuất rồi người duyệt, nên kappa đo đồng thuận giữa (AI + người duyệt) và người mã hoá tay.", ""]
allp, alld, excl = [], [], []
for title, smp, rec, who in PARTS:
    rec = {K(r): r for r in rd(rec)}
    pairs, diff = [], []
    for r in rd(smp):
        k = K(r)
        if not codes.get(k, {}).get("duyet_boi", "").strip():
            excl.append((title, k)); continue
        if k not in rec or rec[k]["nhan"] not in LABELS:
            sys.exit(f"DỪNG: {who} thiếu hoặc sai nhãn ở {k}")
        a, b = codes[k]["nhan"], rec[k]["nhan"]
        pairs.append((a, b))
        if a != b:
            diff.append((k, a, b, codes[k]["ly_do"], who))
    md += block(f"{title}, người 2: {who}", pairs, diff, who)
    allp += pairs; alld += diff
md += block("Gộp hai phần", allp, alld, "người 2")
md += [f"## Ca bị loại vì Thuỳ Anh chưa duyệt ({len(excl)})", ""]
md += [f"- {t}: {k[1]} · {k[2]}" for t, k in excl] or ["Không có."]
(HERE / "dong_thuan.md").write_text("\n".join(md) + "\n")
print("\n".join(l for l in md if l.startswith(("## ", "- Số", "- Tỷ", "- Cohen"))))
