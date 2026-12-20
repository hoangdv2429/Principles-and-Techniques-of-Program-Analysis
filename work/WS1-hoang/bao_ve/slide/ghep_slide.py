"""BG-19: ghép slide bảo vệ của cả nhóm thành slide_bao_ve.pptx, theo slide báo cáo tiến độ lần 1.

Chuẩn lần 1 (Hoàng chốt 17/12) áp cho cả hai mặt:
- Mẫu: layout, nền, logo, font, màu của Presentation/Report_1/*.pptx; nhãn phần ở góc phải; ghi chú có thời lượng gợi ý
  và "NẾU BỊ HỎI".
- Luồng nội dung: đi đúng thứ tự và tên slide của lần 1, cập nhật bằng kết quả cuối. Cột LAN1 trong THU_TU ghi slide lần 1
  tương ứng; "mới" là slide lần 1 chưa có.

Nội dung: slide và lời nói của từng người trong work/WS<n>/bao_ve/, chương báo cáo, data.json. Biên bản ghi nhận của bộ phận
lấy từ bien_ban.json (xem trường trang_thai: "giả định" hay "đã ký").

  python ghep_slide.py            # cần python-pptx; chạy từ bất kỳ đâu
  python ghep_slide.py --check    # kiểm: số có nguồn, slide chép nguyên đủ chữ, nguồn chưa đổi, không có tên riêng (quy tắc 9)
  python ghep_slide.py --chot     # như --check, và báo lỗi nếu biên bản còn là giả định; chạy trước khi trình bày
"""
import copy
import datetime
import hashlib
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
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_TICK_LABEL_POSITION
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
NGAY = "26/12/2026"

NGUOI = {
    "WS1-hoang": "Đỗ Việt Hoàng", "WS2-hien": "Nguyễn Thị Thu Hiền", "WS3-thuyanh": "Đinh Thuỳ Anh",
    "WS4-hao": "Đoàn Chính Hào", "WS5-luu": "Ngô Văn Tấn Lưu", "WS6-viet": "Trần Tuấn Việt",
    "WS7-duy": "Lê Hoàng Duy",
}
W1, W2, W3, W4, W5, W6, W7 = NGUOI

PHAN = {  # 5 phần như lần 1 -> dòng mô tả ở slide Nội dung
    "1 · Bài toán": "Vấn đề tại bộ phận, hiện trạng, ý chính",
    "2 · Câu hỏi và cách giải quyết": "4 câu hỏi nghiên cứu, benchmark, thiết kế, quy trình, cách đo",
    "3 · Cơ sở lý thuyết": "Khái niệm Chương 9, ba bài gốc, bốn khoảng trống",
    "4 · Kết quả": "Cải tiến, kết quả RQ1–RQ4, đánh giá của bộ phận",
    "5 · Kết luận và kế hoạch": "Đóng góp, biên bản của bộ phận, kế hoạch tiếp theo",
}
P1, P2, P3, P4, P5 = PHAN

# Thứ tự trình bày: (phần, người trình bày, hàm dựng, slide gốc của người đó, slide lần 1 tương ứng, lời nói).
# Lời nói: None = mục cùng tên trong loi_noi.md; hoặc danh sách (thư mục, slide, câu dừng) chép từ loi_noi.md của từng người.
THU_TU = [
    ("Mở đầu", W1, "trang_bia", None, "1", None),
    ("Mở đầu", W1, "noi_dung", None, "2", None),
    (P1, W4, "bai_toan", 1, "3", [(W4, 1, None)]),
    (P1, W5, "hien_trang_quy_trinh", None, "4", None),
    (P1, W1, "y_chinh", None, "mới", None),
    (P2, W7, "bon_rq", None, "5", None),
    (P2, W5, "du_lieu", None, "6", None),
    (P2, W7, "thiet_ke", 2, "7", [(W7, 2, None)]),
    (P2, W7, "quy_trinh", None, "8", None),
    (P2, W7, "phuong_phap_do", None, "9", None),
    (P2, W4, "to_be", 2, "mới", [(W4, 2, None)]),
    (P3, W2, "khai_niem", None, "10", None),
    (P3, W2, "ba_bai_goc", None, "11", None),
    (P3, W2, "thiet_ke_tu_bai_goc", None, "12", None),
    (P3, W2, "khoang_trong", 1, "13", None),
    (P4, W1, "cai_tien", None, "14", None),
    (P4, W2, "ket_qua_rq1", 3, "17", [(W2, 3, None)]),
    (P4, W6, "ket_qua_rq2", 1, "17", [(W6, 1, None)]),
    (P4, W7, "ket_qua_rq3", 3, "17", [(W7, 3, "Về giới hạn:")]),
    (P4, W3, "luoi_415", 1, "19", [(W3, 1, None)]),
    (P4, W3, "a_aplus", 2, "19", [(W3, 2, None), (W3, 3, "Kết quả này trong phạm vi")]),
    (P4, W6, "bg09", 2, "mới", [(W6, 2, None)]),
    (P4, W4, "case_devbench", 3, "mới", [(W4, 3, None)]),
    (P4, W4, "bg10", 4, "mới", [(W4, 4, None)]),
    (P4, W1, "bon_tra_loi", None, "18", None),
    (P4, W1, "doi_chieu", None, "20", None),
    (P5, W2, "dong_gop", None, "21", None),
    (P5, W1, "bien_ban", None, "mới", None),
    (P5, W1, "ke_hoach", None, "22", None),
    (P5, W1, "cam_on", None, "23", None),
]
# Phụ lục: slide gốc của từng người đã rút gọn ở phần chính, giữ nguyên chữ để tra cứu. (tiêu đề, thư mục, slide, hàm)
PHU_LUC = [
    ("Phụ lục: hiện trạng tại bộ phận, đủ năm chỉ số", W5, 1, "hien_trang"),
    ("Phụ lục: quy trình đề xuất (TO-BE), chi tiết", W4, 2, "to_be_chu"),
    ("Phụ lục: ba nguyên tắc phương pháp luận", W2, 2, "ba_nguyen_tac"),
    ("Phụ lục: DevBench, dữ liệu nền", W5, 3, "nen_devbench"),
    ("Phụ lục: ba việc để đặc tả UT có ích", W3, 3, "ba_viec"),
]
GIU_NGUYEN = {"luoi_415", "case_devbench", "bg10"}  # slide chính chép nguyên chữ của người làm (trừ tiêu đề)

# Câu hỏi dự kiến -> slide, theo thứ tự câu trong loi_noi.md của từng người (Hoàng: tra_loi_bao_ve.md).
HOI = {
    W1: ["bg09"] * 5 + ["to_be", "quy_trinh", "cam_on", "bg09", "bien_ban"],
    W2: ["ket_qua_rq1"] * 4 + ["dong_gop", "luoi_415"] + ["khoang_trong"] * 2,
    W3: ["luoi_415"] * 3 + ["a_aplus"] * 3,
    W4: ["bai_toan", "to_be", "to_be", "case_devbench", "case_devbench", "case_devbench", "bg10", "bg10", "bg10", "bg10", "case_devbench"],
    W5: ["hien_trang_quy_trinh"] * 5 + ["du_lieu"] * 2,
    W6: ["bg09"],
    W7: ["ket_qua_rq2", "thiet_ke", "a_aplus", "ket_qua_rq3"],
}

# Nguồn của các con số trên từng slide (quy tắc 10); slide không ghi thì không có số cần nguồn.
BC = {w: f"work/{w}/bao_cao" for w in NGUOI}
NGUON_SO = {
    "bai_toan": ["data.json"],
    "hien_trang_quy_trinh": [f"work/{W5}/bao_ve/slides.pptx"],
    "y_chinh": ["work/WS1-hoang/hinh1/hinh1.json", "data.json", f"{BC[W7]}/ch4.md"],
    "du_lieu": [f"{BC[W7]}/ch4.md", f"work/{W5}/bao_ve/slides.pptx", f"{BC[W4]}/ch6_devbench.md"],
    "thiet_ke": [f"work/{W7}/bao_ve/slides.md", f"{BC[W7]}/ch4.md"],
    "quy_trinh": [f"{BC[W7]}/ch4.md", "Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx"],
    "phuong_phap_do": [f"{BC[W7]}/ch4.md"],
    "to_be": [f"work/{W4}/bao_ve/slides.md"],
    "khoang_trong": [f"work/{W2}/bao_ve/slides.md", f"{BC[W2]}/ch2.md"],
    "ba_bai_goc": ["Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx"],
    "thiet_ke_tu_bai_goc": ["tai_lieu.json"],
    "cai_tien": ["data.json"],
    "ket_qua_rq1": [f"work/{W2}/bao_ve/slides.md"],
    "ket_qua_rq2": ["data.json", f"work/{W6}/bao_ve/slides.md"],
    "ket_qua_rq3": [f"work/{W7}/bao_ve/slides.md", f"work/{W7}/bao_ve/loi_noi.md"],
    "a_aplus": [f"work/{W3}/bao_ve/slides.pptx"],
    "bg09": ["data.json", f"work/{W6}/bao_ve/slides.md"],
    "bon_tra_loi": ["data.json"],
    "doi_chieu": ["data.json", "tai_lieu.json", "bien_ban.json", f"work/{W2}/bao_ve/slides.md"],
    "dong_gop": [f"work/{W7}/bao_ve/slides.md", f"{BC[W7]}/ch3_1_3_3.md", f"work/{W2}/bao_ve/slides.md"],
    "bien_ban": ["data.json", "bien_ban.json"],
    "ke_hoach": ["data.json"],
}


def goi(ws):
    return "Thuỳ Anh" if ws == W3 else NGUOI[ws].split()[-1]


def so_slide(ham):
    return next(i for i, t in enumerate(THU_TU, 1) if t[2] == ham)


def duong(f):
    return HERE / f if (HERE / f).exists() else ROOT / f


# Bảng màu của slide lần 1
INK, CHI, RED, PINK, GREY, LINE, CAM, WHITE = (
    "262626", "595959", "C00000", "FBE9E9", "F2F2F2", "A6A6A6", "D98E04", "FFFFFF")
THEME = dict(dk2=INK, lt2=GREY, accent1=RED, accent2=PINK, accent3=CHI, accent4=LINE, accent5=CAM, accent6="7F7F7F")
MAU_THEME = {INK: TC.TEXT_2, GREY: TC.BACKGROUND_2, RED: TC.ACCENT_1, PINK: TC.ACCENT_2, CHI: TC.ACCENT_3,
             LINE: TC.ACCENT_4, CAM: TC.ACCENT_5, WHITE: TC.BACKGROUND_1}
CLR_MAP = dict(bg1="lt1", tx1="dk1", bg2="lt2", tx2="dk2")  # nền 2 là màu nhạt, chữ 2 là màu đậm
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
        for manh in re.findall(r"[^\S\xa0]+|(?:\S|\xa0)+", text):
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


# ---------- đọc markdown, lời nói ----------

def runs_md(s):
    """**đậm**, *nghiêng*, `mã` -> [(chữ, định dạng)]."""
    s = re.sub(r"(?<=\d) → (?=\d)|(?<=\bp) (?=[<=])|(?<=\bp[ \xa0][<=]) (?=\d)", lambda m: m.group(0).replace(" ", "\xa0"), s.replace("\\|", "|"))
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
    """Nguyên văn một slide markdown (kể cả tiêu đề)."""
    t = (ROOT / f"work/{ws}/bao_ve/slides.md").read_text(encoding="utf-8")
    return re.search(rf"(?ms)^# Slide {n}\s*[–-]\s*(.*?)(?=^# Slide |\Z)", t).group(1)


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
    """Lời nói trong loi_noi.md của từng người -> {số slide: lời nói}; bỏ câu chuyển ý vì thứ tự ghép khác."""
    t = (ROOT / f"work/{ws}/bao_ve/loi_noi.md").read_text(encoding="utf-8")
    if ws == W6:  # hai đoạn, mỗi đoạn một slide
        doan = [p.strip() for p in t.split("\n## ")[0].split("\n\n")[1:] if p.strip()]
        if len(doan) != 2:
            raise SystemExit(f"loi_noi.md của WS6 có {len(doan)} đoạn, cần 2")
        return {1: doan[0], 2: doan[1]}
    out = {}
    for m in re.finditer(r"(?ms)^#{2,3} Slide (\d+)\b[^\n]*\n(.*?)(?=^#{2,3} |\Z)", t):
        dong = [re.sub(r"^>\s?", "", ln) for ln in m.group(2).splitlines() if not re.match(r"\*Chuyển ý:\*", ln)]
        out[int(m.group(1))] = re.sub(r"\n{2,}", "\n", "\n".join(dong)).strip().replace("`", "")
    return out


def doc_loi_khung(D):
    """loi_noi.md của thư mục này -> {hàm: (lời nói, nguồn soạn, [(hỏi, đáp)])}."""
    b, so = D["bb"], D["so"]
    kn = b["kha_nang_ap_dung"]
    thay = {"ngay_ky": b["ngay_ky"], "kha_nang_thuong": kn[0].lower() + kn[1:],
            "cau_muc_4": "đã xem các kết quả chính" + (", đồng ý góp ý và đánh giá lượt xác nhận bộ kiểm chứng"
                                                       if b["muc_4_gop_y_danh_gia"] else "")}
    out = {}
    for m in re.finditer(r"(?ms)^### (\w+)\n(.*?)(?=^### |\Z)", (HERE / "loi_noi.md").read_text(encoding="utf-8")):
        t = re.sub(r"\{(\w+)\}", lambda k: str(thay.get(k.group(1)) or so[k.group(1)]), m.group(2).strip())
        tu = re.match(r"Soạn từ: (.+)\n+", t)
        t = t[tu.end():] if tu else t
        hoi = re.findall(r"(?m)^HỎI: (.+?) → (.+)$", t)
        noi = re.sub(r"\n{2,}", "\n", re.sub(r"(?m)^HỎI: .*$", "", t)).strip()
        out[m.group(1)] = (noi, tu.group(1) if tu else None, hoi)
    return out


def bo_md(t):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    return re.sub(r"(?m)^- ", "• ", t.replace("**", "").replace("`", "")).strip()


def doc_hoi(D):
    """Câu hỏi dự kiến của từng người -> {hàm: [(hỏi, đáp, người soạn)]}."""
    out = {}
    for ws, cho in HOI.items():
        if ws == W1:
            t = (HERE.parent / "tra_loi_bao_ve.md").read_text(encoding="utf-8")
            cau = []
            for m in re.finditer(r"(?ms)^## Câu (\d+)(?: \(nhóm tự thêm\))?\. (.*?)\n(.*?)(?=^## |\Z)", t):
                dap = re.search(r"(?s)\*\*Trả lời\.\*\* (.*?)(?=\n\n\*\*(?:Căn cứ|Nguồn|Đường sửa|Hiện trạng|Giới hạn)|\Z)",
                                m.group(3)).group(1)
                dap = re.sub(r"\n+", "\n", dap)
                dap = re.sub(r" ?\[nếu kịp[^\]]*\]", "", dap)  # lời dặn khi soạn, không phải câu trả lời
                dap = re.sub(r"\*\*\[điền ô được tích[^\]]*\]\*\*", f'"{D["bb"]["kha_nang_ap_dung"]}"', dap)
                if "[điền" in dap:
                    raise SystemExit(f"tra_loi_bao_ve.md câu {m.group(1)} còn chỗ trống")
                cau.append((m.group(2), f"{dap} (căn cứ, giới hạn: tra_loi_bao_ve.md, câu {m.group(1)})"))
        else:
            t = (ROOT / f"work/{ws}/bao_ve/loi_noi.md").read_text(encoding="utf-8")
            if ws == W3:
                cau = re.findall(r"(?m)^- \*\*(.+?)\*\* (.+)$", t.split("## Nếu thầy hỏi")[1])
            elif ws == W6:
                cau = [("Cổng 2 khác gì cho agent thấy code?", t.split("\n## ")[1].split("\n\n", 1)[1])]
            else:
                hang = re.findall(r"(?m)^\| (.+?) \| (.+?) \|$", t.split("## Câu hỏi có thể gặp")[1])
                cau = [h for h in hang if h[0] != "Câu hỏi" and not set(h[0]) <= set("- ")]
        if len(cau) != len(cho):
            raise SystemExit(f"{ws}: có {len(cau)} câu hỏi dự kiến, HOI ghi {len(cho)}")
        for (q, a), k in zip(cau, cho):
            out.setdefault(k, []).append((bo_md(q), bo_md(a), ws))
    return out


# ---------- vẽ ----------

KIEU = {"xam": (GREY, None, INK, RED), "hong": (PINK, None, INK, RED), "do": (RED, None, WHITE, WHITE),
        "vien": (WHITE, RED, INK, RED), "trang": (WHITE, None, INK, RED)}
LE, LE_D = 0.15, 0.1  # lề trong thẻ


def to(fill, rgb):
    fill.solid()
    fill.fore_color.theme_color = MAU_THEME[rgb]


def tex(ten):
    m = re.search(r"\\newcommand\{\\%s\}\{(.*?)\}\s*$" % ten, INFO.read_text(encoding="utf-8"), re.M | re.S)
    return m.group(1).replace("--", "–")


def P(text, bullet=False, **f):
    d = dict(runs=runs_md(text) if isinstance(text, str) else text, bullet=bullet, k=f.pop("k", 1))
    rgb = f.pop("rgb", None)
    if f:
        d["runs"] = [(t, {**g, **f}) for t, g in d["runs"]]
    if rgb:
        d["rgb"] = rgb
    return d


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
            r.font.name = f.get("font") or (MONO if f.get("m") else FONT)
            if f.get("font"):  # ký hiệu không có trong Times New Roman
                for the_ in ("a:ea", "a:sym"):
                    etree.SubElement(r._r.get_or_add_rPr(), qn(the_)).set("typeface", f["font"])
            to(r.font.fill, f.get("c") or p.get("rgb") or rgb)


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


def hop(s, x, y, w, h, paras, size, rgb=INK, anchor=MSO_ANCHOR.TOP, can=None, ten=None, sau=0.3):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    ghi(tf, paras, size, rgb, can, sau)
    if ten:
        tb.name = ten
    return tb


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


def bang(s, rows, x, y, w, h_max, cot=None, tu=13, den=11, ten="Bảng", dau=True, dam=True, dem=0.06):
    """Bảng kiểu lần 1: hàng đầu đỏ, hàng xen xám. Trả về (mép dưới, cỡ chữ)."""
    nc = len(rows[0])
    tong = [max(2.5, *(sum(len(t) for t, _ in r[c]) for r in rows)) for c in range(nc)]
    cot = cot or [v ** 0.6 for v in tong]
    ws = [w * v / sum(cot) for v in cot]
    mx, my = 0.08, 0.04
    can_ = [max(rong(u, tu, True) for r in rows for t, _ in (r[c] or [(" ", {})]) for u in re.split(r"[^\S\xa0]+", t) or [" "]) + 2 * mx + 0.05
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


def to_mau(blob, rgb):
    """Biểu tượng PNG một màu: tô lại."""
    im = Image.open(io.BytesIO(blob)).convert("RGBA")
    moi = Image.new("RGBA", im.size, tuple(int(rgb[i:i + 2], 16) for i in (0, 2, 4)) + (0,))
    moi.putalpha(im.getchannel("A"))
    out = io.BytesIO()
    moi.save(out, "PNG")
    out.seek(0)
    return out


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
    if phan in PHAN or phan == "Phụ lục":  # nhãn phần ở góc phải, như lần 1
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


# ---------- mở đầu ----------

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


def dau_muc(s, x, y, w, chu, size=14.5):
    hop(s, x, y, w, 0.28, [P(chu, b=True)], size, ten="Đề mục")


def chan(s, chu, y=6.44, h=0.4):
    """Dòng chú thích xám ở chân slide, như lần 1."""
    paras = [P(chu)]
    hop(s, X0, y, X1 - X0, h, paras, vua(paras, X1 - X0, h, 11, 9), CHI, MSO_ANCHOR.BOTTOM, ten="Chú thích")


def chevron(s, o, y, h, size=14, gop=0.24, x=X0, w=X1 - X0):
    """Dải mũi tên; o = [(đoạn, nền)]."""
    cw = (w + gop * (len(o) - 1)) / len(o)
    for i, (paras, nen) in enumerate(o):
        xx = x + i * (cw - gop)
        sh = khoi(s, xx, y, cw, h, nen, MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON, ten=f"Bước {i + 1}")
        sh.adjustments[0] = 0.3
        lui = 0.3 * h
        hop(s, xx + (0.08 if i == 0 else lui), y, cw - lui - (0.1 if i == 0 else lui) - 0.02, h, paras, size,
            INK if nen in (GREY, LINE, PINK) else WHITE, MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, f"Chữ bước {i + 1}", sau=0.05)


def ba_the(s, o, x=5.95, y=Y0, w=X1 - 5.95, h=1.4, gap=0.14, size=13):
    """Cột thẻ bên phải biểu đồ như slide 17 của lần 1: hồng (số lớn), xám, trắng viền đỏ."""
    for i, (dau, chu) in enumerate(o):
        kieu = ("hong", "xam", "vien")[i % 3]
        paras = [P(dau, b=True, rgb=INK if kieu == "xam" else RED, k=1.55 if i == 0 else 1.12), P(chu)]
        sz = vua(paras, w - 2 * LE, h - 2 * LE_D, size, 11)
        the(s, x, y + i * (h + gap), w, h, paras, sz, kieu, MSO_ANCHOR.MIDDLE, ten=f"Thẻ {i + 1}", sau=0.12)
    return y + len(o) * (h + gap) - gap


def bieu_do(s, kieu, nhom, day, x, y, w, h, mau, ten, dinh_dang="0.0", gap=60, tu=0, den=None, chu=12, nhan=True):
    """Biểu đồ PowerPoint (sửa được) theo màu lần 1."""
    cd = CategoryChartData(number_format=dinh_dang)
    cd.categories = nhom
    for t, v in day:
        cd.add_series(t, v)
    gf = s.shapes.add_chart(kieu, Inches(x), Inches(y), Inches(w), Inches(h), cd)
    gf.name = ten
    ch = gf.chart
    ch.font.name, ch.font.size = FONT, Pt(chu)
    ch.font.color.theme_color = TC.TEXT_2
    ch.has_title = False
    ch.has_legend = len(day) > 1
    if ch.has_legend:
        ch.legend.position, ch.legend.include_in_layout = XL_LEGEND_POSITION.BOTTOM, False
    va, ca = ch.value_axis, ch.category_axis
    va.visible, va.has_major_gridlines = False, False
    va.minimum_scale = tu
    if den:
        va.maximum_scale = den
    ca.format.line.color.theme_color = MAU_THEME[LINE]
    ca.has_major_gridlines = False
    if kieu == XL_CHART_TYPE.BAR_CLUSTERED:
        ca.reverse_order = True
    pl = ch.plots[0]
    pl.gap_width, pl.overlap = gap, 0
    pl.has_data_labels = True
    dl = pl.data_labels
    dl.number_format, dl.number_format_is_linked, dl.position = dinh_dang, False, XL_LABEL_POSITION.OUTSIDE_END
    dl.font.name, dl.font.size, dl.font.bold = FONT, Pt(chu), True
    for q, m in zip(pl.series, mau):
        q.format.fill.solid()
        q.format.fill.fore_color.theme_color = MAU_THEME[m]
        q.invert_if_negative = False
    return ch


# ---------- 1 · Bài toán ----------

def bai_toan(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Bài toán tại bộ phận", phan, ws)
    hop(s, X0, Y0 - 0.02, X1 - X0, 0.28, [P("Công cụ BA tạo sinh: từ yêu cầu khách hàng (RF), dùng LLM viết tài liệu thiết kế và đặc tả UT")],
        14, ten="Công cụ")
    chevron(s, [([P(t, b=True)], RED) for t in ("RF", "BRD / SRS", "BD", "DD + đặc tả UT")], Y0 + 0.38, 0.75, 14, 0.15, w=7.3)
    the(s, 7.9, Y0 + 0.38, 1.6, 0.75, [P("Test bắt được lỗi?", b=True, rgb=RED)], 14, "vien", MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, "Đích")
    hop(s, 3.5, Y0 + 1.2, 6.0, 0.25, [P("agent lập trình đọc yêu cầu, có hoặc không có đặc tả UT, rồi viết test")], 12, CHI,
        can=PP_ALIGN.RIGHT, ten="Chú thích bước")
    y = Y0 + 1.7
    the(s, X0, y, X1 - X0, 1.4, [P("Câu hỏi đặt ra", b=True, rgb=RED, k=0.72),
        P("Test do AI agent sinh từ đặc tả có thực sự bắt được lỗi, hay chỉ “chạy đạt”?", b=True)],
        19, "hong", MSO_ANCHOR.MIDDLE, ten="Câu hỏi đặt ra", sau=0.15)
    luoi(s, [([("Chạy đạt chưa chắc bắt được lỗi", {"b": True})], runs_md(
                f"E1, lượt 1, agent chỉ thấy kịch bản: **{d['pass1_a']}/{d['n_e1']}** test chạy đạt, nhưng chỉ **{d['kc1_a']}** test diệt hết "
                "mutant mà test của lập trình viên diệt được.")),
             ([("Bộ phận cần biết", {"b": True})], runs_md(
                "Đặc tả UT của công cụ có làm test bắt lỗi tốt hơn không, cái giá bao nhiêu, cần kiểm gì để tin một test đạt?"))],
         X0, y + 1.6, X1 - X0, 1.95, 2, tu=16.5)
    chan(s, "Tài liệu và mã nguồn của bộ phận thuộc thoả thuận bảo mật (NDA), nên thí nghiệm chạy trên benchmark công khai.")
    return s, []


def hien_trang_quy_trinh(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Hiện trạng và quy trình tại bộ phận", phan, ws)
    dau_muc(s, X0, Y0 - 0.1, 5, "Quy trình hiện tại (AS-IS)")
    iw, ih = Image.open(HERE / "hinh/as_is.png").size
    w = 9.7
    h = w * ih / iw
    pic = s.shapes.add_picture(str(HERE / "hinh/as_is.png"), Inches(5 - w / 2), Inches(Y0 + 0.22), Inches(w), Inches(h))
    pic.name = "Hình AS-IS"
    pic._element.nvPicPr.cNvPr.set("descr", "Quy trình AS-IS: từ RF tới UT code và các vòng review")
    y = Y0 + 0.22 + h + 0.12
    dau_muc(s, X0, y, 5, "Số liệu bộ phận cung cấp")
    cw = (X1 - X0 - 0.36) / 3
    for i, (so, chu) in enumerate((("3–8 ngày công", "viết đặc tả UT cho một feature của module"),
                                   ("khoảng 10%", "ca UT bị sửa khi review (ước lượng)"), ("1 dự án", "nội bộ đang dùng công cụ"))):
        the(s, X0 + i * (cw + 0.18), y + 0.36, cw, 1.1, [P(so, b=True, rgb=RED, k=1.5), P(chu)], 14, anchor=MSO_ANCHOR.MIDDLE,
            can=PP_ALIGN.CENTER, ten=f"Số {i + 1}", sau=0.1)
    thanh(s, y + 1.64, [P("→ Không có bước kiểm riêng đặc tả UT so với điều kiện nghiệm thu: bộ kiểm chứng của nhóm chèn vào chỗ này",
                         b=True, rgb=RED)], tu=15, h_max=1.0)
    chan(s, "Thời gian viết UT code thủ công và lỗi lọt qua UT: bộ phận không có số (bảng đủ ở phụ lục). Nguồn: biên bản phỏng vấn ẩn danh "
            "và trả lời bổ sung, 12/2026. Trình bày khái quát do ràng buộc bảo mật.")
    return s, []


def ghim_bieu_do(ch, x, y, w, h):
    """Ghim vùng vẽ (tỷ lệ theo khung) để chữ đặt giữa các cột không lệch khi PowerPoint tự dàn."""
    pa = ch._chartSpace.chart.plotArea
    for cu in pa.findall(qn("c:layout")):
        pa.remove(cu)
    pa.insert(0, etree.fromstring(
        '<c:layout xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart"><c:manualLayout><c:layoutTarget val="inner"/>'
        '<c:xMode val="edge"/><c:yMode val="edge"/>' + "".join(f'<c:{k} val="{v}"/>' for k, v in zip("xywh", (x, y, w, h)))
        + "</c:manualLayout></c:layout>"))


def y_chinh(prs, phan, ws, n, D):
    """Câu ý chính và Hình 1 (cùng số với bài báo và báo cáo: work/WS1-hoang/hinh1/hinh1.json)."""
    h = json.loads((ROOT / "work/WS1-hoang/hinh1/hinh1.json").read_text(encoding="utf-8"))
    a, b = h["a"], h["b"]
    s = slide_moi(prs, "1_Section Header", "Ý chính: chạy đạt chưa đủ, phải kiểm rồi sửa", phan, ws)
    cau = [P(f"Test do agent viết thường chạy đạt mà vẫn sót lỗi. Chạy thử trên code đúng và trên 10 lỗi cài, rồi để agent sửa: số test "
             f"bắt được mọi lỗi còn lại tăng từ **{b['kc'][0]} lên {b['kc'][1]}** trên {b['n']} cặp, với khoảng {b['token_them_pct']}% "
             "token nhiều hơn.")]
    the(s, X0, Y0 - 0.02, X1 - X0, 1.08, cau, vua(cau, X1 - X0 - 2 * LE, 1.08 - 2 * LE_D, 17.5, 14), "hong", MSO_ANCHOR.MIDDLE, ten="Ý chính")
    w3 = (X1 - X0) / 3
    chevron(s, [([P(t, b=True)], m) for t, m in (("Agent viết test", GREY), ("Chạy đạt trên code đúng", GREY),
                                                 ("Bắt được mọi lỗi cần bắt", RED))], Y0 + 1.18, 0.46, 13.5, 0.12)

    def hang(y, cao_, tieu_de, day, mau, gap, ten, ty):
        dau_muc(s, X0, y, X1 - X0, tieu_de, 13.5)
        ch = bieu_do(s, XL_CHART_TYPE.COLUMN_CLUSTERED, ["Viết", "Đạt", "Bắt đủ lỗi"], day, X0, y + 0.28, X1 - X0, cao_, mau, ten, "0", gap,
                     den=round(day[0][1][0] * 1.22), chu=13)
        ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.NONE
        ghim_bieu_do(ch, 0, 0.01, 1, ty)

    y1, y2 = Y0 + 1.74, Y0 + 3.4
    hang(y1, 1.3, f"Vấn đề: {a['n']} kịch bản, viết một lần, không kiểm", [("Số test", (a["n"], a["dat"], a["kc"]))], [LINE], 115,
         "Biểu đồ hao hụt", 0.98)
    for i, chu in enumerate((f"{a['trot']} trượt: gọi sai API hoặc framework", f"{a['sot']} đạt nhưng sót lỗi")):
        hop(s, X0 + (i + 1) * w3 - 0.7, y1 + 0.62, 1.4, 0.85, [P(chu, b=True, rgb=RED)], 12, RED, MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER,
            f"Hao hụt {i + 1}")
    hang(y2, 1.6, f"Thêm hai cổng: {b['n']} cặp chưa từng dùng, cùng đặc tả UT",
         [("Không cổng", (b["n"], b["dat"][0], b["kc"][0])), ("Qua cổng 2, cổng 4 và sửa", (b["n"], b["dat"][1], b["kc"][1]))],
         [LINE, RED], 190, "Biểu đồ có cổng", 0.79)
    for i, (dau, chu) in enumerate((("Cổng 2", "chạy trên code đúng"), ("Cổng 4", "chạy trên 10 lỗi cài"))):
        the(s, X0 + (i + 1) * w3 - 0.62, y2 + 0.68, 1.24, 0.8, [P(dau, b=True), P(chu)], 11.5, "vien", MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER,
            dau, sau=0.05)
    chan(s, "Lỗi cần bắt: mutant mà test của lập trình viên diệt được; hàng dưới không tính 10 mutant đã dùng ở cổng 4. Hai hàng là hai lượt "
            "chạy khác nhau. Mức tăng là của cả quy trình, không tách được từng cổng.")
    return s, []


# ---------- 2 · Câu hỏi và cách giải quyết ----------

def bon_rq(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Bốn câu hỏi nghiên cứu", phan, ws)
    o = [("RQ1", "§9.2 · [1]", "Khi agent chuyển yêu cầu thành test chạy được, test hỏng ở khâu nào, với tỷ lệ bao nhiêu?"),
         ("RQ2", "§9.8 · [1]", "Thấy code và chỉ dẫn “kịch bản là chuẩn” thay đổi Pass, KC, tỷ lệ bắt lỗi cài và tỷ lệ chép lỗi ra sao?"),
         ("RQ3", "§9.3–9.5 · [19]", "Trong các test đã đạt, Pass và độ phủ dự báo KC tới đâu; vì sao mutant còn sống?"),
         ("RQ4", "câu hỏi của bộ phận", "Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, "
          "chi phí bao nhiêu?")]
    w, h, gap = 4.41, 1.95, 0.18
    for i, (rq, nhan, cau) in enumerate(o):
        x, y = X0 + (i % 2) * (w + gap), Y0 + (i // 2) * (h + gap)
        the(s, x, y, w, h, [P(rq, b=True, rgb=RED, k=1.5), P(cau)], 17, "hong" if i == 3 else "xam", ten=f"Thẻ {rq}", sau=0.4)
        wn = rong(nhan, 12, False, False) + 0.35
        vien_thuoc(s, x + w - wn - 0.12, y + 0.14, wn, 0.32, [P(nhan)], 12, ten=f"Liên hệ {rq}")
    y = Y0 + 2 * h + gap + 0.2
    the(s, X0, y, X1 - X0, 1.0, [P("Thang kết quả dùng chung cho bốn câu hỏi", b=True, k=0.85),
        P("đặc tả → sinh → biên dịch → nối → thực thi → assertion → đạt (Pass) → bắt được lỗi (KC)", b=True)], 15.5, "do",
        MSO_ANCHOR.MIDDLE, ten="Thang kết quả", sau=0.15)
    chan(s, "[1] Survey sinh test bằng LLM · [19] Metamorphic Coverage. KC (KillComplete): chạy đạt và diệt hết mutant mà test của lập trình "
            "viên diệt được.")
    return s, []


def du_lieu(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Dữ liệu: chọn benchmark và lý do", phan, ws)
    rows = [("Tiêu chí", "Req2Test-Bench [14] (chính)", "DevBench [15] (case study)"),
            ("Yêu cầu dạng văn bản", "Kịch bản Gherkin (.feature)", "PRD dạng văn xuôi"),
            ("Có mã và test của lập trình viên", "Có", "Có, 5 repo Java, 41/41 test gốc đạt"),
            ("Đo được khả năng bắt lỗi", "Mutant có sẵn, KillComplete", "Đo độ phủ; chưa chấm mutation"),
            ("Phần nhóm dùng", "python-docx, algorand-sdk (bỏ Kapua vì nặng)", "idcenter, java_heap")]
    y, size = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0, X1 - X0, 3.1, [2.6, 3.4, 3.0], tu=14, dem=0.2)
    dau_muc(s, X0, y + 0.18, 8, "Mẫu của ba phép so chính")
    o = [("180", "instance · E1: A so với B, hai lượt (python-docx 123, algorand-sdk 57)"), ("45", "instance · A+ so với A, hai lượt"),
         ("38", "cặp chưa dùng · xác nhận bộ kiểm chứng")]
    x, cw = X0, (2.55, 1.75, 1.95)
    for i, ((so, chu), w) in enumerate(zip(o, cw)):
        the(s, x, y + 0.54, w, 1.6, [P(so, b=True, rgb=RED, k=1.9), P(chu)], 13, anchor=MSO_ANCHOR.MIDDLE, can=PP_ALIGN.CENTER,
            ten=f"Mẫu {i + 1}", sau=0.05)
        x += w + 0.14
    the(s, x, y + 0.54, X1 - x, 1.6, [P("Hạn chế", b=True, rgb=RED, k=1.1), P("Gherkin chưa phải định dạng tài liệu ở công ty; model có "
        "thể đã thấy dữ liệu công khai khi huấn luyện")], 12, "hong", MSO_ANCHOR.MIDDLE, ten="Hạn chế", sau=0.1)
    return s, [size]


def thiet_ke(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Cách giải quyết: thiết kế thí nghiệm", phan, ws)
    hop(s, X0, Y0 - 0.04, X1 - X0, 0.3, [P("**Mỗi thí nghiệm đổi một yếu tố** so với đối chứng; riêng Cổng đổi cả quy trình kiểm và sửa")],
        15, ten="Nguyên tắc")
    o = [("A", "Code bị che", "View target-hidden, chuẩn của benchmark", "hong"), ("B", "Thấy code", "View đầy đủ, chạy thử được test", "hong"),
         ("A+", "A + đặc tả UT", "Thêm đặc tả UT do công cụ BA sinh", "xam"), ("Cổng", "A+ qua kiểm chứng", "Cổng 2, cổng 4 và sửa; so với sinh một lần", "xam")]
    cw, gap = (X1 - X0 - 0.54) / 4, 0.18
    for i, (a, b_, c, k) in enumerate(o):
        the(s, X0 + i * (cw + gap), Y0 + 0.36, cw, 1.6, [P(a, b=True, rgb=RED, k=1.9), P(b_, b=True, k=1.1), P(c, rgb=CHI)], 12.5, k,
            ten=f"Nhánh {a}", sau=0.08)
    y = Y0 + 2.16
    dau_muc(s, X0, y, 6, "Các thí nghiệm")
    hang = [("E1", "A so với B", "180 instance × 2 lượt; McNemar từng lượt", "theo giao thức", True),
            ("Lỗi cài", "Thêm chỉ dẫn “kịch bản là chuẩn”", "320 cặp trên code có một lỗi cài", "theo giao thức", True),
            ("A+", "A+ so với A", "45 instance × 2 lượt; so với mức dao động", "sau khi xem số", False),
            ("Xác nhận", "Có cổng so với sinh một lần", "38 cặp chưa dùng, cùng đặc tả UT", "theo giao thức", True)]
    for i, (a, b_, c, nhan, do) in enumerate(hang):
        yy = y + 0.38 + i * 0.52
        hop(s, X0 + 0.05, yy, 0.95, 0.4, [P(a, b=True)], 15, RED, MSO_ANCHOR.MIDDLE, ten=f"Thí nghiệm {a}")
        hop(s, 1.5, yy, 3.1, 0.4, [P(b_, b=True)], 14, anchor=MSO_ANCHOR.MIDDLE, ten=f"So sánh {a}")
        hop(s, 4.6, yy, 3.3, 0.4, [P(c)], 13, CHI, MSO_ANCHOR.MIDDLE, ten=f"Mẫu {a}")
        sh = vien_thuoc(s, 7.95, yy + 0.03, 1.55, 0.34, [P(nhan, b=True, rgb=WHITE if do else RED)], 12, do, ten=f"Bằng chứng {a}")
        if not do:
            to(sh.line.fill, RED); sh.line.width = Pt(1)
    thanh(s, y + 2.55, [P("**Đọc số:** hai lượt cùng nhánh đã lệch nhau, KC trùng 168/180 (A) và 161/180 (B), nên không đọc chênh lệch từng "
                         "instance từ một lượt.")], tu=13.5, h_max=0.75)
    chan(s, "Agent như nhau ở mọi nhánh: Codex CLI 0.161.0 + gpt-6.1-sol, mức suy luận high. Cụm thống kê là file feature.")
    return s, []


def quy_trinh(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Quy trình thực nghiệm", phan, ws)
    o = [("REQ", "Yêu cầu", "Scenario Gherkin và chữ ký các hàm cần kiểm."),
         ("VIEW", "Nguồn thông tin", "A: che thân hàm. B: mở code. A+: A cộng đặc tả UT của công cụ BA."),
         ("GEN", "Sinh test", "Codex + gpt-6.1-sol trong sandbox. Mỗi instance sinh một lần (@1)."),
         ("EVAL", "Chấm", "Mã đúng → Pass, khâu hỏng. Mutant → recall, KillComplete."),
         ("STAT", "Kiểm định", "So theo cặp; McNemar hoặc hoán dấu; bootstrap theo cụm.")]
    gap = 0.14
    cw, h = (X1 - X0 - 4 * gap) / 5, 2.0
    for i, (ma, ten, chu) in enumerate(o):
        the(s, X0 + i * (cw + gap), Y0, cw, h, [P([(ma, {"b": True, "m": True, "c": RED})], k=1.3), P(ten, b=True, k=1.1), P(chu, rgb=CHI)],
            12.5, ten=f"Tầng {ma}", sau=0.15)
    for i, t in enumerate(("tasks.jsonl", "workspace", "predictions", "instances")):  # file trung gian giữa hai tầng
        xc = X0 + (i + 1) * (cw + gap) - gap / 2
        sh = khoi(s, xc - 0.58, Y0 + h + 0.08, 1.16, 0.28, INK, ten=f"File {t}")
        sh.text_frame.margin_left = sh.text_frame.margin_right = sh.text_frame.margin_top = sh.text_frame.margin_bottom = 0
        sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        ghi(sh.text_frame, [P([(t, {"b": True, "m": True})])], 10, WHITE, PP_ALIGN.CENTER)
    y = thanh(s, Y0 + h + 0.52, [P([("Đường phụ cho nhánh A+", {"b": True, "c": RED}), (" · công cụ BA tạo sinh: feature → BRD → SRS → BD → DD "
              "+ đặc tả UT → chọn ca UT theo truy vết → VIEW", {})])], tu=13.5, h_max=0.8, ten="Đường phụ A+")
    dau_muc(s, X0, y + 0.18, 9, "Mới so với lần 1: nhánh có cổng")
    chevron(s, [([P("Test vừa sinh", b=True)], LINE), ([P("Cổng 2", b=True), P("nối được chưa?", k=0.85)], RED),
                ([P("Sửa", b=True), P("tối đa một phiên", k=0.85)], GREY), ([P("Cổng 4", b=True), P("10 mutant", k=0.85)], RED),
                ([P("Sửa", b=True), P("tối đa một phiên", k=0.85)], GREY), ([P("EVAL", b=True), P("mutant còn lại", k=0.85)], LINE)],
            y + 0.55, 0.85, 13, 0.2)
    thanh(s, y + 1.6, [P("**Chạy lại được:** đầu vào, prediction, log và kết quả chấm của mọi lượt được lưu; mọi số trong báo cáo có script, "
                        "không gọi model.")], "xam", 13.5, h_max=0.8, ten="Tái lập")
    return s, []


def phuong_phap_do(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Cách giải quyết: phương pháp đo", phan, ws)
    o = [("KillComplete (KC)", "Chỉ số chính: test chạy đạt VÀ diệt hết các mutant mà test của lập trình viên diệt được"),
         ("Pass", "Test sinh ra chạy đạt trên mã đúng"),
         ("KC_ngoài", "KC trên các mutant agent chưa được thấy khi sửa (bỏ 10 mutant của cổng 4)"),
         ("Bắt lỗi cài · báo động giả", "Test diệt đúng lỗi đã cài · test trượt trên code đúng"),
         ("Chi phí", "Token, số lượt gọi, thời gian sinh và chấm")]
    w, gap = 5.3, 0.12
    h = (5.3 - 4 * gap) / 5
    for i, (a, b_) in enumerate(o):
        the(s, X0, Y0 + i * (h + gap), w, h, [P(a, b=True, rgb=RED if i == 0 else INK, k=1.15), P(b_, rgb=CHI)], 13.5,
            "hong" if i == 0 else "xam", MSO_ANCHOR.MIDDLE, ten=a, sau=0.05)
    x, wr = 6.1, X1 - 6.1
    dau_muc(s, x, Y0 - 0.04, wr, "Thang kết quả")
    thang = ["sinh", "biên dịch", "nối (binding)", "thực thi", "assertion", "đạt (Pass)", "bắt được lỗi (KC)"]
    for i, t in enumerate(thang):
        lui = i * 0.1
        sh = khoi(s, x + lui, Y0 + 0.32 + i * 0.45, wr - 2 * lui, 0.38, RED if i > 4 else GREY, ten=f"Khâu {t}")
        sh.text_frame.margin_top = sh.text_frame.margin_bottom = 0
        sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        ghi(sh.text_frame, [P(t, b=i > 4)], 13, WHITE if i > 4 else INK, PP_ALIGN.CENTER)
    the(s, x, Y0 + 3.62, wr, 1.68, [P("Thống kê", b=True, rgb=RED, k=1.15), P("So theo cặp trên cùng instance: McNemar, hoán dấu theo cụm; "
        "KTC bootstrap theo cụm feature."), P("**Ba nhãn:** *theo giao thức* · *mô tả* · *sau khi xem số*")], 12.5, "vien", MSO_ANCHOR.MIDDLE,
        ten="Thống kê", sau=0.2)
    return s, []


def to_be(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Cách giải quyết: bộ kiểm chứng 4 cổng (TO-BE)", phan, ws)
    iw, ih = Image.open(HERE / "hinh/to_be.png").size
    h = 4.42
    w = h * iw / ih
    pic = s.shapes.add_picture(str(HERE / "hinh/to_be.png"), Inches(5 - w / 2), Inches(Y0), Inches(w), Inches(h))
    pic.name = "Hình TO-BE"
    pic._element.nvPicPr.cNvPr.set("descr", "Quy trình đề xuất (TO-BE) với bộ kiểm chứng 4 cổng")
    thanh(s, Y0 + h + 0.12, [P("**Giữ nguyên** chuỗi tài liệu và hai vòng review; cổng chạy tự động, TL xem kết quả."),
                             P("**Mức can thiệp:** cổng 1 gợi ý (luật UTQ-01 còn báo nhầm 51/153, chưa rõ khả năng bắt trên dữ liệu mới); cổng 2–4 cảnh báo.")],
          tu=13.5, h_max=0.85)
    chan(s, "Việc chia cổng theo hai vòng review là nhóm đọc từ phỏng vấn, chưa được người phát triển công cụ xác nhận. Chi tiết ở phụ lục.", 6.6, 0.22)
    return s, []


# ---------- 3 · Cơ sở lý thuyết ----------

def khai_niem(prs, phan, ws, n, D):
    """Slide 10 lần 1, bỏ liên hệ chọn test hồi quy vì RQ4 đã đổi (07/12)."""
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
    thanh(s, Y0 + 2 * h + gap + 0.22, [P("**Liên hệ:** §9.2 sinh ca kiểm thử tự động (RQ1)"),
          P("**Luận điểm chung:** test “chạy đạt” và “phủ nhiều” chưa đủ; phải đo khả năng bắt lỗi.")], tu=15, h_max=1.0)
    return s, []


def ba_bai_goc(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Ba bài báo gốc: luận điểm chính", phan, ws)
    o = [("[1]", "LLM-Based Test Generation: Information Sources, Generation Strategies, and Quality Evidence", "arXiv 2610.05001 · survey",
          "Tổng hợp 95 nguồn theo bốn chiều: mục tiêu kiểm thử, thông tin có khi sinh, cơ chế sinh, bằng chứng đánh giá",
          "Chạy thử trên code giúp test chạy được, nhưng làm oracle kém độc lập"),
         ("[19]", "Metamorphic Coverage", "Proc. ACM on Software Engineering, 2026",
          "Đo phần code khác biệt được thực thi giữa một cặp lần chạy; tương quan với số bug mạnh hơn line coverage",
          "Độ phủ dòng không đo được phần code đã thực sự được kiểm chứng"),
         ("NameRTS", "Names Are All You Need: Effective and Safe Regression Test Selection for Python", "arXiv 2605.25356",
          "Đồ thị nối phần tử code với tên định danh; chọn test khi phần tử bị sửa đi tới được từ tên trong test, không dựng call graph",
          "Tên trong test phản ánh ý định của test sát hơn coverage")]
    gap = 0.15
    w, h = (X1 - X0 - 2 * gap) / 3, 5.45
    for i, (ma, ten, nguon_, lam, ke) in enumerate(o):
        x = X0 + i * (w + gap)
        the(s, x, Y0, w, h, [P("")], 12, ten=f"Bài {ma}")
        hop(s, x + 0.18, Y0 + 0.12, w - 0.36, 0.4, [P(ma, b=True)], 20, RED, ten=f"Mã {ma}")
        hop(s, x + 0.18, Y0 + 0.58, w - 0.36, 1.3, [P(ten, b=True), P(nguon_, rgb=RED, k=0.95)], 12.5, ten=f"Tên bài {ma}", sau=0.1)
        hop(s, x + 0.18, Y0 + 2.0, w - 0.36, 1.75, [P("Bài báo làm gì", b=True, rgb=CHI, k=0.9), P(lam)], 13.5, ten=f"Nội dung {ma}", sau=0.25)
        the(s, x + 0.12, Y0 + 3.87, w - 0.24, 1.45, [P("Luận điểm nhóm kế thừa", b=True, rgb=RED, k=0.9), P(ke, b=True)], 13.5, "trang",
            MSO_ANCHOR.MIDDLE, ten=f"Kế thừa {ma}", sau=0.1)
    return s, []


def thiet_ke_tu_bai_goc(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Từ ba bài gốc đến thiết kế của nhóm", phan, ws)
    rows = [("Bài", "Nhóm kế thừa", "Thể hiện trong đề tài", "Phần nhóm không thực hiện"),
            ("[1] Survey", "Biến thao tác là nguồn thông tin", "Nhánh A (chỉ yêu cầu), B (+ code), A+ (+ đặc tả UT); RQ1, RQ2, RQ4",
             "Không tái lập phân loại của survey"),
            ("[19] Metamorphic Coverage", "Coverage chưa đủ; ý tưởng so sánh một cặp lần chạy",
             "KillComplete; cặp (mã gốc, mutant): mutant sống vì test không chạy tới hay chạy tới mà không kiểm (RQ3)",
             "Không làm kiểm thử biến hình, không tính MC theo định nghĩa"),
            ("NameRTS", "Liên kết test với code qua tên", "API F1 (hàm test gọi) đặt cạnh độ phủ khi dự báo KC (RQ3)",
             "Không làm chọn test hồi quy")]
    y, size = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0, X1 - X0, 4.6, [1.6, 2.1, 3.3, 2.0], tu=15.5, dem=0.36)
    thanh(s, y + 0.35, [P("→ Muốn biết test tốt hay không, phải đo khả năng bắt lỗi thực tế chứ không chỉ là độ phủ", b=True, rgb=RED)],
          tu=15.5, h_max=0.9)
    chan(s, "NameRTS: arXiv 2605.25356. MC: Metamorphic Coverage. API F1: so tập hàm mà test sinh ra và test của lập trình viên gọi.")
    return s, [size]


def khoang_trong(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Từ tài liệu đến bốn khoảng trống", phan, ws)
    chevron(s, [([P("1.046", b=True, k=1.5), P("kết quả thô, sáu chuỗi truy vấn arXiv")], LINE),
                ([P("527", b=True, k=1.5), P("bản ghi sau khi bỏ trùng")], CHI),
                ([P("12", b=True, k=1.5), P("công trình giữ lại")], RED)], Y0, 0.95, 13, 0.3)
    y = Y0 + 1.1
    w1, w2 = 4.1, 4.4
    dau_muc(s, X0, y, w1, "Đã có"); dau_muc(s, X1 - w2, y, w2, "Khoảng trống → câu hỏi của nhóm")
    o = [("RQ1", "Test sinh từ yêu cầu, chấm bằng cú pháp, độ giống tài liệu hoặc cảm nhận", "Chưa phân tầng khâu hỏng trên thang sinh → … → oracle"),
         ("RQ2", "Đo việc thấy code trên từng hàm", "Chưa đo với tác tử trên toàn kho mã, chạy được mã, kể cả khi code có lỗi"),
         ("RQ3", "Độ phủ và mutant với test người viết, hoặc LLM sinh từ mã nguồn", "Chưa có với test do tác tử sinh từ kịch bản yêu cầu"),
         ("RQ4", "Đặc tả do LLM sinh, chấm bằng độ giống, cảm nhận, coverage và Pass", "Chưa chấm bằng khả năng diệt mutant; chưa đo chi phí của chuỗi cổng")]
    h, gap = 0.84, 0.12
    for i, (rq, a, b_) in enumerate(o):
        yy = y + 0.36 + i * (h + gap)
        the(s, X0, yy, w1, h, [P(a)], 13.5, anchor=MSO_ANCHOR.MIDDLE, ten=f"Đã có {rq}")
        m = khoi(s, X0 + w1 + 0.06, yy + h / 2 - 0.14, 0.38, 0.28, LINE, MSO_SHAPE.RIGHT_ARROW, ten=f"Mũi tên {rq}")
        the(s, X1 - w2, yy, w2, h, [P([(rq + "  ", {"b": True, "c": RED}), (b_, {})])], 13.5, "hong", MSO_ANCHOR.MIDDLE, ten=f"Khoảng trống {rq}")
    chan(s, "Trong phạm vi các công trình đã khảo sát; chỉ chạy được arXiv và Crossref. 12 công trình: 7 bài bắt buộc, 3 bài chọn theo khoảng trống, "
            "2 bài từ sàng lọc.")
    return s, []


# ---------- 4 · Kết quả ----------

def cai_tien(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Cải tiến so với Req2Test-Bench gốc", phan, ws)
    rows = [
        ("Cải tiến", "Đã làm", "Thực nghiệm chứng minh", "Kết quả"),
        ("Nhánh B: agent thấy toàn bộ code (bài gốc [14] chỉ có view che code)", f"Dựng view đầy đủ cho {d['n_e1']} instance; thêm nhánh thấy code "
         "nhưng không chạy được test", "E1: A so với B, hai lượt (RQ2)", f"Pass {d['pass1_a']} → {d['pass1_b']}, {d['pass2_a']} → {d['pass2_b']}; "
         "KC tăng ít hơn, chưa đạt ngưỡng"),
        ("Chỉ dẫn “kịch bản là chuẩn, code có thể sai”", "Đổi đúng hai câu trong prompt", f"{d['n_y1']} cặp trên code có lỗi cài (RQ2)",
         f"Bắt lỗi {d['m1_o']} → {d['m1_p']}; báo động giả {d['gia_o']} → {d['gia_p']}"),
        ("Nhánh A+: thêm đặc tả UT của công cụ BA", "Công cụ viết đặc tả UT; chọn ca UT theo truy vết tới yêu cầu",
         f"A so với A+, {d['n_aplus']} instance, hai lượt (RQ4)", "Chưa khác A vượt mức dao động"),
        ("Bộ kiểm chứng kèm bước sửa", "Cổng 2 và cổng 4 kiểm test, báo lỗi cho agent; mỗi cổng sửa tối đa một lần",
         f"Lượt xác nhận: {d['n_bg09']} cặp chưa dùng, giao thức viết trước (RQ4)", f"KC_ngoài {d['kcn_c']} → {d['kcn_g']}; token +{d['token']}%"),
    ]
    rows = [[runs_md(c) for c in r] for r in rows]
    for r in rows[1:]:
        r[3] = [(t, {**f, "b": True, "c": RED}) for t, f in r[3]]
    y, size = bang(s, rows, X0, Y0, X1 - X0, 4.75, [2.5, 2.8, 2.0, 1.95], tu=14, dem=0.14)
    thanh(s, y + 0.22, [P("Về điều kiện: hai nhánh của mỗi phép so dùng cùng instance, cùng mutant, cùng cách chấm.", b=True, rgb=RED),
                        P("Riêng A+ chạy khác máy, khác ngày với A, nên chỉ đọc như mô tả.")], tu=14.5, h_max=0.95)
    return s, [size]


def ket_qua_rq1(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Kết quả RQ1: 72/73 lượt trượt hỏng ở khâu nối", phan, ws)
    bieu_do(s, XL_CHART_TYPE.BAR_CLUSTERED, ["context.table (behave)", "getRequestUrl() sớm", "Setter boolean false",
            "So chuỗi URL thô", "Sai kiểu ABI", "Oracle sai"], [("Số lượt trượt", (59, 6, 4, 2, 1, 1))],
            X0 - 0.1, Y0 + 0.3, 5.45, 4.0, [RED], "Biểu đồ nguyên nhân", "0", 45, den=70, chu=12.5)
    dau_muc(s, X0, Y0 - 0.04, 5.2, "Nguyên nhân của 73 lượt trượt")
    ba_the(s, [("98,6% ở khâu nối", "72/73 lượt trượt hỏng khi gọi framework hoặc API; KTC 95% [92,6; 99,97]. Chỉ 1 lượt do oracle"),
               ("Nhãn benchmark che khâu hỏng", "Cả 73 lượt mang nhãn assertion_failure; đọc từng ca mới thấy lỗi nối"),
               ("Đặc tả UT không giúp khâu này", "A+ cũng 14/14 dừng ở nối: trong 415 ca UT không ca nào nói cách gọi framework")], h=1.38)
    thanh(s, Y0 + 4.6, [P("**Ý nghĩa:** muốn test chạy được thì phải cho agent chạy thử và đọc lỗi, không chỉ viết đặc tả kỹ hơn.")], tu=14.5, h_max=0.7)
    chan(s, "Mô tả. E1 hai lượt (59 lượt trượt) và A+ (14). Nhãn do AI đề xuất, Hiền duyệt, Thuỳ Anh rà soát độc lập và đồng ý 73/73. Hai dự án, "
            "một model.")
    return s, []


def ket_qua_rq2(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Kết quả RQ2: thấy code giúp chạy đạt, lợi ích bắt lỗi nhỏ hơn", phan, ws)
    p = d["pt_e1"]
    khoa = ("1_a", "1_b", "2_a", "2_b")
    bieu_do(s, XL_CHART_TYPE.COLUMN_CLUSTERED, ["Lượt 1 · A", "Lượt 1 · B", "Lượt 2 · A", "Lượt 2 · B"],
            [("Pass", [p[f"pass{k}"] for k in khoa]), ("KillComplete", [p[f"kc{k}"] for k in khoa])],
            X0 - 0.1, Y0 - 0.05, 5.45, 4.45, [LINE, RED], "Biểu đồ E1", den=105, chu=12)
    ba_the(s, [(f"Pass {d['pass1_a']} → {d['pass1_b']}", f"trên {d['n_e1']}; lượt 2: {d['pass2_a']} → {d['pass2_b']}. Cả hai lượt p < 0,001"),
               (f"KC {d['kc1_a']} → {d['kc1_b']}, {d['kc2_a']} → {d['kc2_b']}", f"Từng lượt p = {d['kc1_p']} và {d['kc2_p']}: chưa đạt ngưỡng 0,05"),
               ("Chỉ dẫn “kịch bản là chuẩn”", f"Trên code có lỗi cài, bắt lỗi {d['m1_o']} → {d['m1_p']}/{d['n_y1']} (+{d['m1_hieu']} điểm, "
                f"p = {d['m1_pval']}); báo động giả {d['gia_o']} → {d['gia_p']}")], h=1.4)
    nr = d["norun"]
    thanh(s, Y0 + 4.62, [P(f"**Vì sao:** thấy code mà không chạy được test (B-norun) thì Pass chỉ bằng mức che code ({nr[1]}% so với {nr[0]}%; chạy được: "
                         f"{nr[2]}%). Sơ bộ, một lượt, 45 instance.")], tu=14, h_max=0.75)
    chan(s, "A: che code, B: thấy code; đơn vị %. Theo giao thức, 180 instance của hai dự án. Thử trước với 30 cặp code có lỗi cài (E2): bắt 26/30 so với "
            "30/30 ở đối chứng, p = 0,125.")
    return s, []


def ket_qua_rq3(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Kết quả RQ3: chạy đạt chưa đủ để tin test", phan, ws)
    b = D["md"][ws][n]["blocks"]
    rows = next(r for k, r in b if k == "table")
    dau_muc(s, X0, Y0 - 0.04, 5.2, "Trong các test đã đạt (E1), tỷ lệ đạt KC")
    y, _ = bang(s, rows, X0, Y0 + 0.32, 5.25, 2.6, [1.5, 1.6, 1.6], tu=15, dem=0.3)
    the(s, X0, y + 0.2, 5.25, 4.42 - (y + 0.2 - Y0), [P("Vì sao mutant còn sống", b=True, k=1.12),
        P("Chủ yếu vì test **không chạy tới** đoạn code có lỗi: python-docx 3394/3636 mutant sống (93,3%), algorand-sdk 887 (68%).")],
        14, ten="Vì sao", anchor=MSO_ANCHOR.MIDDLE, sau=0.2)
    ba_the(s, [("54–58%", "test đã đạt là đạt KC, ở cả hai nhánh và hai lượt"),
               ("Độ phủ dự báo khá tốt", "AUC 0,87–0,91, nhưng đây là độ phủ so với test tham chiếu"),
               ("Khi dùng thật không có test tham chiếu", "nên độ phủ này không làm cổng kiểm được")], h=1.38)
    thanh(s, Y0 + 4.62, [P("**Ý nghĩa:** trước khi tin một test đạt, chấm mutation trên một mẫu nhỏ. Đó là cổng 4 của bộ kiểm chứng.")], tu=14.5,
          h_max=0.75)
    chan(s, "Tỷ lệ KC trong test đạt và AUC: mô tả. Phân loại mutant sống: sau khi xem số.")
    return s, []


def a_aplus(prs, phan, ws, n, D):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D, "Kết quả RQ4: chưa phát hiện A+ khác A vượt mức dao động")
    dat_chart(s, o["kc_chart"], X0 - 0.05, Y0 - 0.05, 5.35, 4.4, {"15937F": RED, "2B3A55": LINE, "1B2333": INK}, 1.12, "Biểu đồ KC")
    ba_the(s, [tuple(o[f"Text {j}"].text_frame.text for j in c) for c in ((2, 3), (5, 6), (8, 9))], h=1.38)
    thanh(s, Y0 + 4.6, [P("**Ý nghĩa cho bộ phận:** công cụ cần viết ca biên và ca lỗi mới, kiểm đúng đối tượng của kịch bản, và cho test qua bộ "
                         "kiểm chứng trước khi tin.")], tu=14.5, h_max=0.75)
    chan(s, o["Text 10"].text_frame.text)
    return s, []


def bg09(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Kết quả RQ4: bộ kiểm chứng giúp test bắt lỗi tốt hơn", phan, ws)
    dau_muc(s, X0, Y0 - 0.04, 5.2, "Số test trên 38 cặp, cùng đặc tả UT")
    bieu_do(s, XL_CHART_TYPE.COLUMN_CLUSTERED, ["Chạy đạt (Pass)", "KC_ngoài"],
            [("Sinh một lần", (33, int(d["kcn_c"]))), ("Qua cổng 2, cổng 4 và sửa", (38, int(d["kcn_g"])))],
            X0 - 0.1, Y0 + 0.25, 5.45, 4.15, [LINE, RED], "Biểu đồ BG-09", "0", 70, den=42, chu=13)
    ba_the(s, [(f"{d['kcn_c']} → {d['kcn_g']}/{d['n_bg09']}", "KC_ngoài +23,68 điểm, KTC 95% [+11,11; +36,84], p = 0,0156. Duy kiểm độc lập số chính"),
               ("9 cặp cải thiện, 0 suy giảm", "Cả hai dự án cùng tăng: 7 → 12/20 và 8 → 12/18"),
               (f"Đánh đổi: token +{d['token']}%", "Token sinh và sửa 5,54 → 9,03 triệu, còn thiếu một phiên của nhánh có cổng")], h=1.38)
    thanh(s, Y0 + 4.6, [P("**Đọc đúng mức:** đây là hiệu của cả quy trình kiểm và sửa, không tách được từng cổng; chưa có số đo trên dự án thật.")],
          tu=14.5, h_max=0.75)
    chan(s, "Theo giao thức viết trước, một model, hai dự án. Pass và token: mô tả. KC_ngoài: chạy đạt và diệt hết mutant agent chưa được "
            "thấy khi sửa.")
    return s, []


def bon_tra_loi(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Kết quả theo câu hỏi nghiên cứu", phan, ws)
    o = [
        ("RQ1", "mô tả", d["rq1"], "lượt trượt hỏng ở khâu nối với API và framework, không ở giá trị kỳ vọng."),
        ("RQ2", "theo giao thức", f"{d['pass1_a']} → {d['pass1_b']}",
         f"Pass/{d['n_e1']} khi thấy code (lượt 2: {d['pass2_a']} → {d['pass2_b']}). KillComplete tăng ít hơn, từng lượt "
         f"p = {d['kc1_p']} và {d['kc2_p']}."),
        ("RQ3", "mô tả", d["kcpass1"], f"test đã đạt diệt hết mutant (lượt 2: {d['kcpass2']}). Pass chưa đủ để tin test."),
        ("RQ4", "theo giao thức", f"{d['kcn_c']} → {d['kcn_g']}",
         f"KC_ngoài/{d['n_bg09']} khi thêm bộ kiểm chứng (p = {d['p_bg09']}), token +{d['token']}%. Đặc tả UT một mình "
         "chưa vượt mức dao động (*mô tả*)."),
    ]
    w, h, gap = 4.41, 1.98, 0.18
    for i, (rq, loai, so, cau) in enumerate(o):
        x, y = X0 + (i % 2) * (w + gap), Y0 + (i // 2) * (h + gap)
        the(s, x, y, w, h, [P(rq, b=True, rgb=RED, k=1.35), P(so, b=True, k=1.75), P(cau)], 14.5, "hong" if i == 3 else "xam",
            ten=f"Thẻ {rq}", sau=0.12)
        wn = rong(loai, 12, False, False) + 0.35
        vien_thuoc(s, x + w - wn - 0.12, y + 0.13, wn, 0.3, [P(loai)], 12, ten=f"Loại bằng chứng {rq}")
    thanh(s, Y0 + 2 * h + gap + 0.2, [P("Rút ra", b=True, k=0.82), P(
        "Cho agent chạy test giúp test chạy được; muốn tin test bắt lỗi thì phải kiểm khả năng bắt lỗi trước khi dùng.", b=True)],
        "do", 16, h_max=1.2)
    chan(s, "Giới hạn: một model, hai dự án mã nguồn mở; mutant là lỗi cài tự động, chưa phải lỗi thật.", 6.6, 0.22)
    return s, []


def doi_chieu(prs, phan, ws, n, D):
    d, b = D["so"], D["bb"]
    s = slide_moi(prs, "1_Section Header", "Đối chiếu yêu cầu đề tài", phan, ws)
    tl = sum(bool(a) for a, *_ in json.loads((HERE / "tai_lieu.json").read_text(encoding="utf-8")))
    o = [("Tài liệu và từ khoá", f"{tl} tài liệu trong danh mục; sáu chuỗi truy vấn, 1.046 kết quả, sàng theo tiêu chí viết trước"),
         ("≥ 3 RQ, hiện trạng và quy trình tại công ty", "4 RQ; AS-IS và TO-BE dựng từ phỏng vấn bộ phận, trình bày khái quát (NDA)"),
         ("Phương án theo RQ, thử nghiệm công cụ", f"E1 và A+ hai lượt; {d['n_y1']} cặp code có lỗi cài; {d['n_bg09']} cặp xác nhận theo giao thức viết trước"),
         ("Đóng góp, triết lý, phương pháp đo", "4 đóng góp đều có số liệu; mỗi số ghi loại bằng chứng"),
         ("Báo cáo thực nghiệm tại công ty", f"Người phát triển công cụ chấm phiếu {', '.join(d['likert'])} trên thang 5; trưởng bộ phận ký biên bản "
          f"ghi nhận {b['ngay_ky']}")]
    h, gap = 0.89, 0.1
    for i, (a, b_) in enumerate(o):
        y = Y0 + i * (h + gap)
        khoi(s, X0, y, X1 - X0, h, GREY, ten=f"Nội dung {i + 1}")
        sh = khoi(s, X0 + 0.18, y + h / 2 - 0.27, 0.54, 0.54, RED, MSO_SHAPE.OVAL, ten=f"Số {i + 1}")
        sh.text_frame.margin_left = sh.text_frame.margin_right = 0
        sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        ghi(sh.text_frame, [P(str(i + 1), b=True)], 17, WHITE, PP_ALIGN.CENTER)
        hop(s, X0 + 0.95, y, 6.55, h, [P(a, b=True, k=1.15), P(b_, rgb=CHI)], 13, anchor=MSO_ANCHOR.MIDDLE, ten=f"Chữ {i + 1}", sau=0.05)
        vien_thuoc(s, X1 - 1.45, y + h / 2 - 0.2, 1.25, 0.4, [P("Xong", b=True, rgb=WHITE)], 13, True, ten=f"Trạng thái {i + 1}")
    thanh(s, Y0 + 5 * (h + gap) + 0.04, [P("Đủ cả năm nội dung; lần 1 mới xong nội dung 1, 2 và một phần nội dung 3", b=True, rgb=RED)], tu=14.5, h_max=0.6)
    return s, []


# ---------- 5 · Kết luận và kế hoạch ----------

def cot_the(s, o, x, y, w, h, gap, size, kieu, so=False):
    """Cột thẻ một cỡ chữ; so=True: số thứ tự lớn bên trái như slide 21 của lần 1."""
    lui = 0.42 if so else 0
    doan = [[P(a, b=True, k=1.1), P(b_, rgb=None if k == "do" else CHI)] for (a, b_), k in zip(o, kieu)]
    sz = min(vua(q, w - 2 * LE - lui, h - 2 * LE_D, size, 11) for q in doan)
    for i, (q, k) in enumerate(zip(doan, kieu)):
        yy = y + i * (h + gap)
        sh = the(s, x, yy, w, h, q, sz, k, MSO_ANCHOR.MIDDLE, ten=f"Thẻ {o[i][0][:30]}", sau=0.12)
        if so:
            sh.text_frame.margin_left = Inches(LE + lui)
            hop(s, x + 0.12, yy, lui, h, [P(str(i + 1), b=True)], 24, RED, MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, f"Số {i + 1}")


def so_tl(ten):
    """Số [n] của tài liệu theo tên bài, đọc từ tai_lieu.json: danh mục báo cáo đổi thì số trên slide đổi theo."""
    khop = [x[0] for x in json.loads((HERE / "tai_lieu.json").read_text(encoding="utf-8")) if ten.lower() in x[1].lower()]
    if len(khop) != 1 or not khop[0]:
        raise SystemExit(f"tai_lieu.json: cần đúng một tài liệu có số, tên chứa {ten!r}, thấy {khop}")
    return khop[0]


def dong_gop(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Đóng góp và triết lý khoa học", phan, ws)
    w1, w2 = 4.45, 4.35
    dau_muc(s, X0, Y0 - 0.04, w1, "Bốn đóng góp"); dau_muc(s, X1 - w2, Y0 - 0.04, w2, "Triết lý khoa học")
    o = [("Thấy code có lợi nhờ chạy được test", "Pass 158 → 173 và 159 → 171/180; KC từng lượt chưa đạt p < 0,05"),
         ("Nhãn benchmark che khâu hỏng thật", "73/73 lượt mang nhãn assertion, 72/73 hỏng ở khâu gọi API hoặc framework"),
         ("“Kịch bản là chuẩn” giúp bắt thêm lỗi cài", "245 → 280/320; trượt trên code đúng 20 → 25/320"),
         ("Chấm đặc tả UT bằng KC; bộ kiểm chứng", "A+ chưa khác A vượt mức dao động; qua cổng: KC_ngoài 15 → 24/38")]
    cot_the(s, o, X0, Y0 + 0.32, w1, 1.21, 0.12, 14, ["xam"] * 4, True)
    o = [("Hậu thực chứng: đo được nhưng có sai số", "Đối chứng cặp, đổi một biến, lặp lại để đo dao động"),
         ("Bác bỏ được", f"Lượt xác nhận viết trước điều kiện: p < 0,05 và hiệu > 0 · {so_tl('Logic of Scientific Discovery')}"),
         ("Đăng ký trước, khoá phân tích", "Tách xác nhận khỏi thăm dò; viết “chưa phát hiện được” thay cho “không có tác dụng”"),
         ("Design Science cho bộ kiểm chứng", "Dựng, trình diễn rồi đo trên mẫu chưa dùng, kể cả chi phí · "
          f"{so_tl('Design Science in Information Systems Research')}, {so_tl('Design Science Research Methodolog')}")]
    cot_the(s, o, X1 - w2, Y0 + 0.32, w2, 1.21, 0.12, 14, ["do", "hong", "hong", "hong"])
    return s, []


def bien_ban(prs, phan, ws, n, D):
    d, b = D["so"], D["bb"]
    s = slide_moi(prs, "1_Section Header", "Đóng góp cho bộ phận và biên bản ghi nhận", phan, ws)
    w1, w2 = 4.3, 4.5
    dau_muc(s, X0, Y0 - 0.04, w1, "Nhóm đã chuyển"); dau_muc(s, X1 - w2, Y0 - 0.04, w2, f"Trưởng bộ phận xác nhận, ký {b['ngay_ky']}")
    o = [("Luật gợi ý cho đặc tả UT (cổng 1)", "Kèm đề xuất đặt cổng 2–4 vào vòng sinh test; đã mở PR, chờ chủ repo công cụ xem xét"),
         ("Công cụ dòng lệnh của bộ kiểm chứng", f"Người phát triển công cụ tự chạy lại, ra đúng số cảnh báo: {d['p1_g2']} ở cổng 2, {d['p1_g4']} ở cổng 4"),
         ("Kết quả trên benchmark công khai", f"Phiếu của người phát triển công cụ: {', '.join(d['likert'])} trên thang 5")]
    cot_the(s, o, X0, Y0 + 0.32, w1, 1.24, 0.11, 14, ["xam"] * 3, True)
    muc = ["Công cụ BA tạo sinh là sản phẩm bộ phận đang phát triển; đồng ý cho nhóm thử nghiệm",
           "Nhóm chỉ dùng repo mã nguồn mở, không dùng tài liệu hay mã của bộ phận và khách hàng", "Đã xem các kết quả chính của nhóm"]
    if b["muc_4_gop_y_danh_gia"]:
        muc.append("Đồng ý góp ý và đánh giá kết quả lượt xác nhận bộ kiểm chứng")
    if b["dong_y_cong_bo"]:
        muc.append("Đồng ý để nhóm công bố số liệu tổng hợp")
    gap = 0.1
    h = (3 * 1.24 + 2 * 0.11 - gap * (len(muc) - 1)) / len(muc)
    for i, t in enumerate(muc):
        the(s, X1 - w2, Y0 + 0.32 + i * (h + gap), w2, h, [P([("✓", {"b": True, "c": RED, "font": "Segoe UI Symbol"}), ("  " + t, {})])], 14, "hong", MSO_ANCHOR.MIDDLE,
            ten=f"Xác nhận {i + 1}")
    the(s, X0, Y0 + 4.48, X1 - X0, 0.85, [P("Ý kiến của bộ phận về khả năng áp dụng", b=True, k=0.75), P(f"“{b['kha_nang_ap_dung']}”", b=True)], 18, "do",
        MSO_ANCHOR.MIDDLE, ten="Khả năng áp dụng", sau=0.05)
    chan(s, f"{b['pham_vi_ap_dung']}. Biên bản không phải số đo hiệu quả trên dự án thật. Bản gốc có tên đơn vị và chữ ký, nộp kèm cho giảng viên.")
    return s, []


def ke_hoach(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Kế hoạch tiếp theo và giới hạn", phan, ws)
    y = Y0 + 0.55
    buoc = [("Model khác", "chạy lại E1, chỉ dẫn và bộ kiểm chứng theo giao thức viết trước"), ("Từng cổng", "tách phần của mỗi cổng và của ngân sách token"),
            ("Ngoài mẫu", "đo luật gợi ý trên đặc tả UT chưa dùng"), ("Module thật", "đo thời gian review và cảnh báo đúng, khi có thoả thuận dữ liệu")]
    cw = (X1 - X0) / 4
    ln = s.shapes.add_connector(1, Inches(X0 + 0.3), Inches(y), Inches(X1 - 0.3), Inches(y))
    to(ln.line.fill, LINE); ln.line.width = Pt(1.25); ln.name = "Trục thời gian"
    for i, (a, b_) in enumerate(buoc):
        xc = X0 + cw * (i + 0.5)
        hop(s, xc - cw / 2, y - 0.52, cw, 0.28, [P(f"Bước {i + 1}", b=True)], 13.5, RED, can=PP_ALIGN.CENTER, ten=f"Nhãn bước {i + 1}")
        khoi(s, xc - 0.15, y - 0.15, 0.3, 0.3, RED if i == 3 else CHI, MSO_SHAPE.OVAL, ten=f"Mốc {i + 1}")
        hop(s, xc - cw / 2 + 0.08, y + 0.28, cw - 0.16, 1.1, [P(a, b=True, k=1.15), P(b_, rgb=CHI)], 13, can=PP_ALIGN.CENTER, ten=f"Bước {i + 1}", sau=0.05)
    y += 1.75
    dau_muc(s, X0, y, 6, "Giới hạn chính")
    gh = ["Một model, hai dự án mã nguồn mở; mutant là lỗi cài tự động, chưa phải lỗi thật",
          f"Bộ kiểm chứng: hiệu của cả quy trình, không tách được từng cổng; token sinh và sửa cao hơn khoảng {d['token']}%",
          "Ở bộ phận: một người chấm phiếu, cũng là người phát triển công cụ; chưa có số đo trên dự án thật"]
    for i, t in enumerate(gh):
        the(s, X0, y + 0.38 + i * 0.94, X1 - X0, 0.82, [P([(f"{i + 1}.  ", {"b": True, "c": RED}), (t, {})])], 15, "hong" if i == 0 else "xam",
            MSO_ANCHOR.MIDDLE, ten=f"Giới hạn {i + 1}")
    return s, []


# ---------- slide chép nguyên chữ của người làm (3 slide chính và phụ lục) ----------

def mo_md(prs, phan, ws, n, D, ten):
    s = slide_moi(prs, "1_Section Header", ten, phan, ws)
    b, day = nguon(s, D["md"][ws][n]["blocks"])
    return s, b, day


def mo_pptx(prs, phan, ws, n, D, ten):
    sl = D["pptx"][ws].slides[n - 1]
    o = {sh.name: sh for sh in sl.shapes}
    return slide_moi(prs, "1_Section Header", ten, phan, ws), sl, o, None


def tieu_de_goc(g, ws):
    """Tiêu đề slide .pptx của Lưu (hộp chữ) hoặc Thuỳ Anh (placeholder)."""
    return next(sh for sh in g.shapes if (sh.name == "TextBox 2" if ws == W5 else sh.is_placeholder and sh.placeholder_format.type == 1))


def luoi_415(prs, phan, ws, n, D, ten="Kết quả RQ4: 71,3% ca UT chỉ chép lại ví dụ có sẵn"):
    """Lưới 415 ô: chép nguyên các khối, đổi màu; xám và cam giữ vì lời nói nhắc hai màu này."""
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D, ten)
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


def case_devbench(prs, phan, ws, n, D, ten="Case study DevBench: hỏng chủ yếu ở khâu nối"):
    s, b, day = mo_md(prs, phan, ws, n, D, ten)
    paras = [dict(runs=b[0][1])]
    hc = cao(paras, 13, X1 - X0)
    hop(s, X0, Y0 - 0.02, X1 - X0, hc, paras, 13, ten="Mẫu")
    y, size = bang(s, b[1][1], X0, Y0 + hc + 0.1, X1 - X0, 1.8, [1.6] + [1.2] * 5, tu=14, dem=0.08)
    items = [tach_dau(r) for r in b[2][1]]
    _, size2 = luoi(s, items, X0, y + 0.18, X1 - X0, day - y - 0.18, 2, ["hong", "xam", "xam", "xam"], tu=14)
    return s, [size, size2]


def bg10(prs, phan, ws, n, D, ten="Đánh giá của người phát triển công cụ ở bộ phận"):
    s, b, _ = mo_md(prs, phan, ws, n, D, ten)
    ng = next(sh for sh in s.shapes if sh.name == "Nguồn")  # toàn đường dẫn tệp: chuyển xuống ghi chú, lấy chỗ cho chữ
    D.setdefault("nguon_ghi_chu", {})["bg10"] = ng.text_frame.text
    ng._element.getparent().remove(ng._element)
    day = Y1
    paras = [dict(runs=b[0][1])]
    hc = cao(paras, 13, X1 - X0)
    hop(s, X0, Y0 - 0.02, X1 - X0, hc, paras, 13, ten="Cách làm")
    y, size = bang(s, b[1][1], X0, Y0 + hc + 0.1, X1 - X0, 2.0, [0.5, 7, 1.3], tu=14, dem=0.08)
    w = X1 - X0 - 2 * LE
    y_kien, gh = gach(b[2][1][:-1]), [dict(runs=b[2][1][-1])]  # gạch cuối là giới hạn
    size2 = 14.0
    while cao(y_kien, size2, w, 0.3) + cao(gh, size2, w) + 0.3 + 0.26 + 0.34 > day - y:
        size2 -= 0.5
    h = cao(y_kien, size2, w, 0.3) + 0.3
    the(s, X0, y + 0.18, X1 - X0, h, y_kien, size2, anchor=MSO_ANCHOR.MIDDLE, ten="Ý kiến")
    the(s, X0, y + h + 0.34, X1 - X0, cao(gh, size2, w) + 0.26, gh, size2, "hong", MSO_ANCHOR.MIDDLE, ten="Giới hạn")
    return s, [size, size2]


def hien_trang(prs, phan, ws, n, D, ten):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D, ten)
    rows = [[[(c.text_frame.text, {})] for c in r.cells] for r in o["Table 6"].table.rows]
    ng = o["TextBox 9"].text_frame.text
    _, day = nguon(s, [("source", [(ng, {})])])
    y, size = bang(s, rows, X0, Y0, X1 - X0, 3.9, [3.2, 4.2, 1.6], tu=15, dem=0.2)
    hop(s, X0, y + 0.25, X1 - X0, 0.3, [P(o["TextBox 7"].text_frame.text, b=True)], 16, ten="Tổng kết")
    thanh(s, y + 0.75, [P(o["Rectangle 8"].text_frame.text, b=True, rgb=RED)], tu=15.5, h_max=1.0)
    return s, [size]


def to_be_chu(prs, phan, ws, n, D, ten):
    s, b, day = mo_md(prs, phan, ws, n, D, ten)
    items = [tach_dau(r) for r in next(d for k, d in b if k == "bullets")]
    _, size = luoi(s, items, X0, Y0, X1 - X0, day - Y0, 2, ["xam", "xam", "hong", "xam"], tu=17, gian=0.35)
    return s, [size]


def ba_nguyen_tac(prs, phan, ws, n, D, ten):
    s, b, day = mo_md(prs, phan, ws, n, D, ten)
    _, size = luoi(s, [tach_dau(r) for r in b[0][1]], X0, Y0, X1 - X0, day - Y0, 2, ["xam"] * 3 + ["hong"], tu=17, gian=0.35)
    return s, [size]


def nen_devbench(prs, phan, ws, n, D, ten):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D, ten)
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


def ba_viec(prs, phan, ws, n, D, ten):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D, ten)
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


def theo_du_an(prs, D):
    s = slide_moi(prs, "1_Section Header", "Phụ lục: kết quả E1 theo từng dự án")
    rows = [["Dự án", "Lượt", "Chỉ số", "A", "B", "Chỉ A / chỉ B", "McNemar p"]]
    rows += [[da, k, ten, f"{a}/{n}", f"{b_}/{n}", f"{ca} / {cb}", p] for da, k, ten, n, a, b_, ca, cb, p in D["so"]["du_an"]]
    y, _ = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0, X1 - X0, 4.2, [2, 0.8, 1.1, 1.3, 1.3, 1.5, 1.3], tu=15, dem=0.12)
    thanh(s, y + 0.25, [P("Cùng chiều ở cả hai dự án và cả hai lượt; phép kiểm chính là số gộp 180 instance, không phải từng dự án.")], "xam", 14)
    chan(s, "p: McNemar chính xác, hai phía, chưa hiệu chỉnh nhiều phép kiểm; chỉ để tra cứu. Nguồn: results/E1, results/E1r2.")
    return s


def phu_luc(prs, D):
    """Slide tra cứu sau lời cảm ơn. -> [(tên section, slide, (thư mục, slide gốc) hoặc None)]."""
    ra = []
    tl = json.loads((HERE / "tai_lieu.json").read_text(encoding="utf-8"))
    nhom, moi = [], 12
    for i in range(0, len(tl), moi):
        nhom.append(tl[i:i + moi])
    for i, g in enumerate(nhom, 1):
        s = slide_moi(prs, "1_Section Header", f"Tài liệu tham khảo ({i}/{len(nhom)})")
        bang(s, [[[(a or " ", {"b": True})], [(b_, {})], [(v, {"c": RED})]] for a, b_, v in g], X0, 0.85, X1 - X0, 5.95, [0.55, 7.0, 1.45],
             tu=12, den=10.5, dau=False, ten="Tài liệu", dem=0.03)
        ghi_chu = ("Slide tra cứu, không trình bày. Số thứ tự theo danh mục tài liệu tham khảo của báo cáo; cột phải là chỗ dùng.")
        if not all(a for a, *_ in g):
            ghi_chu += " Dòng không có số là bài gốc thứ ba, danh mục của báo cáo chưa có."
        s.notes_slide.notes_text_frame.text = ghi_chu
        ra.append(("Tài liệu tham khảo", s, None))
    for ten, ws, n, ham in PHU_LUC:
        s, _ = globals()[ham](prs, "Phụ lục", ws, n, D, ten)
        s.notes_slide.notes_text_frame.text = ("Slide tra cứu, không trình bày; mở khi được hỏi. Nội dung nguyên văn của "
                                               f"{NGUOI[ws]}.\n\n{doc_loi_noi(ws).get(n, '')}").strip()
        ra.append(("Phụ lục", s, (ws, n)))
    s = theo_du_an(prs, D)
    s.notes_slide.notes_text_frame.text = "Slide tra cứu, không trình bày; mở khi được hỏi kết quả từng dự án."
    ra.append(("Phụ lục", s, None))
    muc = re.findall(r"(?ms)^## (.*?)\n(.*?)(?=^## |\Z)", (HERE / "thuat_ngu.md").read_text(encoding="utf-8"))
    for i, (ten, than) in enumerate(muc, 1):
        rows = [[runs_md(re.sub("[¹²]", "", c.strip())) for c in ln.strip("|").split("|")] for ln in than.splitlines()
                if ln.startswith("|") and not ln.startswith("|--")][1:]
        s = slide_moi(prs, "1_Section Header", f"Phụ lục: thuật ngữ ({i}/{len(muc)}) · {ten[0].lower() + ten[1:]}")
        bang(s, rows, X0, 0.85, X1 - X0, 5.95, [2.3, 6.7], tu=13, den=11, dau=False, ten="Thuật ngữ")
        s.notes_slide.notes_text_frame.text = "Slide tra cứu, không trình bày; dùng khi được hỏi về thuật ngữ."
        ra.append(("Phụ lục", s, None))
    return ra


def cam_on(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Content with Caption", None)
    hop(s, 4.4, 3.3, 5.2, 0.9, [P("XIN CẢM ƠN!", b=True)], 46, RED, ten="Cảm ơn")
    return s, []


# ---------- khung file, kiểm ----------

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
    # Mẫu lần 1 nối ngược bg2 -> dk2, tx2 -> lt2: nền xám thành đen, chữ đen thành gần trắng. MAU_THEME cần cách nối thông thường.
    prs.slide_master._element.find(qn("p:clrMap")).attrib.update(CLR_MAP)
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


def chu_slide(s, tieu_de=True):
    out = []
    for sh in s.shapes:
        if sh.is_placeholder and sh.placeholder_format.type in (13, 15) or sh.name == "Nhãn phần":
            continue
        if not tieu_de and sh.is_placeholder and sh.placeholder_format.type == 1:
            continue
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
        elif getattr(sh, "has_table", False) and sh.has_table:
            out += [c.text_frame.text for r in sh.table.rows for c in r.cells]
    return "\n".join(out)


def tu_cua(t):
    return Counter(re.findall(r"\w+", t.replace("**", "").replace("*", "").replace("`", "").lower()))


def so_chart(s):
    return [(list(p.categories), [(q.name, tuple(q.values)) for q in p.series])
            for sh in s.shapes if getattr(sh, "has_chart", False) and sh.has_chart for p in sh.chart.plots]


def so_trong(t):
    """Các con số từ hai chữ số trở lên, bỏ dấu chấm và phẩy ("87,8", "87.8" và "1.046" so theo chữ số)."""
    return {(x, re.sub(r"\D", "", x)) for x in re.findall(r"\d+(?:[.,]\d+)*", t) if len(re.sub(r"\D", "", x)) > 1}


def so_bd(s):
    return " ".join(f"{v:g}" for _, day in so_chart(s) for _, gt in day for v in gt)


def doc_nguon(f):
    p = duong(f)
    if p.suffix != ".pptx":
        return re.sub(r"(\d)\.0\b", r"\1", p.read_text(encoding="utf-8")) if p.suffix == ".json" else p.read_text(encoding="utf-8")
    return "\n".join(chu_slide(s) + " " + so_bd(s) for s in Presentation(str(p)).slides)


def bam_nguon():
    """SHA-256 của bài của từng người và các chương có số được dùng, để biết khi nào nguồn đổi sau lần ghép."""
    fs = {f for ds in NGUON_SO.values() for f in ds if duong(f).parent != HERE}
    for ws in NGUOI:
        fs |= {str(p.relative_to(ROOT)) for p in (ROOT / f"work/{ws}/bao_ve").glob("*") if p.name in ("slides.md", "slides.pptx", "loi_noi.md")}
    fs.add("work/WS1-hoang/bao_ve/tra_loi_bao_ve.md")
    return {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest()[:16] for f in sorted(fs)}


def kiem(prs, D):
    loi = []
    spec = importlib.util.spec_from_file_location("tim_ten", ROOT / "work/WS5-luu/bg14/tim_ten.py")
    tt = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tt)
    nm = prs.slide_master._element.find(qn("p:clrMap"))
    if any(nm.get(k) != v for k, v in CLR_MAP.items()):
        loi.append("bảng nối màu của slide master bị ngược: chữ và nền sẽ sai màu")
    ds = list(prs.slides)
    for i, s in enumerate(ds, 1):  # quy tắc 9 và ghi chú
        notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        for ma, rx in tt.PATTERNS.items():
            if rx.search(chu_slide(s) + notes):
                loi.append(f"slide {i}: có tên thuộc nhóm {ma}")
        if not notes.strip():
            loi.append(f"slide {i}: không có ghi chú")
    for i, (s, t) in enumerate(zip(ds, THU_TU), 1):  # quy tắc 10: số nào cũng có trong nguồn ghi ở NGUON_SO
        if t[2] in GIU_NGUYEN or t[2] in ("trang_bia", "noi_dung", "cam_on"):
            continue
        co = {b for f in NGUON_SO.get(t[2], []) for _, b in so_trong(doc_nguon(f))}
        chu = re.sub(r"\[\d+\]|§[\d.–]+", " ", chu_slide(s))  # bỏ số tài liệu tham khảo và số mục
        thieu = sorted(a for a, b in so_trong(chu + " " + so_bd(s)) if b not in co)
        if thieu:
            loi.append(f"slide {i} ({t[2]}): số không có trong nguồn {thieu}")
    tl = sum(1 for s in ds if s.shapes.title and s.shapes.title.text_frame.text.startswith("Tài liệu tham khảo"))
    chep = [(i, ws, n) for i, (_, ws, ham, n, *_) in enumerate(THU_TU, 1) if ham in GIU_NGUYEN]
    chep += [(len(THU_TU) + tl + k, ws, n) for k, (_, ws, n, _) in enumerate(PHU_LUC, 1)]
    for i, ws, n in chep:  # slide chép nguyên: đủ chữ của người làm (trừ tiêu đề, chú thích hình)
        s = ds[i - 1]
        co = tu_cua(chu_slide(s, False) + "\n" + "\n".join(re.findall(rf"(?m)^{re.escape(NHAN_NGUON)} (.*)$", s.notes_slide.notes_text_frame.text)))
        if ws in D["md"]:
            t = re.sub(r"!\[.*?\]\([^)]*\)", "", md_goc(ws, n).split("\n", 1)[1])
            goc = tu_cua(re.sub(r"\]\([^)]*\)", "]", t))
        else:
            g = D["pptx"][ws].slides[n - 1]
            t = chu_slide(g).replace(tieu_de_goc(g, ws).text_frame.text, "", 1)
            if ws == W5:
                t = re.sub(r"(?m)^Nhóm M3 · .*$\n^\d+$", "", t)
            goc = tu_cua(t)
            if so_chart(g) != so_chart(s):
                loi.append(f"slide {i} ({ws} {n}): số trong biểu đồ khác bản gốc")
        thieu, thua = goc - co, co - goc
        if thieu or thua:
            loi.append(f"slide {i} ({ws} {n}): thiếu {dict(thieu)}, thừa {dict(thua)}")
    cu = json.loads((HERE / "nguon_da_doc.json").read_text(encoding="utf-8"))
    doi = [f for f, v in bam_nguon().items() if cu.get(f) != v]
    if doi:
        loi.append("nguồn đã đổi sau lần ghép, đọc lại rồi chạy lại ghep_slide.py: " + ", ".join(doi))
    return loi


CHUAN_BI = """CHUẨN BỊ TRƯỚC KHI TRÌNH BÀY (không đọc):
- Mỗi người xem trước slide của mình và phần "NẾU BỊ HỎI" trong ghi chú; dòng [Tiếp theo] cho biết chuyển lời cho ai.
- Ghi chú có dòng [Soạn lại từ …] là lời mới hoặc rút gọn: người trình bày đọc lại và sửa theo cách nói của mình.
- Các slide sau "Xin cảm ơn" là tài liệu tham khảo, phụ lục và thuật ngữ: chỉ mở khi được hỏi.
- Thống nhất cách gọi: "công ty", "bộ phận" và "công cụ BA tạo sinh"; không nêu tên đơn vị hay tên công cụ."""
NHAC_BB = ("KIỂM TRƯỚC KHI TRÌNH BÀY (không đọc): slide này viết như đã có bản ký, mọi mục ở mức cao nhất. Đối chiếu từng ô với bản ký "
           "thật; ô nào khác thì sửa bien_ban.json rồi ghép lại.")
NHAN_NGUON = "[Dòng nguồn của slide]"
CO_BB = {"doi_chieu", "bien_ban"}  # slide có nội dung của biên bản


def main():
    bb = json.loads((HERE / "bien_ban.json").read_text(encoding="utf-8"))
    if bb["kha_nang_ap_dung"] not in bb["cac_muc_co_the_chon"] or bb["trang_thai"] not in ("giả định", "đã ký"):
        raise SystemExit("bien_ban.json: giá trị không có trong mẫu biên bản")
    D = {"md": {ws: doc_slides_md(ws) for ws in (W2, W4, W6, W7)}, "bb": bb,
         "pptx": {ws: Presentation(str(ROOT / f"work/{ws}/bao_ve/slides.pptx")) for ws in (W3, W5)}}
    gia_dinh = bb["trang_thai"] != "đã ký"
    if not {"--check", "--chot"} & set(sys.argv):
        D["so"] = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
        khung_, hoi = doc_loi_khung(D), doc_hoi(D)
        prs = khung(D)
        theo = Counter()
        for i, (phan, ws, ham, n, lan1, chep) in enumerate(THU_TU):
            s, co = globals()[ham](prs, phan, ws, n, D)
            them, tu = [], None
            if chep:
                doan = []
                for w, k, dung in chep:
                    t = doc_loi_noi(w)[k]
                    if dung and t.count(dung) != 1:
                        raise SystemExit(f"{w} slide {k}: cần đúng một chỗ {dung!r}")
                    doan.append(t.split(dung)[0].strip() if dung else t)
                noi = "\n".join(doan)
            else:
                noi, tu, them = khung_[ham]
            giay = len(noi.split()) / 3.3
            theo[ws] += giay
            ghi_chu = f"[Thời lượng gợi ý: {max(5, round(giay / 5) * 5)} giây]\n\n{noi}"
            if tu:
                ghi_chu += f"\n\n[Soạn lại từ {tu} {goi(ws)} đọc lại trước khi trình bày.]"
            if i + 1 < len(THU_TU):
                ws2 = THU_TU[i + 1][1]
                ghi_chu += f"\n\n[Tiếp theo: slide {i + 2}, {'cùng người nói' if ws2 == ws else NGUOI[ws2]}]"
            if i == 0:
                ghi_chu += "\n\n" + CHUAN_BI + (f"\n- Slide {', '.join(str(so_slide(h)) for h in sorted(CO_BB, key=so_slide))} đang giả định đã có "
                                                "biên bản ký ở mức cao nhất: đối chiếu với bản ký thật trước." if gia_dinh else "")
            if ham in CO_BB and gia_dinh:
                ghi_chu = NHAC_BB + "\n\n" + ghi_chu
            for q, a, *ai in them + hoi.get(ham, []):
                ghi_chu += f"\n\nNẾU BỊ HỎI: {q} → {f'({goi(ai[0])} trả lời) ' if ai and ai[0] != ws else ''}{a}"
            if ham in D.get("nguon_ghi_chu", {}):
                ghi_chu += f"\n\n{NHAN_NGUON} {D['nguon_ghi_chu'][ham]}"
            s.notes_slide.notes_text_frame.text = ghi_chu
            chu = len(re.findall(r"\w+", chu_slide(s)))
            print(f"{i + 1:2d} lần 1: {lan1:3s} {goi(ws):9s} {ham:20s} {chu:3d} từ · ~{giay:3.0f} giây · cỡ chữ {co or '-'}")
        ten = [t[0] for t in THU_TU] + [a for a, *_ in phu_luc(prs, D)]
        them_phan(prs, ten)
        prs.save(str(OUT))
        (HERE / "nguon_da_doc.json").write_text(json.dumps(bam_nguon(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        tong = sum(theo.values())
        print("Thời gian nói (3,3 tiếng/giây):", ", ".join(f"{goi(w)} {v / 60:.1f}" for w, v in theo.items()),
              f"· tổng {tong / 60:.1f} phút")
    prs = Presentation(str(OUT))
    loi = kiem(prs, D)
    co_nhac = any("KIỂM TRƯỚC KHI TRÌNH BÀY" in s.notes_slide.notes_text_frame.text for s in prs.slides if s.has_notes_slide)
    if co_nhac != gia_dinh:
        loi.append("slide chưa ghép lại sau khi sửa bien_ban.json")
    print("\n".join(loi) if loi else f"Kiểm đạt: {len(prs.slides)} slide ({len(THU_TU)} trình bày), số có nguồn, slide chép nguyên đủ chữ, "
                                     "không có tên riêng.")
    if gia_dinh:
        print(f"LƯU Ý: biên bản của bộ phận còn là GIẢ ĐỊNH (slide {', '.join(str(so_slide(h)) for h in sorted(CO_BB, key=so_slide))}).")
    sys.exit(bool(loi) or ("--chot" in sys.argv and gia_dinh))


if __name__ == "__main__":
    main()
