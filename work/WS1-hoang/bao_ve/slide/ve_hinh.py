"""Vẽ lại hai hình quy trình theo bảng màu slide lần 1 (xám, đỏ, font Times): hinh/as_is.png, hinh/to_be.png.

Chỉ đổi màu và font; nội dung hình lấy nguyên từ file TikZ của Lưu (AS-IS) và Hào (TO-BE).

  python ve_hinh.py            # cần xelatex, TikZ, font TeX Gyre Termes, gói pymupdf
  python ve_hinh.py --check    # chỉ kiểm file TikZ gốc chưa đổi từ lần vẽ trước
"""
import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
NGUON = {"as_is": ROOT / "work/WS5-luu/hien_trang/as_is.tikz", "to_be": ROOT / "work/WS4-hao/bao_cao/hinh/to_be.tikz"}
MAU = {"ink": "262626", "forest": "595959", "mint": "F2F2F2", "amber": "C00000", "slate": "595959", "cream": "FBE9E9"}
KHUNG = r"""\documentclass[border=1mm]{standalone}
\usepackage{fontspec}
\setmainfont{texgyretermes}[Extension=.otf, UprightFont=*-regular, BoldFont=*-bold]
\usepackage{tikz}
\usetikzlibrary{positioning,shapes.geometric,arrows.meta,calc,fit,backgrounds}
\begin{document}
%s
\end{document}
"""


def main():
    so = HERE / "hinh/nguon.txt"
    ma = "".join(f"{k} {hashlib.sha256(p.read_bytes()).hexdigest()}\n" for k, p in NGUON.items())
    if "--check" in sys.argv:
        if so.read_text() != ma:
            raise SystemExit("hình gốc đã đổi: chạy lại ve_hinh.py")
        print("hình khớp file TikZ gốc")
        return
    import pymupdf
    so.parent.mkdir(exist_ok=True)
    for ten, p in NGUON.items():
        t = p.read_text(encoding="utf-8")
        for mau in re.findall(r"\\definecolor\{(\w+)\}", t):
            t = re.sub(r"(\\definecolor\{%s\}\{HTML\}\{)\w+" % mau, r"\g<1>" + MAU[mau], t)
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "h.tex").write_text(KHUNG % t, encoding="utf-8")
            subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "h.tex"], cwd=d, check=True,
                           stdout=subprocess.DEVNULL)
            pymupdf.open(Path(d) / "h.pdf")[0].get_pixmap(dpi=300).save(HERE / f"hinh/{ten}.png")
    so.write_text(ma)
    print("đã ghi hinh/as_is.png, hinh/to_be.png")


if __name__ == "__main__":
    main()
