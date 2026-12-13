"""Sinh hai file Word theo quy cách tiểu luận IT5440.

- ../mau_bao_cao.docx: mẫu, có trang ví dụ (bảng, hình, công thức, trích dẫn).
  Số liệu ở trang ví dụ (Chương 5) đọc từ ../build_baseline.csv; hình lấy từ
  hinh_do_phu.png (chạy make_figure.py trước nếu CSV đổi).
- ../bao_cao/bao_cao.docx: khung báo cáo thật, đủ đề mục chương 1–8 theo
  BAN_GIAO.md BG-11; các chương được ghép vào file này.

Chỉ dùng thư viện chuẩn của Python: ghép XML (OOXML) rồi nén thành .docx.
Dùng: python3 make_template.py
"""
import csv
import struct
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE.parent / "build_baseline.csv"
PNG_PATH = HERE / "hinh_do_phu.png"
OUT = HERE.parent / "mau_bao_cao.docx"
REPORT_OUT = HERE.parent / "bao_cao" / "bao_cao.docx"

# ---------------------------------------------------------------------------
# Quy cách trang (đơn vị twip: 1 cm = 567 twip)
# ---------------------------------------------------------------------------
CM = 567
PAGE_W, PAGE_H = 11906, 16838          # A4
MARGIN_TOP = round(3.5 * CM)           # 3,5 cm
MARGIN_BOTTOM = 3 * CM                 # 3 cm
MARGIN_SIDE = round(2.5 * CM)          # 2,5 cm trái và phải
TEXT_W = PAGE_W - 2 * MARGIN_SIDE      # bề rộng vùng chữ, khoảng 16 cm
FONT = "Times New Roman"
BODY_SZ = 26                           # nửa point: 26 = 13 pt
LINE_15 = 360                          # dãn dòng 1,5 (240 = đơn)

NS = (
    'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
    'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" '
    'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
    'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"'
)
XML_HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'


# ---------------------------------------------------------------------------
# Hàm dựng XML cho đoạn, run, field
# ---------------------------------------------------------------------------
def run(text, b=False, i=False, caps=False, sz=None, not_bold=False):
    rpr = ("<w:b/>" if b else "") + ('<w:b w:val="0"/>' if not_bold else "")
    rpr += ("<w:i/>" if i else "") + ("<w:caps/>" if caps else "")
    rpr += f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>' if sz else ""
    rpr = f"<w:rPr>{rpr}</w:rPr>" if rpr else ""
    return f'<w:r>{rpr}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def br_page():
    return '<w:r><w:br w:type="page"/></w:r>'


def para(*content, style=None, ppr=""):
    st = f'<w:pStyle w:val="{style}"/>' if style else ""
    p = f"<w:pPr>{st}{ppr}</w:pPr>" if (st or ppr) else ""
    return f"<w:p>{p}{''.join(content)}</w:p>"


def field(instr, cached="", dirty=False):
    """Field Word (PAGE, SEQ, STYLEREF, REF, TOC...). `cached` là kết quả hiện trước khi cập nhật."""
    d = ' w:dirty="true"' if dirty else ""
    return (
        f'<w:r><w:fldChar w:fldCharType="begin"{d}/></w:r>'
        f'<w:r><w:instrText xml:space="preserve"> {escape(instr)} </w:instrText></w:r>'
        '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
        f"{cached}"
        '<w:r><w:fldChar w:fldCharType="end"/></w:r>'
    )


_bm_id = [0]


def bookmark(name, content):
    _bm_id[0] += 1
    n = _bm_id[0]
    return f'<w:bookmarkStart w:id="{n}" w:name="{name}"/>{content}<w:bookmarkEnd w:id="{n}"/>'


def chap_num(chap):
    # Số chương lấy từ Heading 1, giống "Insert Caption > Include chapter number"
    return field(r"STYLEREF 1 \s", run(str(chap)))


def caption(label, chap, num, title, bm):
    """Đầu đề bảng/hình: 'Bảng 5.1. Tên'. Số tự đánh theo chương (SEQ ... \\s 1)."""
    numbered = run(f"{label} ") + chap_num(chap) + run(".") + field(
        rf"SEQ {label} \* ARABIC \s 1", run(str(num)))
    return para(bookmark(bm, numbered), run(f". {title}"), style="Caption")


def xref(bm, text):
    # Tham chiếu chéo tới đầu đề (Insert > Cross-reference > Only label and number)
    return field(rf"REF {bm} \h", run(text))


def toc(instr, hint):
    """Mục lục / danh mục bảng / danh mục hình. Word cập nhật khi mở file (updateFields)."""
    return para(field(instr, run(hint, i=True), dirty=True), style="Normal",
                ppr='<w:ind w:firstLine="0"/>')


# ---------------------------------------------------------------------------
# styles.xml
# ---------------------------------------------------------------------------
def pstyle(sid, name, ppr="", rpr="", based="Normal", nxt=None, extra=""):
    b = f'<w:basedOn w:val="{based}"/>' if based else ""
    n = f'<w:next w:val="{nxt}"/>' if nxt else ""
    return (f'<w:style w:type="paragraph" w:customStyle="0" w:styleId="{sid}">'
            f'<w:name w:val="{name}"/>{b}{n}{extra}<w:qFormat/>'
            f"<w:pPr>{ppr}</w:pPr><w:rPr>{rpr}</w:rPr></w:style>")


def heading(level, before, after, jc, rpr):
    # Thứ tự phần tử trong pPr phải đúng schema, nếu không Word báo file hỏng
    brk = "<w:pageBreakBefore/>" if level == 1 else ""
    base = (f'<w:keepNext/><w:keepLines/>{brk}'
            f'<w:numPr><w:ilvl w:val="{level - 1}"/><w:numId w:val="1"/></w:numPr>'
            f'<w:spacing w:before="{before}" w:after="{after}"/>'
            f'<w:ind w:left="0" w:firstLine="0"/><w:jc w:val="{jc}"/>'
            f'<w:outlineLvl w:val="{level - 1}"/>')
    return pstyle(f"Heading{level}", f"heading {level}", base, rpr, nxt="Normal",
                  extra='<w:uiPriority w:val="9"/>')


def toc_style(level, indent_cm):
    ppr = (f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_W}"/></w:tabs>'
           '<w:spacing w:before="60" w:after="0"/>'
           f'<w:ind w:left="{round(indent_cm * CM)}" w:right="567" w:firstLine="0"/><w:jc w:val="left"/>')
    rpr = "<w:caps/>" if level == 1 else ""
    return pstyle(f"TOC{level}", f"toc {level}", ppr, rpr, nxt="Normal",
                  extra='<w:uiPriority w:val="39"/>')


def styles_xml():
    border = '<w:{0} w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
    borders = "".join(border.format(s) for s in
                      ("top", "left", "bottom", "right", "insideH", "insideV"))
    no_indent = '<w:ind w:firstLine="0"/>'
    s = [
        XML_HEAD,
        f'<w:styles {NS}>',
        # Mặc định toàn văn bản: Times New Roman 13, tiếng Việt, dãn dòng 1,5
        '<w:docDefaults><w:rPrDefault><w:rPr>'
        f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:eastAsia="{FONT}" w:cs="{FONT}"/>'
        f'<w:sz w:val="{BODY_SZ}"/><w:szCs w:val="{BODY_SZ}"/>'
        '<w:lang w:val="vi-VN" w:eastAsia="en-US" w:bidi="ar-SA"/>'
        '</w:rPr></w:rPrDefault><w:pPrDefault><w:pPr>'
        f'<w:spacing w:after="0" w:line="{LINE_15}" w:lineRule="auto"/>'
        '</w:pPr></w:pPrDefault></w:docDefaults>',

        # Thân bài: căn hai bên, thụt dòng đầu 1 cm, cách đoạn trên 6 pt
        '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/>'
        f'<w:pPr><w:spacing w:before="120" w:after="0" w:line="{LINE_15}" w:lineRule="auto"/>'
        f'<w:ind w:firstLine="{CM}"/><w:jc w:val="both"/></w:pPr></w:style>',

        '<w:style w:type="character" w:default="1" w:styleId="DefaultParagraphFont">'
        '<w:name w:val="Default Paragraph Font"/><w:uiPriority w:val="1"/><w:semiHidden/></w:style>',
        '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/>'
        '<w:uiPriority w:val="99"/><w:semiHidden/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/>'
        '<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/>'
        '<w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>',
        '<w:style w:type="numbering" w:default="1" w:styleId="NoList"><w:name w:val="No List"/>'
        '<w:uiPriority w:val="99"/><w:semiHidden/></w:style>',

        # 4 cấp đề mục, đánh số tự động: CHƯƠNG 1 / 1.1 / 1.1.1 / 1.1.1.1
        # Chương 16 đậm; mục 14 hoa đậm; tiểu mục 14 đậm; tiểu mục con 14 nghiêng
        heading(1, 0, 240, "center", '<w:b/><w:bCs/><w:caps/><w:sz w:val="32"/><w:szCs w:val="32"/>'),
        heading(2, 240, 60, "left", '<w:b/><w:bCs/><w:caps/><w:sz w:val="28"/><w:szCs w:val="28"/>'),
        heading(3, 180, 60, "left", '<w:b/><w:bCs/><w:sz w:val="28"/><w:szCs w:val="28"/>'),
        heading(4, 120, 60, "left", '<w:i/><w:iCs/><w:sz w:val="28"/><w:szCs w:val="28"/>'),

        # Đề mục không đánh số (Lời cam đoan, Mục lục, Tài liệu tham khảo...): vẫn vào mục lục
        pstyle("TieuDeKhongSo", "Tiêu đề không số",
               '<w:keepNext/><w:pageBreakBefore/><w:spacing w:before="0" w:after="240"/>'
               '<w:ind w:firstLine="0"/><w:jc w:val="center"/><w:outlineLvl w:val="0"/>',
               '<w:b/><w:bCs/><w:caps/><w:sz w:val="32"/><w:szCs w:val="32"/>', nxt="Normal"),

        # Đầu đề bảng (đặt trên bảng) và đầu đề hình (đặt dưới hình)
        pstyle("Caption", "caption",
               '<w:keepNext/><w:spacing w:before="120" w:after="120" w:line="240" w:lineRule="auto"/>'
               + no_indent + '<w:jc w:val="center"/>',
               '<w:b/><w:bCs/>', nxt="Normal", extra='<w:uiPriority w:val="35"/>'),
        pstyle("Hinh", "Hình",
               '<w:keepNext/><w:spacing w:before="120" w:after="0" w:line="240" w:lineRule="auto"/>'
               + no_indent + '<w:jc w:val="center"/>', nxt="Caption"),
        pstyle("NoiDungBang", "Nội dung bảng",
               '<w:spacing w:before="20" w:after="20" w:line="240" w:lineRule="auto"/>'
               + no_indent + '<w:jc w:val="left"/>'),
        pstyle("CongThuc", "Công thức",
               f'<w:tabs><w:tab w:val="center" w:pos="{TEXT_W // 2}"/><w:tab w:val="right" w:pos="{TEXT_W}"/></w:tabs>'
               '<w:spacing w:before="120" w:after="120"/>' + no_indent),
        pstyle("GachDauDong", "Gạch đầu dòng",
               '<w:numPr><w:numId w:val="3"/></w:numPr><w:ind w:left="851" w:hanging="284"/>'),
        pstyle("TaiLieuThamKhao", "Tài liệu tham khảo",
               '<w:numPr><w:numId w:val="2"/></w:numPr><w:ind w:left="680" w:hanging="680"/>'),
        pstyle("TrangBia", "Trang bìa",
               '<w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>'
               + no_indent + '<w:jc w:val="center"/>', '<w:b/><w:bCs/>'),

        toc_style(1, 0), toc_style(2, 0.5), toc_style(3, 1.0), toc_style(4, 1.5),
        pstyle("TableofFigures", "table of figures",
               f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_W}"/></w:tabs>'
               '<w:spacing w:before="60" w:after="0"/><w:ind w:left="0" w:right="567" w:firstLine="0"/>'
               '<w:jc w:val="left"/>', nxt="Normal", extra='<w:uiPriority w:val="99"/>'),
        pstyle("Footer", "footer", '<w:spacing w:before="0" w:line="240" w:lineRule="auto"/>'
               + no_indent + '<w:jc w:val="center"/>'),
        '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/>'
        '<w:basedOn w:val="DefaultParagraphFont"/><w:uiPriority w:val="99"/><w:unhideWhenUsed/></w:style>',

        # Bảng kẻ lưới, chữ trong bảng dùng style "Nội dung bảng"
        '<w:style w:type="table" w:customStyle="1" w:styleId="BangLuoi"><w:name w:val="Bảng lưới"/>'
        '<w:basedOn w:val="TableNormal"/><w:uiPriority w:val="59"/><w:qFormat/>'
        f'<w:tblPr><w:jc w:val="center"/><w:tblBorders>{borders}</w:tblBorders>'
        '<w:tblCellMar><w:left w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tblCellMar>'
        '</w:tblPr></w:style>',
        "</w:styles>",
    ]
    return "".join(s)


# ---------------------------------------------------------------------------
# numbering.xml: đề mục nhiều cấp, tài liệu tham khảo [n], gạch đầu dòng
# ---------------------------------------------------------------------------
def numbering_xml():
    # Không để dấu chấm cuối số chương: STYLEREF \s giữ dấu phân cách,
    # nên "CHƯƠNG 5." sẽ thành "Bảng 5..1".
    texts = ["CHƯƠNG %1", "%1.%2", "%1.%2.%3", "%1.%2.%3.%4"]
    lvls = []
    for i, t in enumerate(texts):
        legal = "<w:isLgl/>" if i else ""
        lvls.append(
            f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="decimal"/>'
            f'<w:pStyle w:val="Heading{i + 1}"/>{legal}<w:suff w:val="space"/>'
            f'<w:lvlText w:val="{t}"/><w:lvlJc w:val="left"/>'
            '<w:pPr><w:ind w:left="0" w:firstLine="0"/></w:pPr></w:lvl>')
    # 5 cấp còn lại để trống cho đủ 9 cấp
    for i in range(4, 9):
        lvls.append(f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="none"/>'
                    '<w:lvlText w:val=""/><w:lvlJc w:val="left"/></w:lvl>')
    return "".join([
        XML_HEAD, f"<w:numbering {NS}>",
        '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="multilevel"/>',
        "".join(lvls), "</w:abstractNum>",
        '<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="singleLevel"/>'
        '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/>'
        '<w:pStyle w:val="TaiLieuThamKhao"/><w:lvlText w:val="[%1]"/><w:lvlJc w:val="left"/>'
        '<w:pPr><w:ind w:left="680" w:hanging="680"/></w:pPr></w:lvl></w:abstractNum>',
        '<w:abstractNum w:abstractNumId="2"><w:multiLevelType w:val="singleLevel"/>'
        '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/>'
        '<w:pStyle w:val="GachDauDong"/><w:lvlText w:val="-"/><w:lvlJc w:val="left"/>'
        '<w:pPr><w:ind w:left="851" w:hanging="284"/></w:pPr></w:lvl></w:abstractNum>',
        '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>',
        '<w:num w:numId="2"><w:abstractNumId w:val="1"/></w:num>',
        '<w:num w:numId="3"><w:abstractNumId w:val="2"/></w:num>',
        "</w:numbering>",
    ])


# ---------------------------------------------------------------------------
# Ngắt phần (section): bìa không số trang, phần đầu số La Mã, thân bài số 1, 2, 3...
# ---------------------------------------------------------------------------
def sect_pr(page_fmt=None, border=False):
    foot = '<w:footerReference w:type="default" r:id="rIdFooter1"/>' if page_fmt else ""
    pgb = ""
    if border:
        side = '<w:{0} w:val="double" w:sz="6" w:space="12" w:color="000000"/>'
        pgb = ('<w:pgBorders w:offsetFrom="text">'
               + "".join(side.format(s) for s in ("top", "left", "bottom", "right"))
               + "</w:pgBorders>")
    pgn = f'<w:pgNumType w:fmt="{page_fmt}" w:start="1"/>' if page_fmt else ""
    return (f'<w:sectPr>{foot}<w:pgSz w:w="{PAGE_W}" w:h="{PAGE_H}"/>'
            f'<w:pgMar w:top="{MARGIN_TOP}" w:right="{MARGIN_SIDE}" w:bottom="{MARGIN_BOTTOM}" '
            f'w:left="{MARGIN_SIDE}" w:header="709" w:footer="851" w:gutter="0"/>'
            f'{pgb}{pgn}<w:cols w:space="720"/><w:docGrid w:linePitch="360"/></w:sectPr>')


def section_end(page_fmt=None, border=False):
    """Đoạn trống mang dấu ngắt phần (kết thúc section hiện tại)."""
    return para(ppr=sect_pr(page_fmt, border), style="TrangBia")


# ---------------------------------------------------------------------------
# Hình và công thức
# ---------------------------------------------------------------------------
def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


def image(rid, w_px, h_px, dpi=300):
    emu = lambda px: round(px / dpi * 914400)  # noqa: E731
    cx, cy = emu(w_px), emu(h_px)
    return (
        '<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
        '<wp:docPr id="1" name="Hình 5.1"/><wp:cNvGraphicFramePr>'
        '<a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
        '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        '<pic:pic><pic:nvPicPr><pic:cNvPr id="0" name="hinh_do_phu.png"/><pic:cNvPicPr/></pic:nvPicPr>'
        f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
        "</a:graphicData></a:graphic></wp:inline></w:drawing></w:r>"
    )


def math_run(text, plain=False):
    sty = '<m:rPr><m:sty m:val="p"/></m:rPr>' if plain else ""
    return f"<m:r>{sty}<m:t>{escape(text)}</m:t></m:r>"


def equation_coverage():
    # P_dòng = C / (C + M) × 100%
    return (
        "<m:oMath>"
        f"<m:sSub><m:e>{math_run('P')}</m:e><m:sub>{math_run('dòng', plain=True)}</m:sub></m:sSub>"
        f"{math_run('=')}"
        f"<m:f><m:num>{math_run('C')}</m:num><m:den>{math_run('C+M')}</m:den></m:f>"
        f"{math_run('×100%', plain=True)}"
        "</m:oMath>"
    )


def equation_para(omath, chap, num, bm):
    tab = "<w:r><w:tab/></w:r>"
    number = chap_num(chap) + run(".") + field(r"SEQ CongThuc \* ARABIC \s 1", run(str(num)))
    return para(tab, omath, tab, run("("), bookmark(bm, number), run(")"), style="CongThuc")


# ---------------------------------------------------------------------------
# Bảng
# ---------------------------------------------------------------------------
def table(headers, rows, widths_cm, aligns):
    widths = [round(w * CM) for w in widths_cm]
    grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)

    def cell(text, w, align, header=False):
        shade = '<w:shd w:val="clear" w:color="auto" w:fill="D9D9D9"/>' if header else ""
        jc = "center" if header else align
        return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{shade}<w:vAlign w:val="center"/></w:tcPr>'
                + para(run(text, b=header), style="NoiDungBang", ppr=f'<w:jc w:val="{jc}"/>') + "</w:tc>")

    out = [f'<w:tbl><w:tblPr><w:tblStyle w:val="BangLuoi"/><w:tblW w:w="{sum(widths)}" w:type="dxa"/>'
           '<w:jc w:val="center"/><w:tblLayout w:type="fixed"/>'
           '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" '
           'w:noHBand="0" w:noVBand="1"/></w:tblPr>'
           f"<w:tblGrid>{grid}</w:tblGrid>"]
    # Hàng tiêu đề lặp lại khi bảng sang trang
    out.append('<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>'
               + "".join(cell(h, w, "center", True) for h, w in zip(headers, widths)) + "</w:tr>")
    for r in rows:
        out.append('<w:tr><w:trPr><w:cantSplit/></w:trPr>'
                   + "".join(cell(t, w, a) for t, w, a in zip(r, widths, aligns)) + "</w:tr>")
    out.append("</w:tbl>")
    return "".join(out)


# ---------------------------------------------------------------------------
# Nội dung tài liệu
# ---------------------------------------------------------------------------
MEMBERS = [
    "Đỗ Việt Hoàng", "Trần Tuấn Việt", "Nguyễn Thị Thu Hiền", "Đinh Thuỳ Anh",
    "Lê Hoàng Duy", "Đoàn Chính Hào", "Ngô Văn Tấn Lưu",
]

ABBREVIATIONS = [
    ("BA", "Business Analyst, người phân tích nghiệp vụ"),
    ("JDK", "Java Development Kit, bộ công cụ phát triển Java"),
    ("PRD", "Product Requirements Document, tài liệu yêu cầu sản phẩm"),
    ("RQ", "Research Question, câu hỏi nghiên cứu"),
    ("UT", "Unit Test, kiểm thử đơn vị"),
]

REFERENCES = [
    "B. Qi và cộng sự, “Benchmarking LLM agents for behaviorally adequate test generation "
    "from software requirements,” arXiv:2610.36584, 2026.",
    "B. Li và cộng sự, “Prompting large language models to tackle the full software "
    "development lifecycle: A case study,” arXiv:2403.08604, 2024.",
    "L. Inozemtseva và R. Holmes, “Coverage is not strongly correlated with test suite "
    "effectiveness,” in Proceedings of the 36th International Conference on Software "
    "Engineering (ICSE 2014), Hyderabad, India, Jun. 2014, pp. 435–445.",
    "C. Wohlin và cộng sự, Experimentation in Software Engineering. Berlin, Germany: "
    "Springer, 2012.",
]

PLACEHOLDER_CHAPTERS = [
    ("Giới thiệu", "Đặt vấn đề, câu hỏi nghiên cứu, đóng góp chính và cấu trúc báo cáo."),
    ("Tổng quan và các nghiên cứu liên quan", "Các nghiên cứu liên quan và định hướng giải quyết vấn đề."),
    ("Cơ sở lý thuyết", "Các khái niệm, thước đo và kỹ thuật dùng trong báo cáo."),
    ("Phương pháp và triển khai", "Quy trình triển khai, thiết kế thí nghiệm và cách đo."),
]


# ---------------------------------------------------------------------------
# Khung báo cáo thật (bao_cao.docx): chương 1–8 theo BAN_GIAO.md BG-11
# ---------------------------------------------------------------------------
REPORT_TITLE = "Sinh test từ yêu cầu bằng LLM agent: đặc tả UT và code giúp gì?"

# (tên chương, người viết và file nguồn, các mục cấp 2)
# Mục cấp 2 chỉ ghi khi chương đã có nháp; số mục do Word tự đánh.
REPORT_CHAPTERS = [
    ("Bối cảnh tại công ty và hiện trạng",
     "Hào, Lưu · work/WS4-hao/bao_cao/ch1.md; mục 1.3, 1.4: work/WS5-luu/bao_cao/ch1_1.3.md, ch1_1.4.md",
     ["Bộ phận và công cụ BA tạo sinh", "Vì sao cần đánh giá", "Hiện trạng có số liệu",
      "Quy trình hiện tại (AS-IS)", "Quy trình đề xuất (TO-BE)",
      "Phạm vi và giới hạn của bối cảnh"]),
    ("Công trình liên quan và khoảng trống",
     "Hiền · work/WS2-hien/bao_cao/ch2.md",
     ["Bộ sinh test được thấy gì (RQ2)", "Sinh test và đặc tả kiểm thử từ yêu cầu (RQ1)",
      "Đo chất lượng của test (RQ3)", "Đặc tả UT và triển khai trong công nghiệp (RQ4)",
      "Đề tài khác gì so với 5 công trình gần nhất", "Tóm tắt chương"]),
    ("Câu hỏi nghiên cứu, triết lý và đóng góp",
     "Duy (RQ, đóng góp), Hiền (triết lý) · work/WS2-hien/bao_cao/ch3.md",
     ["Bốn câu hỏi nghiên cứu", "Triết lý và phương pháp luận", "Đóng góp C1–C4"]),
    ("Thiết kế thực nghiệm chung",
     "Duy · work/WS7-duy/bao_cao/ch4.md. Benchmark, nhánh, agent, chỉ số, thống kê, mức dao động",
     []),
    ("Kết quả",
     "5.1 Hiền, Thuỳ Anh (work/WS2-hien/bao_cao/ch5_1.md, work/WS3-thuyanh/bao_cao/ch5_1.md) · "
     "5.2 Việt, Hoàng duyệt (work/WS6-viet/bao_cao/) · 5.3 Duy (work/WS7-duy/bao_cao/)",
     ["Kết quả RQ1", "Kết quả RQ2", "Kết quả RQ3"]),
    ("Đặc tả UT và bộ kiểm chứng bốn cổng (RQ4)",
     "Thuỳ Anh: A+, đặc tả UT (work/WS3-thuyanh/bao_cao/ch6.md) · Việt: lượt xác nhận BG-09 "
     "(work/WS6-viet/bao_cao/) · Hào: DevBench, BG-10 (work/WS4-hao/bao_cao/ch6_devbench.md). "
     "Phần DevBench đặt ở chương 5.1 hay 6: Duy chốt",
     []),
    ("Thảo luận và các mối đe doạ tới tính hợp lệ",
     "Duy · work/WS7-duy/bao_cao/ch7.md. Kể lại việc nhóm tự sửa kết luận RQ1 lần 1",
     []),
    ("Kết luận",
     "Hoàng · work/WS1-hoang/bao_cao/ch8.md. Mỗi RQ một câu trả lời có số",
     []),
]


def report_chapter(title, source, sections):
    note = run(f"[Người viết: {source}. Mỗi RQ theo khung phương pháp → kết quả → trả lời. "
               "Xoá đoạn này khi ghép.]", i=True)
    out = [para(run(title), style="Heading1"), para(note)]
    for s in sections:
        out.append(para(run(s), style="Heading2"))
        out.append(para(run("[Ghép nội dung mục này. Xoá đoạn này khi ghép.]", i=True)))
    return "".join(out)


def report_back_matter():
    return "".join([
        para(run("Phụ lục"), style="TieuDeKhongSo"),
        para(run("[Phụ lục nếu có. Xoá trang này nếu không dùng.]", i=True)),
        para(run("Tài liệu tham khảo"), style="TieuDeKhongSo"),
        para(run("[Ghép danh mục tài liệu tham khảo của cả nhóm, đánh số theo thứ tự trích dẫn "
                 "[x,y,z]; dùng style “Tài liệu tham khảo”. Xoá đoạn này khi ghép.]", i=True)),
    ])


def report_body():
    return "".join([
        cover(REPORT_TITLE),
        front_matter(),
        "".join(report_chapter(*c) for c in REPORT_CHAPTERS),
        report_back_matter(),
        sect_pr(page_fmt="decimal"),
    ])


def vn(x):
    return f"{x:.1f}".replace(".", ",")


def load_baseline():
    with open(CSV_PATH, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cover(title="[TÊN ĐỀ TÀI]"):
    blank = para(style="TrangBia")
    member_rows = "".join(
        para(run(name, not_bold=True), style="TrangBia",
             ppr='<w:spacing w:line="360" w:lineRule="auto"/>') for name in MEMBERS)
    return "".join([
        para(run("BỘ GIÁO DỤC VÀ ĐÀO TẠO"), style="TrangBia"),
        para(run("ĐẠI HỌC BÁCH KHOA HÀ NỘI"), style="TrangBia"),
        para(run("---------------------------------------"), style="TrangBia"),
        blank * 6,
        para(run("TIỂU LUẬN MÔN HỌC", sz=32), style="TrangBia", ppr='<w:spacing w:after="120"/>'),
        para(run("IT5440 – NGUYÊN LÝ VÀ KỸ THUẬT PHÂN TÍCH CHƯƠNG TRÌNH"), style="TrangBia",
             ppr='<w:spacing w:after="360"/>'),
        para(run(f"Đề tài 1TT: {title}", sz=28), style="TrangBia",
             ppr='<w:spacing w:after="600"/>'),
        para(run("Nhóm M3"), style="TrangBia", ppr='<w:spacing w:after="120"/>'),
        member_rows,
        blank,
        para(run("Giảng viên hướng dẫn: [HỌ VÀ TÊN]", not_bold=True), style="TrangBia"),
        blank * 8,
        para(run("HÀ NỘI – 12/2026"), style="TrangBia"),
        section_end(border=True),
    ])


def front_matter():
    abbr_table = table(["Từ viết tắt", "Nghĩa"], ABBREVIATIONS, [3.5, 12.5], ["left", "left"])
    return "".join([
        para(run("Lời cam đoan"), style="TieuDeKhongSo"),
        para(run("Nhóm M3 xin cam đoan nội dung tiểu luận này là kết quả làm việc của các thành "
                 "viên trong nhóm. Các số liệu trong báo cáo đều chạy lại được từ dữ liệu và mã "
                 "nguồn trong kho mã của nhóm. Mọi tài liệu tham khảo đều được trích dẫn đầy đủ. "
                 "Phần việc có dùng công cụ AI được ghi rõ trong mục đóng góp của từng thành viên.")),
        para(run("Hà Nội, ngày ... tháng 12 năm 2026"), style="Normal",
             ppr='<w:spacing w:before="480"/><w:ind w:left="4536" w:firstLine="0"/><w:jc w:val="center"/>'),
        para(run("Đại diện nhóm", b=True), style="Normal",
             ppr='<w:ind w:left="4536" w:firstLine="0"/><w:jc w:val="center"/>'),

        para(run("Mục lục"), style="TieuDeKhongSo"),
        toc(r'TOC \o "1-4" \h \z \u',
            "Nhấn chuột phải vào đây, chọn Update Field > Update entire table để tạo mục lục."),
        para(run("Danh mục bảng"), style="TieuDeKhongSo"),
        toc(r'TOC \h \z \c "Bảng"', "Nhấn chuột phải, chọn Update Field để tạo danh mục bảng."),
        para(run("Danh mục hình"), style="TieuDeKhongSo"),
        toc(r'TOC \h \z \c "Hình"', "Nhấn chuột phải, chọn Update Field để tạo danh mục hình."),
        para(run("Danh mục từ viết tắt"), style="TieuDeKhongSo"),
        abbr_table,
        section_end(page_fmt="lowerRoman"),
    ])


def placeholder_chapter(title, hint):
    return "".join([
        para(run(title), style="Heading1"),
        para(run(f"[{hint} Xoá đoạn này khi viết. Dùng style Heading 2, 3, 4 cho mục con; "
                 "mỗi nhóm mục con có ít nhất 2 mục.]", i=True)),
    ])


def example_chapter(repos, img_rid):
    chap = 5
    n_repo = len(repos)
    n_build = sum(r["build_ok"] == "1" for r in repos)
    n_test = sum(int(r["so_test"]) for r in repos)
    n_pass = sum(int(r["so_test_dat"]) for r in repos)
    line = [float(r["line_cov_pct"]) for r in repos]
    branch = [float(r["branch_cov_pct"]) for r in repos]
    n_below = sum(b < l for l, b in zip(line, branch))
    jdk = repos[0]["jdk"]

    rows = [[r["repo"], r["so_test"], r["so_test_dat"], vn(float(r["thoi_gian_s"])),
             vn(float(r["line_cov_pct"])), vn(float(r["branch_cov_pct"]))] for r in repos]
    w, h = png_size(PNG_PATH)

    return "".join([
        para(run("Thực nghiệm và đánh giá"), style="Heading1"),
        para(run("[Trang ví dụ: cách trình bày đề mục 4 cấp, bảng, hình, công thức và trích dẫn. "
                 "Số liệu lấy từ dữ liệu nền DevBench của nhóm.]", i=True)),

        para(run("Dữ liệu nền DevBench"), style="Heading2"),
        para(run("Mục này đo dữ liệu nền trên DevBench [2], trước khi đưa test sinh từ đặc tả vào. "
                 "Dữ liệu nền là kết quả của bộ test gốc do lập trình viên viết, dùng làm mốc để so "
                 "sánh. DevBench bổ sung cho benchmark chính của nhóm, vốn đo test sinh từ yêu cầu [1]. "
                 "Cả hai benchmark đều đánh giá bằng test chạy được [1,2].")),

        para(run("Thiết lập đo"), style="Heading3"),
        para(run(f"Nhóm dùng {n_repo} repo Java của DevBench. Mỗi repo được build trong Docker với "
                 f"JDK {jdk}, chạy bộ unit test gốc, rồi đo độ phủ bằng JaCoCo mà không sửa file "
                 "build của repo. Độ phủ dòng tính theo công thức ("),
             xref("_RefCongThuc51", f"{chap}.1"),
             run("), độ phủ nhánh tính tương tự trên số nhánh.")),
        equation_para(equation_coverage(), chap, 1, "_RefCongThuc51"),
        para(run("trong đó C là số dòng được test chạy qua, M là số dòng không được chạy qua."),
             ppr='<w:ind w:firstLine="0"/>'),

        para(run("Kết quả"), style="Heading3"),
        para(run("Số test và thời gian chạy"), style="Heading4"),
        para(xref("_RefBang51", f"Bảng {chap}.1"),
             run(f" cho thấy {n_build}/{n_repo} repo build được và {n_pass}/{n_test} test gốc đều "
                 "đạt. Thời gian chạy tính cả khởi động Gradle nên chỉ để tham khảo.")),
        caption("Bảng", chap, 1, "Kết quả chạy bộ test gốc trên 5 repo DevBench", "_RefBang51"),
        table(["Repo", "Số test", "Số test đạt", "Thời gian (s)", "Phủ dòng (%)", "Phủ nhánh (%)"],
              rows, [4.9, 1.8, 2.1, 2.3, 2.4, 2.5],
              ["left", "center", "center", "center", "center", "center"]),

        para(run("Độ phủ dòng và độ phủ nhánh"), style="Heading4"),
        para(xref("_RefHinh51", f"Hình {chap}.1"),
             run(f" so sánh độ phủ dòng và độ phủ nhánh. Độ phủ dòng từ {vn(min(line))}% đến "
                 f"{vn(max(line))}%. Ở {n_below}/{n_repo} repo, độ phủ nhánh thấp hơn độ phủ dòng. "
                 "Độ phủ cao chưa chắc phát hiện được nhiều lỗi hơn, nên cần đọc cùng các thước đo "
                 "khác như điểm mutation [1,3]. Kết quả chỉ ứng với 5 repo nhỏ, chưa đủ để khái quát "
                 "cho dự án lớn [4].")),
        para(image(img_rid, w, h), style="Hinh"),
        caption("Hình", chap, 1, "Độ phủ dòng và độ phủ nhánh của bộ test gốc", "_RefHinh51"),

        para(run("Đánh giá chung"), style="Heading2"),
        para(run("[Mỗi nhóm mục con có ít nhất 2 mục: có mục 5.1 thì phải có mục 5.2.]", i=True)),
    ])


def back_matter():
    return "".join([
        para(run("Kết luận và hướng phát triển"), style="Heading1"),
        para(run("[Kết luận, hạn chế và hướng phát triển. Xoá đoạn này khi viết.]", i=True)),
        para(run("Phụ lục"), style="TieuDeKhongSo"),
        para(run("[Phụ lục nếu có. Xoá trang này nếu không dùng.]", i=True)),
        para(run("Tài liệu tham khảo"), style="TieuDeKhongSo"),
        "".join(para(run(r), style="TaiLieuThamKhao") for r in REFERENCES),
    ])


def template_body(repos, img_rid):
    return "".join([
        cover(),
        front_matter(),
        "".join(placeholder_chapter(t, h) for t, h in PLACEHOLDER_CHAPTERS),
        example_chapter(repos, img_rid),
        back_matter(),
        sect_pr(page_fmt="decimal"),
    ])


def document_xml(body):
    return f"{XML_HEAD}<w:document {NS}><w:body>{body}</w:body></w:document>"


def footer_xml():
    return (f"{XML_HEAD}<w:ftr {NS}>"
            + para(field("PAGE", run("1")), style="Footer") + "</w:ftr>")


def settings_xml():
    # updateFields: Word hỏi cập nhật field khi mở, mục lục và số bảng/hình tự tạo
    return (f"{XML_HEAD}<w:settings {NS}>"
            '<w:defaultTabStop w:val="720"/>'
            '<w:characterSpacingControl w:val="doNotCompress"/><w:updateFields w:val="true"/>'
            '<w:compat><w:compatSetting w:name="compatibilityMode" '
            'w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat>'
            '<w:themeFontLang w:val="vi-VN"/></w:settings>')


CONTENT_TYPES = XML_HEAD + (
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    '<Default Extension="png" ContentType="image/png"/>'
    '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
    '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
    '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
    '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
    '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
    '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
    '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
    "</Types>")

ROOT_RELS = XML_HEAD + (
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
    '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
    '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
    "</Relationships>")

DOC_RELS = XML_HEAD + (
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    '<Relationship Id="rIdNumbering" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>'
    '<Relationship Id="rIdSettings" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>'
    '<Relationship Id="rIdFooter1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>')
IMG_REL = ('<Relationship Id="rIdImg1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
           'Target="media/hinh_do_phu.png"/>')

CORE = XML_HEAD + (
    '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
    'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
    'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
    "<dc:title>Mẫu báo cáo tiểu luận IT5440</dc:title><dc:creator>Nhóm M3</dc:creator>"
    "<dc:language>vi-VN</dc:language></cp:coreProperties>")

APP = XML_HEAD + (
    '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
    "<Application>make_template.py</Application></Properties>")


def write_docx(out, body, with_image):
    rels = DOC_RELS + (IMG_REL if with_image else "") + "</Relationships>"
    parts = {
        "[Content_Types].xml": CONTENT_TYPES,
        "_rels/.rels": ROOT_RELS,
        "docProps/core.xml": CORE,
        "docProps/app.xml": APP,
        "word/_rels/document.xml.rels": rels,
        "word/document.xml": document_xml(body),
        "word/styles.xml": styles_xml(),
        "word/numbering.xml": numbering_xml(),
        "word/settings.xml": settings_xml(),
        "word/footer1.xml": footer_xml(),
    }
    # Ghi thời điểm cố định để chạy lại ra đúng file như cũ
    fixed = (2026, 11, 30, 0, 0, 0)
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in parts.items():
            z.writestr(zipfile.ZipInfo(name, fixed), data.encode("utf-8"),
                       compress_type=zipfile.ZIP_DEFLATED)
        if with_image:
            z.writestr(zipfile.ZipInfo("word/media/hinh_do_phu.png", fixed), PNG_PATH.read_bytes(),
                       compress_type=zipfile.ZIP_DEFLATED)
    print(f"Đã ghi {out}")


def main():
    write_docx(OUT, template_body(load_baseline(), "rIdImg1"), with_image=True)
    write_docx(REPORT_OUT, report_body(), with_image=False)


if __name__ == "__main__":
    main()
