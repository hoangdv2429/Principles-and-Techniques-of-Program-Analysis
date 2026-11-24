"""Mẫu: sinh gen/data.tex cho slide M2 từ dữ liệu trong repo.

Chép file này vào work/WS<n>-<tên>/m2/, sửa hàm main() để tính số của mình.
Quy tắc 10 (AGENTS.md): mọi số trên slide phải do script trong thư mục của mình chạy ra.
Có thể đọc dữ liệu gốc (instances.jsonl, .tsv, .csv) hoặc gọi lại script phân tích của chính mình.

Dùng: python3 make_data.py
"""
import glob
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "AGENTS.md").exists())  # gốc repo
OUT = HERE / "gen" / "data.tex"


def macro(name, value):
    """Một lệnh LaTeX. Tên chỉ gồm chữ cái (LaTeX không nhận số hay gạch dưới trong tên lệnh)."""
    assert name.isalpha(), name
    return f"\\newcommand{{\\{name}}}{{{value}}}"


def vn(x, nd=1):
    """Số thập phân kiểu Việt Nam: 88.1 -> 88,1."""
    return f"{x:.{nd}f}".replace(".", ",")


def main():
    # Ví dụ: đếm instance và số instance đạt của nhánh A, E1 lượt 1. Thay bằng số của mình.
    n = dat = 0
    for f in glob.glob(str(ROOT / "results/E1/runs/E1-A-*/*/th/instances.jsonl")):
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            n += 1
            dat += int(r["passed"])

    out = ["% Sinh bởi make_data.py. Không sửa tay."]
    out.append(macro("viDuSoInstance", n))
    out.append(macro("viDuSoDat", dat))
    out.append(macro("viDuTyLe", vn(100 * dat / n)))

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[1:]))


if __name__ == "__main__":
    main()
