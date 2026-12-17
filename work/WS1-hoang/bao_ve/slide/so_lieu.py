"""Số cho slide mở đầu và kết luận của Hoàng (BG-19). Quy tắc 10: không gõ số tay.

Đọc ../../bao_cao/ch8_so.md (sinh bởi ch8_so.py) và ../../bg10/phieu_p1.md qua ch8_so.md.
Thiếu dòng nào thì dừng. Đầu ra: data.json.

  python3 -I -B work/WS1-hoang/bao_ve/slide/so_lieu.py           # ghi data.json
  python3 -I -B work/WS1-hoang/bao_ve/slide/so_lieu.py --check   # chỉ so với data.json đã commit
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CH8 = HERE.parents[1] / "bao_cao/ch8_so.md"


def lay():
    t = CH8.read_text(encoding="utf-8")

    def tim(mau, muc=None):
        doan = t
        if muc:
            m = re.search(rf"^## {re.escape(muc)}.*?(?=^## |\Z)", t, re.M | re.S)
            if not m:
                raise SystemExit(f"ch8_so.md thiếu mục: {muc}")
            doan = m.group(0)
        m = re.search(mau, doan, re.M)
        if not m:
            raise SystemExit(f"ch8_so.md thiếu: {mau}")
        return m.groups() if len(m.groups()) > 1 else m.group(1)

    d = {}
    d["rq1"] = tim(r"Gọi sai API hoặc framework: (\d+/\d+)", "RQ1")
    d["pass1_a"], d["pass1_b"] = tim(r"^\| Pass \| 1 \| (\d+)/180 \| (\d+)/180", "RQ2 · E1")
    d["pass2_a"], d["pass2_b"] = tim(r"^\| Pass \| 2 \| (\d+)/180 \| (\d+)/180", "RQ2 · E1")
    d["kc1_a"], d["kc1_p"] = tim(r"^\| KC \| 1 \| (\d+)/180 \|.*\| = ([\d,]+) \|$", "RQ2 · E1")
    d["kc2_p"] = tim(r"^\| KC \| 2 \|.*\| = ([\d,]+) \|$", "RQ2 · E1")
    d["n_e1"] = tim(r"^(\d+) instance, 80 file feature", "RQ2 · E1")
    d["kcpass1"] = tim(r"^\| 1 \| \d+ \| \d+ \| ([\d,]+%)", "RQ3")
    d["kcpass2"] = tim(r"^\| 2 \| \d+ \| \d+ \| ([\d,]+%)", "RQ3")
    d["kcn_c"], d["kcn_g"] = tim(r"KC_ngoài \(chính\) \| (\d+)/38 \| (\d+)/38", "RQ4 · BG-09")
    d["n_bg09"] = tim(r"BG-09 \((\d+) cặp", "RQ4 · BG-09")
    d["p_bg09"] = tim(r"có chênh\) = ([\d,]+);", "RQ4 · BG-09")
    d["token"] = tim(r"gates cao hơn (\d+)%", "RQ4 · BG-09")
    d["p1_g2"], d["p1_g4"], khop = tim(
        r"cảnh báo cổng 2: (\d+/\d+); cảnh báo cổng 4: (\d+/\d+);.*: (có|không)$", "8.5")
    if khop != "có":
        raise SystemExit("P1 chạy lại CLI không khớp tham chiếu")
    d["n_aplus"] = tim(r"\((\d+) instance mẫu vừa\)", "RQ4 · A so với A+")
    d["n_y1"] = tim(r"^- Cặp: (\d+);", "RQ2 · y1-mo-rong")
    d["likert"] = list(tim(r"Likert: L1 = (\d), L2 = (\d), L3 = (\d), L4 = (\d)", "RQ4 · BG-10"))
    return d


if __name__ == "__main__":
    d = lay()
    s = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
    f = HERE / "data.json"
    if "--check" in sys.argv:
        ok = f.read_text(encoding="utf-8") == s
        print("data.json khớp ch8_so.md" if ok else "LỆCH: chạy lại so_lieu.py")
        sys.exit(not ok)
    f.write_text(s, encoding="utf-8")
    print(s, end="")
