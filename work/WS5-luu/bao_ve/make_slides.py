"""BG-19: build 3 defense slides (current state, AS-IS, DevBench baseline).

Every number on the slides is read from a source file, not typed in:
  - Table 1.1     <- ../bao_cao/ch1_1.3.md
  - baseline      <- ../build_baseline.csv
  - 52/52 match   <- ../junit_hao/so_sanh_ca_ut.csv (column khop)
  - speaker notes <- loi_noi.md
The AS-IS figure is drawn with TikZ (xelatex + pdftoppm, cropped with Pillow) into gen/as_is.png.

Run: ~/.venvs/m3-slides/bin/python make_slides.py   (needs python-pptx)
"""
import csv
import re
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageOps

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
WS5 = HERE.parent
GEN = HERE / "gen"
OUT = HERE / "slides.pptx"

# Colours from m2/slides.tex
INK = RGBColor(0x1F, 0x2A, 0x30)
FOREST = RGBColor(0x1B, 0x4D, 0x3E)
MINT = RGBColor(0xEA, 0xF2, 0xEE)
COVLINE = RGBColor(0x2E, 0x8B, 0x57)
COVBRANCH = RGBColor(0xD9, 0x8E, 0x04)
SLATE = RGBColor(0x5B, 0x70, 0x83)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Arial"
FOOTER = "Nhóm M3 · Đề tài 1TT · WS5 Ngô Văn Tấn Lưu"


# ---------- data ----------

def read_table_1_1():
    """Rows of Bảng 1.1 as (chỉ số, trả lời, loại)."""
    lines = (WS5 / "bao_cao/ch1_1.3.md").read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("| Chỉ số |"))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in line.strip("|").split("|")]
        rows.append(tuple(cells[:3]))
    return rows


def read_baseline():
    with open(WS5 / "build_baseline.csv", encoding="utf-8") as f:
        repos = list(csv.DictReader(f))
    line = [float(r["line_cov_pct"]) for r in repos]
    branch = [float(r["branch_cov_pct"]) for r in repos]
    return {
        "repos": repos,
        "n": len(repos),
        "n_build": sum(r["build_ok"] == "1" for r in repos),
        "tests": sum(int(r["so_test"]) for r in repos),
        "tests_pass": sum(int(r["so_test_dat"]) for r in repos),
        "line": line,
        "branch": branch,
        "n_branch_below": sum(b < l for l, b in zip(line, branch)),
    }


def read_junit_match():
    with open(WS5 / "junit_hao/so_sanh_ca_ut.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return sum(r["khop"] == "co" for r in rows), len(rows), len({r["repo"] for r in rows})


def read_notes():
    """Speech per slide from loi_noi.md: text under '### Slide N' up to the next heading."""
    text = (HERE / "loi_noi.md").read_text(encoding="utf-8")
    notes = {}
    for m in re.finditer(r"^### Slide (\d+)[^\n]*\n(.*?)(?=^#)", text, re.S | re.M):
        body = m.group(2).strip().replace("*Chuyển ý:*", "Chuyển ý:")
        notes[int(m.group(1))] = body
    return notes


# ---------- AS-IS figure (TikZ) ----------

TIKZ = r"""
\documentclass{article}
\usepackage[paperwidth=36cm,paperheight=12cm,margin=5mm]{geometry}
\pagestyle{empty}
\usepackage{fontspec}
\setmainfont{texgyreheros}[Extension=.otf, UprightFont=*-regular, BoldFont=*-bold]
\usepackage{tikz}
\usetikzlibrary{positioning,shapes.geometric,arrows.meta,calc}
\definecolor{ink}{HTML}{1F2A30}
\definecolor{forest}{HTML}{1B4D3E}
\definecolor{mint}{HTML}{EAF2EE}
\definecolor{amber}{HTML}{D98E04}
\definecolor{slate}{HTML}{5B7083}
\begin{document}
\noindent\begin{tikzpicture}[
  font=\small, color=ink, node distance=0.7cm,
  doc/.style={draw=forest, fill=mint, rounded corners=3pt, line width=0.9pt,
              minimum width=2.4cm, minimum height=1.25cm, align=center},
  ext/.style={doc, draw=slate, fill=white},
  rev/.style={diamond, draw=forest, fill=white, line width=0.9pt, aspect=1.5,
              inner sep=1pt, align=center, font=\footnotesize},
  go/.style={-{Stealth[length=2.2mm]}, line width=0.9pt, draw=ink},
  back/.style={-{Stealth[length=2mm]}, dashed, draw=slate, line width=0.8pt},
  lbl/.style={font=\footnotesize, text=slate, fill=white, inner sep=1pt},
]
\node[ext] (RF) {RF\\yêu cầu\\khách hàng};
\node[doc, right=of RF] (BRD) {BRD / SRS};
\node[rev, right=of BRD] (R1) {Review};
\node[doc, right=of R1] (BD) {BD\\thiết kế cơ bản};
\node[rev, right=of BD] (R2) {Review};
\node[doc, right=of R2] (DD) {DD +\\đặc tả UT};
\node[rev, right=of DD] (R3) {Review};
\node[ext, right=1.0cm of R3] (UT) {UT code\\người làm\\kết hợp AI};
\node[rev, right=of UT, draw=slate] (R4) {Review\\UT code};
\node[below=0.15cm of R4, font=\footnotesize, text=slate, align=center]
  {dev bước DD, tester,\\TL, khách hàng};

\draw[go] (RF) -- (BRD);
\draw[go] (BRD) -- (R1);
\draw[go] (R1) -- node[lbl, above=1pt] {đạt} (BD);
\draw[go] (BD) -- (R2);
\draw[go] (R2) -- node[lbl, above=1pt] {đạt} (DD);
\draw[go] (DD) -- (R3);
\draw[go] (R3) -- node[lbl, above=1pt] {đạt} (UT);
\draw[go] (UT) -- (R4);

% returned to the step just done (below)
\foreach \r/\d in {R1/BRD, R2/BD, R3/DD}
  \draw[back] (\r.south) to[out=-110, in=-70, looseness=1.1] (\d.south);
\node[lbl, below=0.55cm of BD] {trả lại};

% returned further back, depending on impact (above)
\draw[back] (R2.north) -- ++(0,1.0) -| ([xshift=-3mm]BRD.north);
\draw[back] (R3.north) -- ++(0,1.5) -| ([xshift=-3mm]BD.north);
\node[lbl, above=1.55cm of R2] {hoặc lùi xa hơn, tuỳ mức ảnh hưởng};

% the gap between UT spec and UT code
\coordinate (gap) at ($(R3.east)!0.5!(UT.west)$);
\fill[amber] (gap) circle (2.2pt);
\node[draw=amber, line width=0.9pt, rounded corners=3pt, text=ink, align=center,
      font=\footnotesize, below=1.35cm of gap, xshift=-1.2cm] (note)
  {không có bước kiểm riêng đặc tả UT\\so với điều kiện nghiệm thu};
\draw[amber, line width=0.9pt] (note.north -| gap) -- (gap);
\end{tikzpicture}
\end{document}
"""


def build_figure():
    GEN.mkdir(exist_ok=True)
    xelatex = shutil.which("xelatex") or "/Library/TeX/texbin/xelatex"
    tex = GEN / "as_is.tex"
    tex.write_text(TIKZ, encoding="utf-8")
    subprocess.run([xelatex, "-interaction=nonstopmode", "-halt-on-error", tex.name],
                   cwd=GEN, check=True, capture_output=True)
    subprocess.run(["pdftoppm", "-r", "300", "-png", "-singlefile", "as_is.pdf", "as_is"],
                   cwd=GEN, check=True)
    for ext in (".aux", ".log", ".pdf"):
        (GEN / f"as_is{ext}").unlink(missing_ok=True)
    # basic TeX Live has no standalone class: crop the white page margin here
    png = GEN / "as_is.png"
    img = Image.open(png).convert("RGB")
    x0, y0, x1, y1 = ImageOps.invert(img).getbbox()
    pad = 20
    img.crop((x0 - pad, y0 - pad, x1 + pad, y1 + pad)).save(png)
    return png


# ---------- pptx helpers ----------

def text(slide, x, y, w, h, s, size=16, color=INK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    for i, part in enumerate(s.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = part
        r.font.size, r.font.name, r.font.bold = Pt(size), FONT, bold
        r.font.color.rgb = color
    return box


def rect(slide, x, y, w, h, fill, line=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
    shp.shadow.inherit = False
    return shp


def new_slide(prs, num, title, notes):
    s = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    rect(s, 0, 0, 0.18, 7.5, FOREST)
    text(s, 0.55, 0.35, 12.3, 0.9, title, size=28, bold=True, color=INK)
    rect(s, 0.6, 1.2, 1.2, 0.06, COVLINE)
    text(s, 0.55, 7.0, 9, 0.35, FOOTER, size=11, color=SLATE)
    text(s, 11.8, 7.0, 1.0, 0.35, str(num), size=11, color=SLATE, align=PP_ALIGN.RIGHT)
    s.notes_slide.notes_text_frame.text = notes
    return s


def cell(c, s, size=16, color=INK, bold=False, fill=None):
    c.text = ""
    p = c.text_frame.paragraphs[0]
    r = p.add_run()
    r.text = s
    r.font.size, r.font.name, r.font.bold = Pt(size), FONT, bold
    r.font.color.rgb = color
    c.vertical_anchor = MSO_ANCHOR.MIDDLE
    c.margin_left = c.margin_right = Inches(0.12)
    if fill is not None:
        c.fill.solid()
        c.fill.fore_color.rgb = fill


# ---------- slides ----------

def slide_current_state(prs, notes):
    rows = read_table_1_1()
    kinds = [k for _, _, k in rows]
    n_num = sum(k.startswith("có số") for k in kinds)
    n_est = sum(k == "ước lượng" for k in kinds)
    n_none = len(rows) - n_num - n_est
    s = new_slide(prs, 1, f"Hiện trạng: chỉ {n_num} trên {len(rows)} dòng có số liệu", notes[1])

    widths = [4.9, 5.0, 2.0]
    tbl = s.shapes.add_table(len(rows) + 1, 3, Inches(0.6), Inches(1.55),
                             Inches(sum(widths)), Inches(0.55 * (len(rows) + 1))).table
    for j, w in enumerate(widths):
        tbl.columns[j].width = Inches(w)
    for j, h in enumerate(["Chỉ số", "Trả lời của bộ phận", "Loại"]):
        cell(tbl.cell(0, j), h, size=15, color=WHITE, bold=True, fill=INK)
    kind_color = {"ước lượng": COVBRANCH}
    for i, (name, ans, kind) in enumerate(rows, start=1):
        bg = MINT if i % 2 else WHITE
        cell(tbl.cell(i, 0), name, fill=bg)
        cell(tbl.cell(i, 1), ans, fill=bg)
        col = COVLINE if kind.startswith("có số") else kind_color.get(kind, SLATE)
        cell(tbl.cell(i, 2), kind, color=col, bold=True, fill=bg)

    y = 1.55 + 0.55 * (len(rows) + 1) + 0.25
    text(s, 0.6, y, 12, 0.4,
         f"{n_num} dòng có số · {n_est} ước lượng · {n_none} không có số hoặc chưa đo",
         size=18, bold=True, color=FOREST)
    box = rect(s, 0.6, y + 0.6, 11.9, 0.85, MINT)
    box.text_frame.margin_left = Inches(0.2)
    t = box.text_frame.paragraphs[0]
    r = t.add_run()
    r.text = ("Đủ để thấy chi phí nằm ở đâu (viết đặc tả UT), "
              "chưa đủ để tính công cụ tiết kiệm được bao nhiêu.")
    r.font.size, r.font.name, r.font.color.rgb = Pt(18), FONT, INK
    text(s, 0.6, y + 1.5, 12, 0.4,
         "Nguồn: biên bản phỏng vấn ẩn danh 09/12/2026 (§2, §3), trả lời bổ sung 14/12 (§8). "
         "Không có số thì ghi \"không có\", nhóm không ước đoán.",
         size=12, color=SLATE)


def slide_as_is(prs, notes, png):
    s = new_slide(prs, 2, "AS-IS: không có bước kiểm riêng đặc tả UT",
                  notes[2])
    s.shapes.add_picture(str(png), Inches(0.6), Inches(1.5), width=Inches(12.1))
    points = [
        ("Kiểm đặc tả UT",
         "Không có bước kiểm riêng đặc tả UT so với điều kiện nghiệm thu; "
         "việc này nằm trong các vòng review.", "[B §4]"),
        ("Review tuần tự",
         "BA lead → TL → khách hàng, xong mới sang bước sau. "
         "Bị trả lại thì về bước vừa làm, hoặc xa hơn.", "[S1 slide 4; H câu 1, 2]"),
        ("UT code",
         "Người làm kết hợp với AI; review riêng bởi dev bước DD, tester, TL, khách hàng.",
         "[B §4; H câu 3, 4]"),
    ]
    x, w = 0.6, 3.9
    for title, body, src in points:
        rect(s, x, 4.35, w, 1.65, MINT)
        rect(s, x, 4.35, 0.07, 1.65, COVLINE)
        text(s, x + 0.2, 4.42, w - 0.3, 0.4, title, size=16, bold=True, color=FOREST)
        text(s, x + 0.2, 4.8, w - 0.3, 0.9, body, size=14)
        text(s, x + 0.2, 5.63, w - 0.3, 0.3, src, size=12, color=SLATE)
        x += w + 0.2
    text(s, 0.6, 6.15, 12.2, 0.45,
         "[B] biên bản phỏng vấn 09/12 · [S1] slide quy trình, báo cáo tiến độ lần 1 · "
         "[H] trả lời bổ sung của thành viên nhóm làm tại bộ phận, không phải lời người được phỏng vấn",
         size=11, color=SLATE)


def slide_devbench(prs, notes):
    b = read_baseline()
    ok, total, n_repo = read_junit_match()
    title = (f"DevBench: {b['n_build']}/{b['n']} repo Java build được, "
             f"{b['tests_pass']}/{b['tests']} test gốc đạt")
    s = new_slide(prs, 3, title, notes[3])

    tiles = [
        (f"{b['n_build']}/{b['n']}", "repo build được\n(Docker, JDK 14)"),
        (f"{b['tests_pass']}/{b['tests']}", "unit test gốc đạt"),
        (f"{min(b['line']):.0f}–{max(b['line']):.0f}%", "độ phủ dòng"),
        (f"{b['n_branch_below']}/{b['n']}", "repo có độ phủ nhánh\nthấp hơn độ phủ dòng"),
    ]
    for k, (big, small) in enumerate(tiles):
        x, y = 0.6 + (k % 2) * 2.55, 1.6 + (k // 2) * 2.0
        rect(s, x, y, 2.4, 1.8, MINT)
        text(s, x, y + 0.15, 2.4, 0.8, big, size=34, bold=True, color=FOREST, align=PP_ALIGN.CENTER)
        text(s, x, y + 0.95, 2.4, 0.8, small, size=13, align=PP_ALIGN.CENTER)

    data = CategoryChartData()
    data.categories = [r["repo"] for r in b["repos"]]
    data.add_series("Độ phủ dòng (%)", b["line"])
    data.add_series("Độ phủ nhánh (%)", b["branch"])
    gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(5.9), Inches(1.45),
                            Inches(6.9), Inches(3.9), data)
    ch = gf.chart
    ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM
    ch.legend.include_in_layout = False
    ch.legend.font.size, ch.legend.font.name = Pt(12), FONT
    for ser, col in zip(ch.series, (COVLINE, COVBRANCH)):
        ser.format.fill.solid()
        ser.format.fill.fore_color.rgb = col
        ser.data_labels.show_value = True
        ser.data_labels.number_format = "0.0"
        ser.data_labels.number_format_is_linked = False
        ser.data_labels.font.size, ser.data_labels.font.name = Pt(10), FONT
    va = ch.value_axis
    va.maximum_scale, va.minimum_scale = 100, 0
    va.has_major_gridlines = False
    va.tick_labels.font.size, va.tick_labels.font.name = Pt(10), FONT
    ca = ch.category_axis
    ca.reverse_order = True  # first repo on top, same order as the CSV
    ca.tick_labels.font.size, ca.tick_labels.font.name = Pt(11), FONT

    box = rect(s, 0.6, 5.75, 12.2, 0.75, MINT)
    box.text_frame.margin_left = Inches(0.2)
    r = box.text_frame.paragraphs[0].add_run()
    r.text = (f"Cùng quy trình đo này, đo chính thức {total} JUnit của Hào ({n_repo} repo): "
              f"khớp {ok}/{total} ca với bản đối chiếu của Hào.")
    r.font.size, r.font.name, r.font.color.rgb = Pt(17), FONT, INK


def main():
    notes = read_notes()
    png = build_figure()
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    slide_current_state(prs, notes)
    slide_as_is(prs, notes, png)
    slide_devbench(prs, notes)
    prs.save(OUT)
    print(f"wrote {OUT.relative_to(WS5)} ({len(prs.slides)} slides), figure {png.relative_to(WS5)}")


if __name__ == "__main__":
    main()
