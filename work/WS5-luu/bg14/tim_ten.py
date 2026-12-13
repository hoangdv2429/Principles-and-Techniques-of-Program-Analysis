"""BG-14: liệt kê file còn tên công ty, tên công cụ hay đường dẫn repo công cụ (quy tắc 9).

Chỉ đọc, không sửa file nào. Quét mọi file git đang theo dõi:
- file chữ: đọc thẳng;
- .docx, .pptx, .xlsx: đọc XML bên trong; .zip: đọc tên và nội dung các file bên trong;
- .pdf: chữ lấy bằng `pdftotext` (poppler);
- đường dẫn file: tên thư mục hay tên file có chứa tên.

Đầu ra không chép lại tên, chỉ ghi mã nhóm:
  CT = tên công ty, CC = tên công cụ, RP = đường dẫn repo của công cụ (chủ repo).
Ghi ket_qua_tim_ten.tsv (một dòng một file) và in bảng tóm tắt.
Dùng (từ gốc repo): python3 work/WS5-luu/bg14/tim_ten.py

Lưu ý: chính file này chứa các mẫu tìm, nên cũng phải loại khỏi bản công bố.
"""
import csv
import re
import subprocess
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                           text=True, check=True).stdout.strip())
OUT = HERE / "ket_qua_tim_ten.tsv"

# Mẫu tìm, không phân biệt hoa thường. Nguồn: PLAN.md dòng 7 (công ty), EXTERNAL.md (công cụ, repo).
PATTERNS = {
    "CT": re.compile(r"\bfpt\b|f-?soft|\bjes\b", re.I),
    "CC": re.compile(r"master[-_ ]?ba", re.I),
    "RP": re.compile(r"thanhpt", re.I),
}
OFFICE = {".docx", ".pptx", ".xlsx"}


def text_of(path):
    """Trả về chữ của file, hoặc None nếu là file nhị phân không đọc được."""
    suf = path.suffix.lower()
    if suf in OFFICE:
        try:
            with zipfile.ZipFile(path) as z:
                return "\n".join(z.read(n).decode("utf-8", "ignore")
                                 for n in z.namelist() if n.endswith(".xml"))
        except zipfile.BadZipFile:
            return None
    if suf == ".zip":
        with zipfile.ZipFile(path) as z:
            return "\n".join(n + "\n" + z.read(n).decode("utf-8", "ignore") for n in z.namelist())
    if suf == ".pdf":
        r = subprocess.run(["pdftotext", "-q", str(path), "-"], capture_output=True, text=True)
        return r.stdout
    data = path.read_bytes()
    if b"\0" in data[:8192]:
        return None  # nhị phân (ảnh, nén...)
    return data.decode("utf-8", "ignore")


def kind_of(path):
    suf = path.suffix.lower()
    return "office" if suf in OFFICE else "pdf" if suf == ".pdf" else "zip" if suf == ".zip" else "chu"


def main():
    files = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True,
                           check=True).stdout.decode().split("\0")
    rows = []
    unreadable = 0
    for rel in filter(None, files):
        p = ROOT / rel
        if not p.is_file():
            continue
        in_path = sorted(code for code, rx in PATTERNS.items() if rx.search(rel))
        txt = text_of(p)
        if txt is None:
            unreadable += 1
            txt = ""
        counts = {code: len(rx.findall(txt)) for code, rx in PATTERNS.items()}
        if in_path or any(counts.values()):
            rows.append({"file": rel, "loai": kind_of(p), "ten_trong_duong_dan": ",".join(in_path),
                         **{f"so_{c}": counts[c] for c in PATTERNS}})

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t")
        w.writeheader()
        w.writerows(rows)

    # Tóm tắt
    only_path = [r for r in rows if r["ten_trong_duong_dan"] and not any(r[f"so_{c}"] for c in PATTERNS)]
    in_text = [r for r in rows if any(r[f"so_{c}"] for c in PATTERNS)]
    print(f"File git theo dõi: {len([x for x in files if x])}; không đọc được chữ (ảnh, nén): {unreadable}")
    print(f"File có tên: {len(rows)} (tên trong nội dung: {len(in_text)}; chỉ trong đường dẫn: {len(only_path)})")
    for c in PATTERNS:
        print(f"  {c}: {sum(1 for r in rows if r[f'so_{c}'])} file có trong nội dung, "
              f"{sum(1 for r in rows if c in r['ten_trong_duong_dan'])} file có trong đường dẫn")
    # Gom theo thư mục cấp 2 để dễ chia việc
    by_dir = defaultdict(Counter)
    for r in rows:
        top = "/".join(r["file"].split("/")[:2]) if "/" in r["file"] else r["file"]
        by_dir[top]["file"] += 1
        by_dir[top]["noi_dung"] += any(r[f"so_{c}"] for c in PATTERNS)
        by_dir[top]["duong_dan"] += bool(r["ten_trong_duong_dan"])
    print("\nTheo thư mục (file / có trong nội dung / có trong đường dẫn):")
    for d, c in sorted(by_dir.items(), key=lambda kv: -kv[1]["file"]):
        print(f"  {d}\t{c['file']}\t{c['noi_dung']}\t{c['duong_dan']}")
    print(f"\nĐã ghi {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
