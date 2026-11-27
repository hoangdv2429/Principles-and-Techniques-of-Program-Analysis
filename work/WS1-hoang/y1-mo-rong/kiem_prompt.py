"""Kiểm prompt E2p của nghiên cứu này trùng từng chữ với y-kien-1-2 (giao_thuc.md mục 3). Chạy trước khi sinh.
Dùng: python3 -B kiem_prompt.py   -> in "khớp" hoặc dừng với mã lỗi 1.
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def consts(path):
    out = {}
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and getattr(node.targets[0], "id", "") in (
                "OLD1", "NEW1", "OLD2", "NEW2"):
            out[node.targets[0].id] = ast.literal_eval(node.value)
    return out


a = consts(HERE / "drive_ym.py")
b = consts(HERE.parent / "y-kien-1-2/drive_yk.py")
if len(a) != 4 or a != b:
    sys.exit(f"KHÔNG khớp: {sorted(set(a) ^ set(b)) or [k for k in a if a[k] != b.get(k)]}")
print("khớp")
