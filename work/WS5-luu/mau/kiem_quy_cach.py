"""Kiểm file Word theo quy cách tiểu luận IT5440 (BAN_GIAO.md BG-11).

Đọc thẳng XML trong .docx, không cần Word. Chạy lại sau mỗi lần ghép chương.
Dùng: python3 kiem_quy_cach.py [file.docx ...]
      (không có tham số: kiểm ../mau_bao_cao.docx và ../bao_cao/bao_cao.docx)
Thoát mã 1 nếu có mục không đạt.

Không kiểm tự động được (phải mở Word xem): trích dẫn dạng [x,y,z] trong
thân bài, nội dung mục lục sau khi cập nhật field.
"""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_FILES = [HERE.parent / "mau_bao_cao.docx", HERE.parent / "bao_cao" / "bao_cao.docx"]

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
CM = 567  # twip
A4 = (11906, 16838)
MARGINS = {"top": 3.5, "bottom": 3.0, "left": 2.5, "right": 2.5}  # cm
FONT = "Times New Roman"
SIZE_13PT = "26"   # nửa point
LINE_15 = "360"


def attr(el, name):
    return None if el is None else el.get(W + name)


def style_of(p):
    s = p.find(f"{W}pPr/{W}pStyle")
    return attr(s, "val")


def text_of(el):
    return "".join(t.text or "" for t in el.iter(W + "t"))


def instr_of(el):
    return " ".join(t.text or "" for t in el.iter(W + "instrText"))


def check(path):
    z = zipfile.ZipFile(path)
    doc = ET.fromstring(z.read("word/document.xml"))
    styles = ET.fromstring(z.read("word/styles.xml"))
    numbering = z.read("word/numbering.xml").decode()
    footer = ET.fromstring(z.read("word/footer1.xml"))
    body = doc.find(W + "body")
    results = []

    def ok(name, passed, detail=""):
        results.append((name, passed, detail))

    # 1. Phông và cỡ chữ mặc định
    rpr = styles.find(f"{W}docDefaults/{W}rPrDefault/{W}rPr")
    font = attr(rpr.find(W + "rFonts"), "ascii")
    size = attr(rpr.find(W + "sz"), "val")
    ok("Times New Roman 13", font == FONT and size == SIZE_13PT, f"phông {font}, cỡ {size} nửa pt")

    # 2. Dãn dòng 1,5 cho thân bài (style Normal)
    normal = next(s for s in styles.iter(W + "style") if attr(s, "styleId") == "Normal")
    sp = normal.find(f"{W}pPr/{W}spacing")
    ok("Dãn dòng 1,5 (Normal)", attr(sp, "line") == LINE_15 and attr(sp, "lineRule") == "auto",
       f"line={attr(sp, 'line')}")

    # 3. Khổ A4 và lề trên mọi section
    sects = list(doc.iter(W + "sectPr"))
    bad = []
    for i, s in enumerate(sects, 1):
        sz, mar = s.find(W + "pgSz"), s.find(W + "pgMar")
        if (int(attr(sz, "w")), int(attr(sz, "h"))) != A4:
            bad.append(f"section {i}: không phải A4")
        for side, cm in MARGINS.items():
            if abs(int(attr(mar, side)) - cm * CM) > 1:
                bad.append(f"section {i}: lề {side} = {int(attr(mar, side)) / CM:.2f} cm")
    ok("A4, lề trên 3,5 / dưới 3 / trái phải 2,5 cm", not bad, "; ".join(bad) or f"{len(sects)} section")

    # 4. Số trang ở giữa chân trang
    fp = footer.find(W + "p")
    centered = attr(fp.find(f"{W}pPr/{W}jc"), "val") == "center" or style_of(fp) == "Footer"
    footer_style = next((s for s in styles.iter(W + "style") if attr(s, "styleId") == "Footer"), None)
    if style_of(fp) == "Footer":
        centered = attr(footer_style.find(f"{W}pPr/{W}jc"), "val") == "center"
    ok("Số trang ở giữa chân trang", "PAGE" in instr_of(footer) and centered)

    # 5. Đề mục tối đa 4 cấp
    used = {style_of(p) for p in doc.iter(W + "p")}
    deep = sorted(s for s in used if s and re.fullmatch(r"Heading[5-9]", s))
    ok("Đề mục tối đa 4 cấp", not deep, ", ".join(deep))

    # 6. Có lời cam đoan (trang cam kết trung thực)
    pledge = any(style_of(p) == "TieuDeKhongSo" and "cam đoan" in text_of(p).lower()
                 for p in body.iter(W + "p"))
    ok("Có trang lời cam đoan", pledge)

    # 7. Đầu đề bảng ở trên bảng, đầu đề hình ở dưới hình (chỉ xét từ chương 1 trở đi)
    kids = list(body)
    in_chapters = False
    bad = []
    n_tbl = n_fig = 0
    for i, el in enumerate(kids):
        if el.tag == W + "p" and style_of(el) == "Heading1":
            in_chapters = True
        if not in_chapters:
            continue
        if el.tag == W + "tbl":
            n_tbl += 1
            prev = kids[i - 1] if i else None
            if prev is None or style_of(prev) != "Caption" or not text_of(prev).startswith("Bảng"):
                bad.append(f"bảng thứ {n_tbl} không có đầu đề 'Bảng' ngay trên")
        if el.tag == W + "p" and el.find(f".//{W}drawing") is not None:
            n_fig += 1
            nxt = kids[i + 1] if i + 1 < len(kids) else None
            if nxt is None or style_of(nxt) != "Caption" or not text_of(nxt).startswith("Hình"):
                bad.append(f"hình thứ {n_fig} không có đầu đề 'Hình' ngay dưới")
    ok("Đầu đề bảng trên, hình dưới", not bad,
       "; ".join(bad) or f"{n_tbl} bảng, {n_fig} hình trong các chương")

    # 8. Số bảng, hình đánh theo chương: Bảng <STYLEREF 1>.<SEQ ... \s 1>
    bad = []
    for p in body.iter(W + "p"):
        if style_of(p) != "Caption":
            continue
        ins = instr_of(p)
        if "STYLEREF 1" not in ins or not re.search(r"SEQ \S+ .*\\s 1", ins):
            bad.append(text_of(p)[:40])
    ok("Bảng, hình đánh số theo chương", not bad, "; ".join(bad))

    # 9. Tài liệu tham khảo đánh số [n]
    ok("Tài liệu tham khảo dạng [n]", '<w:lvlText w:val="[%1]"/>' in numbering)

    # 10. Đủ chương (chỉ in ra để xem)
    chapters = [text_of(p) for p in body.iter(W + "p") if style_of(p) == "Heading1"]
    ok(f"Số chương: {len(chapters)}", True, " | ".join(chapters))
    return results


def main():
    files = [Path(a) for a in sys.argv[1:]] or DEFAULT_FILES
    failed = False
    for f in files:
        print(f"== {f}")
        for name, passed, detail in check(f):
            failed |= not passed
            print(f"  [{'đạt' if passed else 'KHÔNG ĐẠT'}] {name}" + (f": {detail}" if detail else ""))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
