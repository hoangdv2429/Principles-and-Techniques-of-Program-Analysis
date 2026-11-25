"""Tạo lại ket_qua.md từ đầu ra nguyên văn của các script trong thư mục này.

Chạy: python3 work/WS1-hoang/phan-tich-ca/tao_ket_qua.py [script.py ...]
Không truyền tên script thì chạy lại mọi script nhanh. Mục của script không chạy lại
(mặc định có repro_context_table.py, cần venv riêng và khoảng 6 phút) được giữ nguyên văn
từ ket_qua.md hiện có. Tiêu đề "##" trong đầu ra được hạ thành "###".
"""
import datetime
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(HERE, "ket_qua.md")
SECTIONS = [
    ("e1_luot_truot.py", "E1, A+: nguyên nhân lượt trượt"),
    ("e1_dat_chua_kc.py", "E1: đạt nhưng chưa KC"),
    ("paths_execute.py", "algorand-sdk *_paths: gửi request thật"),
    ("e2_chinh_test.py", "E2: test lượt có lỗi khác lượt đối chứng"),
    ("aplus_theo_feature.py", "E1+: KC theo feature và nhãn đặc tả UT"),
    ("cong_cu_ba_duong_dan.py", "Công cụ BA tạo sinh: đường dẫn API qua các bước"),
    ("repro_context_table.py", "Chạy lại bẫy context.table trên python-docx thật"),
]
FAST = [s for s, _ in SECTIONS if s != "repro_context_table.py"]


def old_sections():
    """script -> thân mục trong ket_qua.md hiện có."""
    if not os.path.exists(OUT):
        return {}
    text = open(OUT, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"^# [^\n]*\(`([\w.]+)`\)\n(.*?)(?=^---\n\n# |\Z)", text, re.S | re.M):
        out[m.group(1)] = m.group(2).strip("\n")
    return out


todo = sys.argv[1:] or FAST
old = old_sections()
commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                        capture_output=True, text=True).stdout.strip()
parts = [
    "# Kết quả phân tích ca (sinh từ các script trong thư mục này)\n",
    f"Tạo lại ngày {datetime.date.today():%d/%m/%Y} trên commit `{commit}` bằng `tao_ket_qua.py`. "
    "Mỗi mục dưới đây là nguyên văn đầu ra của một script; sửa số thì chạy lại script, không sửa tay.\n",
]
for script, title in SECTIONS:
    if script in todo:
        res = subprocess.run([sys.executable, os.path.join(HERE, script)], cwd=ROOT,
                             capture_output=True, text=True, check=True)
        body = re.sub(r"^## ", "### ", res.stdout, flags=re.M).strip("\n")
    else:
        body = old.get(script, "_(chưa chạy)_")
    parts.append(f"---\n\n# {title} (`{script}`)\n\n{body}\n")
open(OUT, "w", encoding="utf-8").write("\n".join(parts))
print("Đã ghi", OUT, "| chạy lại:", ", ".join(todo))
