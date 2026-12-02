"""Rà soát độc lập A+ (TASK WS2, Việc 3).

Tính Pass và KillComplete của A+ (mẫu vừa, results/Aplus2) và A (E1, E1r2)
trên đúng 45 instance của A+, kèm số cặp lệch và McNemar chính xác.

Chỉ đọc instances.jsonl. Không đọc tools/aplus/compare.py hay kết quả có sẵn
trước khi script này in ra số (AGENTS.md, quy tắc 6).

Chạy từ thư mục gốc repo:
    python work/WS2-hien/aplus_recompute.py
    python work/WS2-hien/aplus_recompute.py --out work/WS2-hien/aplus_recompute.md
"""
import argparse
import glob
import json
import math
import os
import sys
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
ARMS = {
    "A1": ("E1", "E1-A-"),
    "A2": ("E1r2", "E1r2-A-"),
    "A+": ("Aplus2", "Aplus2-"),
    "B1": ("E1", "E1-B-"),
    "B2": ("E1r2", "E1r2-B-"),
}
APLUS = "A+"


class DataError(Exception):
    pass


def load_arm(root, prefix):
    """Đọc mọi run khớp prefix; trả về dict instance_id -> bản ghi.

    Một instance chỉ được có một dòng trong một lượt; trùng thì dừng.
    """
    out = {}
    files = glob.glob(os.path.join(ROOT, "results", root, "runs", prefix + "*", "*", "th", "instances.jsonl"))
    if not files:
        raise DataError(f"không thấy run nào khớp results/{root}/runs/{prefix}*/*/th/instances.jsonl")
    for path in sorted(files):
        for line in open(path, encoding="utf-8"):
            if not line.strip():
                continue
            rec = json.loads(line)
            iid = rec["instance_id"]
            if iid in out:
                raise DataError(f"instance trùng trong lượt {prefix}: {iid} ({path})")
            out[iid] = rec
    return out


def mcnemar_exact(b, c):
    """McNemar chính xác hai phía: p = min(1, 2 * P(X <= min(b, c)))."""
    m = b + c
    if m == 0:
        return 1.0
    tail = sum(math.comb(m, i) for i in range(0, min(b, c) + 1)) / (2 ** m)
    return min(1.0, 2 * tail)


def count(arm, ids, field):
    return sum(1 for i in ids if arm[i].get(field))


def discordant(arm_a, arm_b, ids, field):
    a_only = [i for i in ids if arm_a[i].get(field) and not arm_b[i].get(field)]
    b_only = [i for i in ids if not arm_a[i].get(field) and arm_b[i].get(field)]
    both = [i for i in ids if arm_a[i].get(field) and arm_b[i].get(field)]
    neither = [i for i in ids if not arm_a[i].get(field) and not arm_b[i].get(field)]
    return a_only, b_only, both, neither


def fmt_pct(k, n):
    return f"{k}/{n} = {100 * k / n:.1f}%"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", help="ghi báo cáo markdown ra file này")
    args = ap.parse_args()

    arms = {name: load_arm(root, prefix) for name, (root, prefix) in ARMS.items()}
    ids = sorted(arms[APLUS])
    if not ids:
        raise DataError("A+ không có instance nào")

    for name in arms:
        missing = [i for i in ids if i not in arms[name]]
        if missing:
            raise DataError(f"{name} thiếu {len(missing)} instance của A+: {missing[:5]}")

    projects = Counter(i.split("/")[0] for i in ids)
    lines = []
    w = lines.append

    w("# Rà soát độc lập A+ (recompute)\n")
    w(f"Người làm: Nguyễn Thị Thu Hiền. Script: `work/WS2-hien/aplus_recompute.py`. "
      f"Dữ liệu: `results/Aplus2`, `results/E1`, `results/E1r2`. n = {len(ids)} instance "
      f"({', '.join(f'{p} {k}' for p, k in sorted(projects.items()))}).\n")

    w("## 1. Số đạt theo lượt\n")
    w("| Chỉ số | Phạm vi | A1 | A2 | A+ | B1 | B2 |")
    w("|---|---|---:|---:|---:|---:|---:|")
    for field, label in (("passed", "Pass"), ("kill_complete", "KillComplete")):
        w(f"| {label} | tất cả | " + " | ".join(fmt_pct(count(arms[k], ids, field), len(ids))
                                                for k in ("A1", "A2", "A+", "B1", "B2")) + " |")
        for proj in sorted(projects):
            sub = [i for i in ids if i.startswith(proj + "/")]
            w(f"| {label} | {proj} | " + " | ".join(fmt_pct(count(arms[k], sub, field), len(sub))
                                                     for k in ("A1", "A2", "A+", "B1", "B2")) + " |")
    w("")

    w("## 2. Cặp lệch A+ so với A\n")
    w("Cột `A+ only` = A+ đạt, A trượt; `A only` = A đạt, A+ trượt. "
      "p là McNemar chính xác hai phía, chỉ để đọc chiều.\n")
    w("| Chỉ số | So với | A+ only | A only | Cả hai | Không | p |")
    w("|---|---|---:|---:|---:|---:|---:|")
    detailed = {}
    for field, label in (("passed", "Pass"), ("kill_complete", "KillComplete")):
        for ref in ("A1", "A2"):
            a_only, b_only, both, neither = discordant(arms[APLUS], arms[ref], ids, field)
            p = mcnemar_exact(len(a_only), len(b_only))
            w(f"| {label} | {ref} | {len(a_only)} | {len(b_only)} | {len(both)} | {len(neither)} | {p:.3f} |")
            detailed[(field, ref)] = (a_only, b_only)
    w("")

    w("### Instance lệch\n")
    for field, label in (("passed", "Pass"), ("kill_complete", "KillComplete")):
        for ref in ("A1", "A2"):
            a_only, b_only = detailed[(field, ref)]
            w(f"- **{label} vs {ref}**: A+ only = {', '.join(f'`{i}`' for i in a_only) or 'không có'}; "
              f"A only = {', '.join(f'`{i}`' for i in b_only) or 'không có'}.")
    w("")

    w("## 3. Ghi chú\n")
    w("- A+ có 1 lượt (`Aplus2`). A có 2 lượt (`E1`, `E1r2`), nên so A+ với từng lượt riêng, "
      "không gộp trung bình thành một phép kiểm định.")
    w("- Mẫu A+ được chọn theo kết quả A lượt 1 (phân tầng fail / pass chưa đủ KC / đủ KC), "
      "nên so A+ với A1 không phải so hai mẫu ngẫu nhiên độc lập.")
    w("- B1/B2 chỉ để tham chiếu; TASK Việc 3 chỉ yêu cầu A và A+.")
    w("- Mọi số đọc trực tiếp từ `instances.jsonl`; không dùng `predictions/`, `exec.jsonl` hay script có sẵn.")
    w("")

    text = "\n".join(lines)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"đã ghi {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    try:
        main()
    except DataError as e:
        print(f"DỪNG: {e}", file=sys.stderr)
        sys.exit(2)
