"""So A+ với A (E1 lượt 1, lượt 2) và B trên cùng instance.

Dùng: python3 compare.py [OUT.json] [--with-pilot]
- A+ : run Aplus2-<project> (và Aplus-pilot-<project> nếu --with-pilot).
- A, B: lượt 1 = E1-{A,B}-<chunk>, lượt 2 = E1r2-{A,B}-<chunk>.
Kiểm định: McNemar chính xác (A+ so với A lượt 1, so với A lượt 2) cho Pass/KC; B − A kiểu trung bình
qua 2 lượt A, cluster bootstrap theo file feature phân tầng theo project (như tools/e1/analyze.py).
"""
import glob, json, os, random, sys

sys.path.insert(0, os.path.expanduser("~/work/tools/e1"))
import analyze as an  # noqa: E402

R = os.path.expanduser("~/.req2test/runs")


def runs(pattern):
    out = {}
    for f in glob.glob(f"{R}/{pattern}/*/th/instances.jsonl"):
        for l in open(f):
            r = json.loads(l); out[r["instance_id"]] = r
    return out


def main():
    pilot = "--with-pilot" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    ap = runs("Aplus2-*")
    if pilot:
        ap.update(runs("Aplus-pilot-*"))
    arms = {"A1": runs("E1-A-*"), "A2": runs("E1r2-A-*"), "B1": runs("E1-B-*"), "B2": runs("E1r2-B-*"), "A+": ap}
    ids = sorted(i for i in ap if all(i in arms[k] for k in arms))
    miss = sorted(set(ap) - set(ids))
    rows = [(i.split("/")[0], i, {k: arms[k][i] for k in arms}) for i in ids]
    n = len(rows)
    md = [f"# A+ so với A và B ({n} instance{', gồm pilot' if pilot else ''})\n",
          "A+ = đề bài A + đặc tả UT do master-ba viết từ file feature. A, B có 2 lượt (E1, E1r2), A+ có 1 lượt. "
          f"Cụm = file feature ({len({an.feature(i) for i in ids})} cụm); bootstrap {an.NBOOT} lần, seed {an.SEED}.\n"]
    if miss:
        md.append(f"Bỏ {len(miss)} instance thiếu kết quả: {', '.join(miss)}\n")
    md += ["| Chỉ số | A lượt 1 | A lượt 2 | A+ | B lượt 1 | B lượt 2 | A+ − A (TB 2 lượt) | 95% CI |",
           "|---|---|---|---|---|---|---|---|"]
    out = {"n": n, "ids": ids, "metrics": {}}
    for m, f in an.METRICS.items():
        rng = random.Random(an.SEED)
        v = {k: an.mean([f(r[2][k]) for r in rows]) for k in arms}
        # cặp (A trung bình 2 lượt, A+) cho boot_ci: x[2] = "A", x[3] = "A+"
        pairs = [(p, i, (d["A1"], d["A2"]), (d["A+"],)) for p, i, d in rows]
        avg = lambda rs, f=f: sum(f(r) for r in rs) / len(rs)
        lo, hi = an.boot_ci(pairs, avg, rng)
        dlt = v["A+"] - (v["A1"] + v["A2"]) / 2
        pct = m.startswith(("Pass", "KillComplete"))
        fm = (lambda x: f"{x:.1%}") if pct else (lambda x: f"{x:.3f}")
        sf = (lambda x: f"{x:+.1%}") if pct else (lambda x: f"{x:+.3f}")
        md.append(f"| {m} | " + " | ".join(fm(v[k]) for k in ("A1", "A2", "A+", "B1", "B2"))
                  + f" | {sf(dlt)} | [{sf(lo)}, {sf(hi)}] |")
        out["metrics"][m] = {**v, "diff_vs_Amean": dlt, "ci": [lo, hi]}
    md += ["\n## McNemar theo cặp (A+ so với từng lượt A; B lượt 1 để tham chiếu)\n",
           "| Chỉ số | So với | Chỉ A+ đạt | Chỉ bên kia đạt | p |", "|---|---|---|---|---|"]
    for m, fld in (("Pass@1", "passed"), ("KillComplete@1", "kill_complete")):
        for ref in ("A1", "A2", "B1"):
            a = sum(1 for *_, d in rows if d["A+"][fld] and not d[ref][fld])
            b = sum(1 for *_, d in rows if d[ref][fld] and not d["A+"][fld])
            p = an.mcnemar_exact(a, b)
            md.append(f"| {m} | {ref} | {a} | {b} | {p:.3f} |")
            out["metrics"][m][f"mcnemar_{ref}"] = {"only_Aplus": a, "only_ref": b, "p": p}
    # Từng instance
    st = lambda r: "KC" if r["kill_complete"] else ("pass" if r["passed"] else "fail")
    md += ["\n## Từng instance\n", "| Instance | A1 | A2 | A+ | B1 | B2 | recall A1/A2/A+ |", "|---|---|---|---|---|---|---|"]
    for p, i, d in rows:
        rc = "/".join("–" if d[k]["recall"] is None else f"{d[k]['recall']:.2f}" for k in ("A1", "A2", "A+"))
        md.append(f"| {i.split('/features/')[-1]} | " + " | ".join(st(d[k]) for k in ("A1", "A2", "A+", "B1", "B2"))
                  + f" | {rc} |")
    print("\n".join(md))
    if args:
        json.dump(out, open(args[0], "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
