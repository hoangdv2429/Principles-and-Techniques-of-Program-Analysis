"""BG-19: ghép slide bảo vệ của cả nhóm thành slide_bao_ve.pptx, theo chuẩn của slide báo cáo tiến độ lần 1.

Chuẩn lần 1 (Hoàng chọn 17/12): mẫu HUST 4:3, Times New Roman, thẻ đỏ/hồng/xám, nhãn phần ở góc phải mỗi slide,
mạch 5 phần (Bài toán, Câu hỏi và cách giải quyết, Cơ sở lý thuyết, Kết quả, Kết luận), "Xin cảm ơn",
tài liệu tham khảo, phụ lục; ghi chú có thời lượng gợi ý và "NẾU BỊ HỎI".

- Khung (layout, nền, logo, chữ bìa): lấy từ Presentation/Report_1/*.pptx.
- Slide của Hoàng: dựng ở đây; số từ data.json, lời nói từ loi_noi.md.
- Slide của sáu bạn: đọc slides.md hoặc slides.pptx trong work/WS<n>/bao_ve/, dàn trang lại theo chuẩn lần 1,
  không đổi chữ (--check so từng từ). Slide TO-BE của Hào tách thành hai: hình và chữ.
- Ghi chú: lời nói và câu hỏi dự kiến trong loi_noi.md của từng người, thêm hỏi đáp của Hoàng (../tra_loi_bao_ve.md).

Bạn nào sửa slide thì chạy lại script này; không sửa tay file pptx.

  python ghep_slide.py            # cần python-pptx; chạy từ bất kỳ đâu
  python ghep_slide.py --check    # chỉ kiểm: đủ chữ của từng người, không có tên riêng (quy tắc 9)
"""
import copy
import datetime
import importlib.util
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

from lxml import etree
from PIL import Image, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_THEME_COLOR as TC
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import CONTENT_TYPE as CT
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.parts.chart import ChartPart
from pptx.parts.embeddedpackage import EmbeddedXlsxPart
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = HERE / "slide_bao_ve.pptx"
MAU_LAN1 = ROOT / "Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx"
INFO = ROOT / "work/WS5-luu/bao_cao/latex/info.tex"  # tên đề tài, giảng viên (dùng chung với báo cáo)
NGAY = "19/12/2026"

NGUOI = {
    "WS1-hoang": "Đỗ Việt Hoàng", "WS2-hien": "Nguyễn Thị Thu Hiền", "WS3-thuyanh": "Đinh Thuỳ Anh",
    "WS4-hao": "Đoàn Chính Hào", "WS5-luu": "Ngô Văn Tấn Lưu", "WS6-viet": "Trần Tuấn Việt",
    "WS7-duy": "Lê Hoàng Duy",
}

PHAN = {  # 5 phần như lần 1 -> dòng mô tả ở slide Nội dung
    "1 · Bài toán": "Test đạt chưa chắc bắt được lỗi; hiện trạng và quy trình",
    "2 · Câu hỏi và cách giải quyết": "Bốn câu hỏi nghiên cứu, bốn đóng góp, thiết kế thí nghiệm",
    "3 · Cơ sở lý thuyết": "Khái niệm Chương 9, khoảng trống tài liệu, nguyên tắc",
    "4 · Kết quả": "Cải tiến; RQ1–RQ3; đặc tả UT và bộ kiểm chứng (RQ4)",
    "5 · Kết luận": "Bốn câu trả lời, việc bộ phận dùng được, bước tiếp theo",
}
P1, P2, P3, P4, P5 = PHAN

# Thứ tự trình bày: (phần, thư mục, slide số, hàm dựng). Đổi thứ tự thì sửa ở đây.
THU_TU = [
    ("Mở đầu", "WS1-hoang", 1, "trang_bia"),
    ("Mở đầu", "WS1-hoang", 2, "noi_dung"),
    (P1, "WS1-hoang", 3, "bai_toan"),
    (P1, "WS4-hao", 1, "boi_canh"),
    (P1, "WS5-luu", 1, "hien_trang"),
    (P1, "WS5-luu", 2, "as_is"),
    (P1, "WS4-hao", 2, "to_be_hinh"),
    (P1, "WS4-hao", 2, "to_be_chu"),
    (P2, "WS7-duy", 1, "bon_rq"),
    (P2, "WS7-duy", 2, "thiet_ke"),
    (P3, "WS1-hoang", 4, "khai_niem"),
    (P3, "WS2-hien", 1, "the_2x2"),
    (P3, "WS2-hien", 2, "the_2x2"),
    (P4, "WS1-hoang", 5, "cai_tien"),
    (P4, "WS2-hien", 3, "ket_qua_rq1"),
    (P4, "WS6-viet", 1, "the_2x2"),
    (P4, "WS7-duy", 3, "rq3_gioi_han"),
    (P4, "WS5-luu", 3, "nen_devbench"),
    (P4, "WS4-hao", 3, "case_devbench"),
    (P4, "WS3-thuyanh", 1, "luoi_415"),
    (P4, "WS3-thuyanh", 2, "a_aplus"),
    (P4, "WS3-thuyanh", 3, "ba_viec"),
    (P4, "WS6-viet", 2, "bg09"),
    (P4, "WS4-hao", 4, "bg10"),
    (P5, "WS1-hoang", 6, "bon_tra_loi"),
    (P5, "WS1-hoang", 7, "dung_duoc"),
    (P5, "WS1-hoang", 8, "cam_on"),
]

# Chỗ một slide nhắc tới số slide của chính người đó: đổi sang số trong deck chung.
NHAC_SLIDE = {("WS7-duy", 1): ("(slide 3)", ("WS7-duy", 3))}
# Slide TO-BE tách làm hai: câu đầu của lời nói cho slide thứ hai.
TACH_LOI = {("WS4-hao", 2): "Về ngưỡng,"}
# Câu hỏi dự kiến -> slide, theo thứ tự câu trong loi_noi.md của từng người (Hoàng: tra_loi_bao_ve.md).
HOI = {
    "WS1-hoang": [("WS6-viet", 2)] * 5 + [("WS4-hao", 2)] + [("WS1-hoang", 7)] * 2 + [("WS6-viet", 2), ("WS1-hoang", 7)],
    "WS2-hien": [("WS2-hien", n) for n in (3, 3, 3, 3, 2, 2, 1, 1)],
    "WS3-thuyanh": [("WS3-thuyanh", n) for n in (1, 1, 1, 2, 2, 2)],
    "WS4-hao": [("WS4-hao", n) for n in (1, 2, 2, 3, 3, 3, 4, 4, 4, 3)],
    "WS5-luu": [("WS5-luu", n) for n in (1, 1, 1, 2, 2, 3, 3)],
    "WS6-viet": [("WS6-viet", 2)],
    "WS7-duy": [("WS7-duy", n) for n in (1, 2, 1, 3)],
}


def goi(ws):
    return "Thuỳ Anh" if ws == "WS3-thuyanh" else NGUOI[ws].split()[-1]


def so_trong_deck(ws, n):
    return next(i for i, (_, a, b, _) in enumerate(THU_TU, 1) if (a, b) == (ws, n))


# Bảng màu của slide lần 1
INK, CHI, RED, PINK, GREY, LINE, CAM, WHITE = (
    "262626", "595959", "C00000", "FBE9E9", "F2F2F2", "A6A6A6", "D98E04", "FFFFFF")
THEME = dict(dk2=INK, lt2=GREY, accent1=RED, accent2=PINK, accent3=CHI, accent4=LINE, accent5=CAM, accent6="7F7F7F")
MAU_THEME = {INK: TC.TEXT_2, GREY: TC.BACKGROUND_2, RED: TC.ACCENT_1, PINK: TC.ACCENT_2, CHI: TC.ACCENT_3,
             LINE: TC.ACCENT_4, CAM: TC.ACCENT_5, WHITE: TC.BACKGROUND_1}
FONT, MONO = "Times New Roman", "Courier New"
X0, X1, Y0, Y1 = 0.5, 9.5, 1.05, 6.7   # vùng nội dung (inch), khổ 10 x 7,5 như lần 1
NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"


# ---------- đo chữ (TeX Gyre Termes/Cursor cùng độ rộng với Times New Roman/Courier New) ----------

TG = Path("/usr/share/texmf/fonts/opentype/public/tex-gyre")
_fonts = {}


def font(bold=False, italic=False, mono=False):
    k = (bool(bold), bool(italic), bool(mono))
    if k not in _fonts:
        kieu = {(0, 0): "regular", (1, 0): "bold", (0, 1): "italic", (1, 1): "bolditalic"}[(int(bool(bold)), int(bool(italic)))]
        _fonts[k] = ImageFont.truetype(str(TG / f"texgyre{'cursor' if mono else 'termes'}-{kieu}.otf"), 200)
    return _fonts[k]


def rong(text, size, bold=False, italic=False, mono=False):
    """Độ rộng (inch) của một dòng chữ cỡ size pt."""
    return font(bold, italic, mono).getlength(text) / 200 * size / 72


def so_dong(runs, size, width):
    """Số dòng khi xuống dòng theo từ. runs: [(chữ, {b,i,m})]."""
    tu, dong, x = [], 1, 0.0
    for text, f in runs:
        for manh in re.findall(r"\s+|\S+", text):
            tu.append((manh, f))
    i = 0
    while i < len(tu):
        if tu[i][0].isspace():
            x += rong(" ", size)
            i += 1
            continue
        w, j = 0.0, i
        while j < len(tu) and not tu[j][0].isspace():  # một từ có thể gồm nhiều run
            t, f = tu[j]
            w += rong(t, size, f.get("b"), f.get("i"), f.get("m"))
            j += 1
        if x > 0 and x + w > width:
            dong, x = dong + 1, 0.0
        while w > width:                                # từ dài hơn cả dòng
            dong, w = dong + 1, w - width
        x += w
        i = j
    return dong


def cao(paras, size, width, sau=0.35):
    """Chiều cao (inch) của các đoạn; sau = khoảng cách sau đoạn, tính theo cỡ chữ."""
    h = 0.0
    for p in paras:
        s = size * p.get("k", 1)
        h += so_dong(p["runs"], s, width - (0.22 if p.get("bullet") else 0)) * s * 1.2 / 72 + sau * size / 72
    return h - (sau * size / 72 if paras else 0)


def vua(paras, width, height, tu=20, den=12):
    s = tu
    while s > den and cao(paras, s, width) > height:
        s -= 0.5
    if cao(paras, s, width) > height:
        raise SystemExit(f"tràn chữ ở cỡ {s}: {paras[0]['runs'][0][0][:60]!r} "
                         f"({cao(paras, s, width):.2f} > {height:.2f} inch)")
    return s


# ---------- đọc markdown ----------

def runs_md(s):
    """**đậm**, *nghiêng*, `mã` -> [(chữ, định dạng)]."""
    s = s.replace("\\|", "|")
    out, f, i = [], {}, 0
    buf = ""

    def day():
        nonlocal buf
        if buf:
            out.append((buf, dict(f)))
            buf = ""
    while i < len(s):
        if s.startswith("**", i):
            day(); f["b"] = not f.get("b"); i += 2
        elif s[i] == "*":
            day(); f["i"] = not f.get("i"); i += 1
        elif s[i] == "`":
            day(); f["m"] = not f.get("m"); i += 1
        else:
            buf += s[i]; i += 1
    day()
    return [(t, {k: v for k, v in g.items() if v}) for t, g in out]


def md_goc(ws, n):
    """Nguyên văn một slide markdown (kể cả tiêu đề), đã đổi số slide được nhắc tới."""
    t = (ROOT / f"work/{ws}/bao_ve/slides.md").read_text(encoding="utf-8")
    t = re.search(rf"(?ms)^# Slide {n}\s*[–-]\s*(.*?)(?=^# Slide |\Z)", t).group(1)
    if (ws, n) in NHAC_SLIDE:
        cu, dich = NHAC_SLIDE[ws, n]
        if t.count(cu) != 1:
            raise SystemExit(f"{ws} slide {n}: cần đúng một chỗ {cu!r}")
        t = t.replace(cu, f"(slide {so_trong_deck(*dich)})")
    return t


def doc_slides_md(ws):
    """-> {số: dict(title, blocks)}; block = (loại, dữ liệu)."""
    path, out = ROOT / f"work/{ws}/bao_ve/slides.md", {}
    for n in re.findall(r"(?m)^# Slide (\d+)", path.read_text(encoding="utf-8")):
        title, than = md_goc(ws, int(n)).split("\n", 1)
        blocks, lines, i = [], than.splitlines(), 0
        while i < len(lines):
            ln = lines[i].rstrip()
            if not ln.strip():
                i += 1
            elif ln.startswith("- "):
                items = []
                while i < len(lines) and lines[i].startswith("- "):
                    items.append(runs_md(lines[i][2:].strip())); i += 1
                blocks.append(("bullets", items))
            elif ln.startswith("|"):
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    cells = re.split(r"(?<!\\)\|", lines[i].strip())[1:-1]
                    if not all(re.fullmatch(r"\s*:?-+:?\s*", c) for c in cells):
                        rows.append([runs_md(c.strip()) for c in cells])
                    i += 1
                blocks.append(("table", rows))
            elif m := re.match(r"!\[(.*?)\]\((.*?)\)", ln):
                blocks.append(("image", (m.group(1), (path.parent / m.group(2)).resolve()))); i += 1
            elif ln.startswith("Nguồn:"):
                blocks.append(("source", runs_md(ln))); i += 1
            elif re.fullmatch(r"\*\*[^*]+\*\*", ln.strip()):
                blocks.append(("head", runs_md(ln.strip()))); i += 1
            else:
                blocks.append(("para", runs_md(ln.strip()))); i += 1
        out[int(n)] = dict(title=title.strip(), blocks=blocks)
    return out


def tach_dau(runs):
    """Tách phần dẫn (đậm ở đầu, hoặc chữ trước ': ' đầu tiên) khỏi phần còn lại."""
    if runs and runs[0][1].get("b") and len(runs) > 1 and re.match(r"\s*[:.(]", runs[1][0]) is not None \
            or runs and runs[0][1].get("b") and runs[0][0].rstrip().endswith((":", ".")):
        dau = runs[0][0].strip().rstrip(":")
        con = [(re.sub(r"^\s*:?\s*", "", runs[1][0]), runs[1][1])] + runs[2:]
        return [(dau, {"b": True})], con
    n, mo = 0, 0
    for k, (t, f) in enumerate(runs):
        for j, c in enumerate(t):
            mo += (c == "(") - (c == ")")
            if c == ":" and mo == 0 and not f.get("m") and t[j + 1:j + 2] == " " and n + j <= 110:
                dau = [(a, {**g, "b": True}) for a, g in runs[:k]] + ([(t[:j], {**f, "b": True})] if t[:j] else [])
                con = ([(t[j + 2:], f)] if t[j + 2:] else []) + runs[k + 1:]
                m = re.fullmatch(r"(.+?) (\(.*\))", "".join(a for a, _ in dau))
                if m and len(m.group(0)) > 30:  # chú thích dài trong ngoặc: để ở phần nội dung
                    dau, con = [(m.group(1), {"b": True})], [(m.group(2) + ": ", {})] + con
                if sum(len(a) for a, _ in dau) > 50:  # câu dài, không phải phần dẫn
                    return None, runs
                return dau, con
        n += len(t)
        if n > 110:
            break
    return None, runs


def doc_loi_noi(ws):
    """-> {số slide: lời nói}; bỏ câu chuyển ý vì thứ tự ghép khác."""
    t = (HERE / "loi_noi.md" if ws == "WS1-hoang"
         else ROOT / f"work/{ws}/bao_ve/loi_noi.md").read_text(encoding="utf-8")
    if ws == "WS6-viet":  # hai đoạn, mỗi đoạn một slide
        doan = [p.strip() for p in t.split("\n## ")[0].split("\n\n")[1:] if p.strip()]
        if len(doan) != 2:
            raise SystemExit(f"loi_noi.md của WS6 có {len(doan)} đoạn, cần 2")
        return {1: doan[0], 2: doan[1]}
    out = {}
    for m in re.finditer(r"(?ms)^#{2,3} Slide (\d+)\b[^\n]*\n(.*?)(?=^#{2,3} |\Z)", t):
        dong = []
        for ln in m.group(2).splitlines():
            if re.match(r"\*Chuyển ý:\*", ln):
                continue
            dong.append(re.sub(r"^>\s?", "", ln))
        out[int(m.group(1))] = re.sub(r"\n{2,}", "\n", "\n".join(dong)).strip().replace("`", "")
    return out


def bo_md(t):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    return re.sub(r"(?m)^- ", "• ", t.replace("**", "").replace("`", "")).strip()


def doc_hoi():
    """Câu hỏi dự kiến của từng người -> {(thư mục, slide): [(hỏi, đáp)]}."""
    out = {}
    for ws, cho in HOI.items():
        if ws == "WS1-hoang":
            t = (HERE.parent / "tra_loi_bao_ve.md").read_text(encoding="utf-8")
            cau = []
            for m in re.finditer(r"(?ms)^## Câu (\d+)(?: \(nhóm tự thêm\))?\. (.*?)\n(.*?)(?=^## |\Z)", t):
                dap = re.search(r"(?s)\*\*Trả lời\.\*\* (.*?)(?=\n\n\*\*(?:Căn cứ|Nguồn|Đường sửa|Hiện trạng|Giới hạn)|\Z)",
                                m.group(3)).group(1)
                dap = re.sub(r"\n+", "\n", dap)
                dap = re.sub(r" ?\[nếu kịp[^\]]*\]", "", dap)  # lời dặn khi soạn, không phải câu trả lời
                if "[điền" in dap:  # còn chỗ trống thì chỉ dẫn tới file
                    dap = "(câu này còn chỗ chờ điền)"
                cau.append((m.group(2), f"{dap} (căn cứ, giới hạn: tra_loi_bao_ve.md, câu {m.group(1)})"))
        else:
            t = (ROOT / f"work/{ws}/bao_ve/loi_noi.md").read_text(encoding="utf-8")
            if ws == "WS3-thuyanh":
                cau = re.findall(r"(?m)^- \*\*(.+?)\*\* (.+)$", t.split("## Nếu thầy hỏi")[1])
            elif ws == "WS6-viet":
                cau = [("Cổng 2 khác gì cho agent thấy code?", t.split("\n## ")[1].split("\n\n", 1)[1])]
            else:
                hang = re.findall(r"(?m)^\| (.+?) \| (.+?) \|$", t.split("## Câu hỏi có thể gặp")[1])
                cau = [h for h in hang if h[0] != "Câu hỏi" and not set(h[0]) <= set("- ")]
        if len(cau) != len(cho):
            raise SystemExit(f"{ws}: có {len(cau)} câu hỏi dự kiến, HOI ghi {len(cho)}")
        for (q, a), k in zip(cau, cho):
            out.setdefault(k, []).append((bo_md(q), bo_md(a)))
    return out


# ---------- dựng slide ----------

def to(fill, rgb):
    fill.solid()
    fill.fore_color.theme_color = MAU_THEME[rgb]


def khoi(s, x, y, w, h, nen, kieu=MSO_SHAPE.ROUNDED_RECTANGLE, vien=None, ten=None):
    sh = s.shapes.add_shape(kieu, Inches(x), Inches(y), Inches(w), Inches(h))
    if nen:
        to(sh.fill, nen)
    else:
        sh.fill.background()
    if vien:
        to(sh.line.fill, vien)
        sh.line.width = Pt(1)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    if kieu == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = min(0.09 / min(w, h), 0.5)
    if ten:
        sh.name = ten
    return sh


def ghi(tf, paras, size, rgb=INK, can=None, sau=0.3):
    """Ghi các đoạn vào text frame. para = dict(runs, bullet, k, rgb)."""
    tf.word_wrap = True
    for i, p in enumerate(paras):
        q = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        q.alignment = can if can is not None else PP_ALIGN.LEFT
        s = size * p.get("k", 1)
        if i < len(paras) - 1:
            q.space_after = Pt(round(sau * size, 1))
        if p.get("bullet"):
            pPr = q._p.get_or_add_pPr()
            pPr.set("marL", str(int(0.18 * 914400))); pPr.set("indent", str(-int(0.18 * 914400)))
            bu = etree.SubElement(pPr, qn("a:buFont")); bu.set("typeface", "Arial")
            bu = etree.SubElement(pPr, qn("a:buChar")); bu.set("char", "•")
        for t, f in p["runs"]:
            r = q.add_run()
            r.text = t
            r.font.size = Pt(round(s * 2) / 2)
            r.font.bold = bool(f.get("b"))
            r.font.italic = True if f.get("i") else None
            r.font.name = MONO if f.get("m") else FONT
            to(r.font.fill, f.get("c") or p.get("rgb") or rgb)


def hop(s, x, y, w, h, paras, size, rgb=INK, anchor=MSO_ANCHOR.TOP, can=None, ten=None, sau=0.3):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    ghi(tf, paras, size, rgb, can, sau)
    if ten:
        tb.name = ten
    return tb


def P(text, bullet=False, **f):
    d = dict(runs=runs_md(text) if isinstance(text, str) else text, bullet=bullet, k=f.pop("k", 1))
    rgb = f.pop("rgb", None)
    if f:
        d["runs"] = [(t, {**g, **f}) for t, g in d["runs"]]
    if rgb:
        d["rgb"] = rgb
    return d


# Bốn kiểu thẻ của slide lần 1: (nền, viền, chữ, chữ đầu thẻ)
KIEU = {"xam": (GREY, None, INK, RED), "hong": (PINK, None, INK, RED), "do": (RED, None, WHITE, WHITE),
        "vien": (WHITE, RED, INK, RED)}
LE, LE_D = 0.15, 0.1  # lề trong thẻ


def the(s, x, y, w, h, paras, size, kieu="xam", anchor=MSO_ANCHOR.TOP, can=None, ten=None, sau=0.3):
    """Một thẻ, chữ nằm ngay trong khối."""
    nen, vien, chu, _ = KIEU[kieu]
    sh = khoi(s, x, y, w, h, nen, vien=vien, ten=ten)
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = Inches(LE)
    tf.margin_top = tf.margin_bottom = Inches(LE_D)
    tf.vertical_anchor = anchor
    ghi(tf, paras, size, chu, can, sau)
    return sh


def co_dau(dau, con, kieu="xam", k=1.12):
    """Đoạn cho một thẻ: dòng đầu đậm + nội dung (runs hoặc danh sách đoạn)."""
    if con and not isinstance(con[0], dict):
        a, f = con[0]
        if dau and not f.get("m") and re.match(r"[^\W\d_]+(?![\w-]*\d)", a):  # dòng riêng thì viết hoa chữ đầu
            con = [(a[0].upper() + a[1:], f)] + con[1:]
        elif not dau and f.get("b"):  # không có dòng đầu: cụm đậm đầu tiên cùng màu với dòng đầu các thẻ khác
            con = [(a, {**f, "c": KIEU[kieu][3]})] + con[1:]
        con = [dict(runs=con)]
    return ([dict(runs=dau, k=k, rgb=KIEU[kieu][3])] if dau else []) + con


def gach(items):
    return [dict(runs=r, bullet=True) for r in items]


def luoi(s, items, x, y, w, h, cols, kieu=None, tu=14, den=11.5, gap=0.18, gian=0.3):
    """Lưới thẻ, một cỡ chữ cho cả lưới; items = [(dòng đầu, nội dung)]."""
    kieu = kieu or ["xam"] * len(items)
    rows = [list(zip(items[i:i + cols], kieu[i:i + cols])) for i in range(0, len(items), cols)]
    cw, hh = (w - gap * (cols - 1)) / cols, h - gap * (len(rows) - 1)

    def can_(size):
        return [max(cao(co_dau(*it, k), size, cw - 2 * LE, 0.3) for it, k in r) + 2 * LE_D + 0.06 for r in rows]
    size = tu
    while size > den and sum(can_(size)) > hh:
        size -= 0.5
    hs = can_(size)
    if sum(hs) > hh + 0.01:
        raise SystemExit(f"lưới thẻ tràn: {sum(hs):.2f} > {hh:.2f} ở cỡ {size}")
    du = min((hh - sum(hs)) / len(rows), gian)
    yy, i = y, 0
    for r, hr in zip(rows, hs):
        for c, (it, k) in enumerate(r):
            i += 1
            the(s, x + c * (cw + gap), yy, cw, hr + du, co_dau(*it, k), size, k, ten=f"Thẻ {i}")
        yy += hr + du + gap
    return yy - gap, size


def thanh(s, y, paras, kieu="hong", tu=14, x=X0, w=X1 - X0, h_max=0.8, ten="Thanh nhấn"):
    """Thanh nhấn chạy ngang (hồng hoặc đỏ). Trả về mép dưới."""
    size = vua(paras, w - 2 * LE, h_max - 0.2, tu, 11.5)
    h = cao(paras, size, w - 2 * LE, 0.3) + 0.26
    the(s, x, y, w, h, paras, size, kieu, MSO_ANCHOR.MIDDLE, ten=ten)
    return y + h


def vien_thuoc(s, x, y, w, h, paras, size, do=False, ten=None):
    """Nhãn bo tròn: nền đỏ, hoặc nền trắng."""
    sh = khoi(s, x, y, w, h, RED if do else WHITE, ten=ten)
    sh.adjustments[0] = 0.5
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = Inches(0.06)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    ghi(tf, paras, size, WHITE if do else CHI, PP_ALIGN.CENTER)
    return sh


def bang(s, rows, x, y, w, h_max, cot=None, tu=13, den=11, ten="Bảng", dau=True, dam=True, dem=0.06):
    """Bảng kiểu lần 1: hàng đầu đỏ, hàng xen xám. Trả về (mép dưới, cỡ chữ)."""
    nc = len(rows[0])
    tong = [max(2.5, *(sum(len(t) for t, _ in r[c]) for r in rows)) for c in range(nc)]
    cot = cot or [v ** 0.6 for v in tong]
    ws = [w * v / sum(cot) for v in cot]
    mx, my = 0.08, 0.04
    can_ = [max(rong(u, tu, True) for r in rows for t, _ in (r[c] or [(" ", {})]) for u in t.split() or [" "]) + 2 * mx + 0.05
            for c in range(nc)]
    thieu = [max(0, a - b) for a, b in zip(can_, ws)]
    rong_nhat = ws.index(max(ws))
    ws = [a if b else c for a, b, c in zip(can_, thieu, ws)]
    ws[rong_nhat] -= sum(thieu)

    def hang(size):
        return [max(cao([dict(runs=[(t, {**f, "b": f.get("b") or dau and i == 0}) for t, f in c] or [(" ", {})])],
                        size, ws[k] - 2 * mx) for k, c in enumerate(r)) + 2 * my + dem for i, r in enumerate(rows)]
    size = tu
    while size > den and sum(hang(size)) > h_max:
        size -= 0.5
    hs = hang(size)
    if sum(hs) > h_max + 0.01:
        raise SystemExit(f"bảng tràn: {sum(hs):.2f} > {h_max:.2f}")
    gf = s.shapes.add_table(len(rows), nc, Inches(x), Inches(y), Inches(w), Inches(sum(hs)))
    gf.name = ten
    tb = gf.table
    tb.horz_banding, tb.first_row = False, dau
    for k, v in enumerate(ws):
        tb.columns[k].width = Inches(v)
    so = [all(re.fullmatch(r"[\d\s/%(),.+→–-]*", "".join(t for t, _ in r[c])) for r in rows[1:]) for c in range(nc)]
    for i, r in enumerate(rows):
        tb.rows[i].height = Inches(hs[i])
        for k, c in enumerate(r):
            cell = tb.cell(i, k)
            cell.margin_left = cell.margin_right = Inches(mx)
            cell.margin_top = cell.margin_bottom = Inches(my)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            la_dau = dau and i == 0
            to(cell.fill, RED if la_dau else (GREY if (i % 2 == 0) == dau else WHITE))
            tcPr = cell._tc.get_or_add_tcPr()
            for j, canh in enumerate(("lnL", "lnR", "lnT", "lnB")):
                ln = etree.Element(qn(f"a:{canh}")); ln.set("w", "9525")
                etree.SubElement(etree.SubElement(ln, qn("a:solidFill")), qn("a:srgbClr")).set("val", "BFBFBF")
                tcPr.insert(j, ln)
            runs = [(t, {**f, "b": True}) for t, f in c] if la_dau or k == 0 and dam else c
            ghi(cell.text_frame, [dict(runs=runs or [("", {})])], size,
                WHITE if la_dau else RED if k == 0 and dam else INK, PP_ALIGN.CENTER if so[k] and k else None)
    return y + sum(hs), size


def slide_moi(prs, layout, title, phan=None, ws=None):
    s = prs.slides.add_slide(prs.slide_layouts.get_by_name(layout))
    for ph in list(s.placeholders):
        if ph.placeholder_format.type != 1:
            ph._element.getparent().remove(ph._element)
    if title:
        tf, size = s.shapes.title.text_frame, 24 if layout == "1_Title Only" else 26
        while rong(title, size, True) > s.shapes.title.width / 914400 - 0.45 and size > 18:
            size -= 1
        if rong(title, size, True) > s.shapes.title.width / 914400 - 0.3:
            raise SystemExit(f"tiêu đề dài quá một dòng: {title!r}")
        r = tf.paragraphs[0].add_run()
        r.text, r.font.size, r.font.bold = title, Pt(size), True
        if layout == "1_Title Only":
            to(r.font.fill, RED)
    for ph in s.slide_layout.placeholders:  # số trang, người trình bày: placeholder của mẫu
        loai = ph.placeholder_format.type
        if loai == 13 or loai == 15 and ws:
            el = copy.deepcopy(ph._element)
            ls = el.find(".//" + qn("a:lstStyle"))
            for c in list(ls):
                ls.remove(c)
            s.shapes._spTree.append(el)
            if loai == 13:
                el.findall(".//" + qn("a:t"))[0].text = str(len(prs.slides))
            else:
                p = el.find(".//" + qn("a:p"))
                for c in list(p):
                    p.remove(c)
                etree.SubElement(p, qn("a:pPr")).set("algn", "ctr")
                r = etree.SubElement(p, qn("a:r"))
                rp = etree.SubElement(r, qn("a:rPr")); rp.set("lang", "vi-VN"); rp.set("sz", "1100"); rp.set("b", "0")
                etree.SubElement(etree.SubElement(rp, qn("a:solidFill")), qn("a:schemeClr")).set("val", "accent3")
                etree.SubElement(rp, qn("a:latin")).set("typeface", FONT)
                etree.SubElement(r, qn("a:t")).text = NGUOI[ws]
    if phan in PHAN:  # nhãn phần ở góc phải, như lần 1
        hop(s, 5.0, 0.785, 4.5, 0.2, [P(phan, b=True)], 10.5, RED, can=PP_ALIGN.RIGHT, ten="Nhãn phần")
    return s


def nguon(s, blocks):
    """Dòng Nguồn ở chân slide; trả về (khối còn lại, mép dưới của vùng nội dung)."""
    ng = [b for k, b in blocks if k == "source"]
    if ng:
        paras = [dict(runs=ng[0])]
        size = vua(paras, X1 - X0, 0.34, 10, 8)
        hop(s, X0, 6.5, X1 - X0, 0.34, paras, size, CHI, MSO_ANCHOR.BOTTOM, ten="Nguồn")
    return [(k, b) for k, b in blocks if k != "source"], 6.42 if ng else Y1


# ---------- slide của Hiền, Hào, Việt, Duy (markdown) ----------

def mo_md(prs, phan, ws, n, D, ten=None):
    sl = D["md"][ws][n]
    s = slide_moi(prs, "1_Section Header", ten or sl["title"], phan, ws)
    b, day = nguon(s, sl["blocks"])
    return s, b, day


def the_2x2(prs, phan, ws, n, D):
    s, b, day = mo_md(prs, phan, ws, n, D)
    items = [tach_dau(r) for r in b[0][1]]
    kieu = {("WS2-hien", 1): ["xam", "xam", "hong", "hong"], ("WS2-hien", 2): ["xam"] * 3 + ["hong"],
            ("WS6-viet", 1): ["hong", "xam", "xam", "hong"]}[ws, n]
    _, size = luoi(s, items, X0, Y0, X1 - X0, day - Y0, 2, kieu, tu=17, gian=0.35)
    return s, [size]


def bg09(prs, phan, ws, n, D):
    s, b, day = mo_md(prs, phan, ws, n, D)
    items = [tach_dau(r) for r in b[0][1]]
    _, size = luoi(s, items, X0, Y0, X1 - X0, day - Y0, 2, ["xam", "do", "hong", "xam", "hong", "xam"], tu=16)
    return s, [size]


def ket_qua_rq1(prs, phan, ws, n, D):
    s, b, day = mo_md(prs, phan, ws, n, D)
    y = thanh(s, Y0, [dict(runs=b[0][1][0])], "do", 16, h_max=1.2, ten="Kết quả chính")
    _, size = luoi(s, [tach_dau(r) for r in b[0][1][1:]], X0, y + 0.18, X1 - X0, day - y - 0.18, 2, tu=16)
    return s, [size]


def boi_canh(prs, phan, ws, n, D):
    s, b, day = mo_md(prs, phan, ws, n, D)
    nhom = [(b[i][1], gach(b[i + 1][1])) for i in range(0, len(b), 2)]
    _, size = luoi(s, nhom, X0, Y0, X1 - X0, day - Y0, 1, ["xam", "hong", "xam"], tu=16)
    return s, [size]


def to_be_hinh(prs, phan, ws, n, D):
    s, b, day = mo_md(prs, phan, ws, n, D)
    ten = next(d for k, d in b if k == "image")[0]
    iw, ih = Image.open(HERE / "hinh/to_be.png").size
    w = min(X1 - X0, (day - Y0 - 0.35) * iw / ih)
    h = w * ih / iw
    pic = s.shapes.add_picture(str(HERE / "hinh/to_be.png"), Inches(5 - w / 2), Inches(Y0 + 0.05), Inches(w), Inches(h))
    pic.name = "Hình TO-BE"
    pic._element.nvPicPr.cNvPr.set("descr", ten)
    hop(s, X0, Y0 + h + 0.12, X1 - X0, 0.25, [P([(ten, {"i": True})])], 12, CHI, can=PP_ALIGN.CENTER, ten="Tên hình")
    return s, []


def to_be_chu(prs, phan, ws, n, D):
    s, b, day = mo_md(prs, phan, ws, n, D, D["md"][ws][n]["title"] + " (tiếp)")
    items = [tach_dau(r) for r in next(d for k, d in b if k == "bullets")]
    _, size = luoi(s, items, X0, Y0, X1 - X0, day - Y0, 2, ["xam", "xam", "hong", "xam"], tu=17, gian=0.35)
    return s, [size]


def bon_rq(prs, phan, ws, n, D):
    """Bảng 4 câu hỏi thành 4 thẻ, thang kết quả thành dải mũi tên."""
    s, b, day = mo_md(prs, phan, ws, n, D)
    para = b[0][1]
    nhan, rest = para[0][0].split(": ", 1)
    buoc, hien = [[]], [(rest, para[0][1])] + para[1:]
    for t, f in hien:
        for i, m in enumerate(t.split("→")):
            if i:
                buoc.append([])
            if m.strip():
                buoc[-1].append((m.strip(), f))
    hop(s, X0, Y0 - 0.02, X1 - X0, 0.25, [P(nhan + ":", b=True)], 13.5, ten="Tên thang")

    def hai_dong(c):  # bề rộng nhỏ nhất khi ngắt thành tối đa hai dòng
        w = c.split()
        return min(max(rong(" ".join(w[:k]), 11.5, True), rong(" ".join(w[k:]), 11.5, True)) for k in range(len(w)))
    can = [0.42 + hai_dong("".join(t for t, _ in x)) for x in buoc]
    gop, y = 0.13, Y0 + 0.3
    k = (X1 - X0 + gop * (len(buoc) - 1)) / sum(can)
    x = X0
    for i, (bb, c) in enumerate(zip(buoc, can)):
        do = bool(bb[0][1].get("b"))
        sh = khoi(s, x, y, c * k, 0.56, RED if do else GREY, MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON, ten=f"Khâu {i + 1}")
        sh.adjustments[0] = 0.3
        hop(s, x + (0.06 if i == 0 else 0.2), y, c * k - (0.22 if i == 0 else 0.36), 0.56, [dict(runs=bb)], 11.5,
            WHITE if do else INK, MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, f"Chữ khâu {i + 1}")
        x += c * k - gop
    rows = b[1][1]
    y += 0.66
    hop(s, X0, y, X1 - X0, 0.22, [P(" · ".join("".join(t for t, _ in c) for c in rows[0]), i=True)], 11, CHI, ten="Chú giải thẻ")
    y += 0.28
    gap, cw = 0.16, (X1 - X0 - 0.16) / 2
    the_ = []
    for r in rows[1:]:
        the_.append([dict(runs=[(t, {**f, "b": True}) for t, f in r[0]], k=1.45, rgb=RED),
                     dict(runs=[(t, {**f, "b": True}) for t, f in r[1]]), dict(runs=r[2])])
    size = 13.5
    while True:
        hs = [max(cao(the_[i + j], size, cw - 2 * LE, 0.25) for j in (0, 1)) + 0.26 for i in (0, 2)]
        if sum(hs) + gap <= day - y:
            break
        size -= 0.5
        if size < 11:
            raise SystemExit("bon_rq tràn")
    du = min((day - y - gap - sum(hs)) / 2, 0.25)
    for i, r in enumerate(rows[1:]):
        xx, yy = X0 + (i % 2) * (cw + gap), y + (hs[0] + du + gap if i > 1 else 0)
        the(s, xx, yy, cw, hs[i // 2] + du, the_[i], size, "hong" if i == 3 else "xam", ten=f"Thẻ RQ{i + 1}", sau=0.25)
        wn = sum(rong(t, 11, False, True) for t, _ in r[3]) + 0.25
        vien_thuoc(s, xx + cw - wn - 0.1, yy + 0.11, wn, 0.27, [dict(runs=r[3])], 11, ten=f"Loại bằng chứng RQ{i + 1}")
    return s, [size]


def thiet_ke(prs, phan, ws, n, D):
    s, b, day = mo_md(prs, phan, ws, n, D)
    paras = gach(b[1][1])
    hc = cao(paras, 13, X1 - X0 - 2 * LE, 0.3) + 0.28
    y, size = bang(s, b[0][1], X0, Y0, X1 - X0, day - Y0 - hc - 0.18, [1.5, 3, 2, 2.6], tu=14, dem=0.12)
    the(s, X0, y + 0.18, X1 - X0, hc, paras, 13, "hong", MSO_ANCHOR.MIDDLE, ten="Cách đọc số")
    return s, [size, 13]


def rq3_gioi_han(prs, phan, ws, n, D):
    s, b, day = mo_md(prs, phan, ws, n, D)
    cat = [i for i, (k, _) in enumerate(b) if k == "head"]
    trai, phai = b[cat[0]:cat[1]], b[cat[1]:]
    wl, wr = 5.25, 3.57
    paras = [dict(runs=trai[0][1])]
    hc = cao(paras, 14.5, wl)
    hop(s, X0, Y0, wl, hc, paras, 14.5, ten="Câu dẫn")
    y, _ = bang(s, trai[1][1], X0, Y0 + hc + 0.12, wl, 2.0, [1.5, 1.6, 1.6], tu=14, dem=0.14)
    paras = gach(trai[2][1])
    size = vua(paras, wl - 2 * LE, day - y - 0.18 - 0.26, 16, 12)
    the(s, X0, y + 0.18, wl, cao(paras, size, wl - 2 * LE, 0.3) + 0.28, paras, size, ten="Vì sao")
    paras = co_dau(phai[0][1], gach(phai[1][1]), "hong")
    size2 = vua(paras, wr - 2 * LE, day - Y0 - 0.3, 16, 12)
    the(s, X1 - wr, Y0, wr, cao(paras, size2, wr - 2 * LE, 0.3) + 0.3, paras, size2, "hong", ten="Giới hạn")
    return s, [size, size2]


def case_devbench(prs, phan, ws, n, D):
    s, b, day = mo_md(prs, phan, ws, n, D)
    paras = [dict(runs=b[0][1])]
    hc = cao(paras, 13, X1 - X0)
    hop(s, X0, Y0 - 0.02, X1 - X0, hc, paras, 13, ten="Mẫu")
    y, size = bang(s, b[1][1], X0, Y0 + hc + 0.1, X1 - X0, 1.8, [1.6] + [1.2] * 5, tu=14, dem=0.08)
    items = [tach_dau(r) for r in b[2][1]]
    _, size2 = luoi(s, items, X0, y + 0.18, X1 - X0, day - y - 0.18, 2, ["hong", "xam", "xam", "xam"], tu=14)
    return s, [size, size2]


def bg10(prs, phan, ws, n, D):
    s, b, day = mo_md(prs, phan, ws, n, D)
    paras = [dict(runs=b[0][1])]
    hc = cao(paras, 13, X1 - X0)
    hop(s, X0, Y0 - 0.02, X1 - X0, hc, paras, 13, ten="Cách làm")
    y, size = bang(s, b[1][1], X0, Y0 + hc + 0.1, X1 - X0, 2.0, [0.5, 7, 1.3], tu=14, dem=0.08)
    w = X1 - X0 - 2 * LE
    y_kien, gh = gach(b[2][1][:4]), [dict(runs=b[2][1][4])]
    size2 = 14.0
    while cao(y_kien, size2, w, 0.3) + cao(gh, size2, w) + 0.3 + 0.26 + 0.34 > day - y:
        size2 -= 0.5
    h = cao(y_kien, size2, w, 0.3) + 0.3
    the(s, X0, y + 0.18, X1 - X0, h, y_kien, size2, anchor=MSO_ANCHOR.MIDDLE, ten="Ý kiến")
    the(s, X0, y + h + 0.34, X1 - X0, cao(gh, size2, w) + 0.26, gh, size2, "hong", MSO_ANCHOR.MIDDLE, ten="Giới hạn")
    return s, [size, size2]


# ---------- slide của Lưu, Thuỳ Anh (pptx): lấy chữ, số, biểu đồ; dàn trang lại ----------

def mo_pptx(prs, phan, ws, n, D):
    sl = D["pptx"][ws].slides[n - 1]
    o = {sh.name: sh for sh in sl.shapes}
    chu = [sh.text_frame.text.strip() for sh in sl.shapes if sh.has_text_frame]
    title = (o["TextBox 2"] if ws == "WS5-luu" else
             next(ph for ph in sl.placeholders if ph.placeholder_format.type == 1)).text_frame.text
    s = slide_moi(prs, "1_Section Header", title, phan, ws)
    return s, sl, o, chu


def chep_chart(dst, src_part, mau_doi, k):
    goc = etree.fromstring(src_part.blob)
    for el in goc.iter():
        if isinstance(el.tag, str) and etree.QName(el).localname in ("rPr", "defRPr", "endParaRPr") and el.get("sz"):
            el.set("sz", str(round(int(el.get("sz")) * k / 50) * 50))
    for el in goc.iter(qn("a:srgbClr")):
        el.set("val", mau_doi.get(el.get("val"), el.get("val")))
    for el in goc.iter(qn("a:latin"), qn("a:ea"), qn("a:cs")):
        el.set("typeface", FONT)
    pkg = dst.part.package
    part = ChartPart.load(pkg.next_partname(ChartPart.partname_template), CT.DML_CHART, pkg,
                          etree.tostring(goc, xml_declaration=True, encoding="UTF-8", standalone=True))
    for r in src_part.rels.values():
        if r.reltype == RT.PACKAGE:
            rid = part.relate_to(EmbeddedXlsxPart.new(r.target_part.blob, pkg), RT.PACKAGE)
            part._element.find(qn("c:externalData")).set(qn("r:id"), rid)
    return dst.part.relate_to(part, RT.CHART)


def dat_chart(s, src_sh, x, y, w, h, mau_doi, k, ten):
    el = copy.deepcopy(src_sh._element)
    cel = el.find(".//" + qn("c:chart"))
    cel.set(qn("r:id"), chep_chart(s, src_sh.chart.part, mau_doi, k))
    s.shapes._spTree.append(el)
    gf = s.shapes[-1]
    gf.left, gf.top, gf.width, gf.height = (Inches(v) for v in (x, y, w, h))
    gf.name = ten


def hien_trang(prs, phan, ws, n, D):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D)
    rows = [[[(c.text_frame.text, {})] for c in r.cells] for r in o["Table 6"].table.rows]
    ng = o["TextBox 9"].text_frame.text
    _, day = nguon(s, [("source", [(ng, {})])])
    y, size = bang(s, rows, X0, Y0, X1 - X0, 3.9, [3.2, 4.2, 1.6], tu=15, dem=0.2)
    hop(s, X0, y + 0.25, X1 - X0, 0.3, [P(o["TextBox 7"].text_frame.text, b=True)], 16, ten="Tổng kết")
    thanh(s, y + 0.75, [P(o["Rectangle 8"].text_frame.text, b=True, rgb=RED)], tu=15.5, h_max=1.0)
    return s, [size]


def as_is(prs, phan, ws, n, D):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D)
    iw, ih = Image.open(HERE / "hinh/as_is.png").size
    w = 9.7
    h = w * ih / iw
    pic = s.shapes.add_picture(str(HERE / "hinh/as_is.png"), Inches(5 - w / 2), Inches(Y0 + 0.05), Inches(w), Inches(h))
    pic.name = "Hình AS-IS"
    pic._element.nvPicPr.cNvPr.set("descr", "Hình AS-IS: quy trình hiện tại từ RF tới UT code và các vòng review")
    items = []
    for a, b_, c in ((9, 10, 11), (14, 15, 16), (19, 20, 21)):
        t = [o[f"TextBox {i}"].text_frame.text for i in (a, b_, c)]
        items.append(([(t[0], {"b": True})], [P(t[1]), P(t[2], rgb=CHI, k=0.85)]))
    y, size = luoi(s, items, X0, Y0 + h + 0.3, X1 - X0, 2.75, 3, ["hong", "xam", "xam"], tu=16)
    paras = [P(o["TextBox 22"].text_frame.text)]
    hop(s, X0, y + 0.15, X1 - X0, 0.45, paras, vua(paras, X1 - X0, 0.45, 11, 9.5), CHI, ten="Nguồn")
    return s, [size]


def nen_devbench(prs, phan, ws, n, D):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D)
    dat_chart(s, o["Chart 18"], X0 - 0.05, Y0, 5.35, 4.2, {"2E8B57": LINE, "D98E04": RED}, 1.0, "Biểu đồ độ phủ")
    gap, x0, hh = 0.16, 5.95, 2.02
    cw = (X1 - x0 - gap) / 2
    for i, (a, b_) in enumerate(((7, 8), (10, 11), (13, 14), (16, 17))):
        so, chu = (o[f"TextBox {j}"].text_frame.text for j in (a, b_))
        the(s, x0 + (i % 2) * (cw + gap), Y0 + (i // 2) * (hh + gap), cw, hh,
            [P(so, b=True, rgb=RED, k=1.75)] + [P(chu.replace("\n", " "))], 13.5, "hong" if i == 1 else "xam",
            MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, f"Số {i + 1}")
    thanh(s, Y0 + 2 * hh + gap + 0.25, [P(o["Rectangle 19"].text_frame.text, b=True, rgb=RED)], tu=15, h_max=1.0)
    return s, []


def luoi_415(prs, phan, ws, n, D):
    """Lưới 415 ô: chép nguyên các khối, đổi màu; xám và cam giữ vì lời nói nhắc hai màu này."""
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D)
    doi = {"accent1": "accent4", "accent2": "accent5", "accent3": "accent1", "accent4": "tx2", "tx1": "tx2"}
    for sh in sl.shapes:
        if sh.is_placeholder:
            continue
        el = copy.deepcopy(sh._element)
        for e in el.iter(qn("a:schemeClr")):
            e.set("val", doi.get(e.get("val"), e.get("val")))
        for e in el.iter(qn("a:latin"), qn("a:ea"), qn("a:cs")):
            e.set("typeface", FONT)
        for e in el.iter(qn("a:rPr")):
            if e.get("sz") in ("1100", "1200"):
                e.set("sz", "1350")
            elif e.get("sz") == "1400":
                e.set("sz", "1600")
        if sh.name == "Text 429":  # dòng cuối: đưa vào thanh nhấn
            continue
        s.shapes._spTree.append(el)
        moi = s.shapes[-1]
        k = 1.12 if sh.left < Inches(6) else 1.32  # khổ 4:3 cao hơn: giãn dọc lưới 12%, chú giải 32%
        moi.top = Emu(round(Inches(Y0) + (moi.top - Inches(1.1)) * k))
        if sh.width < Inches(0.2):
            moi.height = Emu(round(moi.height * k))
        elif sh.name == "Text 1":
            moi.width, moi.top = Inches(9), Inches(Y0)
        elif sh.name in ("Text 419", "Text 422", "Text 425", "Text 428"):
            moi.top, moi.height = moi.top - Inches(0.1), Inches(0.5)
            moi.text_frame.vertical_anchor = MSO_ANCHOR.TOP
    thanh(s, 5.65, [P(o["Text 429"].text_frame.text)], tu=14.5, h_max=0.8)
    return s, []


def a_aplus(prs, phan, ws, n, D):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D)
    dat_chart(s, o["kc_chart"], X0 - 0.05, Y0, 5.35, 4.35, {"15937F": RED, "2B3A55": "7F7F7F", "1B2333": INK}, 1.12, "Biểu đồ KC")
    x, w, h, gap = 5.95, X1 - 5.95, 1.36, 0.135
    for i, (a, b_) in enumerate(((2, 3), (5, 6), (8, 9))):
        so, chu = (o[f"Text {j}"].text_frame.text for j in (a, b_))
        the(s, x, Y0 + i * (h + gap), w, h, [P(so, b=True, rgb=RED, k=1.6), P(chu)], 13, ("hong", "xam", "vien")[i],
            MSO_ANCHOR.MIDDLE, ten=f"Thẻ {i + 1}", sau=0.15)
    thanh(s, Y0 + 3 * h + 2 * gap + 0.25, [P(o["Text 10"].text_frame.text)], tu=13.5, h_max=0.9)
    return s, []


def to_mau(blob, rgb):
    """Biểu tượng PNG một màu: tô lại."""
    im = Image.open(io.BytesIO(blob)).convert("RGBA")
    moi = Image.new("RGBA", im.size, tuple(int(rgb[i:i + 2], 16) for i in (0, 2, 4)) + (0,))
    moi.putalpha(im.getchannel("A"))
    out = io.BytesIO()
    moi.save(out, "PNG")
    out.seek(0)
    return out


def ba_viec(prs, phan, ws, n, D):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D)
    gap = 0.2
    w, h, y = (X1 - X0 - 2 * gap) / 3, 3.3, Y0 + 0.25
    for i, (a, b_) in enumerate(((2, 3), (5, 6), (8, 9))):
        x, icon = X0 + i * (w + gap), o[f"Image {i}"]
        the(s, x, y, w, h, [P("")], 12, "hong" if i == 2 else "xam", ten=f"Thẻ {i + 1}")
        pic = s.shapes.add_picture(to_mau(icon.image.blob, RED), Inches(x + 0.2), Inches(y + 0.25), Inches(0.65), Inches(0.65))
        pic.name = f"Biểu tượng {i + 1}"
        pic._element.nvPicPr.cNvPr.set("descr", icon._element.nvPicPr.cNvPr.get("descr"))
        hop(s, x + 0.2, y + 1.1, w - 0.35, 0.6, [P(o[f"Text {a}"].text_frame.text, b=True)], 17, RED, ten=f"Việc {i + 1}")
        hop(s, x + 0.2, y + 1.62, w - 0.35, 1.5, [P(o[f"Text {b_}"].text_frame.text)], 16, ten=f"Lý do {i + 1}")
    thanh(s, y + h + 0.3, [P(o["Text 10"].text_frame.text)], tu=14, h_max=0.9)
    return s, []


# ---------- slide của Hoàng ----------

def tex(ten):
    m = re.search(r"\\newcommand\{\\%s\}\{(.*?)\}\s*$" % ten, INFO.read_text(encoding="utf-8"), re.M | re.S)
    return m.group(1).replace("--", "–")


def trang_bia(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Title and Content", None)
    pic = s.shapes.add_picture(io.BytesIO(D["logo"]), Emu(413012), Emu(317038), Emu(2576374), Emu(936215))
    pic.name = "Logo"
    pic._element.nvPicPr.cNvPr.set("descr", "Logo Đại học Bách khoa Hà Nội")
    a, b_ = tex("tenDeTai").split(": ", 1)
    hop(s, 0.55, 2.0, 7.4, 1.5, [P(a + ":", b=True), P(b_, b=True)], 30, RED, ten="Tên đề tài", sau=0)
    ds = D["thanh_vien"]
    if sorted(t for _, t in ds) != sorted(NGUOI.values()):
        raise SystemExit(f"danh sách thành viên ở slide lần 1 lệch: {ds}")
    hop(s, 0.55, 3.6, 6.5, 3.0, [P("Bảo vệ tiểu luận · " + NGAY, b=True, k=1.3, rgb=INK), P("Giảng viên: " + tex("giangVien"), rgb=INK),
        P("Đề tài 1TT Nhóm M3:")] + [P(f"{m}  {t}") for m, t in ds], 14, CHI, ten="Nhóm", sau=0.12)
    return s, []


def noi_dung(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Title Only", "Nội dung trình bày")
    for i, (p, mo_ta) in enumerate(PHAN.items()):
        y = 1.27 + i * 1.13
        sh = khoi(s, 3.9, y, 0.62, 0.62, RED, MSO_SHAPE.OVAL, ten=f"Số {i + 1}")
        tf = sh.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        ghi(tf, [P(str(i + 1), b=True)], 18, WHITE, PP_ALIGN.CENTER)
        ai = []
        for c, w, *_ in THU_TU:
            if c == p and goi(w) not in ai:
                ai.append(goi(w))
        hop(s, 4.75, y - 0.02, 4.85, 1.05, [P(p.split(" · ")[1], b=True, k=1.35), P(mo_ta, rgb=CHI), P(", ".join(ai), rgb=RED, i=True)],
            13, ten=f"Phần {i + 1}", sau=0.08)
    return s, []


def mui_ten(s, x, y, w, h, n, i, nen, ten):
    sh = khoi(s, x, y, w, h, nen, MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON, ten=ten)
    sh.adjustments[0] = 0.3
    return sh


def bai_toan(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Bài toán: test chạy đạt chưa chắc bắt được lỗi", phan, ws)
    hop(s, X0, Y0 - 0.02, X1 - X0, 0.28, [P("**E1, lượt 1:** agent chỉ thấy kịch bản, viết test một lần cho mỗi instance")], 14, ten="Bối cảnh số")
    w, gop, y = 3.2, 0.3, Y0 + 0.4
    for i, (so, chu, nen) in enumerate(((d["n_e1"], "test sinh ra", LINE), (d["pass1_a"], "chạy đạt (Pass)", CHI),
                                        (d["kc1_a"], "diệt hết mutant (KC)", RED))):
        x = X0 + i * (w - gop)
        mui_ten(s, x, y, w, 1.15, 3, i, nen, f"Bước {i + 1}")
        hop(s, x + (0.1 if i == 0 else 0.35), y, w - (0.5 if i == 0 else 0.7), 1.15, [P(so, b=True, k=2.1), P(chu, b=True)], 14,
            INK if i == 0 else WHITE, MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, f"Số bước {i + 1}", sau=0)
    y += 1.4
    the(s, X0, y, X1 - X0, 1.2, [P("Câu hỏi đặt ra", b=True, rgb=RED, k=0.75),
        P("Test do AI agent viết từ yêu cầu có thực sự bắt được lỗi, hay chỉ “chạy đạt”? Công ty cần gì để tin nó?", b=True)],
        18.5, "hong", MSO_ANCHOR.MIDDLE, ten="Câu hỏi đặt ra", sau=0.1)
    y += 1.42
    hop(s, X0, y, X1 - X0, 0.28, [P("Trả lời ngắn của nhóm", b=True)], 14.5, ten="Đề mục")
    luoi(s, [([("Đặc tả UT một mình", {"b": True})], runs_md("Chưa thấy test bắt lỗi tốt hơn mức dao động giữa hai lượt chạy.")),
             ([("Thêm bộ kiểm chứng", {"b": True})], runs_md(
                 f"**{d['kcn_c']} → {d['kcn_g']}/{d['n_bg09']}** test diệt hết mutant ngoài mẫu phản hồi; đổi lại token sinh và sửa "
                 f"cao hơn khoảng {d['token']}%."))],
         X0, y + 0.36, X1 - X0, 1.15, 2, ["xam", "xam"], tu=14.5)
    hop(s, X0, 6.45, X1 - X0, 0.25, [P("KC (KillComplete): test chạy đạt và diệt hết các mutant mà test của lập trình viên diệt được.")],
        11.5, CHI, ten="Chú thích KC")
    return s, []


def khai_niem(prs, phan, ws, n, D):
    """Bốn khái niệm của slide 10 lần 1; bỏ ý chọn test hồi quy vì RQ4 đã đổi."""
    s = slide_moi(prs, "1_Section Header", "Khái niệm nền từ Chương 9", phan, ws)
    o = [("Bộ tiên tri kiểm thử / Oracle", "§9.8", "Cơ chế quyết định một kết quả là đúng hay sai. Test sinh từ đặc tả phải lấy "
          "kết quả mong đợi từ yêu cầu.", "→ RQ1, RQ2"),
         ("Tiêu chí độ bao phủ", "§9.3–9.4", "Đo phần mã được thực thi. Mã được chạy qua chưa chắc đã tương đương kiểm chứng kết quả.", "→ RQ3"),
         ("Kiểm thử đột biến", "§9.5", "Cấy lỗi nhỏ (mutant) vào mã; test tốt phải phát hiện, tức “diệt” mutant. Là nền của KillComplete.",
          "→ RQ2, RQ3, RQ4"),
         ("Đánh giá độ đầy đủ", "§9.10", "So sánh coverage và mutation score như thước đo chất lượng của một bộ test.", "→ RQ3")]
    w, h, gap = 4.41, 2.0, 0.18
    for i, (ten, muc, noi, rq) in enumerate(o):
        x, y = X0 + (i % 2) * (w + gap), Y0 + (i // 2) * (h + gap)
        the(s, x, y, w, h, [P(ten, b=True, rgb=RED, k=1.12), P(noi)], 15, ten=ten, sau=0.4)
        hop(s, x + w - 1.0, y + 0.14, 0.85, 0.25, [P(muc, b=True)], 13, CHI, can=PP_ALIGN.RIGHT, ten=f"Mục {muc}")
        vien_thuoc(s, x + 0.15, y + h - 0.42, 1.65, 0.3, [P(rq, b=True, rgb=RED)], 12, ten=f"RQ của {muc}")
    thanh(s, Y0 + 2 * h + gap + 0.25, [P("**Luận điểm chung:** test “chạy đạt” và “phủ nhiều” chưa đủ; phải đo khả năng bắt lỗi. "
          "Liên hệ: §9.2 sinh ca kiểm thử tự động (RQ1).")], tu=15, h_max=1.0)
    return s, []


def cai_tien(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Cải tiến so với Req2Test-Bench gốc", phan, ws)
    o = so_trong_deck
    rows = [
        ("Cải tiến", "Đã làm", "Thực nghiệm chứng minh", "Slide"),
        ("Agent thấy toàn bộ code (bài gốc chỉ có view che code)", f"Nhánh B: dựng view đầy đủ cho {d['n_e1']} instance; thêm nhánh B-norun không chạy được test",
         "E1: A so với B, hai lượt (RQ1, RQ2)", f"{o('WS2-hien', 3)}, {o('WS6-viet', 1)}"),
        ("Chỉ dẫn “kịch bản là chuẩn, code có thể sai”", "Đổi đúng hai câu trong prompt; cùng code có lỗi cài", f"{d['n_y1']} cặp trên code có lỗi cài (RQ2)",
         str(o("WS6-viet", 1))),
        ("Thêm đặc tả UT của công cụ BA vào đầu vào", "Nhánh A+: công cụ viết đặc tả UT, chọn ca UT theo truy vết tới yêu cầu",
         f"A so với A+, {d['n_aplus']} instance, hai lượt (RQ4)", f"{o('WS3-thuyanh', 1)}, {o('WS3-thuyanh', 2)}"),
        ("Bộ kiểm chứng kèm bước sửa", "Cổng 2 và cổng 4 kiểm test, báo lỗi cho agent; mỗi cổng sửa tối đa một lần",
         f"BG-09: {d['n_bg09']} cặp chưa dùng, giao thức viết trước (RQ4)", str(o("WS6-viet", 2))),
    ]
    y, size = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0, X1 - X0, 4.6, [2.5, 3.1, 2.55, 0.9], tu=14.5, dem=0.18)
    thanh(s, y + 0.3, [P("→ Hai nhánh của mỗi phép so dùng cùng instance, cùng mutant, cùng cách chấm.", b=True, rgb=RED),
                       P(f"Riêng A+ chạy khác máy, khác ngày với A (giới hạn: slide {o('WS7-duy', 3)}).")], tu=15, h_max=1.0)
    return s, [size]


def bon_tra_loi(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Bốn câu trả lời: test đạt chưa đủ, cần bước kiểm chứng", phan, ws)
    o = [
        ("RQ1", "*mô tả*", d["rq1"], "lượt trượt hỏng ở khâu nối với API và framework, không ở giá trị kỳ vọng."),
        ("RQ2", "*theo giao thức*", f"{d['pass1_a']} → {d['pass1_b']}",
         f"Pass/{d['n_e1']} khi thấy code (lượt 2: {d['pass2_a']} → {d['pass2_b']}). KillComplete tăng ít hơn, từng lượt "
         f"p\u00a0=\u00a0{d['kc1_p']} và\u00a0{d['kc2_p']}."),
        ("RQ3", "*mô tả*", d["kcpass1"], f"test đã đạt diệt hết mutant (lượt 2: {d['kcpass2']}). Pass chưa đủ để tin test."),
        ("RQ4", "*theo giao thức*", f"{d['kcn_c']} → {d['kcn_g']}",
         f"KC_ngoài/{d['n_bg09']} khi thêm bộ kiểm chứng (p\u00a0=\u00a0{d['p_bg09']}), token +{d['token']}% (*mô tả*). Đặc tả UT một mình "
         "chưa vượt mức dao động (*mô tả*)."),
    ]
    w, h, gap = 4.41, 1.98, 0.18
    for i, (rq, loai, so, cau) in enumerate(o):
        x, y = X0 + (i % 2) * (w + gap), Y0 + (i // 2) * (h + gap)
        the(s, x, y, w, h, [P(rq, b=True, rgb=RED, k=1.35), P(so, b=True, k=1.75), P(cau)], 14.5, "hong" if i == 3 else "xam",
            ten=f"Thẻ {rq}", sau=0.12)
        wn = rong(loai.strip("*"), 12, False, True) + 0.3
        vien_thuoc(s, x + w - wn - 0.12, y + 0.13, wn, 0.3, [P(loai)], 12, ten=f"Loại bằng chứng {rq}")
    y = thanh(s, Y0 + 2 * h + gap + 0.22, [P("Rút ra", b=True, k=0.82), P(
        "Cho agent chạy test giúp test chạy được; muốn tin test bắt lỗi thì phải kiểm khả năng bắt lỗi trước khi dùng.", b=True)],
        "do", 16, h_max=1.2)
    hop(s, X0, y + 0.1, X1 - X0, 0.25, [P("Giới hạn: một model, hai dự án mã nguồn mở; mutant là lỗi cài tự động, chưa phải lỗi thật.")],
        11.5, CHI, ten="Giới hạn")
    return s, []


def dung_duoc(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Bộ phận dùng được gì, và bước tiếp theo", phan, ws)
    w = 4.41
    for x, ten in ((X0, "Dùng được ngay"), (X0 + w + 0.18, "Đã chuyển cho bộ phận")):
        hop(s, x, Y0 - 0.02, w, 0.28, [P(ten, b=True)], 15, ten="Đề mục")
    viec = ["Cho agent **chạy test**: phần lợi ích rõ nhất (RQ2).", "**Không dừng ở Pass**: thêm bước kiểm khả năng bắt lỗi (RQ3).",
            "**Đọc lại khâu hỏng**, không tin nhãn tự động (RQ1).", "Thử bộ kiểm chứng ở **chế độ cảnh báo** trước (RQ4)."]
    y, h, gap = Y0 + 0.36, 0.78, 0.1
    for i, v in enumerate(viec):
        the(s, X0, y + i * (h + gap), w, h, [P([(f"{i + 1}  ", {"b": True, "c": RED})] + runs_md(v))], 14, anchor=MSO_ANCHOR.MIDDLE,
            ten=f"Việc {i + 1}")
    cao_cot = 4 * h + 3 * gap
    luoi(s, [([("Công cụ dòng lệnh của bộ kiểm chứng", {"b": True})], runs_md(
                f"Người phát triển công cụ ở bộ phận tự chạy lại ngoại tuyến, ra đúng số cảnh báo {d['p1_g2']} (cổng 2) và {d['p1_g4']} (cổng 4).")),
             ([("Luật gợi ý cho đặc tả UT", {"b": True})], runs_md("Cùng đề xuất đặt cổng 2–4: đã gửi PR để bộ phận xem xét.")),
             ([("Phiếu đánh giá của một người phát triển công cụ", {"b": True})], runs_md(f"{', '.join(d['likert'])} trên thang 5."))],
         X0 + w + 0.18, y, w, cao_cot, 1, ["hong"] * 3, tu=14, gap=0.1)
    y += cao_cot + 0.22
    hop(s, X0, y, X1 - X0, 0.28, [P("Bước tiếp theo", b=True)], 15, ten="Đề mục")
    y += 0.52
    buoc = [("Model khác", "chạy lại các so sánh chính"), ("Từng cổng", "tách phần của mỗi cổng và của ngân sách token"),
            ("Ngoài mẫu", "đo luật gợi ý trên dữ liệu chưa dùng"), ("Module thật", "khi có thoả thuận về dữ liệu")]
    cw = (X1 - X0) / 4
    ln = s.shapes.add_connector(1, Inches(X0 + cw / 2), Inches(y), Inches(X1 - cw / 2), Inches(y))
    to(ln.line.fill, LINE); ln.line.width = Pt(1.25); ln.name = "Trục thời gian"
    for i, (a, b_) in enumerate(buoc):
        xc = X0 + cw * (i + 0.5)
        khoi(s, xc - 0.13, y - 0.13, 0.26, 0.26, RED if i == 3 else CHI, MSO_SHAPE.OVAL, ten=f"Mốc {i + 1}")
        hop(s, xc - cw / 2 + 0.06, y + 0.2, cw - 0.12, 0.75, [P(a, b=True, k=1.1), P(b_, rgb=CHI)], 12.5, can=PP_ALIGN.CENTER,
            ten=f"Bước {i + 1}", sau=0.05)
    hop(s, X0, 6.52, X1 - X0, 0.22, [P("Phạm vi: benchmark công khai, hai dự án mã nguồn mở, một model; chưa phải triển khai trên dự án thật "
        "của bộ phận.")], 11, CHI, ten="Phạm vi")
    return s, []


def cam_on(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Content with Caption", None)
    hop(s, 4.4, 3.3, 5.2, 0.9, [P("XIN CẢM ƠN!", b=True)], 46, RED, ten="Cảm ơn")
    return s, []


# ---------- phụ lục (sau slide cảm ơn, không trình bày) ----------

def phu_luc(prs):
    so = []
    tl = json.loads((HERE / "tai_lieu.json").read_text(encoding="utf-8"))
    nhom, moi = [], 12
    for i in range(0, len(tl), moi):
        nhom.append(tl[i:i + moi])
    for i, g in enumerate(nhom, 1):
        s = slide_moi(prs, "1_Section Header", f"Tài liệu tham khảo ({i}/{len(nhom)})")
        bang(s, [[[(a, {"b": True})], [(b_, {})]] for a, b_ in g], X0, 0.85, X1 - X0, 5.95, [0.6, 8.4], tu=12, den=10.5, dau=False,
             ten="Tài liệu", dem=0.03)
        s.notes_slide.notes_text_frame.text = "Slide tra cứu, không trình bày. Số thứ tự theo danh mục tài liệu tham khảo của báo cáo."
        so.append("Tài liệu tham khảo")
    t = (HERE / "thuat_ngu.md").read_text(encoding="utf-8")
    muc = re.findall(r"(?ms)^## (.*?)\n(.*?)(?=^## |\Z)", t)
    for i, (ten, than) in enumerate(muc, 1):
        rows = [[runs_md(re.sub("[¹²]", "", c.strip())) for c in ln.strip("|").split("|")] for ln in than.splitlines()
                if ln.startswith("|") and not ln.startswith("|--")][1:]
        s = slide_moi(prs, "1_Section Header", f"Phụ lục: thuật ngữ ({i}/{len(muc)}) · {ten[0].lower() + ten[1:]}")
        bang(s, rows, X0, 0.85, X1 - X0, 5.95, [2.3, 6.7], tu=13, den=11, dau=False, ten="Thuật ngữ")
        s.notes_slide.notes_text_frame.text = "Slide tra cứu, không trình bày; dùng khi được hỏi về thuật ngữ."
        so.append("Phụ lục")
    return so


# ---------- khung: mẫu slide lần 1 ----------

def khung(D):
    prs = Presentation(str(MAU_LAN1))
    bia = prs.slides[0]
    D["logo"] = next(sh for sh in bia.shapes if sh.shape_type == 13).image.blob
    D["thanh_vien"] = re.findall(r"(?m)(\d{8}M)\s+(.+?)\s*$", "\n".join(
        sh.text_frame.text.replace("\v", "\n") for sh in bia.shapes if sh.has_text_frame))
    for el in list(prs.slides._sldIdLst):
        prs.part.drop_rel(el.get(qn("r:id")))
        prs.slides._sldIdLst.remove(el)
    goc = prs.part._element
    ext = goc.find(qn("p:extLst"))  # dữ liệu của Google Slides và hướng dẫn cũ
    for e in list(ext):
        for c in e.iter():
            rid = c.get(qn("r:id")) if isinstance(c.tag, str) else None
            if rid:
                prs.part.drop_rel(rid)
        ext.remove(e)
    goc.remove(ext)
    tp = prs.slide_master.part.part_related_by(RT.THEME)
    g = etree.fromstring(tp.blob)
    A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    cs = g.find(f".//{A}clrScheme")
    cs.set("name", "Nhom M3")
    for ten, hexv in THEME.items():
        el = cs.find(A + ten)
        for c in list(el):
            el.remove(c)
        etree.SubElement(el, A + "srgbClr").set("val", hexv)
    tp._blob = etree.tostring(g, xml_declaration=True, encoding="UTF-8", standalone=True)
    for r in prs.part.package.iter_rels():
        if r.reltype == RT.EXTENDED_PROPERTIES:  # app.xml cũ liệt kê tiêu đề slide lần 1
            r.target_part._blob = (b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Properties xmlns="http://schemas.'
                                   b'openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Office '
                                   b'PowerPoint</Application></Properties>')
    cp = prs.core_properties
    cp.title, cp.author, cp.last_modified_by = tex("tenDeTai"), "Nhóm M3", "Nhóm M3"
    cp.subject, cp.keywords, cp.comments, cp.revision = "Slide bảo vệ, đề tài 1TT", "", "", 1
    cp.created = cp.modified = datetime.datetime(2026, 12, 17)
    return prs


def them_phan(prs, ten):
    """Section của PowerPoint theo 5 phần và phụ lục."""
    goc = prs.part._element
    ext = etree.SubElement(etree.SubElement(goc, qn("p:extLst")), qn("p:ext"))
    ext.set("uri", "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}")
    sl = etree.SubElement(ext, f"{{{NS_P14}}}sectionLst", nsmap={"p14": NS_P14})
    truoc, k = None, 0
    for c, e in zip(ten, prs.slides._sldIdLst):
        if c != truoc:
            k += 1
            se = etree.SubElement(sl, f"{{{NS_P14}}}section"); se.set("name", c)
            se.set("id", "{%08X-0000-4000-8000-000000000000}" % k)
            lst = etree.SubElement(se, f"{{{NS_P14}}}sldIdLst")
            truoc = c
        etree.SubElement(lst, f"{{{NS_P14}}}sldId").set("id", e.get("id"))


# ---------- kiểm ----------

def chu_slide(s, anh=True):
    out = []
    for sh in s.shapes:
        if sh.is_placeholder and sh.placeholder_format.type in (13, 15) or sh.name == "Nhãn phần":
            continue
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
        elif getattr(sh, "has_table", False) and sh.has_table:
            out += [c.text_frame.text for r in sh.table.rows for c in r.cells]
        elif anh and sh.shape_type == 13 and sh._element.nvPicPr.cNvPr.get("descr"):
            out.append(sh._element.nvPicPr.cNvPr.get("descr"))
    return "\n".join(out)


def so_chart(s):
    return [(list(p.categories), [(q.name, tuple(q.values)) for q in p.series])
            for sh in s.shapes if getattr(sh, "has_chart", False) and sh.has_chart for p in sh.chart.plots]


def tu_cua(t):
    return Counter(re.findall(r"\w+", t.replace("**", "").replace("*", "").replace("`", "").lower()))


def kiem(prs, D):
    loi = []
    spec = importlib.util.spec_from_file_location("tim_ten", ROOT / "work/WS5-luu/bg14/tim_ten.py")
    tt = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tt)
    ds = list(prs.slides)
    for i, s in enumerate(ds, 1):
        notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        for ma, rx in tt.PATTERNS.items():  # quy tắc 9
            if rx.search(chu_slide(s) + notes):
                loi.append(f"slide {i}: có tên thuộc nhóm {ma}")
        if not notes.strip():
            loi.append(f"slide {i}: không có ghi chú")
    gom = {}
    for i, (s, (_, ws, n, ham)) in enumerate(zip(ds, THU_TU), 1):
        gom.setdefault((ws, n), []).append((i, s, ham))
    for (ws, n), cac in gom.items():
        if ws == "WS1-hoang":
            continue
        co = sum((tu_cua(chu_slide(s, ws != "WS5-luu")) for _, s, _ in cac), Counter())
        if ws in D["md"]:
            goc = tu_cua(re.sub(r"\]\([^)]*\)", "]", md_goc(ws, n)))
        else:
            g = D["pptx"][ws].slides[n - 1]
            t = chu_slide(g, ws != "WS5-luu")
            if ws == "WS5-luu":
                t = re.sub(r"(?m)^Nhóm M3 · .*$\n^\d+$", "", t)
            goc = tu_cua(t)
            if so_chart(g) != [c for _, s, _ in cac for c in so_chart(s)]:
                loi.append(f"{ws} slide {n}: số trong biểu đồ khác bản gốc")
        thieu, thua = goc - co, co - goc
        if len(cac) == 2:  # slide tách đôi: tiêu đề, nguồn lặp lại, tên hình ghi hai chỗ
            sl = D["md"][ws][n]
            lap = " ".join([sl["title"], "tiếp", next(d for k, d in sl["blocks"] if k == "image")[0]]
                           + ["".join(t for t, _ in d) for k, d in sl["blocks"] if k == "source"])
            thua -= tu_cua(lap)
        if thieu or thua:
            loi.append(f"slide {', '.join(str(i) for i, *_ in cac)} ({ws} {n}): thiếu {dict(thieu)}, thừa {dict(thua)}")
    return loi


# ---------- chính ----------

CHUAN_BI = """CHUẨN BỊ TRƯỚC KHI TRÌNH BÀY (không đọc):
- Mỗi người xem trước slide của mình và phần "NẾU BỊ HỎI" trong ghi chú; dòng [Tiếp theo] cho biết chuyển lời cho ai.
- Các slide sau "Xin cảm ơn" là tài liệu tham khảo và thuật ngữ: chỉ mở khi được hỏi.
- Thống nhất cách gọi: "công ty", "bộ phận" và "công cụ BA tạo sinh"; không nêu tên đơn vị hay tên công cụ."""


def main():
    D = {"md": {ws: doc_slides_md(ws) for ws in ("WS2-hien", "WS4-hao", "WS6-viet", "WS7-duy")},
         "pptx": {ws: Presentation(str(ROOT / f"work/{ws}/bao_ve/slides.pptx")) for ws in ("WS3-thuyanh", "WS5-luu")}}
    if "--check" not in sys.argv:
        D["so"] = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
        loi_noi, hoi = {ws: doc_loi_noi(ws) for ws in NGUOI}, doc_hoi()
        prs = khung(D)
        theo, da_noi = Counter(), set()
        for i, (phan, ws, n, ham) in enumerate(THU_TU):
            s, co = globals()[ham](prs, phan, ws, n, D)
            noi = loi_noi[ws][n]
            if (ws, n) in TACH_LOI:  # một lời nói cho hai slide
                a, b_ = noi.split(TACH_LOI[ws, n])
                noi = TACH_LOI[ws, n] + b_ if (ws, n) in da_noi else a.strip()
            giay = len(noi.split()) / 3.3
            theo[ws] += giay
            ghi_chu = f"[Thời lượng gợi ý: {max(5, round(giay / 5) * 5)} giây]\n\n{noi}"
            if i + 1 < len(THU_TU):
                ws2 = THU_TU[i + 1][1]
                ghi_chu += f"\n\n[Tiếp theo: slide {i + 2}, {'cùng người nói' if ws2 == ws else NGUOI[ws2]}]"
            if i == 0:
                ghi_chu += "\n\n" + CHUAN_BI
            if i + 1 == len(THU_TU) or THU_TU[i + 1][1:3] != (ws, n):
                for q, a in hoi.get((ws, n), []):
                    ghi_chu += f"\n\nNẾU BỊ HỎI: {q} → {a}"
            da_noi.add((ws, n))
            s.notes_slide.notes_text_frame.text = ghi_chu
            chu = len(re.findall(r"\w+", chu_slide(s)))
            print(f"{i + 1:2d} {phan[:22]:22s} {goi(ws):9s} {ham:13s} {chu:3d} từ · ~{giay:3.0f} giây · cỡ chữ {co or '-'}")
        ten = [t[0] for t in THU_TU] + phu_luc(prs)
        them_phan(prs, ten)
        prs.save(str(OUT))
        tong = sum(theo.values())
        print("Thời gian nói (3,3 tiếng/giây):", ", ".join(f"{goi(w)} {v / 60:.1f}" for w, v in theo.items()),
              f"· tổng {tong / 60:.1f} phút")
    prs = Presentation(str(OUT))
    loi = kiem(prs, D)
    print("\n".join(loi) if loi else f"Kiểm đạt: {len(prs.slides)} slide ({len(THU_TU)} trình bày), đủ chữ của từng người, "
                                     "số biểu đồ khớp, không có tên riêng.")
    sys.exit(bool(loi))


if __name__ == "__main__":
    main()
