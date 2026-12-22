"""Số cho chương 8 (kết luận, mỗi RQ một câu trả lời có số). Quy tắc 10: mọi số trong ch8.md ra từ script này.

Tính trực tiếp từ dữ liệu gốc trong repo (chỉ đọc):
  - E1, E1r2: results/E1*/runs/E1-<nhánh>-<project>-cNN/<project>/th/instances.jsonl
  - A+ pilot, mẫu vừa, lượt 2: results/Aplus*/runs/*/*/th/instances.jsonl
  - Nhãn nguyên nhân lượt trượt: work/WS2-hien/fail_causes.csv (Hiền phân loại, Thuỳ Anh rà soát)
  - BG-09: chạy lại work/WS6-viet/xac_nhan/analyze_final.py (của Việt, chỉ in JSON); token từ model_cost_observed.csv
  - Hai lần sinh (#102): work/WS1-hoang/bg09-best2/ket_qua.json, kiểm bằng tinh.py --check
  - BG-10 (#113): work/WS1-hoang/bg10/phieu_p1.md; CLI v0.3 (#111): work/WS6-viet/gates_offline/replay_result/summary.json
  - UTQ-01 đo lại trên 109 ca (#166): work/WS3-thuyanh/utq01/paths_109/ket_qua.md (chay_luat.py của Thuỳ Anh sinh)
  - CLI do P1 chạy lại (tin 3, d9d6dcc): work/WS6-viet/gates_offline/replay_p1/summary.json
Chạy lại script của chính Hoàng (y1-mo-rong/tinh.py, tinh_m2.py; y-kien-1-2/tinh_y_kien_2.py) trong bản sao
tạm, rồi đọc file kết quả các script đó sinh ra; không ghi vào thư mục gốc.

  python3 -I -B work/WS1-hoang/bao_cao/ch8_so.py           # in bảng số
  python3 -I -B work/WS1-hoang/bao_cao/ch8_so.py --check   # kiểm mọi số trích trong ch8.md có trong bảng số
"""
import collections
import csv
import glob
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SEED, NBOOT = 20261118, 10000  # giao thức E1 (PLAN.md mục 5, tools/e1/analyze.py)


def rows(pattern):
    for f in sorted(glob.glob(str(ROOT / pattern))):
        for line in open(f, encoding="utf-8"):
            if line.strip():
                yield Path(f), json.loads(line)


def vn(x, d=1):
    return f"{x:.{d}f}".replace(".", ",")


def pct(k, n):
    return vn(100 * k / n) + "%"


def sgn(x):
    return ("+" if x >= 0 else "−") + vn(abs(x))


def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def pfmt(p):
    return "< 0,001" if p < 0.001 else "= " + vn(p, 3)


def auc(pos, neg):
    w = sum((p > q) + 0.5 * (p == q) for p in pos for q in neg)
    return w / (len(pos) * len(neg))


# ---------- E1: A (che code) so với B (thấy code), hai lượt ----------
def load_e1():
    d = {}
    for run, exp in ((1, "E1"), (2, "E1r2")):
        for f, r in rows(f"results/{exp}/runs/{exp}-*-*-c*/*/th/instances.jsonl"):
            arm = re.match(rf"{exp}-(A|B)-", f.parts[-4]).group(1)
            d.setdefault((run, arm), {})[r["instance_id"]] = r
    return d


def boot_ci(diff, rng):
    """Cluster bootstrap: cụm = file feature, phân tầng theo project (như analyze.py)."""
    strata = collections.defaultdict(lambda: collections.defaultdict(list))
    for iid, v in diff.items():
        strata[iid.split("/")[0]][iid.rsplit(":", 1)[0]].append(v)
    strata = {p: [cl[k] for k in sorted(cl)] for p, cl in sorted(strata.items())}
    out = []
    for _ in range(NBOOT):
        s = []
        for cls in strata.values():
            for _ in range(len(cls)):
                s += rng.choice(cls)
        out.append(sum(s) / len(s))
    out.sort()
    return out[int(0.025 * NBOOT)], out[int(0.975 * NBOOT) - 1]


def rq2_e1(d):
    ids = sorted(d[(1, "A")])
    for k in d:
        assert sorted(d[k]) == ids, k
    out = {"n": len(ids), "feat": len({i.rsplit(":", 1)[0] for i in ids})}
    rng = random.Random(SEED)
    for name, key in (("Pass", "passed"), ("KC", "kill_complete")):
        for run in (1, 2):
            a = {i: bool(d[(run, "A")][i][key]) for i in ids}
            b = {i: bool(d[(run, "B")][i][key]) for i in ids}
            oa = sum(a[i] and not b[i] for i in ids)
            ob = sum(b[i] and not a[i] for i in ids)
            out[(name, run)] = dict(A=sum(a.values()), B=sum(b.values()), oa=oa, ob=ob, p=mcnemar(oa, ob))
        diff = {i: (sum(bool(d[(r, "B")][i][key]) for r in (1, 2)) - sum(bool(d[(r, "A")][i][key]) for r in (1, 2))) / 2
                for i in ids}
        ma = sum(bool(d[(r, "A")][i][key]) for r in (1, 2) for i in ids) / (2 * len(ids))
        mb = sum(bool(d[(r, "B")][i][key]) for r in (1, 2) for i in ids) / (2 * len(ids))
        lo, hi = boot_ci(diff, rng)
        out[(name, "gop")] = dict(A=ma, B=mb, d=mb - ma, lo=lo, hi=hi)
    return out


# ---------- RQ1: lượt trượt và nguyên nhân ----------
def rq1(d):
    fails = []
    for (run, arm), m in d.items():
        fails += [("E1", run, arm, r) for r in m.values() if not r["passed"]]
    for exp in ("Aplus", "Aplus2"):
        fails += [(exp, 1, "A+", r) for _, r in rows(f"results/{exp}/runs/*/*/th/instances.jsonl") if not r["passed"]]
    with open(ROOT / "work/WS2-hien/fail_causes.csv", encoding="utf-8-sig") as fh:
        lab = list(csv.DictReader(fh))
    return dict(n=len(fails), n_e1=sum(f[0] == "E1" for f in fails), n_ap=sum(f[0] != "E1" for f in fails),
                outcome=collections.Counter(f[3]["outcome"] for f in fails),
                n_lab=len(lab), nhan=collections.Counter(r["nhan"] for r in lab),
                duyet=collections.Counter(r["duyet_boi"] for r in lab))


# ---------- RQ3: trong test đã đạt, Pass và độ phủ dự báo KC ----------
def rq3(d):
    out = {}
    for run in (1, 2):
        rs = [r for arm in "AB" for r in d[(run, arm)].values() if r["passed"]]
        kc = [r["coverage_j"] for r in rs if r["kill_complete"]]
        nk = [r["coverage_j"] for r in rs if not r["kill_complete"]]
        out[run] = dict(n=len(rs), kc=len(kc), auc=auc(kc, nk))
    return out


# ---------- RQ4: A so với A+ trên 45 instance mẫu vừa ----------
def rq4(d):
    ap = {}
    for run, exp in ((1, "Aplus2"), (2, "Aplus2r2")):
        ap[run] = {r["instance_id"]: r for _, r in rows(f"results/{exp}/runs/*/*/th/instances.jsonl")}
    ids = sorted(ap[1])
    assert len(ids) == 45 and sorted(ap[2]) == ids
    out = {"n": len(ids)}
    for name, key in (("Pass", "passed"), ("KC", "kill_complete")):
        for run in (1, 2):
            a = {i: bool(d[(run, "A")][i][key]) for i in ids}
            p = {i: bool(ap[run][i][key]) for i in ids}
            out[(name, run)] = dict(A=sum(a.values()), P=sum(p.values()),
                                   oa=sum(a[i] and not p[i] for i in ids), op=sum(p[i] and not a[i] for i in ids))
    for run in (1, 2):  # coverage J trung bình trên cả 45 instance; lượt trượt không có số, tính 0
        out[("cov", run)] = [sum(x[i]["coverage_j"] or 0 for i in ids) / len(ids) for x in (d[(run, "A")], ap[run])]
    return out


# ---------- RQ4 · lượt xác nhận BG-09, hai lần sinh (#102), BG-10, CLI ----------
def bg09():
    """Số chính BG-09: chạy lại analyze_final.py của Việt (chỉ in JSON, không ghi file), token từ CSV đã commit,
    phân tích hai lần sinh của Hoàng (#102, tinh.py --check), phiếu P1 (#113), bản chạy lại CLI (#111)."""
    xn = ROOT / "work/WS6-viet/xac_nhan"
    r = subprocess.run([sys.executable, "-I", "-B", str(xn / "analyze_final.py")], cwd=ROOT, check=True,
                       capture_output=True, text=True)
    a = json.loads(r.stdout)
    o = {"n": a["n"], "cl": a["clusters"], "cl_act": a["active_clusters"], "d": a["delta"], "p": a["p"],
         "lo": a["ci95"][0], "hi": a["ci95"][1], "tot": a["discordant"].get("1", 0),
         "kem": a["discordant"].get("-1", 0), "bang": a["discordant"].get("0", 0),
         "g2_tinh": a["initial_static_warnings"], "g2_fail": a["initial_G2"]["test_failure"],
         "g4_truoc": a["pre_G4_repair_warnings"], "g4_cuoi": a["arms"]["gates"]["sample_warnings_final"],
         "gate_s": a["machine"]["gates"]["gate_seconds"]}
    for arm in ("control", "gates"):
        x = a["arms"][arm]
        o[arm] = dict(pas=x["pass"], kc=x["KC_outside"])
    tok, miss = collections.Counter(), collections.Counter()
    with open(xn / "model_cost_observed.csv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            tok[row["arm"]] += int(row["total_tokens"])
            miss[row["arm"]] += int(row["missing_token_sessions"])
    o["tok"], o["tok_miss"] = dict(tok), dict(miss)

    b2 = ROOT / "work/WS1-hoang/bg09-best2"
    if not (b2 / "ket_qua.json").exists():
        sys.exit("Thiếu work/WS1-hoang/bg09-best2/ (PR #102): gộp #102 trước khi chạy script này.")
    chk = subprocess.run([sys.executable, "-I", "-B", str(b2 / "tinh.py"), "--check"], cwd=ROOT, check=True,
                         capture_output=True, text=True).stdout
    k = json.loads((b2 / "ket_qua.json").read_text(encoding="utf-8"))
    o["b2"] = dict(k["tong"], tok=k["token"], same=chk.strip() == "khớp", tot_hon=k["G_so_voi"]["B2max"]["tot_hon"])
    assert k["tong"]["C1"] == o["control"]["kc"] and k["tong"]["G"] == o["gates"]["kc"], "#102 lệch BG-09"

    ph = ROOT / "work/WS1-hoang/bg10/phieu_p1.md"
    if not ph.exists():
        sys.exit("Thiếu work/WS1-hoang/bg10/phieu_p1.md (PR #113): gộp #113 trước khi chạy script này.")
    t = ph.read_text(encoding="utf-8")
    o["likert"] = dict(re.findall(r"^\| (L\d) \| [^|]+ \| (\d) \|", t, re.M))
    assert sorted(o["likert"]) == ["L1", "L2", "L3", "L4"], o["likert"]
    o["dong_y"] = "> [x] Tôi đồng ý" in t

    def replay(thu_muc):
        rp = json.loads((ROOT / "work/WS6-viet/gates_offline" / thu_muc / "summary.json").read_text(encoding="utf-8"))
        return dict(n=rp["cohort"], g2=rp["replay"]["G2"], g4=rp["replay"]["G4"], python=rp["python"],
                    khop=rp["replay"] == rp["reference"] and not (rp["g2_mismatch"] or rp["g4_mismatch"]
                                                                  or rp["g4_inconclusive"]))
    kq = (ROOT / "work/WS3-thuyanh/utq01/paths_109/ket_qua.md").read_text(encoding="utf-8")
    o["utq109"] = re.search(r"^- Bắt được: (\d+)/(\d+) ca", kq, re.M).groups()  # dòng đầu: gộp hai feature
    o["cli"] = replay("replay_result")  # Việt chạy (#111)
    o["cli_p1"] = replay("replay_p1")   # P1 chạy theo tin 3 (d9d6dcc, nhật ký work/WS1-hoang/bg10/thu_p1.md)
    return o


# ---------- RQ2: script của Hoàng (y1-mo-rong, y-kien-1-2), chạy trong bản sao tạm ----------
def hoang_scripts():
    with tempfile.TemporaryDirectory() as t0:
        # Bản sao giữ nguyên cấu trúc repo (script tìm gốc repo qua AGENTS.md): mọi thứ là liên kết chỉ đọc,
        # trừ hai thư mục chạy script là bản chép thật, để file kết quả chỉ ghi vào bản sao.
        t0 = Path(t0)
        keep = {Path("work"), Path("work/WS1-hoang")}
        def mirror(rel):
            (t0 / rel).mkdir(parents=True, exist_ok=True)
            for p in (ROOT / rel).iterdir():
                r = rel / p.name
                if r in keep:
                    mirror(r)
                elif r.parent == Path("work/WS1-hoang") and p.name in ("y1-mo-rong", "y-kien-1-2"):
                    shutil.copytree(p, t0 / r, symlinks=True)
                else:
                    (t0 / r).symlink_to(p)
        mirror(Path("."))
        t = t0 / "work/WS1-hoang"
        for cwd, s in (("y1-mo-rong", "tinh.py"), ("y1-mo-rong", "tinh_m2.py"), ("y-kien-1-2", "tinh_y_kien_2.py")):
            subprocess.run([sys.executable, "-I", "-B", s], cwd=t / cwd, check=True, capture_output=True)
        kq = (t / "y1-mo-rong/ket_qua.txt").read_text(encoding="utf-8")
        m2 = (t / "y1-mo-rong/ket_qua_m2.txt").read_text(encoding="utf-8")
        y2 = (t / "y-kien-1-2/ket_qua_y2.txt").read_text(encoding="utf-8")
    # đối chiếu với bản đã commit: chạy lại phải ra đúng file đã có
    same = all((ROOT / "work/WS1-hoang" / p).read_text(encoding="utf-8") == s
               for p, s in (("y1-mo-rong/ket_qua.txt", kq), ("y1-mo-rong/ket_qua_m2.txt", m2),
                            ("y-kien-1-2/ket_qua_y2.txt", y2)))
    g = lambda pat, s: re.search(pat, s).groups()
    o = {}
    o["n"], = g(r"cặp đủ hai nhánh: (\d+)", kq)
    o["m1o"], o["m1p"] = g(r"M1: E2o (\d+)/\d+ · E2p (\d+)/\d+", kq)
    o["d"], o["lo"], o["hi"] = g(r"Hiệu E2p − E2o: ([+-][\d.]+) điểm %, KTC 95% \[([+-][\d.]+); ([+-][\d.]+)\]", kq)
    o["p"], = g(r"p \(hoán dấu theo cụm, hai phía\): ([\d.]+)", kq)
    o["fa_o"], = g(r"E2o: trượt trên code đúng (\d+)/", m2)
    o["fa_p"], = g(r"E2p: trượt trên code đúng (\d+)/", m2)
    o["cl_o"], = g(r"E2o: .*chep_loi (\d+)/", m2)
    o["cl_p"], = g(r"E2p: .*chep_loi (\d+)/", m2)
    o["duyet_m2"], = g(r"duyệt bởi \[([^\]]*)\]", m2)
    o["y2_pass"] = g(r"Pass@1: A ([\d,]+)% · B-norun ([\d,]+)% · B ([\d,]+)%", y2)
    o["y2_kc"] = g(r"KC@1: A ([\d,]+)% · B-norun ([\d,]+)% · B ([\d,]+)%", y2)
    o["y2_dp"] = g(r"Pass@1.*\n.*\n  B − B-norun: ([-\d,]+) điểm, KTC 95% \[([-\d,]+); ([-\d,]+)\]", y2)
    o["y2_dk"] = g(r"KC@1.*\n.*\n  B − B-norun: ([-\d,]+) điểm, KTC 95% \[([-\d,]+); ([-\d,]+)\]", y2)
    o["same"] = same
    return o


def render():
    d = load_e1()
    e1, r1, r3, r4, h, g = rq2_e1(d), rq1(d), rq3(d), rq4(d), hoang_scripts(), bg09()
    L = ["# Bảng số chương 8", "", "Sinh bởi `ch8_so.py`. Không sửa tay.", ""]
    L += ["## RQ1", "",
          f"- Lượt trượt trong phạm vi (E1 hai lượt hai nhánh + A+ pilot + A+ mẫu vừa): {r1['n']} "
          f"(E1 {r1['n_e1']}, A+ {r1['n_ap']}); `outcome`: {dict(r1['outcome'])}",
          f"- `fail_causes.csv`: {r1['n_lab']} dòng; nhãn {dict(r1['nhan'])}; duyệt bởi {dict(r1['duyet'])}",
          f"- Gọi sai API hoặc framework: {r1['nhan']['goi_sai_api']}/{r1['n_lab']}", ""]
    L += ["## RQ2 · E1 (A che code, B thấy code)", "",
          f"{e1['n']} instance, {e1['feat']} file feature; bootstrap {NBOOT} lần, seed {SEED}.", "",
          "| Chỉ số | Lượt | A | B | Chỉ A | Chỉ B | McNemar p |", "|---|---|---|---|---|---|---|"]
    for name in ("Pass", "KC"):
        for run in (1, 2):
            x = e1[(name, run)]
            L.append(f"| {name} | {run} | {x['A']}/{e1['n']} | {x['B']}/{e1['n']} | {x['oa']} | {x['ob']} | {pfmt(x['p'])} |")
    L += ["", "| Chỉ số | A (TB 2 lượt) | B (TB 2 lượt) | B − A | KTC 95% |", "|---|---|---|---|---|"]
    for name in ("Pass", "KC"):
        x = e1[(name, "gop")]
        L.append(f"| {name} | {vn(100 * x['A'])}% | {vn(100 * x['B'])}% | {sgn(100 * x['d'])} điểm | "
                 f"[{sgn(100 * x['lo'])}; {sgn(100 * x['hi'])}] |")
    L += ["", "## RQ2 · y1-mo-rong (E2p so với E2o) và B-norun", "",
          f"- Cặp: {h['n']}; M1 E2o {h['m1o']}/{h['n']} ({pct(int(h['m1o']), int(h['n']))}) · "
          f"E2p {h['m1p']}/{h['n']} ({pct(int(h['m1p']), int(h['n']))})",
          f"- Hiệu: {h['d'].replace('.', ',')} điểm, KTC 95% [{h['lo'].replace('.', ',')}; {h['hi'].replace('.', ',')}], "
          f"p = {h['p'].replace('.', ',')}",
          f"- Trượt trên code đúng (báo động giả): E2o {h['fa_o']}/{h['n']} · E2p {h['fa_p']}/{h['n']}",
          f"- Chép lỗi: E2o {h['cl_o']}/{h['n']} · E2p {h['cl_p']}/{h['n']}; nhãn duyệt bởi {h['duyet_m2']}",
          f"- B-norun (python-docx, 1 lượt): Pass A {h['y2_pass'][0]}% · B-norun {h['y2_pass'][1]}% · B {h['y2_pass'][2]}%; "
          f"B − B-norun +{h['y2_dp'][0]} điểm [{h['y2_dp'][1]}; {h['y2_dp'][2]}]",
          f"- B-norun: KC A {h['y2_kc'][0]}% · B-norun {h['y2_kc'][1]}% · B {h['y2_kc'][2]}%; "
          f"B − B-norun +{h['y2_dk'][0]} điểm [{h['y2_dk'][1]}; {h['y2_dk'][2]}]",
          f"- Chạy lại ra đúng file kết quả đã commit: {'có' if h['same'] else 'KHÔNG'}", ""]
    L += ["## RQ3 · E1, test đã đạt (A và B gộp)", "", "| Lượt | n đạt | KC | P(KC \\| pass) | AUC coverage J |",
          "|---|---|---|---|---|"]
    for run in (1, 2):
        x = r3[run]
        L.append(f"| {run} | {x['n']} | {x['kc']} | {pct(x['kc'], x['n'])} | {vn(x['auc'], 2)} |")
    L += ["", f"## RQ4 · A so với A+ ({r4['n']} instance mẫu vừa)", "",
          "| Chỉ số | Lượt | A | A+ | Chỉ A | Chỉ A+ |", "|---|---|---|---|---|---|"]
    for name in ("Pass", "KC"):
        for run in (1, 2):
            x = r4[(name, run)]
            L.append(f"| {name} | {run} | {x['A']}/{r4['n']} | {x['P']}/{r4['n']} | {x['oa']} | {x['op']} |")
    for run in (1, 2):
        a, p = r4[("cov", run)]
        L.append(f"| Coverage J trung bình (lượt trượt tính 0) | {run} | {vn(a, 2)} | {vn(p, 2)} | | |")
    n, c, gt, b2 = g["n"], g["control"], g["gates"], g["b2"]
    tc, tg = g["tok"]["control"], g["tok"]["gates"]
    L += ["", f"## RQ4 · BG-09 ({n} cặp, chạy lại `work/WS6-viet/xac_nhan/analyze_final.py`)", "",
          "| Chỉ số | Control | Gates |", "|---|---|---|",
          f"| Pass | {c['pas']}/{n} | {gt['pas']}/{n} |",
          f"| KC_ngoài (chính) | {c['kc']}/{n} | {gt['kc']}/{n} |", "",
          f"- Hiệu gates − control: {sgn(100 * g['d'])} điểm; tốt hơn {g['tot']}, kém đi {g['kem']}, không đổi {g['bang']}",
          f"- p (hoán dấu theo cụm, chính xác, {g['cl_act']}/{g['cl']} cụm có chênh) = {vn(g['p'], 4)}; "
          f"KTC 95% [{sgn(100 * g['lo'])}; {sgn(100 * g['hi'])}]",
          f"- Cổng 2 tĩnh ban đầu cảnh báo {g['g2_tinh']}/{n}; chạy trên code đúng trượt {g['g2_fail']}/{n}. "
          f"Cổng 4 cảnh báo {g['g4_truoc']}/{n} trước sửa, {g['g4_cuoi']}/{n} trên bản cuối",
          f"- Token sinh/sửa quan sát: control {tc}, gates {tg} (thiếu token {g['tok_miss'].get('gates', 0)} phiên); "
          f"gates cao hơn {vn(100 * (tg / tc - 1), 0)}%",
          f"- Giây chạy cổng (receipt máy chính): {vn(g['gate_s'], 2)}", "",
          "## RQ4 · Hai lần sinh một lần so với bộ cổng (#102, sau khi xem số)", "",
          f"- KC_ngoài: control {b2['C1']}/{n}; lượt sinh đầu của gates {b2['C2']}/{n}; chọn theo Pass {b2['B2']}/{n}; "
          f"tốt nhất trong hai {b2['B2max']}/{n}; gates {b2['G']}/{n}; gates tốt hơn B2max ở {b2['tot_hon']} cặp",
          f"- Token: hai lần sinh {b2['tok']['hai_lan_sinh']} ({vn(b2['tok']['hai_lan_sinh'] / 1e6)} triệu); "
          f"gates {b2['tok']['gates_tong']} ({vn(b2['tok']['gates_tong'] / 1e6)} triệu)",
          f"- `tinh.py --check` khớp `ket_qua.json`: {'có' if b2['same'] else 'KHÔNG'}", "",
          "## RQ4 · BG-10 (phiếu P1, `work/WS1-hoang/bg10/phieu_p1.md`)", "",
          "- Likert: " + ", ".join(f"{k} = {v}" for k, v in sorted(g["likert"].items())),
          f"- Đồng ý dùng ẩn danh: {'có' if g['dong_y'] else 'KHÔNG'}", "",
          "## 8.4 · Luật UTQ-01 đo lại trên đặc tả sinh lại của hai feature `*_paths` (`paths_109/ket_qua.md`)", "",
          f"- Bắt được: {g['utq109'][0]}/{g['utq109'][1]} ca không kiểm được, trên {g['utq109'][1]} ca", "",
          "## Gói tối thiểu bộ kiểm chứng (CLI v0.3, chạy lại ngoại tuyến, `replay_result/summary.json`)", "",
          f"- Cảnh báo tĩnh cổng 2: {g['cli']['g2']}/{g['cli']['n']}; cảnh báo cổng 4: {g['cli']['g4']}/{g['cli']['n']}; "
          f"khớp số tham chiếu BG-09, không ID lệch: {'có' if g['cli']['khop'] else 'KHÔNG'}", "",
          "## 8.5 · CLI do người của bộ phận (P1) chạy lại (`replay_p1/summary.json`)", "",
          f"- Python {g['cli_p1']['python']}; cảnh báo cổng 2: {g['cli_p1']['g2']}/{g['cli_p1']['n']}; "
          f"cảnh báo cổng 4: {g['cli_p1']['g4']}/{g['cli_p1']['n']}; "
          f"khớp số tham chiếu BG-09, không ID lệch: {'có' if g['cli_p1']['khop'] else 'KHÔNG'}"]
    return "\n".join(L) + "\n"


def main():
    txt = render()
    (HERE / "ch8_so.md").write_text(txt, encoding="utf-8")
    print(txt)
    if "--check" in sys.argv:
        ch8 = (HERE / "ch8.md").read_text(encoding="utf-8")
        ch8 = "\n".join(l for l in ch8.splitlines() if not l.startswith("> **Ghi chú khi ghép"))  # ghi chú bị xoá khi ghép
        nums = set(re.findall(r"(?<![\w/`.-])[+−-]?\d+(?:,\d+)?%?(?:/\d+)?", ch8))
        tab = txt + " 0,05 "  # 0,05: ngưỡng alpha của giao thức
        miss = sorted(n for n in nums if n not in tab and not re.fullmatch(r"\d{1,2}|20\d\d|\d{1,2}/12", n))
        print("Số trong ch8.md không có trong bảng số:", miss or "không")
        sys.exit(1 if miss else 0)


if __name__ == "__main__":
    main()
