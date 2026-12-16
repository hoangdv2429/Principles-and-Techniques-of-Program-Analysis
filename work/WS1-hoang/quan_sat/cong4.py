"""Cổng 4: chấm mutation chọn lọc (k mutant/instance) và báo mutant sống theo vùng code. Ghi trước: README, commit c2f4451.

  python3 -B work/WS1-hoang/quan_sat/cong4.py catalog   (chỉ máy chính: chép danh mục mutant từ manifest của benchmark)
  python3 -B work/WS1-hoang/quan_sat/cong4.py           ghi cong4.md
"""
import glob, json, random, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
W = "work/WS1-hoang"
GROUPS = {
    "E1": ["results/E1/runs/*/*/th", "results/E1r2/runs/*/*/th"],
    "A+": ["results/Aplus/runs/*/*/th", "results/Aplus2/runs/*/*/th", "results/Aplus2r2/runs/*/*/th"],
    "y-kien-1-2": [f"{W}/y-kien-1-2/runs/*/*/th"],
    "y1-mo-rong": [f"{W}/y1-mo-rong/runs/*/*/th"],
}
KS = (3, 5, 10, 20)
REPS, SEED = 200, 20261203


def runs():
    for g, ps in GROUPS.items():
        for p in ps:
            for d in sorted(glob.glob(str(ROOT / p))):
                d = Path(d)
                mut = defaultdict(dict)
                for f in sorted(glob.glob(str(d / "mutation/w*.jsonl"))):
                    for l in open(f):
                        try:
                            r = json.loads(l)
                        except ValueError:
                            continue
                        mut[r["instance_id"]][r["mutant_id"]] = r.get("outcome")
                for l in open(d / "instances.jsonl"):
                    r = json.loads(l)
                    if r.get("outcome") == "pass" and mut.get(r["instance_id"]):
                        yield g, d.parent.name, r, mut[r["instance_id"]]


def catalog():
    import subprocess
    ids = {m for *_, ms in runs() for m in ms}
    out = {}
    for proj in ("python-docx", "algorand-sdk"):
        raw = subprocess.run(["zstd", "-dc", str(Path.home() / f".req2test/kits/{proj}/1.1/mutation/manifest.json.zst")],
                             check=True, capture_output=True, text=True).stdout
        for m in json.loads(raw)["mutants"]:
            if m["id"] in ids:
                out[m["id"]] = dict(project=proj, file=m.get("file"), line=m.get("start_line"), operator=m.get("operator"))
    json.dump(out, open(HERE / "runs/mutant_catalog.json", "w"), indent=0, sort_keys=True)
    print(len(out), "/", len(ids), "mutant")


def main():
    cat = json.load(open(HERE / "runs/mutant_catalog.json"))
    rng = random.Random(SEED)
    R = list(runs())
    L = ["# Cổng 4: chấm mutation chọn lọc", "", "Sinh bởi `cong4.py`. Cách đo ghi trước ở README (commit c2f4451). Chỉ mô tả.", "",
         f"Lượt đạt trên code đúng có bản ghi mutation: {len(R)}. Mỗi ô: độ nhạy (tỷ lệ lượt không KillComplete bị cảnh báo, "
         f"trung bình {REPS} lần rút) / chi phí (số mutant chạy so với chạy hết).", ""]
    hdr = "| Nhóm | Project | Lượt đạt | không KillComplete | " + " | ".join(f"k = {k}" for k in KS) + " |"
    L += [hdr, "|---" * (4 + len(KS)) + "|"]
    keys = sorted({(g, r["instance_id"].split("/")[0]) for g, _, r, _ in R}) + [("**Tổng**", "")]
    for g, proj in keys:
        sel = [x for x in R if (g == "**Tổng**" or x[0] == g) and (not proj or x[2]["instance_id"].startswith(proj))]
        bad = [x for x in sel if any(o == "passed" for o in x[3].values())]
        full = sum(len(x[3]) for x in sel)
        cells = []
        for k in KS:
            hit = 0
            for _ in range(REPS):
                for x in bad:
                    ms = list(x[3].items())
                    s = ms if len(ms) <= k else rng.sample(ms, k)
                    hit += any(o == "passed" for _, o in s)
            cost = sum(min(k, len(x[3])) for x in sel)
            cells.append(f"{100 * hit / (REPS * len(bad)):.0f}% / {100 * cost / full:.0f}%" if bad else "- / -")
        L.append(f"| {g} | {proj} | {len(sel)} | {len(bad)} | " + " | ".join(cells) + " |")
    L += ["", "## Mutant sống theo vùng code (chạy hết, mọi lượt đạt)", ""]
    for proj in ("python-docx", "algorand-sdk"):
        sv = [cat.get(m, {}) for g, _, r, ms in R if r["instance_id"].startswith(proj) for m, o in ms.items() if o == "passed"]
        tot = sum(1 for g, _, r, ms in R if r["instance_id"].startswith(proj) for _ in ms)
        L += [f"### {proj}: {len(sv)} lượt mutant sống / {tot} lượt mutant chạy", "", "| File | mutant sống |", "|---|---|"]
        L += [f"| `{f}` | {n} |" for f, n in Counter(x.get("file") for x in sv).most_common(10)]
        L += ["", "| Loại phép biến đổi | mutant sống |", "|---|---|"]
        L += [f"| {o} | {n} |" for o, n in Counter(x.get("operator") for x in sv).most_common(10)]
        L.append("")
    (HERE / "cong4.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:20]))


if __name__ == "__main__":
    catalog() if sys.argv[1:] == ["catalog"] else main()
