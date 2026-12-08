#!/usr/bin/env python3
"""BG-17: đối chiếu KillComplete của nhóm với số theo từng dự án trong bài Req2Test gốc.

Chạy từ thư mục gốc repo (cần pdfplumber):
    python3 work/WS3-thuyanh/doi_chieu_bai_goc.py
Ghi ra work/WS3-thuyanh/doi_chieu_bai_goc.md.

Nguồn:
- Bài gốc: Reference/pdf/04_qi2026req2test.pdf (arXiv 2610.36584), Hình 3 trang 13.
  Bài không in số theo dự án; Hình 3 là hình vector, nên script đọc chiều cao từng cột
  từ toạ độ hình chữ nhật trong PDF (0% = đường đáy, 100% = đường lưới trên cùng của khung
  "Target-hidden"). Kiểm chứng: trung bình không trọng số của 8 dự án phải ra đúng số bài
  in trong văn bản cho Codex/Sol (Pass@1 73,5%, KillComplete@1 31,3%), nếu lệch quá 0,1 điểm thì dừng.
- Nhóm: nhánh A (view TH = Target-hidden) của E1 lượt 1 và E1r2 lượt 2,
  results/E1/runs/E1-A-*, results/E1r2/runs/E1r2-A-*.
Chỉ mô tả, không kiểm định.
"""
import glob
import json
import sys
from collections import defaultdict
from pathlib import Path

import pdfplumber

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PDF = ROOT / "Reference/pdf/04_qi2026req2test.pdf"
OUT = HERE / "doi_chieu_bai_goc.md"

PAGE = 13                       # trang có Hình 3 (đánh số từ 1)
PROJECTS = ["python-docx", "Algorand SDK", "coddy-agent", "Kapua", "e-petitions", "Sylius", "PrestaShop", "CoreShop"]
N_PAPER = [237, 111, 274, 330, 98, 319, 348, 334]   # in dưới Hình 3
SOL_LIGHT = (0.929, 0.816, 0.878)   # Codex/Sol, phần sáng = Pass@1 (màu chú thích hình)
SOL_DARK = (0.8, 0.475, 0.655)      # Codex/Sol, phần đậm = KillComplete@1
PAPER_TEXT = (73.5, 31.3)           # Codex/Sol, Target-hidden, in trong bảng tổng của bài
OURS = {"python-docx": "python-docx", "Algorand SDK": "algorand-sdk"}


def color(r):
    c = r.get("non_stroking_color")
    return tuple(round(x, 3) for x in c) if isinstance(c, (list, tuple)) else c


def paper_bars():
    pg = pdfplumber.open(PDF).pages[PAGE - 1]
    grid = sorted({round(e["top"], 2) for e in pg.edges
                   if e["orientation"] == "h" and e["x1"] - e["x0"] > 200})
    # Khung trên (Target-hidden): đường lưới 100, 75, 50, 25, 0 là 5 đường đầu sau viền khung.
    top = [g for g in grid if 100 < g < 170]
    y100, y0 = top[0], top[-1]
    bars = defaultdict(dict)
    for r in pg.rects:
        if abs(r["bottom"] - y0) < 0.5 and color(r) in (SOL_LIGHT, SOL_DARK):
            bars[round(r["x0"], 1)][color(r)] = (y0 - r["top"]) / (y0 - y100) * 100
    xs = sorted(bars)
    if len(xs) != len(PROJECTS):
        sys.exit(f"DỪNG: tìm thấy {len(xs)} cột Codex/Sol, cần {len(PROJECTS)}.")
    res = {p: (bars[x][SOL_LIGHT], bars[x].get(SOL_DARK, 0.0)) for p, x in zip(PROJECTS, xs)}
    mp = sum(v[0] for v in res.values()) / len(res)
    mk = sum(v[1] for v in res.values()) / len(res)
    if abs(mp - PAPER_TEXT[0]) > 0.1 or abs(mk - PAPER_TEXT[1]) > 0.1:
        sys.exit(f"DỪNG: trung bình đọc từ hình ({mp:.2f}; {mk:.2f}) không khớp số in ({PAPER_TEXT}).")
    return res, mp, mk


def ours():
    out = {}
    for name, pat in [("E1 lượt 1", "E1/runs/E1-A-*"), ("E1r2 lượt 2", "E1r2/runs/E1r2-A-*")]:
        d = defaultdict(lambda: [0, 0, 0])
        for f in glob.glob(str(ROOT / "results" / pat / "*/th/instances.jsonl")):
            for line in open(f, encoding="utf-8"):
                r = json.loads(line)
                p = r["instance_id"].split("/")[0]
                d[p][0] += 1
                d[p][1] += bool(r["passed"])
                d[p][2] += bool(r["kill_complete"])
        out[name] = dict(d)
    return out


def pct(a, b):
    return f"{100 * a / b:.1f}%"


def main():
    paper, mp, mk = paper_bars()
    us = ours()
    md = ["# BG-17 · Đối chiếu KillComplete với bài Req2Test gốc theo từng dự án", "",
          "Sinh bởi `doi_chieu_bai_goc.py`. Loại bằng chứng: **mô tả**.", "",
          "## Vì sao cần đối chiếu", "",
          "Nhánh A của nhóm đạt KillComplete 47,8% (E1 lượt 1), còn bài gốc báo 31,3% cho Codex/Sol ở view Target-hidden. "
          "Hai số này không so trực tiếp được: số của bài là **trung bình không trọng số trên 8 dự án**, "
          "còn nhóm chỉ dùng 2 dự án (python-docx, algorand-sdk).", "",
          "## Số của bài gốc theo dự án (Codex/Sol, Target-hidden)", "",
          "Bài không in số theo dự án; số dưới đây đọc từ toạ độ cột trong Hình 3 (hình vector, trang 13). "
          f"Kiểm chứng: trung bình 8 dự án đọc từ hình là Pass@1 {mp:.1f}%, KillComplete@1 {mk:.1f}%, "
          f"khớp số in trong bài ({PAPER_TEXT[0]}%, {PAPER_TEXT[1]}%).", "",
          "| Dự án | N (bài) | Pass@1 | KillComplete@1 |", "|---|---|---|---|"]
    order = sorted(PROJECTS, key=lambda p: -paper[p][1])
    for p in order:
        md.append(f"| {p} | {N_PAPER[PROJECTS.index(p)]} | {paper[p][0]:.1f}% | {paper[p][1]:.1f}% |")
    rank = {p: i + 1 for i, p in enumerate(order)}
    md += ["", f"python-docx đứng thứ {rank['python-docx']} và Algorand SDK đứng thứ {rank['Algorand SDK']} "
           "về KillComplete trong 8 dự án: hai dự án nhóm dùng đều nằm trong **3 dự án dễ nhất** với cấu hình này.", "",
           "## So với nhánh A của nhóm trên cùng dự án", "",
           "| Dự án | Bài gốc, Codex/Sol (Pass / KC) | Nhóm, E1 lượt 1 (Pass / KC) | Nhóm, E1r2 lượt 2 (Pass / KC) |",
           "|---|---|---|---|"]
    tot = {k: [0, 0, 0] for k in us}
    for p, key in OURS.items():
        cells = []
        for k in us:
            n, ps, kc = us[k][key]
            tot[k] = [a + b for a, b in zip(tot[k], (n, ps, kc))]
            cells.append(f"{pct(ps, n)} / {pct(kc, n)} (n = {n})")
        md.append(f"| {p} | {paper[p][0]:.1f}% / {paper[p][1]:.1f}% | " + " | ".join(cells) + " |")
    n_mix = [us["E1 lượt 1"][OURS[p]][0] for p in OURS]
    mix_p = sum(paper[p][0] * w for p, w in zip(OURS, n_mix)) / sum(n_mix)
    mix_k = sum(paper[p][1] * w for p, w in zip(OURS, n_mix)) / sum(n_mix)
    md.append(f"| **Gộp 2 dự án** (bài: theo cỡ mẫu của nhóm) | {mix_p:.1f}% / {mix_k:.1f}% | "
              + " | ".join(f"{pct(t[1], t[0])} / {pct(t[2], t[0])} (n = {t[0]})" for t in tot.values()) + " |")
    md += ["", "## Đọc kết quả", "",
           f"- Trên **cùng 2 dự án**, KillComplete của bài gốc (gộp theo cỡ mẫu của nhóm) là {mix_k:.1f}%; "
           f"nhánh A của nhóm là {pct(tot['E1 lượt 1'][2], tot['E1 lượt 1'][0])} (lượt 1) và "
           f"{pct(tot['E1r2 lượt 2'][2], tot['E1r2 lượt 2'][0])} (lượt 2). "
           "Tức là cấu hình của nhóm **không tốt hơn** bài gốc; khoảng cách 47,8% so với 31,3% đến từ việc chỉ dùng 2 dự án dễ.",
           "- Khi trích 47,8% trong báo cáo, ghi kèm: \"trên 2 dự án python-docx và algorand-sdk; "
           f"bài gốc đạt {paper['python-docx'][1]:.1f}% và {paper['Algorand SDK'][1]:.1f}% trên hai dự án này "
           "(31,3% là trung bình 8 dự án)\".", "",
           "## Giới hạn", "",
           "- Số của bài đọc từ hình, không phải bảng số; độ chính xác theo toạ độ vẽ (đã kiểm bằng trung bình in trong bài).",
           "- Nhóm dùng một phần instance của 2 dự án (180 trên 348 instance Target-hidden), không phải toàn bộ.",
           "- Phiên bản khác nhau: bài dùng Codex CLI 0.157.1 với GPT-6 Sol; nhóm dùng Codex 0.161.0 với gpt-6.1-sol, reasoning high.",
           ""]
    OUT.write_text("\n".join(md), encoding="utf-8")
    print(f"Đã ghi {OUT.name}: bài gốc 2 dự án KC {mix_k:.1f}%; nhóm lượt 1 {pct(tot['E1 lượt 1'][2], tot['E1 lượt 1'][0])}")


if __name__ == "__main__":
    main()
