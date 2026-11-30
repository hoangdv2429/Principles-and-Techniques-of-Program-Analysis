"""Vẽ Hình ví dụ cho mẫu báo cáo: độ phủ dòng và nhánh của 5 repo DevBench.

Chữ trong hình cỡ 13 như thân bài. Đọc ../build_baseline.csv, sinh gen/hinh_do_phu.tex (TikZ), dịch bằng XeLaTeX
rồi đổi sang PNG 300 dpi bằng pdftoppm. Kết quả: hinh_do_phu.png.
Cần: xelatex (TeX Live, có TikZ, fontspec), pdftoppm (poppler), font Times New Roman.
Dùng: python3 make_figure.py
"""
import csv
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE.parent / "build_baseline.csv"
TEX_OUT = HERE / "gen" / "hinh_do_phu.tex"
PNG_OUT = HERE / "hinh_do_phu.png"

# Kích thước (cm): 100% ứng với BAR_MAX; mỗi repo một nhóm 2 cột ngang.
BAR_MAX = 9.0
BAR_H = 0.32
GROUP_GAP = 1.0


def vn(x):
    """Số thập phân kiểu Việt Nam: 54.2 -> 54,2."""
    return f"{x:.1f}".replace(".", ",")


def tex(s):
    return s.replace("_", r"\_")


def build_tex(repos):
    n = len(repos)
    top = n * GROUP_GAP
    lines = [
        "% Sinh tự động bởi make_figure.py từ build_baseline.csv. Không sửa tay.",
        # BasicTeX không có standalone.cls: tự đặt cỡ trang bằng cỡ hình
        r"\documentclass{article}",
        r"\usepackage{fontspec}",
        r"\setmainfont{Times New Roman}",
        r"\usepackage{tikz}",
        r"\begin{document}",
        r"\setbox0=\hbox{\fontsize{13}{15}\selectfont",
        r"\begin{tikzpicture}",
    ]
    # Lưới dọc và nhãn trục
    for tick in range(0, 101, 25):
        x = tick / 100 * BAR_MAX
        lines.append(rf"\draw[black!20] ({x:.2f},0) -- ({x:.2f},{top:.2f});")
        lines.append(rf"\node[below] at ({x:.2f},0) {{{tick}}};")
    lines.append(rf"\draw (0,0) -- ({BAR_MAX:.2f},0);")
    lines.append(rf"\node[below=14pt] at ({BAR_MAX / 2:.2f},0) {{Độ phủ (\%)}};")

    # Repo đầu tiên trong CSV nằm trên cùng
    for i, r in enumerate(repos):
        yc = top - (i + 0.5) * GROUP_GAP
        line = float(r["line_cov_pct"])
        branch = float(r["branch_cov_pct"])
        xl = line / 100 * BAR_MAX
        xb = branch / 100 * BAR_MAX
        lines += [
            rf"\node[left] at (-0.1,{yc:.2f}) {{{tex(r['repo'])}}};",
            rf"\fill[black!75] (0,{yc + 0.02:.2f}) rectangle ({xl:.2f},{yc + 0.02 + BAR_H:.2f});",
            rf"\node[right,inner sep=2pt] at ({xl:.2f},{yc + 0.02 + BAR_H / 2:.2f}) {{{vn(line)}}};",
            rf"\fill[black!30] (0,{yc - 0.02 - BAR_H:.2f}) rectangle ({xb:.2f},{yc - 0.02:.2f});",
            rf"\node[right,inner sep=2pt] at ({xb:.2f},{yc - 0.02 - BAR_H / 2:.2f}) {{{vn(branch)}}};",
        ]

    # Chú giải phía trên biểu đồ
    ly = top + 0.45
    lines += [
        rf"\fill[black!75] (0.5,{ly - 0.15:.2f}) rectangle (0.9,{ly + 0.15:.2f});",
        rf"\node[right] at (0.95,{ly:.2f}) {{Độ phủ dòng}};",
        rf"\fill[black!30] (4.0,{ly - 0.15:.2f}) rectangle (4.4,{ly + 0.15:.2f});",
        rf"\node[right] at (4.45,{ly:.2f}) {{Độ phủ nhánh}};",
        r"\end{tikzpicture}}",
        r"\pdfpagewidth=\dimexpr\wd0+8pt\relax",
        r"\pdfpageheight=\dimexpr\ht0+\dp0+8pt\relax",
        r"\hoffset=-1in \voffset=-1in",
        r"\shipout\hbox{\kern4pt\vbox{\kern4pt\box0}}",
        r"\end{document}",
    ]
    return "\n".join(lines) + "\n"


def main():
    with open(CSV_PATH, encoding="utf-8") as f:
        repos = list(csv.DictReader(f))

    TEX_OUT.parent.mkdir(exist_ok=True)
    TEX_OUT.write_text(build_tex(repos), encoding="utf-8")

    # Dịch trong thư mục tạm để không để lại file phụ
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(TEX_OUT, tmp)
        subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-halt-on-error", TEX_OUT.name],
            cwd=tmp, check=True, stdout=subprocess.DEVNULL,
        )
        pdf = Path(tmp) / TEX_OUT.with_suffix(".pdf").name
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-singlefile", str(pdf), str(PNG_OUT.with_suffix(""))],
            check=True,
        )
    print(f"Đã ghi {PNG_OUT}")


if __name__ == "__main__":
    main()
