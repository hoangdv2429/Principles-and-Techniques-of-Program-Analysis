#!/usr/bin/env python3
"""WS7 · Việc 2: kiểm chứng độc lập độ ổn định giữa 2 lượt E1 (E1 và E1r2).

Chỉ đọc results/E1/runs/*/*/th/instances.jsonl và results/E1r2/runs/*/*/th/instances.jsonl.
Không dùng script hay kết quả có sẵn nào khác. Thư viện chuẩn Python 3.

Chạy từ thư mục gốc repo:
    python work/WS7-duy/stability.py          # in bảng, cập nhật phần bảng trong stability.md
    python work/WS7-duy/stability.py --check  # kiểm tra stability.md khớp số chạy ra

Định nghĩa: xem stability.md, mục "Định nghĩa".
"""
import glob
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
RUNS = {1: "E1", 2: "E1r2"}
BEGIN, END = "<!-- BEGIN stability.py -->", "<!-- END stability.py -->"


def load():
    """data[lượt][nhánh][instance_id] = dòng instances.jsonl. Nhánh lấy từ tên run E1*-<nhánh>-..."""
    data = {r: defaultdict(dict) for r in RUNS}
    for r, exp in RUNS.items():
        for f in sorted(glob.glob(str(ROOT / "results" / exp / "runs" / "*" / "*" / "th" / "instances.jsonl"))):
            run = Path(f).parts[-4]
            br = re.match(rf"{exp}-(A|B)-", run).group(1)
            for line in open(f, encoding="utf-8"):
                d = json.loads(line)
                assert d["instance_id"] not in data[r][br], (exp, br, d["instance_id"])
                data[r][br][d["instance_id"]] = d
    return data


METRICS = {
    "Pass": lambda d: int(bool(d["passed"])),
    "KC": lambda d: int(bool(d["kill_complete"])),
    "Pass+KC": lambda d: int(bool(d["passed"])) + int(bool(d["kill_complete"])),  # 0, 1, 2
}


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"),) * 2
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return c - h, c + h


def kappa(x, y):
    """Cohen's kappa cho 2 dãy nhãn rời rạc."""
    n = len(x)
    po = sum(a == b for a, b in zip(x, y)) / n
    cats = set(x) | set(y)
    pe = sum((x.count(c) / n) * (y.count(c) / n) for c in cats)
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)


def pct(k, n):
    return f"{100 * k / n:.1f}%"


def md_table(head, rows):
    s = "| " + " | ".join(head) + " |\n|" + "|".join("---" for _ in head) + "|\n"
    return s + "".join("| " + " | ".join(str(v) for v in r) + " |\n" for r in rows)


def project(iid):
    return iid.split("/")[0]


def main():
    data = load()
    o = []
    ids = {br: sorted(set(data[1][br]) & set(data[2][br])) for br in "AB"}
    only = {br: (len(data[1][br]) - len(ids[br]), len(data[2][br]) - len(ids[br])) for br in "AB"}
    o.append("Số instance ghép được giữa 2 lượt: "
             + "; ".join(f"nhánh {br}: {len(ids[br])} (chỉ có ở lượt 1: {only[br][0]}, chỉ ở lượt 2: {only[br][1]})"
                         for br in "AB") + ".\n\n")

    # ---- 1, 2: tỷ lệ trùng theo nhánh ----
    o.append("### Bảng 1. Tỷ lệ instance có kết quả trùng nhau giữa 2 lượt\n\n")
    rows = []
    for m in ("Pass", "KC"):
        f = METRICS[m]
        for br in "AB":
            for proj in ("tất cả", "algorand-sdk", "python-docx"):
                sel = [i for i in ids[br] if proj == "tất cả" or project(i) == proj]
                x = [f(data[1][br][i]) for i in sel]
                y = [f(data[2][br][i]) for i in sel]
                agree = sum(a == b for a, b in zip(x, y))
                lo, hi = wilson(agree, len(sel))
                r1, r2 = sum(x), sum(y)
                rows.append([m, br, proj, len(sel), f"{agree}/{len(sel)} = {pct(agree, len(sel))}",
                             f"[{100 * lo:.1f}; {100 * hi:.1f}]", f"{kappa(x, y):.2f}",
                             f"{r1} → {r2}", f"{sum(a > b for a, b in zip(x, y))} / {sum(a < b for a, b in zip(x, y))}"])
    o.append(md_table(["Chỉ số", "Nhánh", "Project", "n", "Trùng", "KTC 95% (Wilson)", "κ",
                       "Số đạt lượt 1 → lượt 2", "Đạt→trượt / trượt→đạt"], rows))

    # ---- 3, 4: chênh lệch A–B ----
    both = sorted(set(ids["A"]) & set(ids["B"]))
    o.append(f"\n### Bảng 2. Chênh lệch A–B theo từng instance qua 2 lượt (n = {len(both)} instance có đủ A, B ở cả 2 lượt)\n\n")
    rows, lists = [], {}
    for m, f in METRICS.items():
        d1 = {i: f(data[1]["A"][i]) - f(data[1]["B"][i]) for i in both}
        d2 = {i: f(data[2]["A"][i]) - f(data[2]["B"][i]) for i in both}
        loose = [i for i in both if d1[i] != d2[i]]
        strict = [i for i in both if d1[i] * d2[i] < 0]
        signflip = [i for i in both if (d1[i] > 0) != (d2[i] > 0) or (d1[i] < 0) != (d2[i] < 0)]
        b_both = [i for i in both if d1[i] < 0 and d2[i] < 0]
        a_both = [i for i in both if d1[i] > 0 and d2[i] > 0]
        nz1 = sum(1 for i in both if d1[i] != 0)
        nz2 = sum(1 for i in both if d2[i] != 0)
        lists[m] = dict(strict=strict, b_both=b_both, a_both=a_both)
        rows.append([m, f"{nz1} / {nz2}", len(signflip), len(loose), len(strict), len(b_both), len(a_both)])
    o.append(md_table(["Chỉ số", "Instance A≠B (lượt 1 / lượt 2)", "Đổi chiều (dấu khác)", "Đổi chiều nới (d₁ ≠ d₂)",
                       "Đổi chiều chặt (d₁·d₂ < 0)", "B hơn A cả 2 lượt", "A hơn B cả 2 lượt"], rows))
    o.append("\nVới Pass và KC (d ∈ {−1, 0, 1}), \"dấu khác\" và \"d₁ ≠ d₂\" trùng nhau. Chúng chỉ khác nhau ở điểm gộp Pass+KC.\n")

    o.append("\n### Danh sách instance\n\n")
    for m in METRICS:
        for key, name in (("b_both", "B hơn A cả 2 lượt"), ("strict", "đổi chiều chặt")):
            L = lists[m][key]
            o.append(f"- {m}, {name} ({len(L)}): " + (", ".join(f"`{i}`" for i in L) if L else "không có") + "\n")

    body = "".join(o)
    md = OUT / "stability.md"
    text = md.read_text(encoding="utf-8")
    new = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda _: f"{BEGIN}\n{body}{END}", text, flags=re.S)
    if "--check" in sys.argv:
        ok = new == text
        print("stability.md khớp số chạy ra" if ok else "stability.md KHÔNG khớp; chạy lại không có --check")
        sys.exit(0 if ok else 1)
    md.write_text(new, encoding="utf-8")
    print(body)


if __name__ == "__main__":
    main()
