#!/usr/bin/env python3
"""WS7 · BG-04: tính lại các số của C1–C4 và bảng ma trận đo (dong_gop.md) từ dữ liệu gốc.

Số của C1 và C4 (A, A+) Duy tự tính từ `instances.jsonl`. Số của C2 (73 lượt trượt, 72/73) và C3 (y1-mo-rong)
đọc từ `fail_causes.csv` và chạy lại script của người làm ra chúng (`context_table.py`, `tinh.py`, `tinh_m2.py`);
phần C3 chạy trong bản sao tạm, không ghi vào thư mục của người khác.

Chạy từ thư mục gốc repo, chỉ cần Python 3:
    python3 -I work/WS7-duy/dong_gop_so.py          # in bảng số, cập nhật phần giữa hai mốc trong dong_gop.md
    python3 -I work/WS7-duy/dong_gop_so.py --check  # kiểm tra dong_gop.md khớp số chạy ra
"""
import csv
import glob
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "dong_gop.md"
BEGIN, END = "<!-- BEGIN dong_gop_so.py -->", "<!-- END dong_gop_so.py -->"
SEED, NBOOT = 20261118, 10000  # như tools/e1/analyze.py (giao thức E1, PLAN.md mục 5)


def rows(pattern):
    for f in sorted(glob.glob(str(ROOT / pattern))):
        for line in open(f, encoding="utf-8"):
            yield Path(f), json.loads(line)


def run_arm(path, exp):
    m = re.match(rf"{exp}-(A|B)-", path.parts[-4])
    return m.group(1)


def mcnemar_exact(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def pct(x, n=1):
    return f"{100 * x:.{n}f}%".replace(".", ",")


def pfmt(p):
    """p theo dấu phẩy; dưới 0,001 ghi '< 0,001' (checklist BG-12)."""
    return "< 0,001" if p < 0.0005 else f"{p:.3f}".replace(".", ",")


def pts(x, n=1):
    return f"{100 * x:+.{n}f}".replace(".", ",")


# ---------------------------------------------------------------- C1
def load_e1():
    data = {}
    for run, exp in ((1, "E1"), (2, "E1r2")):
        for p, d in rows(f"results/{exp}/runs/*/*/th/instances.jsonl"):
            data.setdefault((run, run_arm(p, exp)), {})[d["instance_id"]] = d
    return data


def boot_ci(diff, rng):
    """Cluster bootstrap: cụm = file feature, phân tầng theo project (như tools/e1/analyze.py).
    `rng` dùng chung cho các chỉ số theo thứ tự Pass rồi KC, như analyze.py: mỗi lần gọi đẩy trạng thái rng đi tiếp."""
    groups = defaultdict(lambda: defaultdict(list))
    for i, v in diff.items():
        groups[i.split("/")[0]][i.split(":")[0]].append(v)
    keys = {p: sorted(g) for p, g in groups.items()}
    out = []
    for _ in range(NBOOT):
        s = n = 0
        for p in sorted(keys):
            for _ in keys[p]:
                c = groups[p][rng.choice(keys[p])]
                s += sum(c)
                n += len(c)
        out.append(s / n)
    out.sort()
    return out[int(0.025 * NBOOT)], out[int(0.975 * NBOOT) - 1]


def c1():
    data = load_e1()
    ids = sorted(data[(1, "A")])
    assert len(ids) == 180 and all(sorted(data[k]) == ids for k in data)
    res = {}
    rng = random.Random(SEED)
    for name, key in (("Pass", "passed"), ("KC", "kill_complete")):
        v = {(r, a): {i: int(bool(data[(r, a)][i][key])) for i in ids} for r in (1, 2) for a in "AB"}
        per_run = {}
        for r in (1, 2):
            only_a = sum(1 for i in ids if v[(r, "A")][i] and not v[(r, "B")][i])
            only_b = sum(1 for i in ids if v[(r, "B")][i] and not v[(r, "A")][i])
            per_run[r] = (sum(v[(r, "A")].values()), sum(v[(r, "B")].values()), only_a, only_b,
                          mcnemar_exact(only_a, only_b))
        mean = {a: {i: (v[(1, a)][i] + v[(2, a)][i]) / 2 for i in ids} for a in "AB"}
        pa, pb = sum(mean["A"].values()) / 180, sum(mean["B"].values()) / 180
        lo, hi = boot_ci({i: mean["B"][i] - mean["A"][i] for i in ids}, rng)
        res[name] = dict(per_run=per_run, A=pa, B=pb, d=pb - pa, lo=lo, hi=hi)
    return res


# ---------------------------------------------------------------- C2
def c2():
    fails = Counter()
    for exp, pat in (("E1", "results/E1/runs/*/*/th/instances.jsonl"), ("E1r2", "results/E1r2/runs/*/*/th/instances.jsonl"),
                     ("Aplus", "results/Aplus/runs/*/*/th/instances.jsonl"),
                     ("Aplus2", "results/Aplus2/runs/*/*/th/instances.jsonl")):
        for _, d in rows(pat):
            if d["outcome"] != "pass":
                fails[d["outcome"]] += 1
    cs = list(csv.DictReader(open(ROOT / "work/WS2-hien/fail_causes.csv", encoding="utf-8-sig")))
    lab = Counter(r["nhan"] for r in cs)
    ct = subprocess.run([sys.executable, "-I", "-B", str(ROOT / "work/WS1-hoang/quan_sat/context_table.py")],
                        capture_output=True, text=True, check=True, cwd=ROOT).stdout
    tot = [l for l in ct.splitlines() if l.startswith("| **Tổng**")][0].split("|")
    return dict(fails=fails, labels=lab, n_csv=len(cs),
                ct_runs=int(tot[2]), ct_fail=int(tot[3]), ct_table=int(tot[6]))


# ---------------------------------------------------------------- C3
def c3():
    src = ROOT / "work/WS1-hoang"
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "work/WS1-hoang"
        for d in ("y1-mo-rong", "y-kien-1-2"):
            shutil.copytree(src / d, dst / d, symlinks=True)
        for s in ("tinh.py", "tinh_m2.py"):
            subprocess.run([sys.executable, "-I", "-B", s], cwd=dst / "y1-mo-rong", check=True,
                           capture_output=True, text=True)
        a = (dst / "y1-mo-rong/ket_qua.txt").read_text(encoding="utf-8")
        b = (dst / "y1-mo-rong/ket_qua_m2.txt").read_text(encoding="utf-8")
    g = lambda pat, t: re.search(pat, t)
    m1 = g(r"M1: E2o (\d+)/(\d+) · E2p (\d+)/(\d+)", a)
    ci = g(r"Hiệu E2p − E2o: ([+-][\d.]+) điểm %, KTC 95% \[([+-][\d.]+); ([+-][\d.]+)\]", a)
    pp = g(r"hoán dấu theo cụm, hai phía\): ([\d.]+)", a)
    fo = g(r"E2o: trượt trên code đúng (\d+)/(\d+); chep_loi (\d+)/", b)
    fp = g(r"E2p: trượt trên code đúng (\d+)/(\d+); chep_loi (\d+)/", b)
    return dict(o=int(m1[1]), p=int(m1[3]), n=int(m1[2]), d=ci[1], lo=ci[2], hi=ci[3], pval=pp[1],
                fa_o=int(fo[1]), fa_p=int(fp[1]), copy_o=int(fo[3]), copy_p=int(fp[3]), n_m2=int(fo[2]))


# ---------------------------------------------------------------- C4
def c4():
    data = load_e1()
    aplus = {1: {}, 2: {}}
    for r, exp in ((1, "Aplus2"), (2, "Aplus2r2")):
        for _, d in rows(f"results/{exp}/runs/*/*/th/instances.jsonl"):
            aplus[r][d["instance_id"]] = d
    ids = sorted(aplus[1])
    assert len(ids) == 45 and sorted(aplus[2]) == ids
    out = {}
    for name, key in (("Pass", "passed"), ("KC", "kill_complete")):
        out[name] = {"A1": sum(int(bool(data[(1, "A")][i][key])) for i in ids),
                     "A2": sum(int(bool(data[(2, "A")][i][key])) for i in ids),
                     "P1": sum(int(bool(aplus[1][i][key])) for i in ids),
                     "P2": sum(int(bool(aplus[2][i][key])) for i in ids)}
    # ca UT: đếm theo (feature, test_id), bỏ trùng giữa pilot và mẫu vừa
    seen, files = set(), 0
    for f in sorted(glob.glob(str(ROOT / "results/Aplus*/masterba/*/json/test_ut/DOC-TEST_UT-*.json"))):
        files += 1
        feat = Path(f).parts[-4]
        for it in json.load(open(f, encoding="utf-8"))["content"]["items"]:
            seen.add((feat, it["test_id"]))
    out["ut_cases"], out["ut_files"] = len(seen), files
    chk = subprocess.run([sys.executable, "-I", "-B", str(ROOT / "work/WS7-duy/aplus_vs_noise.py"), "--check"],
                         capture_output=True, text=True, cwd=ROOT)
    out["noise_check"] = chk.returncode == 0
    return out


# ---------------------------------------------------------------- BG-09 (C2, C4)
def bg09():
    """Chạy lại kiem_chung.py của Duy (BG-09, đọc receipt gốc) vào file tạm, lấy số chính."""
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "kiem_chung.json"
        subprocess.run([sys.executable, "-I", "-B", str(ROOT / "work/WS7-duy/bg09/kiem_chung.py"), "--out", str(out)],
                       capture_output=True, text=True, check=True, cwd=ROOT)
        k = json.loads(out.read_text(encoding="utf-8"))
    assert k["label"] == "CHÍNH THỨC" and k["n_complete"] == k["n_target"]
    s, dc = k["summary"], k["diff_counts"]
    return dict(n=k["n_complete"], c_kc=s["control"]["kc_out"], g_kc=s["gates"]["kc_out"],
                c_pass=s["control"]["pass"], g_pass=s["gates"]["pass"],
                better=dc.get("1", 0), same=dc.get("0", 0), worse=dc.get("-1", 0),
                diff=k["diff"], lo=k["ci95"][0], hi=k["ci95"][1], p=k["perm"]["p"],
                nz=k["perm"]["clusters_nonzero"], ncl=k["perm"]["clusters"])


# ---------------------------------------------------------------- render
def render():
    a, b, c, d, e = c1(), c2(), c3(), c4(), bg09()
    L = []
    P, K = a["Pass"], a["KC"]
    L += ["### Số C1 (E1 hai lượt, 180 instance; 80 file feature)", "",
          "| Chỉ số | Lượt | A | B | Chỉ A | Chỉ B | McNemar p |", "|---|---|---|---|---|---|---|"]
    for nm, x in (("Pass", P), ("KC", K)):
        for r in (1, 2):
            pa, pb, oa, ob, p = x["per_run"][r]
            L.append(f"| {nm} | {r} | {pa}/180 | {pb}/180 | {oa} | {ob} | {pfmt(p)} |")
    L += ["", "| Chỉ số | A (TB 2 lượt) | B (TB 2 lượt) | B − A | KTC 95% (cluster bootstrap) |", "|---|---|---|---|---|"]
    for nm, x in (("Pass", P), ("KC", K)):
        L.append(f"| {nm} | {pct(x['A'])} | {pct(x['B'])} | {pts(x['d'])} điểm | [{pts(x['lo'])}; {pts(x['hi'])}] |")
    L += ["", "### Số C2", "",
          f"- Lượt trượt trong phạm vi (E1 hai lượt, A+ pilot, A+ mẫu vừa): {sum(b['fails'].values())}; "
          f"`outcome` = {dict(b['fails'])}.",
          f"- Nhãn nguyên nhân (`fail_causes.csv`, {b['n_csv']} dòng): {dict(b['labels'])}; "
          f"gọi API hoặc framework {b['labels']['goi_sai_api']}/{b['n_csv']}.",
          f"- python-docx: {b['ct_table']}/{b['ct_fail']} lượt trượt do `context.table` "
          f"({pct(b['ct_table'] / b['ct_fail'], 0)}), trên {b['ct_runs']} lượt chạy.",
          "", "### Số C3 (y1-mo-rong, 320 cặp)", "",
          f"- M1 (bắt lỗi cài): E2o {c['o']}/{c['n']} ({pct(c['o'] / c['n'])}), E2p {c['p']}/{c['n']} ({pct(c['p'] / c['n'])}); "
          f"hiệu {c['d'].replace('.', ',')} điểm, KTC 95% [{c['lo'].replace('.', ',')}; {c['hi'].replace('.', ',')}], p hoán dấu theo cụm = {pfmt(float(c['pval']))}.",
          f"- Trượt trên code đúng: E2o {c['fa_o']}/{c['n_m2']}, E2p {c['fa_p']}/{c['n_m2']}; chép lỗi: E2o {c['copy_o']}, E2p {c['copy_p']}.",
          "", "### Số C4 (A+ so với A, 45 instance)", "",
          "| Chỉ số | A lượt 1 | A lượt 2 | A+ lượt 1 | A+ lượt 2 |", "|---|---|---|---|---|"]
    for nm in ("Pass", "KC"):
        x = d[nm]
        L.append(f"| {nm} | {x['A1']}/45 | {x['A2']}/45 | {x['P1']}/45 | {x['P2']}/45 |")
    L += ["", f"- Ca UT trong đặc tả (bỏ trùng theo feature và `test_id`): {d['ut_cases']}, trong {d['ut_files']} file `DOC-TEST_UT-*.json`.",
          f"- `aplus_vs_noise.py --check` {'đạt' if d['noise_check'] else 'KHÔNG đạt'} (các số khác của A+ lấy từ `aplus_vs_noise.md`).",
          "", f"### Số BG-09 (C2, C4; {e['n']} cặp, Duy tính lại bằng `bg09/kiem_chung.py`)", "",
          f"- KC_ngoài: control {e['c_kc']}/{e['n']}, gates {e['g_kc']}/{e['n']}; hiệu {pts(e['diff'])} điểm; "
          f"tốt hơn / không đổi / kém đi: {e['better']} / {e['same']} / {e['worse']}.",
          f"- Hoán dấu theo cụm feature (chính xác, {e['nz']}/{e['ncl']} cụm khác 0): p = {str(e['p']).replace('.', ',')}.",
          f"- KTC 95% (cluster bootstrap trong project, thứ tự cụm theo `heldout.ids`): [{pts(e['lo'])}; {pts(e['hi'])}] điểm. "
          "`ket_qua.md` ghi [+11,11; +36,84] (thứ tự cụm theo tên feature); chênh cận trên giải thích ở `bg09/doi_chieu.md`.",
          f"- Pass: control {e['c_pass']}/{e['n']}, gates {e['g_pass']}/{e['n']}."]
    return "\n".join(L)


def main():
    body = render()
    text = OUT.read_text(encoding="utf-8") if OUT.exists() else f"{BEGIN}\n{END}\n"
    cur = text.split(BEGIN)[1].split(END)[0].strip() if BEGIN in text else None
    if "--check" in sys.argv:
        if cur != body.strip():
            print("KHÔNG khớp: dong_gop.md khác số script chạy ra")
            sys.exit(1)
        print("khớp")
        return
    print(body)
    if OUT.exists() and BEGIN in text:
        OUT.write_text(text.split(BEGIN)[0] + BEGIN + "\n" + body + "\n" + END + text.split(END)[1], encoding="utf-8")


if __name__ == "__main__":
    main()
