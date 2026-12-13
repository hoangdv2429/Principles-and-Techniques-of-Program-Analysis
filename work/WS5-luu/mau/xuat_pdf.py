"""Xuất .docx sang PDF bằng LibreOffice, sau khi cập nhật mục lục và field.

Chế độ headless của LibreOffice không tự cập nhật mục lục, danh mục bảng, hình.
Python đi kèm LibreOffice bị macOS chặn khi chạy riêng, nên script này cài một
macro Python vào hồ sơ người dùng của LibreOffice rồi để chính `soffice` chạy macro:
mở file, cập nhật field và mục lục, xuất PDF.

Cần LibreOffice (brew install --cask libreoffice).
Dùng: python3 xuat_pdf.py [file.docx]
Không có tham số: xuất ../bao_cao/bao_cao.docx thành ../bao_cao/bao_cao.pdf.
"""
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parent / "bao_cao" / "bao_cao.docx"
MACRO_DIR = Path.home() / "Library/Application Support/LibreOffice/4/user/Scripts/python"
MACRO_FILE = MACRO_DIR / "m3_xuat_pdf.py"
MACRO_URL = "vnd.sun.star.script:m3_xuat_pdf.py$xuat?language=Python&location=user"

# Macro chạy bên trong soffice; đọc đường dẫn từ biến môi trường
MACRO = '''
import os
import uno
from com.sun.star.beans import PropertyValue


def _prop(name, value):
    p = PropertyValue()
    p.Name, p.Value = name, value
    return p


def xuat(*args):
    try:
        _xuat()
    except Exception:
        import traceback
        with open(os.environ["M3_LOG"], "w") as f:
            traceback.print_exc(file=f)
        XSCRIPTCONTEXT.getDesktop().terminate()


def _xuat():
    desktop = XSCRIPTCONTEXT.getDesktop()
    src, out = os.environ["M3_SRC_URL"], os.environ["M3_OUT_URL"]
    doc = desktop.loadComponentFromURL(src, "_blank", 0, (_prop("Hidden", True),))
    try:
        # Hai lượt: lượt sau để số trang trong mục lục đúng khi mục lục đã chiếm chỗ
        for _ in range(2):
            doc.getTextFields().refresh()
            idx = doc.getDocumentIndexes()
            for i in range(idx.getCount()):
                idx.getByIndex(i).update()
        doc.storeToURL(out, (_prop("FilterName", "writer_pdf_Export"),))
    finally:
        doc.close(True)
        desktop.terminate()
'''


def main():
    src = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT
    out = src.with_suffix(".pdf")
    MACRO_DIR.mkdir(parents=True, exist_ok=True)
    MACRO_FILE.write_text(MACRO, encoding="utf-8")
    log = out.with_suffix(".loi.txt")
    log.unlink(missing_ok=True)
    env = dict(os.environ, M3_SRC_URL=src.as_uri(), M3_OUT_URL=out.as_uri(), M3_LOG=str(log))
    before = out.stat().st_mtime if out.exists() else None
    subprocess.run(["soffice", "--headless", "--invisible", "--norestore", MACRO_URL],
                   env=env, timeout=300, check=False)
    if log.exists():
        sys.exit(f"Macro lỗi, xem {log}:\n{log.read_text()}")
    if not out.exists() or out.stat().st_mtime == before:
        sys.exit(f"Không xuất được {out}")
    print(f"Đã ghi {out}")


if __name__ == "__main__":
    main()
