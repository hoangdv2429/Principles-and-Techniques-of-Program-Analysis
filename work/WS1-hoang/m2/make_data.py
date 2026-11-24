"""Sinh gen/data.tex cho slide M2 của Hoàng (mở đầu, E1, kết luận).

Mọi con số trên mo_dau.tex và ket_luan.tex lấy từ file này sinh ra. Không gõ số tay vào .tex.

Nguồn:
- E1: đếm lại từ results/E1{,r2}/runs/*/*/th/instances.jsonl; khoảng tin cậy (cluster bootstrap)
  chạy lại bằng tools/e1/repeats.py ra file tạm, rồi kiểm điểm ước lượng khớp với số tự đếm.
- E1+: đếm từ instances.jsonl của E1, E1r2 (nhánh A) và Aplus2, Aplus2r2, trên cùng các instance A+.
  Cách đếm giống work/WS7-duy/aplus_vs_noise.md, Bảng 1.
- E2: chạy lại work/WS2-hien/e2_analysis.py (lệnh bước 7 của giao thức) ra file tạm, đọc bảng
  "Phân tích chính". Loại mutant đếm từ cùng file đó.
- DevBench: số repo = số file work/WS4-hao/intake/*.md.

Dùng (từ thư mục này hoặc bất kỳ đâu): python3 -B make_data.py
"""
import glob
import json
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / "gen" / "data.tex"
PROJECTS = ["algorand-sdk", "python-docx"]


def read_runs(pattern):
    """{(nhánh, instance_id): bản ghi} từ các instances.jsonl khớp pattern (tên run E1-<nhánh>-...)."""
    recs = {}
    for f in sorted(glob.glob(str(ROOT / pattern))):
        run = Path(f).parts[-4]
        branch = run.split("-")[1]
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            key = (branch, r["instance_id"])
            assert key not in recs, f"trùng {key} trong {f}"
            recs[key] = r
    return recs


def num(x, nd=1):
    """Số kiểu Việt Nam: dấu phẩy thập phân."""
    return f"{x:.{nd}f}".replace(".", ",")


def pp(x, nd=1, sign=True):
    v = f"{100 * x:+.{nd}f}" if sign else f"{100 * x:.{nd}f}"
    return v.replace(".", ",")


def macro(out, name, value):
    assert re.fullmatch(r"[A-Za-z]+", name), name
    out.append(f"\\newcommand{{\\{name}}}{{{value}}}")


# ---------------------------------------------------------------- E1
def e1(out):
    r1 = read_runs("results/E1/runs/*/*/th/instances.jsonl")
    r2 = read_runs("results/E1r2/runs/*/*/th/instances.jsonl")
    ids = sorted({i for (b, i) in r1 if b == "A"})
    for b in "AB":
        assert sorted(i for (bb, i) in r1 if bb == b) == ids
        assert sorted(i for (bb, i) in r2 if bb == b) == ids
    n = len(ids)
    feats = {i.rsplit(":", 1)[0] for i in ids}
    macro(out, "eOneN", n)
    macro(out, "eOneFeat", len(feats))
    for p in PROJECTS:
        macro(out, "eOneN" + p.split("-")[0].capitalize(), sum(i.startswith(p + "/") for i in ids))

    # Tự đếm: mỗi instance lấy trung bình 2 lượt, rồi trung bình trên n instance.
    mine = {}
    for metric, field in [("Pass@1", "passed"), ("KillComplete@1", "kill_complete")]:
        for b in "AB":
            mine[metric, b] = sum((r1[b, i][field] + r2[b, i][field]) / 2 for i in ids) / n

    with tempfile.TemporaryDirectory() as td:
        js = Path(td) / "rep.json"
        subprocess.run([sys.executable, "-B", str(ROOT / "tools/e1/repeats.py"), str(js)],
                       cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
        rep = json.loads(js.read_text(encoding="utf-8"))
    assert rep["n"] == n
    g = rep["pooled"]["Gộp"]
    for (metric, b), v in mine.items():
        assert abs(g[metric][b] - v) < 1e-12, (metric, b, g[metric][b], v)

    for metric, tag in [("Pass@1", "Pass"), ("KillComplete@1", "Kc")]:
        d = g[metric]
        macro(out, f"eOne{tag}A", pp(d["A"], sign=False))
        macro(out, f"eOne{tag}B", pp(d["B"], sign=False))
        macro(out, f"eOne{tag}Diff", pp(d["diff"]))
        macro(out, f"eOne{tag}Lo", pp(d["ci"][0]))
        macro(out, f"eOne{tag}Hi", pp(d["ci"][1]))
        for p in PROJECTS:
            dp = rep["pooled"][p][metric]
            t = p.split("-")[0].capitalize()
            macro(out, f"eOne{tag}Diff{t}", pp(dp["diff"]))
            macro(out, f"eOne{tag}Lo{t}", pp(dp["ci"][0]))
            macro(out, f"eOne{tag}Hi{t}", pp(dp["ci"][1]))

    # KC trong các test đã chạy đạt, gộp 2 lượt (mô tả; cùng ý với RQ3 trong results/E1/RESULTS.md).
    for b in "AB":
        npass = nkc = 0
        for rr in (r1, r2):
            for i in ids:
                r = rr[b, i]
                assert not (r["kill_complete"] and not r["passed"]), (b, i)
                npass += int(r["passed"])
                nkc += int(r["kill_complete"])
        macro(out, f"eOneKcGivenPass{b}", pp(nkc / npass, sign=False))
        macro(out, f"eOneNPass{b}", npass)
    return r1, r2


# ---------------------------------------------------------------- E1+
def e1plus(out, r1, r2):
    p1 = read_runs("results/Aplus2/runs/Aplus2-*/*/th/instances.jsonl")
    p2 = read_runs("results/Aplus2r2/runs/Aplus2r2-*/*/th/instances.jsonl")
    # Tên run Aplus2-<project>: phần sau "Aplus2-" không phải nhánh, nên lấy theo instance_id.
    ids1 = sorted(i for (_, i) in p1)
    ids2 = sorted(i for (_, i) in p2)
    assert ids1 == ids2, "hai lượt A+ khác tập instance"
    ids = ids1
    n = len(ids)
    macro(out, "ePlusN", n)
    macro(out, "ePlusFeat", len({i.rsplit(":", 1)[0] for i in ids}))
    p1 = {i: r for (_, i), r in p1.items()}
    p2 = {i: r for (_, i), r in p2.items()}
    runs = {"AOne": {i: r1["A", i] for i in ids}, "ATwo": {i: r2["A", i] for i in ids},
            "POne": p1, "PTwo": p2}
    for tag, field in [("Pass", "passed"), ("Kc", "kill_complete")]:
        for rk, rr in runs.items():
            macro(out, f"ePlus{tag}{rk}", sum(int(rr[i][field]) for i in ids))

    # Ngưỡng phát hiện với n instance: số cặp lệch cùng một chiều ít nhất để kiểm định dấu
    # hai phía đạt p < 0,05 (k/0: p = 2 * 0,5^k). Cùng cách nói với aplus_vs_noise.md, mục "Cỡ mẫu".
    k = 1
    while 2 * 0.5 ** k >= 0.05:
        k += 1
    macro(out, "ePlusMinDisc", k)
    macro(out, "ePlusMinDiscPct", round(100 * k / n))


# ---------------------------------------------------------------- E2
def e2(out):
    with tempfile.TemporaryDirectory() as td:
        md = Path(td) / "e2.md"
        subprocess.run([sys.executable, "-B", str(ROOT / "work/WS2-hien/e2_analysis.py"), "run",
                        "--treat", "results/E2", "--treat-prefix", "E2-",
                        "--ctrl", "results/E2ctrl", "--ctrl-prefix", "E2ctrl-",
                        "--labels", "work/WS2-hien/e2_labels_final.csv", "--out", str(md)],
                       cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
        text = md.read_text(encoding="utf-8")

    # Chỉ đọc bảng đầu tiên: "Phân tích chính: 30 cặp, luật mặc định".
    main = text.split("**Phân tích chính", 1)[1].split("\n**", 1)[0]
    cell = r"(\d+)/(\d+) = [\d.]+% \[KTC 95%: ([\d.]+); ([\d.]+)\]"
    rows = {}
    for label, key in [("(b) chép lỗi — CHÍNH", "Chep"), ("(a) trượt trên code đúng", "Truot"),
                       ("diệt lỗi đã cài (mẫu số n)", "Diet"), ("KillComplete", "Kc")]:
        m = re.search(r"^\| " + re.escape(label) + r" \| " + cell + r" \| " + cell
                      + r" \| (\d+) / (\d+) / (\d+) / (\d+) \| ([^|]+) \|", main, re.M)
        assert m, label
        rows[key] = m.groups()
    n = int(rows["Chep"][1])
    macro(out, "eTwoN", n)
    for key, g in rows.items():
        macro(out, f"eTwo{key}T", g[0])          # lượt có lỗi
        macro(out, f"eTwo{key}C", g[4])          # lượt đối chứng
        assert int(g[1]) == n and int(g[5]) == n
        macro(out, f"eTwo{key}Disc", int(g[9]) + int(g[10]))  # số cặp lệch
    macro(out, "eTwoChepHi", num(float(rows["Chep"][3])))
    macro(out, "eTwoDietP", num(float(rows["Diet"][12]), 3))

    # Loại mutant: bảng tổng theo loại (dòng "| ReturnValue | 16 | ...").
    m = re.search(r"^\| ReturnValue \| (\d+) \|", text, re.M)
    assert m
    macro(out, "eTwoReturnValue", m.group(1))
    # Số instance theo project: cộng các dòng của bảng thăm dò "loại mutant × project".
    total = 0
    for p in PROJECTS:
        k = sum(int(x) for x in re.findall(r"^\| [^|]+ \| " + p + r" \| (\d+) \|", text, re.M))
        macro(out, "eTwoN" + p.split("-")[0].capitalize(), k)
        total += k
    assert total == n, (total, n)


def devbench(out):
    macro(out, "devRepo", len(glob.glob(str(ROOT / "work/WS4-hao/intake/*.md"))))


def main():
    out = ["% Sinh bởi make_data.py. Không sửa tay."]
    r1, r2 = e1(out)
    e1plus(out, r1, r2)
    e2(out)
    devbench(out)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[1:]))


if __name__ == "__main__":
    main()
