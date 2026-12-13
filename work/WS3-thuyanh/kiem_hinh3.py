"""BG-17: kiểm lại số theo dự án của bài Req2Test gốc trên ảnh Hình 3.

`doi_chieu_bai_goc.py` đọc số từ toạ độ hình chữ nhật vector trong PDF. Script này kiểm
theo cách khác: dựng trang 13 thành ảnh (pdftoppm, 400 dpi), đo chiều cao cột Codex/Sol
(màu hồng) ở hàng Target-hidden bằng pixel, so với vạch 0 và vạch 100 của trục.

Cần: pdftoppm (poppler-utils), Pillow, numpy.
Chạy ở gốc repo: python work/WS3-thuyanh/kiem_hinh3.py
Ghi ra: work/WS3-thuyanh/kiem_hinh3.md
"""
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PDF = HERE.parents[1] / "Reference/pdf/04_qi2026req2test.pdf"
DPI = 400
LIGHT = (237, 208, 224)  # Codex/Sol, Pass@1 (phần nhạt)
DARK = (204, 121, 167)   # Codex/Sol, KillComplete@1 (phần đậm)
GRID = (224, 224, 224)   # vạch lưới
AXIS = (138, 138, 138)   # trục 0
# Số mà doi_chieu_bai_goc.md đọc từ vector (Pass, KC)
VECTOR = {"python-docx": (88.2, 56.1), "Algorand SDK": (78.4, 45.9)}


def is_color(px, c, tol=6):
    return all(abs(int(px[i]) - c[i]) <= tol for i in range(3))


def main():
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-f", "13", "-l", "13", "-r", str(DPI), "-png", str(PDF), f"{d}/p"], check=True)
        im = np.array(Image.open(next(Path(d).glob("p*.png"))).convert("RGB"))
    H, W, _ = im.shape
    top, bot = int(H * 0.14), int(H * 0.24)  # dải hàng Target-hidden

    # Cột hồng: các cột pixel có cả màu nhạt và đậm của Codex/Sol trong dải
    xs = [x for x in range(W) if any(is_color(im[y, x], DARK) for y in range(top, bot, 3))]
    groups, s = [], xs[0]
    for a, b in zip(xs, xs[1:]):
        if b != a + 1:
            groups.append((s, a)); s = b
    groups.append((s, xs[-1]))
    groups = [g for g in groups if g[1] - g[0] > 10]
    if len(groups) < 2:
        raise SystemExit(f"DỪNG: chỉ thấy {len(groups)} cột Codex/Sol")

    out = ["# BG-17 · Kiểm lại Hình 3 trên ảnh (kiem_hinh3.py)", "",
           f"Dựng trang 13 của `Reference/pdf/04_qi2026req2test.pdf` thành ảnh {DPI} dpi, đo chiều cao cột Codex/Sol "
           "ở hàng Target-hidden theo pixel, quy về phần trăm bằng vạch 0 và vạch 100 của trục. "
           "Cách đo này độc lập với cách đọc toạ độ vector trong `doi_chieu_bai_goc.py`.", "",
           "| Dự án | Pass@1 (ảnh) | KC@1 (ảnh) | Pass@1 (vector) | KC@1 (vector) | Chênh lớn nhất |",
           "|---|---:|---:|---:|---:|---:|"]
    for name, (a, b) in zip(["python-docx", "Algorand SDK"], groups[:2]):
        x = (a + b) // 2
        col = im[:, x]
        y0 = max(y for y in range(top, int(H * 0.26)) if is_color(col[y], AXIS, 10))
        # vạch 100: dòng lưới xám đầu tiên phía trên trục, kéo dài qua phần lớn bề ngang biểu đồ
        band = im[:, int(W * 0.1):int(W * 0.9)]
        grid_rows = [y for y in range(int(H * 0.13), y0)
                     if (np.abs(band[y].astype(int) - GRID).max(axis=1) <= 14).mean() > 0.5]
        y100 = min(grid_rows)
        yl = min(y for y in range(y100, y0) if is_color(col[y], LIGHT))
        yd = min(y for y in range(y100, y0) if is_color(col[y], DARK))
        scale = (y0 - y100) / 100
        p, k = (y0 - yl) / scale, (y0 - yd) / scale
        vp, vk = VECTOR[name]
        diff = max(abs(p - vp), abs(k - vk))
        out.append(f"| {name} | {p:.1f}% | {k:.1f}% | {vp}% | {vk}% | {diff:.1f} điểm |".replace(".", ","))
    out += ["", f"Một pixel ứng với khoảng {100 / (y0 - y100):.2f} điểm phần trăm. "
            "Chênh dưới 0,5 điểm nghĩa là số đọc từ vector khớp với hình in trong bài.".replace(".", ",", 1), ""]
    (HERE / "kiem_hinh3.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
