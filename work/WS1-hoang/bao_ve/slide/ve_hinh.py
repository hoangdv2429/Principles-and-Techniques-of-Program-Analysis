"""Vẽ hai hình quy trình cho slide theo bảng màu lần 1 (xám, đỏ, font Times): hinh/as_is.png, hinh/to_be.png.

Nội dung lấy từ file TikZ của Lưu (AS-IS) và Hào (TO-BE). Bản cho slide (hinh/*_slide.tikz) dàn lại thành hai hàng để chữ đủ lớn
khi chiếu (từ 20/12, theo góp ý soát slide). Script dựng cả bản gốc và báo lỗi nếu hai bản không cùng số lần dùng từng từ.

  python ve_hinh.py            # cần xelatex, TikZ, font TeX Gyre Termes, gói pymupdf
  python ve_hinh.py --check    # chỉ kiểm file TikZ gốc chưa đổi từ lần vẽ trước
"""
import hashlib
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SLIDE = {k: HERE / f"hinh/{k}_slide.tikz" for k in ("as_is", "to_be")}
NGUON = {"as_is": ROOT / "work/WS5-luu/hien_trang/as_is.tikz", "to_be": ROOT / "work/WS4-hao/bao_cao/hinh/to_be.tikz"}
MAU = {"ink": "262626", "forest": "595959", "mint": "F2F2F2", "amber": "C00000", "slate": "595959", "cream": "FBE9E9"}
DINH_MAU = "".join(r"\definecolor{%s}{HTML}{%s}" % m + "\n" for m in MAU.items())
KHUNG = r"""\documentclass[border=1mm]{standalone}
\usepackage{fontspec}
\setmainfont{texgyretermes}[Extension=.otf, UprightFont=*-regular, BoldFont=*-bold]
\usepackage{tikz}
\usetikzlibrary{positioning,shapes.geometric,arrows.meta,calc,fit,backgrounds}
\begin{document}
%s
\end{document}
"""


def ve(tikz, d):
    """Dựng một hình -> trang PDF."""
    import pymupdf
    t = DINH_MAU + re.sub(r"(?m)^\\definecolor.*$", "", tikz)
    (Path(d) / "h.tex").write_text(KHUNG % t, encoding="utf-8")
    subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "h.tex"], cwd=d, check=True, stdout=subprocess.DEVNULL)
    return pymupdf.open(stream=(Path(d) / "h.pdf").read_bytes())[0]


def main():
    so = HERE / "hinh/nguon.txt"
    ma = "".join(f"{k} {hashlib.sha256(p.read_bytes()).hexdigest()}\n" for k, p in NGUON.items())
    ma += "".join(f"{k}_slide {hashlib.sha256(p.read_bytes()).hexdigest()}\n" for k, p in SLIDE.items())
    if "--check" in sys.argv:
        if so.read_text() != ma:
            raise SystemExit("hình gốc hoặc bản cho slide đã đổi: chạy lại ve_hinh.py")
        print("hình khớp file TikZ")
        return
    with tempfile.TemporaryDirectory() as d:
        for ten in NGUON:
            goc, moi = (ve(p.read_text(encoding="utf-8"), d) for p in (NGUON[ten], SLIDE[ten]))
            a, b = (Counter(re.findall(r"\w+", t.get_text())) for t in (goc, moi))
            if a != b:
                raise SystemExit(f"{ten}: chữ khác bản gốc, thiếu {dict(a - b)}, thừa {dict(b - a)}")
            moi.get_pixmap(dpi=300).save(HERE / f"hinh/{ten}.png")
            print(f"hinh/{ten}.png: {moi.rect.width / 72:.2f} x {moi.rect.height / 72:.2f} inch, đủ chữ của bản gốc")
    so.write_text(ma)


if __name__ == "__main__":
    main()
