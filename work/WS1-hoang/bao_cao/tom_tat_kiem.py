"""Kiểm trang Tóm tắt (tom_tat.tex): mọi số phải có trong ch8_so.md hoặc hinh1/hinh1.json (quy tắc 10).

  python3 -I -B work/WS1-hoang/bao_cao/tom_tat_kiem.py    # trả mã 1 nếu có số lạ
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SO = re.compile(r"(?<![\w,])\d+(?:,\d+)?(?:/\d+)?%?(?![\w,]*\d)")


def so(t):
    return set(SO.findall(t))


def main():
    tex = (HERE / "tom_tat.tex").read_text(encoding="utf-8")
    tex = "\n".join(d for d in tex.splitlines() if not d.startswith("%"))
    tex = tex[tex.index(r"\textbf{Vấn đề.}"):].replace(r"\%", "%")
    tex = re.sub(r"\\resizebox.*", "", tex)                  # kích thước hình, tên tệp
    tex = re.sub(r"\((?:\d)\)", "", tex)                     # số thứ tự ý (1)..(4)
    tex = re.sub(r"cổng[ ~]\d|10 lỗi đã dùng", "", tex)       # tên cổng; 10 lỗi: giao_thuc.md mục mẫu (đúng 10 mutant)
    bang = (HERE / "ch8_so.md").read_text(encoding="utf-8")
    h = json.loads((HERE.parent / "hinh1/hinh1.json").read_text(encoding="utf-8"))
    co = so(bang) | {s.split("/")[0] for s in so(bang)} | {str(h["a"][k]) for k in ("n", "dat", "kc")}
    co |= {str(x) for x in [h["b"]["n"], *h["b"]["kc"], *h["b"]["dat"]]}
    la = sorted(so(tex) - co)
    print("Số lạ: " + ", ".join(la) if la else f"Tóm tắt: {len(so(tex))} số, đều có nguồn.")
    sys.exit(1 if la else 0)


if __name__ == "__main__":
    main()
