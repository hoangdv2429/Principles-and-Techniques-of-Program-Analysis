"""Dựng bản LaTeX hai cột (IEEEtran, pdflatex) của bài báo từ phần tiếng Anh của cả nhóm.

Đọc (chỉ đọc): bố cục và các phần qua `ghep.py` cùng thư mục; `work/WS2-hien/refs.bib`;
`work/WS1-hoang/hinh1/hinh1_en.pdf`. Ghi vào `Paper/LaTeX/` (thư mục gốc của Hoàng, BAN_GIAO 9.2):
  main.tex  khung IEEEtran: tên bài, tác giả, Abstract, Keywords, \\input{body}, tài liệu tham khảo;
  body.tex  thân bài do pandoc sinh rồi chỉnh (bảng, hình, ký tự), không sửa tay;
  refs.bib  bản sao refs.bib của Hiền; figures/ bản sao Hình 1 và hình các thành viên dẫn trong phần của mình;
và `Paper/Supplementary/`: phần đầy đủ đã chuyển ra khỏi bài (ghep.PHU_LUC), chép nguyên.
`IEEEtran.cls` và `IEEEtran.bst` (CTAN, bản 1.8b, giấy phép LPPL) để sẵn trong `Paper/LaTeX/`, script không ghi đè.

  python3 -I -B work/WS1-hoang/arxiv/latex.py          # sinh lại main.tex, body.tex, refs.bib, hình
  python3 -I -B work/WS1-hoang/arxiv/latex.py --pdf    # thêm: biên dịch (pdflatex, bibtex) ra Paper/Manuscript.pdf
  python3 -I -B work/WS1-hoang/arxiv/latex.py --check  # sinh vào thư mục tạm, so với bản đã commit, biên dịch,
                                                       # kiểm: không lỗi LaTeX, không trích dẫn thiếu, <= 12 trang

Cần pandoc (đã thử 2.5) và TeX Live có pdflatex, bibtex. Tên tác giả ghi không dấu vì pdflatex trên máy
chính và trên arXiv không có sẵn bộ mã tiếng Việt (T5); arXiv cũng khuyên ghi tên không dấu.
"""
import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ghep", HERE / "ghep.py")
ghep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ghep)
ROOT = ghep.ROOT
OUT = ROOT / "Paper/LaTeX"
PDF = ROOT / "Paper/Manuscript.pdf"
PHU_LUC = ROOT / "Paper/Supplementary"
HINH = ROOT / "work/WS1-hoang/hinh1/hinh1_en.pdf"
TRANG_TOI_DA = 12
AFFIL = "Hanoi University of Science and Technology, Hanoi, Vietnam"
UNICODE = {"→": r"\ensuremath{\rightarrow}", "κ": r"\ensuremath{\kappa}", "−": r"\ensuremath{-}",
           "≥": r"\ensuremath{\geq}", "≤": r"\ensuremath{\leq}", "≈": r"\ensuremath{\approx}",
           "±": r"\ensuremath{\pm}", "✓": r"\checkmark{}"}
TEN_MUC_KHONG_SO = {"Data Availability", "Author Contributions and AI Usage"}


def khong_dau(s):
    """Bỏ dấu tiếng Việt (tên người); giữ ký tự Latin khác như ö."""
    out = []
    for ch in s:
        if ch in "đĐ":
            out.append("d" if ch == "đ" else "D")
        elif ghep.CHU_VIET.match(ch) or ch in "ÀÁẢÃẠÈÉẺẼẸÌÍỈĨỊÒÓỎÕỌÙÚỦŨỤỲÝỶỸỴàáảãạèéẻẽẹìíỉĩịòóỏõọùúủũụỳýỷỹỵ":
            out.append(unicodedata.normalize("NFD", ch)[0])
        else:
            out.append(ch)
    return "".join(out)


def tach(md):
    """Tách bản ghép thành (abstract, keywords, thân bài markdown)."""
    m = re.search(r"^## Abstract\s*\n(.*?)^\*\*Keywords:?\*\*:?\s*(.*?)\s*$", md, flags=re.S | re.M)
    if not m:
        raise SystemExit("không tách được Abstract và Keywords")
    tom_tat, tu_khoa = m.group(1).strip(), m.group(2).strip()
    than = md[m.end():]
    than = than[than.index("\n## "):]
    return tom_tat, tu_khoa, than


def chuan_bi(than):
    out = []
    for line in than.splitlines():
        h = re.match(r"^(#{2,6}) (.*)$", line)
        if h:
            ten = h.group(2).strip()
            line = "#" * (len(h.group(1)) - 1) + " " + ten + (" {-}" if ten in TEN_MUC_KHONG_SO else "")
        k = re.match(r"^> \*\*\[CHƯA CÓ: ([^,]+), `([^`]+)`\]\*\* (.*)$", line)
        if k:  # phần chưa nộp: khung đỏ dễ thấy trong bản nháp
            line = (r"\begin{center}\fbox{\parbox{0.94\columnwidth}{\raggedright\textbf{[MISSING -- "
                    + k.group(1) + r"]} " + k.group(3).replace("_", r"\_").replace("~", r"$\sim$")
                    + r"}}\end{center}")
        line = line.replace("![**Figure 1.** ", "![").replace("(../hinh1/hinh1_en.png)", "(figures/hinh1_en.pdf)")
        out.append(line)
    return khong_dau("\n".join(out))


def hinh_thanh_vien(md, dich):
    """Hình người khác dẫn bằng tên tệp (ví dụ ![...](architecture.pdf)) trong thư mục arxiv/ của họ:
    chép vào figures/ và đổi đường dẫn."""
    def doi(m):
        ten = m.group(2)
        if ten.startswith("figures/") or "/" in ten:
            return m.group(0)
        tim = sorted(ROOT.glob(f"work/WS*/arxiv/{ten}"))
        if not tim:
            raise SystemExit(f"không thấy hình {ten} trong work/WS*/arxiv/")
        if dich is not None:
            (dich / "figures").mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tim[0], dich / "figures" / ten)
        return f"{m.group(1)}(figures/{ten})"
    return re.sub(r"(!\[[^\]]*\])\(([^)\s]+)\)", doi, md)


def pandoc(md):
    r = subprocess.run(["pandoc", "-f", "markdown-auto_identifiers-implicit_figures+implicit_figures",
                        "-t", "latex", "--wrap=none"], input=md, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("pandoc lỗi: " + r.stderr)
    return r.stdout


def bang(tex):
    """longtable của pandoc không chạy trong hai cột: đổi sang tabular; bảng rộng thành table*."""
    def doi(m):
        dau_de, cot, than = m.group(1), m.group(2), m.group(3)
        cap = ""
        mc = re.search(r"\\caption\{(.*?)\}\\tabularnewline\n", than, flags=re.S)
        if mc:
            cap, than = mc.group(1), than.replace(mc.group(0), "")
        if dau_de:
            cap = dau_de
        # bỏ phần lặp đầu bảng của longtable
        than = re.sub(r"\\endfirsthead\n.*?\\endhead\n", "", than, flags=re.S)
        than = re.sub(r"\\end(firsthead|head|foot|lastfoot)\n", "", than)
        so_cot = len(re.findall(r"[lcr]|p\{", re.sub(r"@\{[^}]*\}", "", cot)))
        dong = [re.sub(r"\\[a-zA-Z]+(\{[^}]*\})?|[{}&]", "", x) for x in than.split("\\tabularnewline")]
        rong = max((len(x.strip()) for x in dong), default=0)
        hep = "minipage" not in than and "p{" not in cot and (so_cot <= 4 and rong <= 64 or so_cot <= 6 and rong <= 45)
        if hep:
            khoi = (r"\begin{table}[!htbp]\centering\footnotesize" + "\n" + (rf"\caption{{{cap}}}" + "\n" if cap else "")
                    + r"\begin{tabular}{" + cot + "}" + than + r"\end{tabular}" + "\n" + r"\end{table}")
        else:
            cot = cot.replace(r"\columnwidth", r"\textwidth")
            than = than.replace(r"\columnwidth", r"\textwidth")
            khoi = (r"\begin{table*}[!t]\centering\footnotesize" + "\n" + (rf"\caption{{{cap}}}" + "\n" if cap else "")
                    + r"\begin{tabular}{" + cot + "}" + than + r"\end{tabular}" + "\n" + r"\end{table*}")
        return khoi
    tex = re.sub(r"(?:\\emph\{Table \d+\. (.*?)\}\n\n)?\\begin\{longtable\}\[\]\{(.*?)\}\n(.*?)\\end\{longtable\}",
                 doi, tex, flags=re.S)
    return tex


def hinh(tex):
    """Hình 1 rộng: trải hai cột; hình khác rộng bằng một cột."""
    tex = re.sub(r"\\includegraphics\{(figures/(?!hinh1_en)[^}]+)\}", r"\\includegraphics[width=\\columnwidth]{\1}", tex)
    tex = re.sub(r"\\begin\{figure\}\n?\\centering\n?\\includegraphics\{figures/hinh1_en.pdf\}",
                 r"\\begin{figure*}[!t]\n\\centering\n\\includegraphics[width=\\textwidth]{figures/hinh1_en.pdf}", tex)
    return re.sub(r"(figures/hinh1_en.pdf\}.*?)\\end\{figure\}", r"\1\\end{figure*}", tex, flags=re.S)


def ky_tu(tex):
    return tex


def main_tex(tom_tat, tu_khoa):
    tac_gia = [khong_dau(t.strip()) for t in ghep.AUTHORS.split("  \n")[0].split(",")]
    tg = ", ".join(tac_gia[:4]) + r",\\" + ", ".join(tac_gia[4:])  # hai dòng căn giữa; \and làm IEEEtran tách cột
    td = khong_dau(ghep.TITLE)
    tom = pandoc(khong_dau(tom_tat)).strip()
    kw = khong_dau(tu_khoa).rstrip(".").replace(";", ",")
    unicode_defs = "\n".join(rf"\newunicodechar{{{k}}}{{{v}}}" for k, v in UNICODE.items())
    return rf"""% Sinh bởi work/WS1-hoang/arxiv/latex.py. Không sửa tay; sửa phần .md của từng người rồi chạy lại.
% Biên dịch: pdflatex main; bibtex main; pdflatex main; pdflatex main (Overleaf: chọn pdfLaTeX).
\documentclass[conference]{{IEEEtran}}
\usepackage[T1]{{fontenc}}
\usepackage[utf8]{{inputenc}}
\usepackage{{textcomp}}
\usepackage{{newunicodechar}}
{unicode_defs}
\usepackage{{amsmath}}
\usepackage{{amssymb}}
\usepackage{{graphicx}}
\usepackage{{booktabs}}
\usepackage{{array}}
\usepackage{{calc}}
\usepackage{{cite}}
\usepackage{{url}}
\usepackage[hidelinks]{{hyperref}}
\providecommand{{\tightlist}}{{\setlength{{\itemsep}}{{0pt}}\setlength{{\parskip}}{{0pt}}}}
\renewcommand{{\arraystretch}}{{1.1}}
\begin{{document}}
\bstctlcite{{IEEE:ctl}}
\title{{{td}}}
\author{{\IEEEauthorblockN{{{tg}}}
\IEEEauthorblockA{{{AFFIL}}}}}
\maketitle
\begin{{abstract}}
{tom}
\end{{abstract}}
\begin{{IEEEkeywords}}
{kw}
\end{{IEEEkeywords}}
\input{{body}}
\bibliographystyle{{IEEEtran}}
\bibliography{{refs}}
\end{{document}}
"""


def sach_bib(text):
    """Bỏ dòng chú thích % và trường note viết tiếng Việt (in ra danh mục của bài tiếng Anh)."""
    bo, out = [], []
    for line in text.splitlines():
        if line.lstrip().startswith("%"):
            continue
        m = re.match(r"\s*note\s*=\s*\{(.*)\},?\s*$", line)
        if m and ghep.CHU_VIET.search(m.group(1)):
            bo.append(m.group(1))
            continue
        out.append(line)
    # kiểu IEEE: trên sáu tác giả thì ghi người đầu và "et al."
    ctl = ('@IEEEtranBSTCTL{IEEE:ctl,\n  CTLuse_forced_etal = "yes",\n  CTLmax_names_forced_etal = "6",\n'
           '  CTLnames_show_etal = "1"\n}\n\n')
    return ctl + "\n".join(out) + "\n", bo


def sinh(dich):
    md, thieu, nguon = ghep.ghep()
    tom_tat, tu_khoa, than = tach(md)
    body = ky_tu(hinh(bang(pandoc(hinh_thanh_vien(chuan_bi(than), dich)))))
    body = "% Sinh bởi work/WS1-hoang/arxiv/latex.py từ các phần work/WS<n>-<tên>/arxiv/*.md. Không sửa tay.\n" + body
    (dich / "figures").mkdir(parents=True, exist_ok=True)
    (dich / "main.tex").write_text(main_tex(tom_tat, tu_khoa), encoding="utf-8")
    (dich / "body.tex").write_text(body, encoding="utf-8")
    bib, bo = sach_bib(ghep.BIB.read_text(encoding="utf-8"))
    (dich / "refs.bib").write_text(bib, encoding="utf-8")
    for x in bo:
        print("  cảnh báo: bỏ trường note tiếng Việt trong refs.bib (nhờ Hiền dịch):", x)
    shutil.copyfile(HINH, dich / "figures/hinh1_en.pdf")
    return thieu


def bien_dich(thu_muc):
    """Biên dịch trong bản chép tạm để không để tệp phụ trong repo; trả (pdf, log)."""
    tmp = Path(tempfile.mkdtemp(prefix="paper-"))
    shutil.copytree(thu_muc, tmp / "src")
    src = tmp / "src"
    for f in ("IEEEtran.cls", "IEEEtran.bst"):
        if not (src / f).exists():
            shutil.copyfile(OUT / f, src / f)
    for cmd in (["pdflatex", "-interaction=nonstopmode", "main"], ["bibtex", "main"],
                ["pdflatex", "-interaction=nonstopmode", "main"], ["pdflatex", "-interaction=nonstopmode", "main"]):
        subprocess.run(cmd, cwd=src, capture_output=True, timeout=180)
    log = (src / "main.log").read_text(encoding="latin-1") if (src / "main.log").exists() else ""
    blg = (src / "main.blg").read_text(encoding="latin-1") if (src / "main.blg").exists() else ""
    return src / "main.pdf", log, blg


def bao_cao(pdf, log, blg):
    loi = re.findall(r"^! .*", log, flags=re.M)
    thieu_trich = sorted(set(re.findall(r"Citation `([^']+)' .*undefined", log)))
    m = re.search(r"Output written on .*?\((\d+) pages?", log)
    trang = int(m.group(1)) if m else 0
    tran = len(re.findall(r"^Overfull \\hbox \((\d+\.\d+)pt", log, flags=re.M))
    print(f"PDF: {trang} trang; lỗi LaTeX: {len(loi)}; trích dẫn thiếu: {len(thieu_trich)}; "
          f"dòng tràn lề: {tran}; cảnh báo bibtex: {len(re.findall('^Warning', blg, flags=re.M))}")
    for x in loi[:10]:
        print("  ", x)
    for x in thieu_trich:
        print("   trích dẫn thiếu:", x)
    return loi, thieu_trich, trang


def main():
    if "--check" in sys.argv:
        tmp = Path(tempfile.mkdtemp(prefix="paper-check-"))
        thieu = sinh(tmp)
        hinh_moi = sorted(str(f.relative_to(tmp)) for f in (tmp / "figures").iterdir())
        khac = [f for f in ["main.tex", "body.tex", "refs.bib"] + hinh_moi
                if not (OUT / f).exists() or (OUT / f).read_bytes() != (tmp / f).read_bytes()]
        pdf, log, blg = bien_dich(tmp)
        loi, thieu_trich, trang = bao_cao(pdf, log, blg)
        van_de = [f"tệp đã commit khác bản sinh lại: {f}" for f in khac]
        van_de += [f"Supplementary/{ten} khác nguồn {src}" for ten, src in ghep.PHU_LUC.items()
                   if not (PHU_LUC / ten).exists() or (PHU_LUC / ten).read_bytes() != (ROOT / src).read_bytes()]
        van_de += [f"phần chưa có: {t}" for t in thieu]
        if loi or thieu_trich:
            van_de.append("LaTeX có lỗi hoặc trích dẫn thiếu")
        if trang > TRANG_TOI_DA:
            van_de.append(f"{trang} trang, quá {TRANG_TOI_DA}")
        if PDF.exists() and pdf.exists() and abs(PDF.stat().st_size - pdf.stat().st_size) > 0.02 * pdf.stat().st_size:
            van_de.append("Paper/Manuscript.pdf có vẻ cũ: chạy lại với --pdf")
        print("Vấn đề:", "không" if not van_de else "")
        print("\n".join(f"  - {x}" for x in van_de))
        sys.exit(1 if van_de else 0)
    thieu = sinh(OUT)
    PHU_LUC.mkdir(parents=True, exist_ok=True)
    for ten, src in ghep.PHU_LUC.items():
        shutil.copyfile(ROOT / src, PHU_LUC / ten)
    print(f"Đã sinh {OUT.relative_to(ROOT)}/ (main.tex, body.tex, refs.bib, figures/) và {PHU_LUC.relative_to(ROOT)}/.")
    if thieu:
        print("Phần chưa có (hiện thành khung MISSING trong PDF):")
        print("\n".join(f"  - {t}" for t in thieu))
    if "--pdf" in sys.argv:
        pdf, log, blg = bien_dich(OUT)
        bao_cao(pdf, log, blg)
        if pdf.exists():
            shutil.copyfile(pdf, PDF)
            print(f"Đã chép {PDF.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
