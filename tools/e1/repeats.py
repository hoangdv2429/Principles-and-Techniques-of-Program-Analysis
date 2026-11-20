"""E1 lặp lại: độ ổn định giữa các lượt và hiệu ứng B − A gộp nhiều lượt.

Dùng: python3 repeats.py [OUT.json]       (các lượt: biến REPS, mặc định "E1 E1r2")
- Độ ổn định: với mỗi nhánh, so từng instance giữa hai lượt (tỷ lệ trùng, kappa Cohen,
  McNemar lượt 1 vs lượt 2 để xem có trôi hệ thống không).
- Gộp: mỗi instance lấy trung bình chỉ số qua các lượt, rồi B − A với cluster-bootstrap CI
  (cụm = file feature, phân tầng theo project, cùng seed như analyze.py).
"""
import collections, json, os, random, sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze as an  # noqa: E402

REPS = os.environ.get("REPS", "E1 E1r2").split()


def load(exp):
    an.EXP = exp
    return {(p, i): (a, b) for p, i, a, b in an.load()}


def kappa(x, y):
    n = len(x); po = sum(a == b for a, b in zip(x, y)) / n
    px, py = sum(x) / n, sum(y) / n
    pe = px * py + (1 - px) * (1 - py)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def main():
    runs = {e: load(e) for e in REPS}
    keys = sorted(set.intersection(*(set(r) for r in runs.values())))
    out = {"reps": REPS, "n": len(keys), "stability": {}, "pooled": {}}
    md = [f"# E1 lặp lại: {len(REPS)} lượt ({', '.join(REPS)}), {len(keys)} cặp instance\n",
          "Cùng đầu vào, cùng model và cấu hình; chỉ khác lần gọi model. "
          f"Cụm = file feature; bootstrap {an.NBOOT} lần, seed {an.SEED}.\n",
          "\n## Độ ổn định giữa hai lượt (từng instance)\n",
          "| Nhánh | Chỉ số | Lượt 1 | Lượt 2 | Trùng | Kappa | Chỉ lượt 1 | Chỉ lượt 2 | McNemar p |",
          "|---|---|---|---|---|---|---|---|---|"]
    bins = {"Pass@1": "passed", "KillComplete@1": "kill_complete"}
    for e1, e2 in combinations(REPS, 2):
        for arm, idx in (("A", 0), ("B", 1)):
            for m, fld in bins.items():
                x = [int(bool(runs[e1][k][idx][fld])) for k in keys]
                y = [int(bool(runs[e2][k][idx][fld])) for k in keys]
                agree = sum(a == b for a, b in zip(x, y)); n10 = sum(a and not b for a, b in zip(x, y))
                n01 = sum(b and not a for a, b in zip(x, y)); kp = kappa(x, y)
                p = an.mcnemar_exact(n01, n10)
                out["stability"][f"{e1}~{e2}/{arm}/{m}"] = dict(agree=agree, kappa=kp, only1=n10, only2=n01, p=p)
                md.append(f"| {arm} | {m} | {sum(x)} | {sum(y)} | {agree}/{len(keys)} ({agree/len(keys):.0%}) | "
                          f"{kp:.2f} | {n10} | {n01} | {p:.3f} |")
    # B − A có cùng dấu ở mọi lượt không (theo instance, KC)
    flips = collections.Counter()
    for k in keys:
        s = tuple(int(bool(runs[e][k][1]["kill_complete"])) - int(bool(runs[e][k][0]["kill_complete"])) for e in REPS)
        flips["luôn B > A" if all(v > 0 for v in s) else "luôn A > B" if all(v < 0 for v in s)
              else "luôn bằng nhau" if all(v == 0 for v in s) else "đổi chiều giữa các lượt"] += 1
    out["kc_direction"] = dict(flips)
    md.append("\n**Chiều chênh KC (B so với A) của từng instance qua các lượt:** "
              + ", ".join(f"{k} {v}" for k, v in flips.most_common()) + ".\n")

    # Gộp các lượt
    pairs = [(k[0], k[1], tuple(runs[e][k][0] for e in REPS), tuple(runs[e][k][1] for e in REPS)) for k in keys]
    md.append(f"\n## Hiệu ứng B − A gộp {len(REPS)} lượt (trung bình theo instance)\n")
    groups = [("Gộp", pairs)] + [(p, [x for x in pairs if x[0] == p]) for p in sorted({x[0] for x in pairs})]
    for name, ps in groups:
        rng = random.Random(an.SEED)
        md += [f"\n### {name} (n = {len(ps)}, {len({an.feature(x[1]) for x in ps})} file feature)\n",
               "| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) |", "|---|---|---|---|---|"]
        g = {}
        for m, f in an.METRICS.items():
            avg = lambda rs, f=f: sum(f(r) for r in rs) / len(rs)
            va = an.mean([avg(a) for _, _, a, _ in ps]); vb = an.mean([avg(b) for *_, b in ps])
            lo, hi = an.boot_ci(ps, avg, rng)
            g[m] = {"A": va, "B": vb, "diff": vb - va, "ci": [lo, hi]}
            pct = m.startswith(("Pass", "KillComplete"))
            fmt = (lambda v: f"{v:.1%}") if pct else (lambda v: f"{v:.3f}")
            sfmt = (lambda v: f"{v:+.1%}") if pct else (lambda v: f"{v:+.3f}")
            md.append(f"| {m} | {fmt(va)} | {fmt(vb)} | {sfmt(vb-va)} | [{sfmt(lo)}, {sfmt(hi)}] |")
        out["pooled"][name] = g
    print("\n".join(md))
    if len(sys.argv) > 1:
        json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
