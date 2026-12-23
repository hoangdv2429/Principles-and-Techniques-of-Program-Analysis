"""BG-11: ghép các chương markdown của nhóm thành báo cáo LaTeX (main.pdf).

Chạy (từ gốc repo, sau khi kéo main mới nhất):
    python3 work/WS5-luu/bao_cao/latex/ghep.py           # ghép và biên dịch
    python3 work/WS5-luu/bao_cao/latex/ghep.py --no-pdf  # chỉ ghép và kiểm, không chạy LaTeX

Cần: pandoc (>= 3), XeLaTeX + latexmk + bibtex, font Times New Roman (hoặc TeX Gyre Termes).

Script chỉ ghép, không sửa nội dung của ai. Các việc nó làm với markdown:
  - bỏ tiêu đề cấp 1 của file, dòng "Người viết ...", khối ghi chú "xoá khi ghép", dòng "---";
  - chọn mục theo danh sách CHUONG bên dưới, bỏ mục meta (BO_MUC);
  - bỏ số đánh tay ở đề mục (LaTeX tự đánh), dời cấp đề mục cho khớp chương;
  - đổi dòng "*Bảng X.Y. ...*" thành đầu đề bảng thật (đánh số tự động theo chương);
  - ghép phụ lục (PHU_LUC) vào gen/phu_luc.tex, đánh chữ A, B, ...;
  - bỏ dòng ghi chú "*Nháp: ...*" của người viết (ghi vào canh_bao.md);
  - chèn hình SVG của Việt (HINH_SVG) sau bảng đã định, in SVG ra PDF bằng Chrome headless;
  - thay hình Mermaid bằng hình TikZ theo đầu đề: TO-BE dùng TikZ của Hào, còn lại là AS-IS (dùng chung với slide).
Mọi chỗ lệch (số bảng viết tay khác số tự động, mục chỉ có 1 tiểu mục, tên công ty...)
được ghi vào gen/canh_bao.md để comment lên #54, không tự sửa.
"""
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
GEN = HERE / "gen"
TIKZ_SRC = ROOT / "work/WS5-luu/hien_trang/as_is.tikz"  # dùng chung với slide BG-19
TIKZ_AS_IS = "gen/as_is.tikz"  # chép vào gen/ để thư mục latex/ tự đủ (Overleaf)
TO_BE_SRC = ROOT / "work/WS4-hao/bao_cao/hinh/to_be.tikz"  # Hình 1.2 của Hào (#105)
TIKZ_TO_BE = "gen/to_be.tikz"
TOM_TAT_SRC = ROOT / "work/WS1-hoang/bao_cao/tom_tat.tex"  # trang Tóm tắt của Hoàng (#139)
HINH1_SRC = ROOT / "work/WS1-hoang/hinh1/hinh1_vi.tikz"    # Hình 1 trong trang Tóm tắt
BIB = ROOT / "work/WS2-hien/refs.bib"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"  # in SVG ra PDF

# Hình SVG của Việt (#107): chèn ngay sau bảng có đầu đề chứa `sau_bang`.
# Vị trí và chú thích lấy từ work/WS6-viet/bao_cao/figures/README.md.
HINH_SVG = [
    dict(file="work/WS6-viet/bao_cao/ch5_2.md",
         sau_bang="Kết quả Pass@1 và KillComplete@1 của E1 theo từng lượt",
         svg="work/WS6-viet/bao_cao/figures/rq2-e1.svg",
         ten="So sánh Pass và KillComplete giữa hai nhánh A/B ở từng lượt E1. Mỗi lượt có 180 cặp; "
             "không gộp hai lượt thành mẫu độc lập. KC từng lượt chưa đạt ngưỡng kiểm định đã định."),
    dict(file="work/WS6-viet/bao_cao/ch6_bg09.md",
         sau_bang="trên hai nhánh control và gates",  # khớp cả đầu đề cũ và mới (#142)
         svg="work/WS6-viet/bao_cao/figures/bg09.svg",
         ten="Tỷ lệ Pass và KillComplete ngoài mẫu phản hồi ở lượt xác nhận. Hai nhánh ghép cặp "
             "38 instance; KC ngoài mẫu là chỉ số chính; Pass chỉ mô tả. Hình trình bày tỷ lệ biên, "
             "không thể hiện trực tiếp chuyển đổi của từng cặp."),
]

# Mục meta của PR, không đưa vào báo cáo (ghi lại trong canh_bao.md)
BO_MUC = ["Phần dùng AI", "Nguồn số"]


@dataclass
class Phan:
    file: str                 # đường dẫn từ gốc repo
    chon: list = field(default_factory=list)  # số mục cấp ## cần lấy, rỗng = lấy hết
    dich: int = 0             # dời cấp đề mục (+1: ## thành ###)
    tieu_de: str = ""         # thêm đề mục cấp ## cho cả phần (khi phần là một mục của chương)
    chen: tuple = ()          # (chỗ đánh dấu, file nguồn, dòng bắt đầu, dòng kết thúc)


# Thứ tự và tên chương theo BAN_GIAO.md BG-11 (khung Word 13/12)
CHUONG = [
    ("Bối cảnh tại công ty và hiện trạng", [
        Phan("work/WS4-hao/bao_cao/ch1.md", chon=["1.1", "1.2"]),
        Phan("work/WS5-luu/bao_cao/ch1_1.3.md", chon=["1.3"]),
        Phan("work/WS5-luu/bao_cao/ch1_1.4.md", chon=["1.4"],
             chen=("*[Chèn đoạn sáu chủ đề của Hào", "work/WS4-hao/bao_cao/ch1.md",
                   "Mã hoá chủ đề 27 đơn vị", "Chủ đề 1, 2, 5, 6 có trong hình AS-IS")),
        Phan("work/WS4-hao/bao_cao/ch1.md", chon=["1.5", "1.6"]),
    ]),
    ("Công trình liên quan và khoảng trống", [
        Phan("work/WS2-hien/bao_cao/ch2.md"),
    ]),
    ("Câu hỏi nghiên cứu, triết lý và đóng góp", [
        Phan("work/WS7-duy/bao_cao/ch3_1_3_3.md", chon=["3.1"]),
        Phan("work/WS2-hien/bao_cao/ch3.md", chon=["3.2"]),
        Phan("work/WS7-duy/bao_cao/ch3_1_3_3.md", chon=["3.3"]),
    ]),
    ("Thiết kế thực nghiệm chung", [
        Phan("work/WS7-duy/bao_cao/ch4.md"),
    ]),
    ("Kết quả", [
        Phan("work/WS2-hien/bao_cao/ch5_1.md", dich=1, tieu_de="Kết quả RQ1"),
        Phan("work/WS3-thuyanh/bao_cao/ch5_1.md", chon=["5.1.5"], dich=1),  # BG-17, cuối 5.1
        Phan("work/WS6-viet/bao_cao/ch5_2.md"),
        Phan("work/WS7-duy/bao_cao/ch5_3.md", dich=1, tieu_de="Kết quả RQ3"),
    ]),
    ("Đặc tả UT và bộ kiểm chứng bốn cổng (RQ4)", [
        Phan("work/WS3-thuyanh/bao_cao/ch6.md", dich=1, tieu_de="A+ và đặc tả UT"),
        Phan("work/WS6-viet/bao_cao/ch6_bg09.md"),
        Phan("work/WS4-hao/bao_cao/ch6_devbench.md", dich=1,
             tieu_de="Đặc tả UT trên tài liệu yêu cầu dạng PRD (DevBench)"),
        Phan("work/WS4-hao/bao_cao/ch6_bg10.md", dich=1,
             tieu_de="Ý kiến ban đầu của người phát triển công cụ tại bộ phận"),
    ]),
    ("Thảo luận và các mối đe doạ tới tính hợp lệ", [
        Phan("work/WS7-duy/bao_cao/ch7.md"),
    ]),
    ("Kết luận", [
        Phan("work/WS1-hoang/bao_cao/ch8.md"),
    ]),
]

# Phụ lục, đánh chữ A, B, ... sau \appendix trong main.tex
# Phụ lục dữ liệu và mã nguồn (#54): mỗi người tách đường dẫn khỏi chương vào tệp riêng.
# Chỉ ghép tệp đã có trên main; khi có từ hai tệp, mỗi tệp thành một mục có đầu đề riêng.
# Thứ tự theo chương xuất hiện đầu tiên.
NGUON = [
    ("Bối cảnh (chương 1), DevBench (mục 6.3) và ý kiến ban đầu của bộ phận (mục 6.4)", "work/WS4-hao/bao_cao/phu_luc_nguon.md"),
    ("Tổng quan (chương 2), mục 3.2 và mục 5.1", "work/WS2-hien/bao_cao/phu_luc_nguon_ws2.md"),
    ("Thiết kế nghiên cứu (mục 3.1, 3.3, chương 4), RQ3 (mục 5.3) và thảo luận (chương 7)", "work/WS7-duy/bao_cao/phu_luc_nguon_ws7.md"),
    ("RQ2 (mục 5.2) và lượt xác nhận (mục 6.2)", "work/WS6-viet/bao_cao/phu_luc_nguon.md"),
    ("Đặc tả UT (mục 6.1) và đối chiếu với bài gốc (mục 5.1.5)", "work/WS3-thuyanh/bao_cao/phu_luc_nguon_ws3.md"),
]
NGUON_CO = [(ten, f) for ten, f in NGUON if (ROOT / f).exists()]

PHU_LUC = [
    ("Bảng đóng góp thành viên (CRediT) và khai báo sử dụng công cụ AI", [
        Phan("work/WS7-duy/bao_cao/phu_luc_credit_ai.md"),
    ]),
    ("Dữ liệu và mã nguồn", [
        Phan(f, tieu_de=ten, dich=1) if len(NGUON_CO) > 1 else Phan(f) for ten, f in NGUON_CO
    ]),
]

# Quy tắc 9: không tên công ty, tên công cụ, đường dẫn repo công cụ (mẫu như bg14/tim_ten.py)
TEN_CAM = re.compile(r"\bfpt\b|f-?soft|\bjes\b|master[-_ ]?ba|thanhpt", re.I)
CON_SOT = re.compile(r"xo[áa] khi ghép|TODO|\[Chèn|viết —|\[ghi khi xong\]|\[chờ|\[…\]|\[\.\.\.\]", re.I)
XOA = re.compile(r"xo[áa] khi ghép", re.I)
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
SO_DE_MUC = re.compile(r"^(?:Chương\s+)?(?:\d+|x|D|[A-Z](?=\.\d))(?:\.(?:\d+|x|D))*\.?\s*(?:[–·:-]\s*)?")
DAU_DE = re.compile(r"^\*{1,2}(Bảng|Hình)\s+((?:\d+|[A-Z])(?:\.[\dA-Za-z]+)*)\.?\**\s*(.*)$")

canh_bao = []


def warn(noi, viec):
    canh_bao.append((noi, viec))


# ---------- đọc và làm sạch một file ----------

def bo_dau_file(lines):
    """Bỏ tiêu đề cấp 1, dòng 'Người viết', khối 'xoá khi ghép', dòng '---'."""
    out, i, h1_done = [], 0, False
    while i < len(lines):
        ln = lines[i]
        if not h1_done and ln.startswith("# "):
            h1_done = True
            i += 1
            continue
        if re.match(r"^\*?Người viết", ln):
            i += 1
            continue
        if ln.startswith(">"):
            block = []
            while i < len(lines) and lines[i].startswith(">"):
                block.append(lines[i])
                i += 1
            if not XOA.search(" ".join(block)):
                out.extend(block)
            continue
        if ln.strip() == "---":
            i += 1
            continue
        out.append(ln)
        i += 1
    return out


def chia_muc(lines, level):
    """Chia theo đề mục cấp `level` (bỏ qua khối code). Trả về [(tiêu đề hoặc None, dòng)]."""
    parts, cur, title, fence = [], [], None, False
    for ln in lines:
        if ln.startswith("```"):
            fence = not fence
        m = HEADING.match(ln) if not fence else None
        if m and len(m.group(1)) == level:
            parts.append((title, cur))
            title, cur = m.group(2).strip(), [ln]
        else:
            cur.append(ln)
    parts.append((title, cur))
    return parts


def bo_muc_meta(lines, noi):
    out, skip_level, fence = [], None, False
    for ln in lines:
        if ln.startswith("```"):
            fence = not fence
        m = HEADING.match(ln) if not fence else None
        if m:
            lv = len(m.group(1))
            if skip_level is not None and lv <= skip_level:
                skip_level = None
            if skip_level is None and any(b in m.group(2) for b in BO_MUC):
                skip_level = lv
                warn(noi, f"bỏ mục meta \"{m.group(2).strip()}\" (không đưa vào báo cáo)")
        if skip_level is None:
            out.append(ln)
    return out


def lay_doan(file, start, end):
    lines = (ROOT / file).read_text(encoding="utf-8").splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith(start))
    j = next(k for k, l in enumerate(lines) if k >= i and l.startswith(end))
    return lines[i:j + 1]


def doc_phan(p: Phan):
    path = ROOT / p.file
    if not path.exists():
        warn(p.file, "chưa có file; để chỗ trống")
        title = f"## {p.tieu_de}\n\n" if p.tieu_de else ""
        return f"{title}\\textit{{[Chưa có: \\texttt{{{p.file.replace('_', chr(92) + '_')}}}]}}\n"
    lines = bo_dau_file(path.read_text(encoding="utf-8").splitlines())
    if p.chon:
        picked = []
        for title, body in chia_muc(lines, 2):
            if title and any(SO_DE_MUC.match(title) and title.startswith(c) for c in p.chon):
                picked.extend(body)
        if not picked:
            warn(p.file, f"không tìm thấy mục {p.chon}")
        lines = picked
    lines = bo_muc_meta(lines, p.file)
    for ln in [l for l in lines if l.startswith("*Nháp:")]:
        warn(p.file, f"bỏ dòng ghi chú nháp: {ln[:60]}")
    lines = [l for l in lines if not l.startswith("*Nháp:")]
    if p.chen:
        mark, src, a, b = p.chen
        k = next((k for k, l in enumerate(lines) if l.startswith(mark)), None)
        if k is None:
            warn(p.file, "không thấy chỗ đánh dấu để chèn đoạn")
        else:
            lines[k:k + 1] = lay_doan(src, a, b)
    lines = chen_hinh_svg(lines, p.file)
    out = []
    if p.tieu_de:
        out += [f"## {p.tieu_de}", ""]
    fence = False
    for ln in lines:
        if ln.startswith("```"):
            fence = not fence
        m = HEADING.match(ln) if not fence else None
        if m:
            text = SO_DE_MUC.sub("", m.group(2).strip()) or m.group(2).strip()
            ln = "#" * (len(m.group(1)) + p.dich) + " " + text
        elif not fence and "`" not in ln:
            # dấu hiệu tập hợp "G_i \\ S_i": pandoc hiểu "\\ " là khoảng trắng nên mất dấu
            ln = re.sub(r"(?<!\\)\\ (?=\S)", r"\\\\ ", ln)
        out.append(ln)
    return "\n".join(out).strip("\n") + "\n"


# ---------- bảng, hình ----------

def md_inline_to_tex(text):
    r = subprocess.run(["pandoc", "-f", "markdown+lists_without_preceding_blankline", "-t", "latex", "--wrap=none",
                        "--lua-filter", str(HERE / "loc.lua")],
                       input=text, capture_output=True, text=True, check=True)
    return r.stdout.strip()


def hinh(noi_dung, ten):
    """Khối LaTeX cho một hình, đầu đề ở dưới hình."""
    cap = md_inline_to_tex(ten)
    short = md_inline_to_tex(ten.split(". ")[0])
    return ["```{=latex}", r"\begin{figure}[htbp]", r"\centering", noi_dung,
            rf"\caption[{short}]{{{cap}}}", r"\end{figure}", "```"]


def hinh_tikz(tikz, ten):
    return hinh(rf"\resizebox{{\textwidth}}{{!}}{{\input{{{tikz}}}}}", ten)


def svg_sang_pdf(svg):
    """In SVG ra PDF vector bằng Chrome headless (khổ giấy đúng cỡ hình). Trả về đường dẫn trong gen/."""
    out = GEN / (svg.stem + ".pdf")
    if out.exists() and out.stat().st_mtime >= svg.stat().st_mtime:
        return out
    if not Path(CHROME).exists():
        warn(str(svg.relative_to(ROOT)), "không có Chrome để chuyển SVG sang PDF")
        return out if out.exists() else None
    src = svg.read_text(encoding="utf-8")
    w = re.search(r'width="(\d+)"', src).group(1)
    h = re.search(r'height="(\d+)"', src).group(1)
    html = GEN / (svg.stem + ".html")
    html.write_text(f"<style>@page{{size:{w}px {h}px;margin:0}}body{{margin:0}}</style>{src}", encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out}", html.as_uri()], capture_output=True, check=True)
    html.unlink()
    return out


def chen_hinh_svg(lines, file):
    """Chèn hình SVG ngay sau bảng đã định trong HINH_SVG."""
    for h in [h for h in HINH_SVG if h["file"] == file]:
        k = next((k for k, l in enumerate(lines) if DAU_DE.match(l.strip()) and h["sau_bang"] in l), None)
        pdf = svg_sang_pdf(ROOT / h["svg"])
        if k is None or pdf is None:
            warn(file, f"không chèn được hình {h['svg']}")
            continue
        j = k + 1
        while j < len(lines) and not lines[j].lstrip().startswith("|"):
            j += 1
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            j += 1
        lines[j:j] = [""] + hinh(rf"\includegraphics[width=\textwidth]{{gen/{pdf.name}}}", h["ten"])
    return lines


def dau_de(md, so_chuong, noi):
    """Đổi dòng đầu đề viết tay thành đầu đề thật; kiểm số viết tay với số tự động."""
    lines = md.splitlines()
    out, dem = [], {"Bảng": 0, "Hình": 0}
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```mermaid"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            k = j + 1
            while k < len(lines) and not lines[k].strip():
                k += 1
            m = DAU_DE.match(lines[k].strip()) if k < len(lines) else None
            if not m or m.group(1) != "Hình":
                warn(noi, "hình Mermaid không có đầu đề ngay dưới; giữ nguyên khối code")
                out.append(ln)
                i += 1
                continue
            dem["Hình"] += 1
            kiem_so(m, so_chuong, dem["Hình"], noi)
            if "TO-BE" not in m.group(3):
                tikz = TIKZ_AS_IS
            elif TO_BE_SRC.exists():
                tikz = TIKZ_TO_BE
            else:
                warn(noi, f"chưa có {TO_BE_SRC.relative_to(ROOT)}; giữ nguyên khối Mermaid TO-BE")
                out.append(ln)
                i += 1
                continue
            out += hinh_tikz(tikz, m.group(3).rstrip("*").strip())
            i = k + 1
            continue
        m = DAU_DE.match(ln.strip())
        if m:
            nxt = [l for l in lines[i + 1:i + 4] if l.strip()]
            if m.group(1) == "Bảng" and nxt and nxt[0].lstrip().startswith("|"):
                dem["Bảng"] += 1
                kiem_so(m, so_chuong, dem["Bảng"], noi)
                out.append("Table: " + m.group(3).rstrip("*").strip())
                i += 1
                continue
            warn(noi, f"đầu đề \"{ln.strip()[:70]}\" không đi kèm bảng/hình; giữ thành đoạn văn")
        elif ln.lstrip().startswith("|") and (i == 0 or not lines[i - 1].lstrip().startswith("|")):
            prev = [l for l in out if l.strip()]
            if not (prev and prev[-1].startswith("Table: ")):
                warn(noi, f"bảng không có đầu đề: {ln.strip()[:60]}")
        out.append(ln)
        i += 1
    return "\n".join(out) + "\n"


def kiem_so(m, so_chuong, n, noi):
    tu_dong = f"{so_chuong}.{n}"
    if m.group(2) != tu_dong:
        warn(noi, f"{m.group(1)} ghi tay {m.group(2)}, số tự động là {tu_dong} "
                  f"(nhớ sửa chỗ nhắc tới trong bài)")


# ---------- kiểm ----------

def kiem_cau_truc(md, so_chuong):
    """Tối đa 4 cấp; mỗi nhóm tiểu mục có ít nhất 2 mục."""
    con = {}  # cha -> số con
    stack, fence = [], False
    for ln in md.splitlines():
        if ln.startswith("```"):
            fence = not fence
        m = HEADING.match(ln) if not fence else None
        if not m:
            continue
        lv, title = len(m.group(1)), m.group(2).strip()
        if lv > 4:
            warn(f"chương {so_chuong}", f"đề mục quá 4 cấp: \"{title}\"")
        stack = stack[:lv - 1]
        parent = stack[-1] if stack else None
        if parent is not None and lv >= 3:
            con[parent] = con.get(parent, 0) + 1
        stack += [None] * (lv - 1 - len(stack)) + [title]
    for parent, n in con.items():
        if n == 1:
            warn(f"chương {so_chuong}", f"mục \"{parent}\" chỉ có 1 tiểu mục (quy cách cần ít nhất 2)")


def kiem_noi_dung(md, so_chuong):
    for k, ln in enumerate(md.splitlines(), 1):
        if TEN_CAM.search(ln):
            warn(f"chương {so_chuong}", f"quy tắc 9, dòng {k}: {ln.strip()[:80]}")
        if CON_SOT.search(ln):
            warn(f"chương {so_chuong}", f"còn chữ chờ sửa, dòng {k}: {ln.strip()[:80]}")


def kiem_trich_dan(all_md):
    keys = set(re.findall(r"^@\w+\{([^,]+),", BIB.read_text(encoding="utf-8"), re.M))
    cited = set()
    for grp in re.findall(r"\\cite[tp]?\{([^}]*)\}", all_md):
        cited |= {c.strip() for c in grp.split(",")}
    for c in sorted(cited - keys):
        warn("trích dẫn", f"\\cite{{{c}}} không có trong {BIB.relative_to(ROOT)}")
    khong_code = re.sub(r"`[^`]*`", "", all_md)  # bỏ code nội dòng, vd. `[7, 4, 2]`
    so_tay = sorted(set(re.findall(r"(?<![\w\]])\[\d+(?:\s*[,–-]\s*\d+)*\]", khong_code)))
    if so_tay:
        warn("trích dẫn", f"trích dẫn số viết tay (không nối với danh mục tài liệu): {', '.join(so_tay)}")


# ---------- chạy ----------

def main():
    GEN.mkdir(exist_ok=True)
    all_md = ""
    phan_chinh = [(f"ch{n}", n, ten, phan) for n, (ten, phan) in enumerate(CHUONG, 1)]
    phu_luc = [(f"pl{chr(64 + n)}", chr(64 + n), ten, phan) for n, (ten, phan) in enumerate(PHU_LUC, 1)]
    for tep, so, ten, phan in phan_chinh + phu_luc:
        md = f"# {ten}\n\n" + "\n".join(doc_phan(p) for p in phan)
        md = dau_de(md, so, f"chương {so}")
        kiem_cau_truc(md, so)
        kiem_noi_dung(md, so)
        all_md += md
        (GEN / f"{tep}.md").write_text(md, encoding="utf-8")
        subprocess.run(["pandoc", str(GEN / f"{tep}.md"), "-f", "markdown+lists_without_preceding_blankline", "-t", "latex",
                        "--top-level-division=chapter", "--wrap=preserve",
                        "--lua-filter", str(HERE / "loc.lua"), "-o", str(GEN / f"{tep}.tex")],
                       check=True)
    (GEN / "chuong.tex").write_text("".join(f"\\input{{gen/{t}}}\n" for t, *_ in phan_chinh), encoding="utf-8")
    (GEN / "phu_luc.tex").write_text("".join(f"\\input{{gen/{t}}}\n" for t, *_ in phu_luc), encoding="utf-8")
    shutil.copy(BIB, GEN / "refs.bib")
    shutil.copy(TIKZ_SRC, GEN / "as_is.tikz")
    if TO_BE_SRC.exists():
        shutil.copy(TO_BE_SRC, GEN / "to_be.tikz")
    shutil.copy(TOM_TAT_SRC, HERE / "phan_dau/tom_tat.tex")  # main.tex \input ngay sau Lời cam đoan
    shutil.copy(HINH1_SRC, GEN / "hinh1_vi.tikz")
    kiem_trich_dan(all_md)

    if "--no-pdf" not in sys.argv:
        r = subprocess.run(["latexmk", "-xelatex", "main.tex"], cwd=HERE,
                           capture_output=True, text=True)
        log = (HERE / "main.log").read_text(encoding="utf-8", errors="replace")
        if r.returncode != 0:
            err = [l for l in log.splitlines() if l.startswith("!")][:5]
            warn("LaTeX", "biên dịch lỗi: " + " | ".join(err))
        n_over = len(re.findall(r"^Overfull \\hbox", log, re.M))
        if n_over:
            warn("LaTeX", f"{n_over} dòng tràn lề (Overfull \\hbox), xem main.log")
        for undef in sorted(set(re.findall(r"Citation `([^']+)' .*undefined", log))):
            warn("LaTeX", f"trích dẫn chưa định nghĩa: {undef}")

    lines = ["# Cảnh báo khi ghép", "", f"{len(canh_bao)} mục. Sinh bởi `ghep.py`; không sửa tay.", "",
             "| Ở đâu | Việc |", "|---|---|"]
    lines += [f"| {noi} | {viec.replace('|', '/')} |" for noi, viec in canh_bao]
    (GEN / "canh_bao.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(canh_bao)} cảnh báo -> {(GEN / 'canh_bao.md').relative_to(ROOT)}")
    if (HERE / "main.pdf").exists() and "--no-pdf" not in sys.argv:
        print(f"PDF: {(HERE / 'main.pdf').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
