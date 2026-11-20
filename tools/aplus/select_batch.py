"""Chọn feature cho A+ mẫu vừa (Aplus2), phân tầng theo project và theo kết quả nhánh A ở E1 lượt 1.

python3 select_batch.py OUT_DIR [--seed 20261120] [--n-docx 11] [--n-algo 4]

Tầng của một feature (theo các instance của nó trong mẫu E1, nhánh A):
  fail   : có ít nhất một instance không pass
  weak   : mọi instance pass, có instance chưa KillComplete
  strong : mọi instance KillComplete
Mỗi project chia số feature đều cho ba tầng (phần dư ưu tiên fail, rồi weak); trong mỗi tầng ưu tiên
feature có >= 2 instance, rồi bốc ngẫu nhiên theo seed. Bỏ 3 feature của pilot.
Ghi OUT_DIR/features.tsv và OUT_DIR/A.tasks.jsonl (task A gốc của E1 cho các instance được chọn).
"""
import argparse, collections, glob, json, os, random

E1 = os.path.expanduser("~/work/results/E1")
RUNS = os.path.expanduser("~/.req2test/runs")
PILOT = {"python-docx/features/tbl-cell-access.feature", "python-docx/features/txt-parfmt-props.feature",
         "algorand-sdk/features/unit/v2indexerclient_paths.feature"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=20261120)
    ap.add_argument("--n-docx", type=int, default=11)
    ap.add_argument("--n-algo", type=int, default=4)
    a = ap.parse_args()
    res = {}
    for f in glob.glob(f"{RUNS}/E1-A-*/*/th/instances.jsonl"):
        for l in open(f):
            r = json.loads(l)
            res[r["instance_id"]] = r
    feats = collections.defaultdict(list)
    for iid, r in res.items():
        feats[iid.rsplit(":", 1)[0]].append(r)

    def stratum(rs):
        if not all(r["passed"] for r in rs):
            return "fail"
        return "strong" if all(r["kill_complete"] for r in rs) else "weak"

    rng = random.Random(a.seed)
    chosen = []
    for proj, n in (("python-docx", a.n_docx), ("algorand-sdk", a.n_algo)):
        by = collections.defaultdict(list)
        for f, rs in sorted(feats.items()):
            if f.startswith(proj + "/") and f not in PILOT:
                by[stratum(rs)].append(f)
        quota = {s: n // 3 for s in ("fail", "weak", "strong")}
        for s in ("fail", "weak", "strong")[: n % 3]:
            quota[s] += 1
        # Tầng thiếu feature -> dồn phần thiếu sang tầng khác
        short = 0
        for s in ("fail", "weak", "strong"):
            if len(by[s]) < quota[s]:
                short += quota[s] - len(by[s]); quota[s] = len(by[s])
        for s in ("fail", "weak", "strong"):
            extra = min(short, len(by[s]) - quota[s]); quota[s] += extra; short -= extra
        for s in ("fail", "weak", "strong"):
            pool = by[s][:]
            rng.shuffle(pool)
            pool.sort(key=lambda f: len(feats[f]) < 2)  # ổn định: feature >= 2 instance lên trước
            chosen += [(proj, s, f) for f in pool[: quota[s]]]
    os.makedirs(a.out, exist_ok=True)
    ids = set()
    with open(f"{a.out}/features.tsv", "w") as o:
        o.write("feature\tproject\tn_instances\tstratum\tname\n")
        for proj, s, f in chosen:
            o.write(f"{f}\t{proj}\t{len(feats[f])}\t{s}\t{os.path.basename(f)[:-8]}\n")
            ids |= {r["instance_id"] for r in feats[f]}
    n = 0
    with open(f"{a.out}/A.tasks.jsonl", "w") as o:
        for tf in sorted(glob.glob(f"{E1}/inputs/chunks/*.A.tasks.jsonl")):
            for l in open(tf):
                if json.loads(l)["instance_id"] in ids:
                    o.write(l); n += 1
    print(f"{len(chosen)} feature(s), {n} instance(s) -> {a.out}")
    for proj, s, f in chosen:
        print(f"  {s:6s} {len(feats[f])}  {f}")


if __name__ == "__main__":
    main()
