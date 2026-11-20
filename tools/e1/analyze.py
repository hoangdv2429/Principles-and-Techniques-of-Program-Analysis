"""Phân tích E1 (A so với B) theo PLAN §5: McNemar chính xác + cluster-bootstrap CI.

Cụm = file feature (các instance cùng file feature không độc lập). Bootstrap lấy lại cụm
có hoàn lại, phân tầng theo project. In markdown ra stdout và ghi số thô ra JSON.
Dùng: [EXP=E1r2] python3 analyze.py [OUT.json]   (EXP = tiền tố run-id, mặc định E1)
"""
import json, os, sys, random, math, collections
from math import comb

R = os.path.expanduser("~/.req2test/runs")
ORDER = os.path.expanduser("~/work/results/E1/inputs/chunks/ORDER")
SEED, NBOOT = 20261118, 10000
EXP = os.environ.get("EXP", "E1")


def load():
    pairs = []
    for c in [l.strip() for l in open(ORDER) if l.strip()]:
        p = c.rsplit("-c", 1)[0]
        a, b = ({json.loads(l)["instance_id"]: json.loads(l)
                 for l in open(f"{R}/{EXP}-{arm}-{c}/{p}/th/instances.jsonl")} for arm in "AB")
        assert set(a) == set(b), c
        pairs += [(p, i, a[i], b[i]) for i in sorted(a)]
    return pairs


def feature(iid):
    return iid.rsplit(":", 1)[0]


def mcnemar_exact(b01, b10):
    n = b01 + b10
    if n == 0:
        return 1.0
    k = min(b01, b10)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else float("nan")


METRICS = {
    "Pass@1": lambda r: float(bool(r["passed"])),
    "KillComplete@1": lambda r: float(bool(r["kill_complete"])),
    "KillComplete strict": lambda r: float(bool(r["kill_complete_strict"])),
    "KillComplete 95%": lambda r: float(bool(r["kill_complete_95"])),
    # recall/coverage/apiF1 chỉ có khi test chạy qua; instance lỗi tính 0 (intention-to-treat)
    "Mutant recall (lỗi = 0)": lambda r: r["recall"] if r["recall"] is not None else 0.0,
    "Coverage J (lỗi = 0)": lambda r: r["coverage_j"] if r["coverage_j"] is not None else 0.0,
    "API F1 (lỗi = 0)": lambda r: r["api_f1"] if r["api_f1"] is not None else 0.0,
}


def diff(pairs, f):
    return mean([f(b) for *_, b in pairs]) - mean([f(a) for _, _, a, _ in pairs])


def boot_ci(pairs, f, rng):
    strata = collections.defaultdict(lambda: collections.defaultdict(list))
    for pr in pairs:
        strata[pr[0]][feature(pr[1])].append(pr)
    strata = {p: list(cl.values()) for p, cl in strata.items()}
    ds = []
    for _ in range(NBOOT):
        s = []
        for cls in strata.values():
            for _ in range(len(cls)):
                s += rng.choice(cls)
        ds.append(diff(s, f))
    ds.sort()
    return ds[int(0.025 * NBOOT)], ds[int(0.975 * NBOOT) - 1]


def auc(pos, neg):
    if not pos or not neg:
        return float("nan")
    w = sum((p > q) + 0.5 * (p == q) for p in pos for q in neg)
    return w / (len(pos) * len(neg))


def main():
    pairs = load()
    out = {"n_pairs": len(pairs), "seed": SEED, "n_boot": NBOOT, "groups": {}}
    md = [f"# Kết quả {EXP}: A (target-hidden) so với B (không giấu code)\n",
          f"{len(pairs)} cặp instance; cụm = file feature; bootstrap {NBOOT} lần, seed {SEED}, "
          "phân tầng theo project. McNemar là kiểm định nhị thức chính xác trên cặp lệch, hai phía.\n"]
    groups = [("Gộp", pairs)] + [(p, [x for x in pairs if x[0] == p])
                                for p in sorted({x[0] for x in pairs})]
    for name, ps in groups:
        rng = random.Random(SEED)
        n = len(ps)
        ncl = len({feature(x[1]) for x in ps})
        md.append(f"\n## {name} (n = {n}, {ncl} file feature)\n")
        md.append("| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) | Chỉ A | Chỉ B | McNemar p |")
        md.append("|---|---|---|---|---|---|---|---|")
        g = {}
        for m, f in METRICS.items():
            va = mean([f(a) for _, _, a, _ in ps]); vb = mean([f(b) for *_, b in ps])
            lo, hi = boot_ci(ps, f, rng)
            row = {"A": va, "B": vb, "diff": vb - va, "ci": [lo, hi]}
            binary = m.startswith(("Pass", "KillComplete"))
            if binary:
                b10 = sum(1 for _, _, a, b in ps if f(a) and not f(b))
                b01 = sum(1 for _, _, a, b in ps if f(b) and not f(a))
                p = mcnemar_exact(b01, b10)
                row.update(only_A=b10, only_B=b01, mcnemar_p=p)
                cells = (f"{int(round(va*n))}/{n} ({va:.1%})", f"{int(round(vb*n))}/{n} ({vb:.1%})",
                         f"{vb-va:+.1%}", f"[{lo:+.1%}, {hi:+.1%}]", str(b10), str(b01), ("<0.001" if p < 0.001 else f"{p:.3f}"))
            else:
                cells = (f"{va:.3f}", f"{vb:.3f}", f"{vb-va:+.3f}", f"[{lo:+.3f}, {hi:+.3f}]", "–", "–", "–")
            md.append(f"| {m} | " + " | ".join(cells) + " |")
            g[m] = row
        out["groups"][name] = g

    # RQ1: thang kết quả
    md.append("\n## RQ1: thang kết quả theo nhánh\n")
    md.append("| Project | Nhánh | " + " | ".join(["pass", "assertion_failure", "khác"]) + " |")
    md.append("|---|---|---|---|---|")
    ladder = {}
    for name, ps in groups:
        for arm, idx in (("A", 2), ("B", 3)):
            c = collections.Counter(x[idx]["outcome"] for x in ps)
            ladder[f"{name}/{arm}"] = dict(c)
            other = sum(v for k, v in c.items() if k not in ("pass", "assertion_failure"))
            md.append(f"| {name} | {arm} | {c['pass']} | {c['assertion_failure']} | {other} |")
    out["ladder"] = ladder

    # Chuyển trạng thái cặp
    md.append("\n## Chuyển trạng thái trong cặp (A → B)\n")
    st = lambda r: "KC" if r["kill_complete"] else ("pass, chưa KC" if r["passed"] else "fail")
    tr = collections.Counter((st(a), st(b)) for _, _, a, b in pairs)
    labels = ["fail", "pass, chưa KC", "KC"]
    md.append("| A \\ B | " + " | ".join(labels) + " |")
    md.append("|---|---|---|---|")
    for la in labels:
        md.append(f"| {la} | " + " | ".join(str(tr[(la, lb)]) for lb in labels) + " |")
    out["transitions"] = {f"{a}->{b}": v for (a, b), v in tr.items()}

    # RQ3: trong các test đã pass, Pass/coverage có dự báo KC không
    md.append("\n## RQ3: trong các test đã chạy qua, coverage có dự báo KillComplete không\n")
    md.append("KillComplete chỉ có thể đạt khi test pass, nên Pass là điều kiện cần. Bảng dưới xét riêng các instance pass. "
              "AUC = xác suất một instance KC có chỉ số cao hơn một instance không KC (0,5 = không dự báo được).\n")
    md.append("| Nhóm | n pass | P(KC \\| pass) | AUC coverage J | AUC API F1 |")
    md.append("|---|---|---|---|---|")
    rq3 = {}
    for name, ps in groups:
        for arm, idx in (("A", 2), ("B", 3), ("A+B", None)):
            rs = [x[2] for x in ps] + [x[3] for x in ps] if idx is None else [x[idx] for x in ps]
            rs = [r for r in rs if r["passed"]]
            kc = [r for r in rs if r["kill_complete"]]; nk = [r for r in rs if not r["kill_complete"]]
            a_cov = auc([r["coverage_j"] for r in kc], [r["coverage_j"] for r in nk])
            a_api = auc([r["api_f1"] for r in kc], [r["api_f1"] for r in nk])
            p = len(kc) / len(rs) if rs else float("nan")
            rq3[f"{name}/{arm}"] = {"n_pass": len(rs), "p_kc_given_pass": p, "auc_cov": a_cov, "auc_api": a_api}
            md.append(f"| {name} / {arm} | {len(rs)} | {p:.1%} | {a_cov:.2f} | {a_api:.2f} |")
    out["rq3"] = rq3

    print("\n".join(md))
    if len(sys.argv) > 1:
        json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
