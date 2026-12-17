"""Hình 1 dùng chung cho bài báo (tiếng Anh), trang Tóm tắt của báo cáo và slide (tiếng Việt).

Đọc số từ dữ liệu gốc, không gõ tay:
  - phần (a): results/E1/runs/*-A-*/*/th/instances.jsonl (lượt 1, nhánh A: chỉ thấy kịch bản);
              work/WS2-hien/fail_causes.csv (nguyên nhân trượt của đúng các lượt đó);
  - phần (b): work/WS6-viet/xac_nhan/analyze_final.py (lượt xác nhận, 38 cặp), chạy lại rồi đọc JSON.
Ghi: hinh1.json (số), hinh1_en.tikz, hinh1_vi.tikz; với --pdf thì dựng thêm hinh1_en.pdf, hinh1_vi.pdf và .png.

  python3 -I -B work/WS1-hoang/hinh1/hinh1.py            # ghi json và tikz
  python3 -I -B work/WS1-hoang/hinh1/hinh1.py --check    # so với bản đã commit, không ghi (mã 1 nếu khác)
  python3 -I -B work/WS1-hoang/hinh1/hinh1.py --pdf      # cần xelatex; .png cần thêm pymupdf
"""
import csv
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def so_lieu():
    d = {}
    for f in sorted((ROOT / "results/E1/runs").glob("E1-A-*/*/th/instances.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            x = json.loads(line)
            assert x["instance_id"] not in d, x["instance_id"]
            d[x["instance_id"]] = x
    trot = {k for k, x in d.items() if not x["passed"]}
    with open(ROOT / "work/WS2-hien/fail_causes.csv", encoding="utf-8-sig", newline="") as fh:
        nhan = {r["instance_id"]: r["nhan"] for r in csv.DictReader(fh)
                if (r["thi_nghiem"], r["luot"], r["nhanh"]) == ("E1", "1", "A")}
    assert set(nhan) == trot, "fail_causes.csv không khớp các lượt trượt"
    ra = subprocess.run([sys.executable, "-I", "-B", "analyze_final.py"], cwd=ROOT / "work/WS6-viet/xac_nhan",
                        capture_output=True, text=True, check=True).stdout
    b = json.loads(ra)
    c, g = b["arms"]["control"], b["arms"]["gates"]
    chi = b["model_cost_observed"]
    tok_c = sum(v["total_tokens"] for k, v in chi.items() if k.startswith("control") and "total_tokens" in v)
    tok_g = sum(v["total_tokens"] for k, v in chi.items() if k.startswith("gates") and "total_tokens" in v)
    return {
        "a": {"n": len(d), "dat": sum(bool(x["passed"]) for x in d.values()),
              "kc": sum(bool(x["kill_complete"]) for x in d.values()),
              "trot_goi_sai": sum(v == "goi_sai_api" for v in nhan.values()), "trot": len(trot),
              "sot": sum(bool(x["passed"]) and not x["kill_complete"] for x in d.values())},
        "b": {"n": b["n"], "dat": [c["pass"], g["pass"]], "kc": [c["KC_outside"], g["KC_outside"]], "p": b["p"],
              "token_them_pct": round(100 * (tok_g / tok_c - 1))},
    }


CHU = {
    "en": {
        "c1": r"Agent writes\\a test", "c2": r"Test passes\\on correct code", "c3": r"Test catches every\\reference fault",
        "ta": r"\textbf{(a) The problem.} %(n)s scenarios, one attempt, no checks",
        "tb": r"\textbf{(b) With two gates.} %(n)s unseen scenarios",
        "l1": r"%(x)s fail:\\%(why)s", "why": r"wrong API or\\framework call", "l2": r"%(x)s pass but\\miss a fault",
        "g2": r"\textbf{Gate 2}\\run on\\correct code", "g4": r"\textbf{Gate 4}\\run on 10\\seeded faults",
        "sua": "result goes back to the agent, which repairs the test",
        "ks": "no gates", "co": "with gates", "tok": r"cost: about %(t)s\%% more\\generation tokens",
    },
    "vi": {
        "c1": r"Agent viết\\một test", "c2": r"Test chạy đạt\\trên code đúng", "c3": r"Test bắt được\\mọi lỗi cần bắt",
        "ta": r"\textbf{(a) Vấn đề.} %(n)s kịch bản, viết một lần, không kiểm",
        "tb": r"\textbf{(b) Thêm hai cổng.} %(n)s kịch bản chưa dùng",
        "l1": r"%(x)s trượt:\\%(why)s", "why": r"gọi sai API\\hoặc framework", "l2": r"%(x)s đạt nhưng\\sót lỗi",
        "g2": r"\textbf{Cổng 2}\\chạy trên\\code đúng", "g4": r"\textbf{Cổng 4}\\chạy trên\\10 lỗi cài",
        "sua": "kết quả trả về cho agent để sửa test",
        "ks": "không cổng", "co": "có cổng", "tok": r"cái giá: thêm khoảng\\%(t)s\%% token sinh test",
    },
}


def tikz(D, nn):
    t, a, b = CHU[nn], D["a"], D["b"]
    assert a["trot_goi_sai"] == a["trot"], "không còn đúng là mọi lượt trượt đều gọi sai API"
    X, W = (1.5, 7.75, 14.0), 2.6           # tâm ba cột, bề rộng cột (cm)
    HA, HB = 2.3 / a["n"], 2.0 / b["n"]      # chiều cao trên một test
    YA, YB = 3.8, 0.0                       # chân của hai phần
    L = ["% Sinh bởi work/WS1-hoang/hinh1/hinh1.py, không sửa tay. Cần tikz với thư viện arrows.meta."]
    for ten, ma in (("hmuc", "1F2A30"), ("hxanh", "1B4D3E"), ("hbac", "EAF2EE"), ("hcam", "B45F06"), ("hxam", "9AA7B1"),
                    ("hchu", "4A5A66")):
        L.append(r"\definecolor{%s}{HTML}{%s}" % (ten, ma))
    # Cỡ chữ cố định (không dùng \\small, \\footnotesize) để hình không đổi theo cỡ chữ của tài liệu chứa nó.
    L += [r"\begingroup\linespread{1}%", r"\def\nho{\fontsize{8}{9.5}\selectfont}%",
          r"\def\vua{\fontsize{9}{11}\selectfont}%", r"\def\lon{\fontsize{10}{12}\selectfont\bfseries}%"]
    L += [r"\begin{tikzpicture}[x=1cm,y=1cm,color=hmuc,font=\vua,",
          r"  dau/.style={draw=hxanh,fill=hbac,rounded corners=3pt,line width=0.8pt,align=center,minimum width=3.3cm,"
          r"minimum height=1.05cm},",
          r"  cong/.style={draw=hxanh,fill=hxanh,text=white,rounded corners=3pt,align=center,minimum width=2.1cm,"
          r"inner sep=3pt,font=\nho},",
          r"  mat/.style={text=hcam,align=center,font=\nho},",
          r"  di/.style={-{Stealth[length=2.2mm]},line width=0.9pt,draw=hmuc},",
          r"  ve/.style={-{Stealth[length=2mm]},dashed,line width=0.8pt,draw=hxanh}]"]
    yd = 7.75
    for i, x in enumerate(X):
        L.append(r"\node[dau] (c%d) at (%.2f,%.2f) {%s};" % (i + 1, x, yd, t["c%d" % (i + 1)]))
    L += [r"\draw[di] (c1) -- (c2);", r"\draw[di] (c2) -- (c3);"]
    # (a)
    L.append(r"\node[anchor=west] at (%.2f,%.2f) {%s};" % (X[0] - W / 2 - 0.35, YA + 2.3 + 0.75, t["ta"] % {"n": a["n"]}))
    for x, v in zip(X, (a["n"], a["dat"], a["kc"])):
        L.append(r"\fill[hxam] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (x - W / 2, YA, x + W / 2, YA + v * HA))
        L.append(r"\node[anchor=south,font=\lon,inner sep=2pt] at (%.2f,%.3f) {%d};" % (x, YA + v * HA, v))
    m1, m2 = (X[0] + X[1]) / 2, (X[1] + X[2]) / 2
    L.append(r"\node[mat] at (%.2f,%.2f) {%s};" % (m1, YA + 1.15, t["l1"] % {"x": a["trot"], "why": t["why"]}))
    L.append(r"\node[mat] at (%.2f,%.2f) {%s};" % (m2, YA + 1.15, t["l2"] % {"x": a["sot"]}))
    L.append(r"\draw[hxam,line width=0.4pt] (%.2f,%.2f) -- (%.2f,%.2f);" % (X[0] - W / 2, YA, X[2] + W / 2, YA))
    # (b)
    L.append(r"\node[anchor=west] at (%.2f,%.2f) {%s};" % (X[0] - W / 2 - 0.35, YB + 2.0 + 0.8, t["tb"] % {"n": b["n"]}))
    w = W / 2 - 0.06
    for x, (k, g) in zip(X, ((b["n"], b["n"]), b["dat"], b["kc"])):
        for x0, v, mau in ((x - W / 2, k, "hxam"), (x + 0.06, g, "hxanh")):
            L.append(r"\fill[%s] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (mau, x0, YB, x0 + w, YB + v * HB))
            L.append(r"\node[anchor=south,font=\lon,inner sep=2pt] at (%.3f,%.3f) {%d};"
                     % (x0 + w / 2, YB + v * HB, v))
            L.append(r"\node[anchor=north,font=\nho,text=hchu,inner sep=3pt,text height=1.7ex,text depth=.5ex] at (%.3f,%.2f) {%s};"
                     % (x0 + w / 2, YB, t["ks"] if mau == "hxam" else t["co"]))
    L.append(r"\draw[hxam,line width=0.4pt] (%.2f,%.2f) -- (%.2f,%.2f);" % (X[0] - W / 2, YB, X[2] + W / 2, YB))
    L.append(r"\node[cong] (g2) at (%.2f,%.2f) {%s};" % (m1, YB + 1.05, t["g2"]))
    L.append(r"\node[cong] (g4) at (%.2f,%.2f) {%s};" % (m2, YB + 1.05, t["g4"]))
    yl = YB - 0.95
    L.append(r"\draw[ve] (g4.south) -- (%.2f,%.2f) -- (%.2f,%.2f) -- (%.2f,%.2f);" % (m2, yl, X[0], yl, X[0], YB - 0.5))
    L.append(r"\draw[dashed,line width=0.8pt,draw=hxanh] (g2.south) -- (%.2f,%.2f);" % (m1, yl))
    L.append(r"\node[anchor=north,font=\nho,text=hxanh] at (%.2f,%.2f) {%s};" % ((X[0] + m2) / 2, yl, t["sua"]))
    L.append(r"\node[mat] at (%.2f,%.2f) {%s};" % (X[2], yl - 0.12, t["tok"] % {"t": b["token_them_pct"]}))
    L.append(r"\end{tikzpicture}\endgroup%")
    return "\n".join(L) + "\n"


DOC = r"""\documentclass[border=4pt]{standalone}
\usepackage{fontspec}
\setmainfont{texgyretermes}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]
\usepackage{tikz}
\usetikzlibrary{arrows.meta}
\begin{document}
\input{hinh}
\end{document}
"""


def dung_pdf(nn, noi_dung):
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / "hinh.tex").write_text(noi_dung, encoding="utf-8")
        (td / "m.tex").write_text(DOC, encoding="utf-8")
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "m.tex"], cwd=td,
                           capture_output=True, text=True)
        if r.returncode:
            sys.exit(r.stdout[-1500:])
        (HERE / f"hinh1_{nn}.pdf").write_bytes((td / "m.pdf").read_bytes())
    try:
        import pymupdf
    except ImportError:
        print("không có pymupdf, bỏ qua .png")
        return
    pymupdf.open(HERE / f"hinh1_{nn}.pdf")[0].get_pixmap(dpi=220).save(HERE / f"hinh1_{nn}.png")


def main():
    D = so_lieu()
    ra = {"hinh1.json": json.dumps(D, ensure_ascii=False, indent=1) + "\n"}
    ra.update({f"hinh1_{nn}.tikz": tikz(D, nn) for nn in CHU})
    if "--check" in sys.argv:
        khac = [f for f, s in ra.items() if not (HERE / f).exists() or (HERE / f).read_text(encoding="utf-8") != s]
        print("khác bản đã commit: " + ", ".join(khac) if khac else "Hình 1: số và hình khớp dữ liệu gốc.")
        sys.exit(1 if khac else 0)
    for f, s in ra.items():
        (HERE / f).write_text(s, encoding="utf-8")
    if "--pdf" in sys.argv:
        for nn in CHU:
            dung_pdf(nn, ra[f"hinh1_{nn}.tikz"])
    print(json.dumps(D, ensure_ascii=False))


if __name__ == "__main__":
    main()
