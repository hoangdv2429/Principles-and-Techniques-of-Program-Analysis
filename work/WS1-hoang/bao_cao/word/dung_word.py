"""Dựng bản Word của báo cáo từ đúng các chương đã ghép cho bản PDF.

    python dung_word.py --pdf-cmd "<lệnh đổi docx sang PDF>"   # dựng, hai lượt để điền số trang mục lục
    python dung_word.py --check                               # so chữ của bản Word đã dựng với nguồn
    python dung_word.py --hinh                                # vẽ lại hinh/*.png (cần XeLaTeX)

Chạy `work/WS5-luu/bao_cao/latex/ghep.py` trước: script đọc gen/*.md, main.aux, main.bbl, main.lot, main.lof
của lần dựng PDF đó, nên số chương, bảng, hình và tài liệu tham khảo trùng bản PDF.
Cần: pandoc >= 3, python-docx; pymupdf cho --hinh và số trang mục lục.
"""
import argparse
import os
import re
import shlex
import subprocess
import sys
import tempfile
from collections import Counter
from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as CAN, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
TEX = ROOT / "work/WS5-luu/bao_cao/latex"
GEN = TEX / "gen"
HINH = HERE / "hinh"
RA = ROOT / "Report/bao_cao_1TT_M3.docx"
MD = "markdown+lists_without_preceding_blankline"
FONT, MONO = "Times New Roman", "Courier New"
RONG = 9071  # bề rộng chữ: A4 trừ hai lề 2,5 cm, đơn vị twip
TEN_CAM = re.compile(r"\bfpt\b|f-?soft|\bjes\b|master[-_ ]?ba|thanhpt", re.I)
CHUONG = [f"ch{i}" for i in range(1, 9)]
PHU_LUC = ["plA", "plB"]
# tệp hình trong LaTeX -> ảnh; bề rộng tính theo bề rộng chữ
ANH = {"as_is.tikz": ("as_is", 1.0), "to_be.tikz": ("to_be", 1.0), "rq2-e1.pdf": ("rq2-e1", 1.0),
       "bg09.pdf": ("bg09", 1.0), "architecture-vi.pdf": ("architecture-vi", None)}


def pandoc(text, tu, den, *them, env=None):
    r = subprocess.run(["pandoc", "-f", tu, "-t", den, "--wrap=none", *them], input=text, text=True,
                       capture_output=True, env=env)
    if r.returncode:
        sys.exit("pandoc lỗi: " + r.stderr)
    return r.stdout


# ---------- hình ----------

def ve_hinh():
    import pymupdf
    HINH.mkdir(exist_ok=True)
    nguon = {"rq2-e1": GEN / "rq2-e1.pdf", "bg09": GEN / "bg09.pdf",
             "architecture-vi": ROOT / "work/WS6-viet/bao_cao/figures/architecture-vi.pdf"}
    with tempfile.TemporaryDirectory() as tmp:
        for ten in ("as_is", "to_be", "hinh1_vi"):
            d = Path(tmp) / ten
            d.mkdir()
            (d / "h.tex").write_text(
                r"\documentclass[12pt]{article}\usepackage[paperwidth=60cm,paperheight=40cm,margin=1cm]{geometry}"
                r"\usepackage{fontspec}\setmainfont{Times New Roman}\setmonofont{Latin Modern Mono}[Scale=MatchLowercase]"
                r"\usepackage{amsmath,amssymb,xcolor,graphicx,tikz}"
                r"\usetikzlibrary{arrows.meta,positioning,shapes.geometric,calc,fit,backgrounds}"
                r"\renewcommand{\normalsize}{\fontsize{13pt}{15pt}\selectfont}\pagestyle{empty}\parindent0pt"
                "\n\\begin{document}\\normalsize\\input{%s}\\end{document}\n" % (GEN / f"{ten}.tikz"), encoding="utf-8")
            subprocess.run(["xelatex", "-interaction=nonstopmode", "h.tex"], cwd=d, check=True, capture_output=True)
            nguon[ten] = d / "h.pdf"
        for ten, f in nguon.items():
            p = pymupdf.open(f)[0]
            o = pymupdf.Rect()
            for r in [x["rect"] for x in p.get_drawings()] + [pymupdf.Rect(b[:4]) for b in p.get_text("blocks")]:
                if r.width < p.rect.width * .98 or r.height < p.rect.height * .98:
                    o |= r
            o = (o + (-4, -4, 4, 4)) & p.rect
            z = 2000 / o.width
            p.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=o, alpha=False).save(HINH / f"{ten}.png")
            print(f"{ten}.png {o.width:.0f}x{o.height:.0f} pt")


# ---------- nguồn markdown ----------

def lay_ngoac(s, i):
    """Nội dung trong cặp ngoặc nhọn mở ở vị trí i."""
    sau, j = 0, i
    while True:
        sau += {"{": 1, "}": -1}.get(s[j], 0) if s[j - 1] != "\\" else 0
        if sau == 0:
            return s[i + 1:j]
        j += 1


def hinh_md(m):
    khoi = m.group(1)
    ten = next(k for k in ANH if k in khoi)
    anh, ti_le = ANH[ten]
    i = khoi.index(r"\caption")
    i = khoi.index("]", i) + 1 if khoi[i + 8] == "[" else i + 8
    cap = pandoc(lay_ngoac(khoi, i), "latex", "markdown").strip()
    co = f"width={RONG / 567 * ti_le:.2f}cm" if ti_le else "height=17.5cm"
    return f"![{cap}]({HINH / (anh + '.png')}){{{co}}}"


def doc_chuong(tep):
    md = (GEN / f"{tep}.md").read_text(encoding="utf-8")
    return re.sub(r"```\{=latex\}\n(\\begin\{figure\}.*?\\end\{figure\})\n```", hinh_md, md, flags=re.S)


def khoa_so():
    aux = (TEX / "main.aux").read_text(encoding="utf-8")
    return dict(re.findall(r"\\bibcite\{([^}]+)\}\{\{(\d+)\}", aux))


def tai_lieu():
    bbl = (TEX / "main.bbl").read_text(encoding="utf-8")
    so, muc = khoa_so(), []
    for k in re.split(r"\\bibitem", bbl)[1:]:
        k = k.split(r"\end{thebibliography}")[0]
        m = re.match(r"\[.*?\]\{([^}]+)\}(.*)", k, re.S)
        t = m.group(2).replace(r"\newblock", " ").replace(r"\penalty0", "")
        t = re.sub(r"\\doi\{([^}]*)\}", lambda d: r"doi: \url{https://doi.org/" + d.group(1) + "}", t)
        muc.append((int(so[m.group(1)]), " ".join(t.split())))
    assert [n for n, _ in muc] == list(range(1, len(so) + 1)), "thứ tự tài liệu khác main.aux"
    cac = [pandoc(t, "latex", "markdown").strip() for _, t in muc]
    return "\n\n".join(f'::: {{#ref-{n} custom-style="Tai lieu"}}\n\\[{n}\\] {t}\n:::' for (n, _), t in zip(muc, cac))


def lenh(ten):
    s = (TEX / "info.tex").read_text(encoding="utf-8")
    i = s.index("{\\%s}" % ten)
    return lay_ngoac(s, s.index("{", i + len(ten) + 3)).replace(" -- ", " – ")


def doan(style, chu):
    return f'::: {{custom-style="{style}"}}\n{chu}\n:::\n'


def phan_dau():
    dau = TEX / "phan_dau"
    # \thanhVien{số}{họ và tên}{MSSV} trong info.tex: dùng cho bìa và bảng ký tên của Lời cam đoan (góp ý lần 3, 23/12)
    tv = re.findall(r"\\thanhVien\{(\d+)\}\{([^}]*)\}\{([^}]*)\}", lenh("thanhVienNhom"))
    tab = "`<w:r><w:tab/></w:r>`{=openxml}"
    bia = [doan("Bia 1", lenh("tenTruong")), doan("Bia 1", lenh("tenKhoa")),
           doan("Bia anh", f"![]({TEX / 'figures/logo.png'}){{width=2.7cm}}"),
           doan("Bia 2", "TIỂU LUẬN MÔN HỌC"), doan("Bia 1", lenh("tenMonHoc").upper()),
           doan("Bia ten", lenh("tenDeTai").upper().replace(": ", ":\\\n")),
           doan("Bia trai", f"**Giảng viên hướng dẫn:** {lenh('giangVien')}"),
           doan("Bia trai", f"**Nhóm thực hiện:** {lenh('tenNhom')}"),
           doan("Bia thanh vien", f"*Họ và tên*{tab}*MSSV*")]
    bia += [doan("Bia thanh vien", f"{so}\\. {ten}{tab}{mssv}") for so, ten, mssv in tv]
    bia += [doan("Bia cuoi", lenh("diaDiemNam")), "@@PHAN@@\n"]
    cd = (dau / "loi_cam_doan.tex").read_text(encoding="utf-8").split("\n\n")[1]
    cam_doan = [doan("De muc khong so", "Lời cam đoan"), pandoc(cd, "latex", "markdown"),
                doan("Ky ten", f"Hà Nội, {lenh('ngayCamDoan')}"), doan("Ky ten", "**Các thành viên nhóm M3**"),
                "| STT | Họ và tên | MSSV | Chữ ký |\n|---|---|---|---|\n"
                + "".join(f"| {so} | {ten} | {mssv} | *{ten}* |\n" for so, ten, mssv in tv)]
    tt = (dau / "tom_tat.tex").read_text(encoding="utf-8")
    tt = tt[tt.index(r"\setlength{\parskip}{4pt}") + 25:tt.index(r"\endgroup")]
    a, b = tt.split(r"\begin{center}")
    giua, b = b.split(r"\end{center}")
    chu = lay_ngoac(giua, giua.index(r"{\small")).replace(r"\small", "")
    tom = [doan("De muc khong so", "Tóm tắt")]
    for khoi, la_hinh in ((a, False), (chu, True), (b.replace(r"\par", ""), False)):
        if la_hinh:
            tom += [doan("Bia anh", f"![]({HINH / 'hinh1_vi.png'}){{width=13.5cm}}"), doan("Chu hinh", pandoc(khoi, "latex", "markdown"))]
        else:
            tom += [doan("Tom tat", d) for d in pandoc(khoi, "latex", "markdown").strip().split("\n\n")]
    ds = [doan("De muc khong so", "Mục lục"), "@@TOC@@\n", doan("De muc khong so", "Danh mục bảng"), "@@BANG@@\n",
          doan("De muc khong so", "Danh mục hình"), "@@HINH@@\n"]
    vt = (dau / "viet_tat.tex").read_text(encoding="utf-8")
    dong = re.findall(r"^(\w+) & (.*?)\\\\$", vt, re.M)
    viet_tat = [doan("De muc khong so", "Danh mục từ viết tắt"),
                "| Từ viết tắt | Nghĩa |\n|---|----------|\n" + "\n".join(f"| {x} | {y} |" for x, y in dong) + "\n", "@@PHAN@@\n"]
    return "\n".join(bia + cam_doan + tom + ds + viet_tat)


def nguon():
    khoi = [phan_dau()] + [doc_chuong(c) for c in CHUONG] + [doc_chuong(p).replace("\n# ", "\n# ", 1) for p in PHU_LUC]
    return "\n\n".join(khoi) + "\n\n" + doan("De muc khong so", "Tài liệu tham khảo") + "\n" + tai_lieu() + "\n"


# ---------- kiểu chữ ----------

def con(cha, ten, **at):
    e = OxmlElement(ten)
    for k, v in at.items():
        e.set(qn("w:" + k), str(v))
    cha.append(e)
    return e


def kieu_mau(duong):
    d = Document(str(duong))
    st = d.styles
    for rpr in d.styles.element.iter(qn("w:rPrDefault")):
        for lang in rpr.iter(qn("w:lang")):
            lang.set(qn("w:val"), "vi-VN")

    def dat(ten, co=13, dam=False, nghieng=False, truoc=6, sau=0, dong=1.5, thut=None, can=CAN.JUSTIFY, theo="Normal",
            hoa=False, giu=False, font=FONT, trai=None):
        s = st[ten] if ten in [x.name for x in st] else st.add_style(ten, 1)
        if theo and ten != theo and s.base_style is None and ten != "Normal":
            s.base_style = st[theo]
        rpr = s.element.get_or_add_rPr()
        for t in ("w:rFonts", "w:color", "w:sz", "w:szCs", "w:i", "w:iCs", "w:b", "w:bCs", "w:caps", "w:spacing", "w:kern"):
            for x in rpr.findall(qn(t)):
                rpr.remove(x)
        f = s.font
        f.name, f.size, f.bold, f.italic, f.all_caps, f.color.rgb = font, Pt(co), dam, nghieng, hoa, RGBColor(0, 0, 0)
        for a in ("w:eastAsia", "w:cs", "w:hAnsi", "w:ascii"):
            rpr.rFonts.set(qn(a), font)
        p = s.paragraph_format
        p.space_before, p.space_after, p.line_spacing, p.alignment = Pt(truoc), Pt(sau), dong, can
        p.first_line_indent = Cm(thut) if thut is not None else Cm(0)
        if trai is not None:
            p.left_indent = Cm(trai)
        p.keep_with_next, p.widow_control = giu, True
        return s

    dat("Normal")
    for t in ("Body Text", "First Paragraph"):
        dat(t, thut=1)
    dat("Compact", truoc=3)
    dat("Block Text", trai=1, thut=0)
    dat("Heading 1", 16, True, truoc=0, sau=18, dong=1.2, can=CAN.CENTER, hoa=True, giu=True).paragraph_format.page_break_before = True
    dat("Heading 2", 14, True, truoc=12, sau=6, dong=1.2, can=CAN.LEFT, hoa=True, giu=True)
    dat("Heading 3", 14, True, truoc=10, sau=4, dong=1.2, can=CAN.LEFT, giu=True)
    dat("Heading 4", 14, nghieng=True, truoc=8, sau=4, dong=1.2, can=CAN.LEFT, giu=True)
    s = dat("De muc khong so", 16, True, truoc=0, sau=18, dong=1.2, can=CAN.CENTER, hoa=True, giu=True)
    s.paragraph_format.page_break_before = True
    con(s.element.get_or_add_pPr(), "w:outlineLvl", val=0)
    dat("Table Caption", truoc=10, sau=6, dong=1.0, can=CAN.CENTER, giu=True)
    dat("Image Caption", truoc=6, sau=10, dong=1.0, can=CAN.CENTER)
    dat("Captioned Figure", truoc=10, dong=1.0, can=CAN.CENTER, giu=True)
    dat("Chu bang", 11, truoc=2, sau=2, dong=1.0, can=CAN.LEFT)
    dat("Tai lieu", truoc=6, dong=1.2, can=CAN.LEFT)
    st["Tai lieu"].paragraph_format.left_indent, st["Tai lieu"].paragraph_format.first_line_indent = Cm(1), Cm(-1)
    dat("Tom tat", truoc=5, dong=1.0)
    dat("Chu hinh", 11, truoc=3, dong=1.0, can=CAN.CENTER)
    dat("Ky ten", truoc=6, dong=1.2, can=CAN.CENTER, trai=8)
    dat("Bia 1", 14, True, truoc=3, dong=1.2, can=CAN.CENTER)
    dat("Bia anh", truoc=14, dong=1.0, can=CAN.CENTER)
    dat("Bia 2", 17, True, truoc=36, dong=1.2, can=CAN.CENTER)
    dat("Bia ten", 18, True, truoc=32, sau=34, dong=1.3, can=CAN.CENTER)
    dat("Bia trai", truoc=4, dong=1.2, can=CAN.LEFT, trai=2)
    dat("Bia thanh vien", truoc=2, dong=1.2, can=CAN.LEFT, trai=5.7).paragraph_format.tab_stops.add_tab_stop(Cm(11.2))
    dat("Bia cuoi", 14, truoc=52, dong=1.2, can=CAN.CENTER)  # 70 -> 52: bìa thêm một dòng tiêu đề cột MSSV (23/12)
    for i, (trai, dam) in enumerate(((0, True), (0.6, False), (1.4, False)), 1):
        s = dat(f"toc {i}", dam=dam, truoc=4 if i == 1 else 1, dong=1.15, can=CAN.LEFT, trai=trai)
        s.paragraph_format.tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        s.paragraph_format.right_indent = Cm(1)
    s = dat("table of figures", truoc=2, dong=1.15, can=CAN.LEFT)
    s.paragraph_format.tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    s.paragraph_format.right_indent = Cm(1)
    for t in ("Verbatim Char", "Hyperlink"):
        s = st[t]
        rpr = s.element.get_or_add_rPr()
        for x in list(rpr):
            rpr.remove(x)
        if t == "Verbatim Char":
            s.font.name, s.font.size = MONO, Pt(11)
            for a in ("w:eastAsia", "w:cs", "w:hAnsi"):
                rpr.rFonts.set(qn(a), MONO)
    d.save(str(duong))


# ---------- sửa sau pandoc ----------

def danh_so(doc):
    """Đánh số đề mục thật của Word: 'Chương 1', 1.1, 1.1.1, 1.1.1.1; phụ lục: 'Phụ lục A', A.1."""
    num = doc.part.numbering_part.element
    co = [int(x.get(qn("w:abstractNumId"))) for x in num.findall(qn("w:abstractNum"))]
    so = [int(x.get(qn("w:numId"))) for x in num.findall(qn("w:num"))]
    dau = num.find(qn("w:num"))
    ids = []
    for k, (chu, kieu) in enumerate((("CHƯƠNG", "decimal"), ("PHỤ LỤC", "upperLetter"))):
        a, n = max(co) + 1 + k, max(so) + 1 + k
        muc = "".join(
            f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="{kieu if i == 0 else "decimal"}"/>'
            + (f'<w:pStyle w:val="Heading{i + 1}"/>' if k == 0 else "")
            + f'<w:suff w:val="{"nothing" if i == 0 else "space"}"/>'
            f'<w:lvlText w:val="{chu + " %1. " if i == 0 else ".".join(f"%{j + 1}" for j in range(i + 1))}"/>'
            f'<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="0" w:firstLine="0"/></w:pPr></w:lvl>' for i in range(4))
        x = parse_xml(f'<w:abstractNum {nsdecls("w")} w:abstractNumId="{a}"><w:multiLevelType w:val="multilevel"/>{muc}</w:abstractNum>')
        dau.addprevious(x)
        num.append(parse_xml(f'<w:num {nsdecls("w")} w:numId="{n}"><w:abstractNumId w:val="{a}"/></w:num>'))
        ids.append(n)
    for i in range(4):
        ppr = doc.styles[f"Heading {i + 1}"].element.get_or_add_pPr()
        ppr.append(parse_xml(f'<w:numPr {nsdecls("w")}><w:ilvl w:val="{i}"/><w:numId w:val="{ids[0]}"/></w:numPr>'))
        xep_ppr(ppr)
    return ids[1]


THU_TU = ["pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl", "numPr", "suppressLineNumbers",
          "pBdr", "shd", "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap", "overflowPunct", "topLinePunct", "autoSpaceDE",
          "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents",
          "suppressOverlap", "jc", "textDirection", "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle",
          "rPr", "sectPr", "pPrChange"]


def xep_ppr(ppr):
    ppr[:] = sorted(ppr, key=lambda e: THU_TU.index(e.tag.split("}")[1]))


def run(chu=None, fld=None, instr=None, tab=False, dam=False):
    r = OxmlElement("w:r")
    if dam:
        con(con(r, "w:rPr"), "w:b")
    if fld:
        con(r, "w:fldChar", fldCharType=fld)
    if instr:
        t = con(r, "w:instrText")
        t.text = instr
        t.set(qn("xml:space"), "preserve")
    if tab:
        con(r, "w:tab")
    if chu is not None:
        t = con(r, "w:t")
        t.text = chu
        t.set(qn("xml:space"), "preserve")
    return r


def truong(ma, chu, dam=False):
    return [run(fld="begin", dam=dam), run(instr=f" {ma} ", dam=dam), run(fld="separate", dam=dam), run(chu, dam=dam), run(fld="end", dam=dam)]


def dau_trang(p, ten, so):
    """Bao đoạn p bằng một bookmark."""
    a, b = OxmlElement("w:bookmarkStart"), OxmlElement("w:bookmarkEnd")
    a.set(qn("w:id"), str(so)); a.set(qn("w:name"), ten); b.set(qn("w:id"), str(so))
    vt = 1 if p._p.pPr is not None else 0
    p._p.insert(vt, a)
    p._p.append(b)


def muc_va_dau_de(doc, id_pl):
    """Đánh số chương, phụ lục, bảng, hình; trả về danh sách mục lục, bảng, hình."""
    muc, bang, hinh = [], [], []
    dem, chuong, pl = [0] * 4, "", False
    n_h1, bm = 0, 90000
    for p in doc.paragraphs:
        ten = p.style.name
        bm += 1
        if ten.startswith("Heading "):
            lv = int(ten[-1])
            if lv == 1:
                n_h1 += 1
                if n_h1 == len(CHUONG) + 1:
                    pl, dem = True, [0] * 4
            dem[lv - 1] += 1
            dem[lv:] = [0] * (4 - lv)
            goc = chr(64 + dem[0]) if pl else str(dem[0])
            if lv == 1:
                chuong, n_b, n_h = goc, 0, 0
            so = ".".join([goc] + [str(x) for x in dem[1:lv]])
            if pl:
                ppr = p._p.get_or_add_pPr()
                ppr.append(parse_xml(f'<w:numPr {nsdecls("w")}><w:ilvl w:val="{lv - 1}"/><w:numId w:val="{id_pl}"/></w:numPr>'))
                xep_ppr(ppr)
            if lv <= 3:
                dau = (f"{'Phụ lục' if pl else 'Chương'} {so}. " if lv == 1 else f"{so} ")
                muc.append((lv, dau + p.text, f"_Toc{bm}"))
                dau_trang(p, f"_Toc{bm}", bm)
        elif ten == "De muc khong so":
            if p.text != "Mục lục":
                muc.append((1, p.text, f"_Toc{bm}"))
                dau_trang(p, f"_Toc{bm}", bm)
        elif ten in ("Table Caption", "Image Caption"):
            la_bang = ten == "Table Caption"
            n_b, n_h = n_b + la_bang, n_h + (not la_bang)
            loai, n, ds = ("Bảng", n_b, bang) if la_bang else ("Hình", n_h, hinh)
            ds.append((f"{loai} {chuong}.{n}. " + p.text, f"_Toc{bm}"))
            dau = [run(f"{loai} {chuong}.", dam=True)] + truong(f"SEQ {loai} \\* ARABIC" + (" \\r 1" if n == 1 else ""), str(n), dam=True) + [run(". ", dam=True)]
            vt = 1 if p._p.pPr is not None else 0
            for k, r in enumerate(dau):
                p._p.insert(vt + k, r)
            dau_trang(p, f"_Toc{bm}", bm)
    return muc, bang, hinh


def chen_danh_muc(doc, cho, ma, ds, trang):
    """Mục lục thật của Word (cập nhật được bằng F9), điền sẵn nội dung và số trang."""
    moc = next(p for p in doc.paragraphs if p.text == cho)
    cu = moc._p
    for i, (kieu, chu, bm) in enumerate(ds):
        p = OxmlElement("w:p")
        con(con(p, "w:pPr"), "w:pStyle", val=doc.styles[kieu].style_id)
        if i == 0:
            p.extend([run(fld="begin"), run(instr=f" {ma} "), run(fld="separate")])
        h = con(p, "w:hyperlink", anchor=bm, history=1)
        h.append(run(chu))
        h.append(run(tab=True))
        h.extend(truong(f"PAGEREF {bm} \\h", str(trang.get(bm, "000"))))
        if i == len(ds) - 1:
            p.append(run(fld="end"))
        cu.addprevious(p)
    cu.getparent().remove(cu)


def bang_bieu(doc):
    for t in doc.tables:
        so_cot = len(t.columns)
        o = [[c for c in r._tr.tc_lst] for r in t.rows]
        chu = [["".join(x.text or "" for x in c.iter(qn("w:t"))) for c in r] for r in o]
        tu, tong = [], []
        for j in range(so_cot):
            cot = [r[j] for r in chu if j < len(r)]
            tu.append(min(max((len(w) for c in cot for w in re.split(r"[\s/_.\-]+", c)), default=1), 16) * 118 + 190)
            tong.append(max(sum(len(c) for c in cot) / len(cot), max(len(c) for c in cot) * .45, 1) ** .75)
        du = RONG - sum(tu)
        rong = [int(w + du * x / sum(tong)) for w, x in zip(tu, tong)] if du > 0 else [int(RONG * w / sum(tu)) for w in tu]
        rong[-1] += RONG - sum(rong)
        pr = t._tbl.tblPr
        for tag in ("w:tblStyle", "w:tblW", "w:tblLayout", "w:tblBorders", "w:tblCellMar", "w:tblLook", "w:jc", "w:tblInd"):
            for x in pr.findall(qn(tag)):
                pr.remove(x)
        vien = "".join(f'<w:{c} w:val="single" w:sz="{z}" w:space="0" w:color="{m}"/>' for c, z, m in
                       (("top", 8, "000000"), ("bottom", 8, "000000"), ("insideH", 4, "BFBFBF")))
        for x in (f'<w:tblW {nsdecls("w")} w:w="{RONG}" w:type="dxa"/>', f'<w:tblBorders {nsdecls("w")}>{vien}</w:tblBorders>',
                  f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>',
                  f'<w:tblCellMar {nsdecls("w")}><w:left w:w="70" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar>'):
            pr.append(parse_xml(x))
        # tblCaption/tblDescription của pandoc phải đứng sau cùng
        for x in pr.findall(qn("w:tblCaption")) + pr.findall(qn("w:tblDescription")):
            pr.remove(x)
        for g, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), rong):
            g.set(qn("w:w"), str(w))
        for i, r in enumerate(o):
            trpr = t.rows[i]._tr.get_or_add_trPr()
            for x in list(trpr):
                trpr.remove(x)
            con(trpr, "w:cantSplit")
            if i == 0:
                con(trpr, "w:tblHeader")
            for j, c in enumerate(r):
                tcpr = c.get_or_add_tcPr()
                for x in list(tcpr):
                    tcpr.remove(x)
                con(tcpr, "w:tcW", w=rong[j], type="dxa")
                if i == 0:
                    tcpr.append(parse_xml(f'<w:tcBorders {nsdecls("w")}><w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/></w:tcBorders>'))
                    tcpr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="F2F2F2"/>'))
                for p in c.p_lst:
                    ppr = p.get_or_add_pPr()
                    for x in list(ppr):
                        ppr.remove(x)
                    con(ppr, "w:pStyle", val=doc.styles["Chu bang"].style_id)
                    for rr in p.iter(qn("w:r")):
                        rpr = rr.get_or_add_rPr()
                        if rpr.find(qn("w:rStyle")) is not None:
                            con(rpr, "w:sz", val=18)
                        elif i == 0 and rpr.find(qn("w:b")) is None:
                            rpr.insert(0, OxmlElement("w:b"))


def bang_ky_ten(doc):
    """Bảng ký tên của Lời cam đoan: cột chữ ký rộng, hàng cao khoảng 1,2 cm; ghi sẵn tên từng người (Hoàng yêu cầu 24/12)."""
    t = next(t for t in doc.tables if [c.text for c in t.rows[0].cells] == ["STT", "Họ và tên", "MSSV", "Chữ ký"])
    rong = [1000, 3400, 1900, RONG - 6300]
    for g, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), rong):
        g.set(qn("w:w"), str(w))
    for i, r in enumerate(t.rows):
        for c, w in zip(r._tr.tc_lst, rong):
            tcpr = c.get_or_add_tcPr()
            tcpr.find(qn("w:tcW")).set(qn("w:w"), str(w))
            con(tcpr, "w:vAlign", val="center")
        if i:
            con(r._tr.get_or_add_trPr(), "w:trHeight", val=680, hRule="atLeast")


def phu_luc_canh_trai(doc):
    """Phụ lục B nhiều đường dẫn dài: căn trái để chữ không bị giãn."""
    h1 = [i for i, p in enumerate(doc.paragraphs) if p.style.name == "Heading 1"]
    for p in doc.paragraphs[h1[-1]:]:
        if p.style.name in ("Compact", "Body Text", "First Paragraph"):
            p.alignment = CAN.LEFT


def phan_trang(doc):
    """Ba phần: bìa không số, phần đầu i, ii, iii, nội dung từ 1."""
    cuoi = doc.element.body.sectPr
    for x in list(cuoi):
        cuoi.remove(x)
    con(cuoi, "w:pgSz", w=11906, h=16838)
    con(cuoi, "w:pgMar", top=1984, right=1417, bottom=1701, left=1417, header=850, footer=850, gutter=0)
    moc = [p for p in doc.paragraphs if p.text == "@@PHAN@@"]
    assert len(moc) == 2
    for p, kieu in zip(moc, (None, "lowerRoman")):
        for r in list(p._p):
            if r.tag != qn("w:pPr"):
                p._p.remove(r)
        s = deepcopy(cuoi)
        if kieu:
            con(s, "w:pgNumType", fmt=kieu, start=1)
        p.style = doc.styles["Chu bang"]
        p._p.get_or_add_pPr().append(s)
    con(cuoi, "w:pgNumType", fmt="decimal", start=1)
    for i, s in enumerate(doc.sections):
        s.header.is_linked_to_previous = s.footer.is_linked_to_previous = False
        if i == 0:
            continue
        for khung in (s.header, s.footer):
            p = khung.paragraphs[0]
            p.style = doc.styles["Chu bang"]
            if khung is s.footer or "ftr" in khung._element.tag:
                p.alignment = CAN.CENTER
                p._p.extend(truong("PAGE", "1"))
            else:
                p.paragraph_format.tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT)
                p._p.extend([run("Tiểu luận IT5440"), run(tab=True), run("Nhóm M3 · Đề tài 1TT")])


def tao(ra, trang):
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        mau = tmp / "mau.docx"
        mau.write_bytes(subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], capture_output=True, check=True).stdout)
        kieu_mau(mau)
        (tmp / "so").write_text("".join(f"{k}\t{n}\n" for k, n in khoa_so().items()))
        pandoc(nguon(), MD, "docx", "--lua-filter", str(HERE / "loc_word.lua"), "--reference-doc", str(mau),
               "-o", str(tmp / "tho.docx"), env={**os.environ, "SO_TRICH_DAN": str(tmp / "so")})
        doc = Document(str(tmp / "tho.docx"))
    id_pl = danh_so(doc)
    muc, bang, hinh = muc_va_dau_de(doc, id_pl)
    chen_danh_muc(doc, "@@TOC@@", 'TOC \\o "1-3" \\h \\z \\u', [(f"toc {lv}", t, b) for lv, t, b in muc], trang)
    chen_danh_muc(doc, "@@BANG@@", 'TOC \\h \\z \\c "Bảng"', [("table of figures", t, b) for t, b in bang], trang)
    chen_danh_muc(doc, "@@HINH@@", 'TOC \\h \\z \\c "Hình"', [("table of figures", t, b) for t, b in hinh], trang)
    bang_bieu(doc)
    bang_ky_ten(doc)
    phu_luc_canh_trai(doc)
    phan_trang(doc)
    cp = doc.core_properties
    cp.title, cp.author, cp.language, cp.comments = lenh("tenDeTai"), "Nhóm M3", "vi-VN", ""
    doc.save(str(ra))
    return muc, bang, hinh


# ---------- số trang, kiểm ----------

def gon(s):
    return re.sub(r"\W+", "", s).lower()


def tim_trang(pdf, muc, bang, hinh):
    """Trang của từng đề mục, bảng, hình trong bản PDF đổi từ Word."""
    import pymupdf
    d = pymupdf.open(str(pdf))
    chu = [gon(p.get_text()) for p in d]
    # đề mục không số của phần đầu đứng ngay dưới dòng đầu trang; các trang trước chương 1 đánh số La Mã
    mo = [c.split(gon("Đề tài 1TT"), 1)[-1].lstrip("ivx") for c in chu]
    dau = next(i for i, c in enumerate(mo) if c.startswith(gon("Danh mục từ viết tắt"))) + 1
    trang = {}
    la_ma = lambda n: "".join(("", "i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix")[n % 10] if k == 0 else "x" * (n // 10) for k in (1, 0))
    i, thieu = 1, []
    for lv, t, b in muc:
        if re.match(r"(Chương|Phụ lục|\d|[A-Z]\.)", t) or t == "Tài liệu tham khảo":
            i = max(i, dau)
            tr = next((j for j in range(i, len(d)) if gon(t) in chu[j]), None)
        else:
            tr = next((j for j in range(1, dau) if mo[j].startswith(gon(t))), None)
        if tr is None:
            thieu.append(t)
            continue
        i = tr if tr >= dau else i
        trang[b] = tr - dau + 1 if tr >= dau else la_ma(tr)
    i = dau
    for ds in (bang, hinh):
        i = dau
        for t, b in ds:
            tr = next((j for j in range(i, len(d)) if gon(t)[:60] in chu[j]), None)
            if tr is None:
                thieu.append(t)
                continue
            i, trang[b] = tr, tr - dau + 1
    if thieu:
        print("không thấy trang:", *thieu, sep="\n  ")
    return trang, len(d)


def kiem(doc_path):
    doc = Document(str(doc_path))
    loi = []
    # số và tên bảng, hình trùng danh mục của bản PDF
    for tep, kieu, loai in (("main.lot", "Table Caption", "Bảng"), ("main.lof", "Image Caption", "Hình")):
        pdf = re.findall(r"\\numberline \{([\w.]+)\}", (TEX / tep).read_text(encoding="utf-8"))
        word = [re.match(loai + r" ([\w.]+?)\.\s", p.text).group(1) for p in doc.paragraphs if p.style.name == kieu]
        if pdf != word:
            loi.append(f"{loai}: PDF {len(pdf)} mục, Word {len(word)} mục, số không trùng")
        print(f"{loai}: {len(word)} mục, trùng PDF: {pdf == word}")
    # mọi từ trong chương phải có trong bản Word
    md = "\n\n".join(doc_chuong(c) for c in CHUONG + PHU_LUC)
    md = re.sub(r"\\cite[tp]?\{[^}]*\}", "", md)
    tu = lambda s: Counter(re.findall(r"[^\W_]+", s))
    a = tu(pandoc(md, MD, "plain"))
    tho = " ".join("".join(x.text or "" for x in p.iter(qn("w:t"))) for p in doc.element.body.iter(qn("w:p")))
    b = tu(tho)
    thieu = {k: n - b[k] for k, n in a.items() if n > b[k]}
    print(f"từ trong chương: {sum(a.values())}; thiếu trong Word: {sum(thieu.values())} {dict(list(thieu.items())[:12])}")
    if thieu:
        loi.append("thiếu chữ")
    so = len(khoa_so())
    tl = sum(p.style.name == "Tai lieu" for p in doc.paragraphs)
    print(f"tài liệu tham khảo: {tl}/{so}")
    for dau, sai in (("mẫu @@", "@@" in tho), ("LaTeX sót", re.search(r"\\(cite|begin|textbf|emph|newblock)", tho)),
                     ("tên cấm", TEN_CAM.search(tho)), ("số trang trống", any(p.text.endswith("\t000") for p in doc.paragraphs)), ("tài liệu", tl != so)):
        if sai:
            loi.append(dau)
    print("Lỗi:", "; ".join(loi) or "không")
    return not loi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ra", type=Path, default=RA)
    ap.add_argument("--pdf-cmd", help="lệnh đổi docx sang PDF, dùng {docx} và {thu_muc}")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--hinh", action="store_true")
    a = ap.parse_args()
    if a.hinh:
        return ve_hinh()
    ban = subprocess.run(["pandoc", "--version"], capture_output=True, text=True).stdout.split()[1]
    if int(ban.split(".")[0]) < 3:
        sys.exit(f"cần pandoc >= 3, máy đang dùng {ban}")
    if not a.check:
        ds = tao(a.ra, {})
        if a.pdf_cmd:
            for luot in (1, 2):
                with tempfile.TemporaryDirectory(dir=os.environ.get("THU_MUC_TAM")) as tmp:
                    os.chmod(tmp, 0o777)
                    subprocess.run(shlex.split(a.pdf_cmd.format(docx=a.ra, thu_muc=tmp)), check=True, stdout=subprocess.DEVNULL)
                    trang, n = tim_trang(next(Path(tmp).glob("*.pdf")), *ds)
                if luot == 2:
                    assert trang == cu, "số trang đổi giữa hai lượt"
                    break
                cu = trang
                tao(a.ra, trang)
            print(f"{a.ra.name}: {n} trang khi đổi bằng LibreOffice")
    sys.exit(0 if kiem(a.ra) else 1)


if __name__ == "__main__":
    main()
