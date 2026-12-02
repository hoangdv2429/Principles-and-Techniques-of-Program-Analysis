"""Sinh gen/data.tex cho slide M2 của WS3 từ ../ut_codes.csv.

Mọi con số về nhãn trên slide (ô số liệu, biểu đồ, số ca đã duyệt) đều lấy từ file này.
Hai con số pass của A và A+ ở slide 2 lấy từ bảng kết quả trong results/Aplus/README.md (ghi nguồn trên slide).
Dùng: python3 make_data.py
"""
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE.parent / "ut_codes.csv"
OUT = HERE / "gen" / "data.tex"

LABELS = ["lap_examples", "ca_bien", "ca_loi", "mau_thuan", "khong_kiem_duoc"]
COLOR = {"lap_examples": "cLap", "ca_bien": "cBien", "ca_loi": "cLoi",
         "mau_thuan": "cMau", "khong_kiem_duoc": "cKkd"}
PILOT = ["tbl-cell-access", "txt-parfmt-props", "v2indexerclient_paths"]

# Biểu đồ thanh ngang (cm): toàn bộ số ca của feature lớn nhất ứng với BAR_MAX.
BAR_MAX = 7.0
BAR_H = 0.42
GAP = 1.25


def tex(s):
    return s.replace("_", r"\_").replace("%", r"\%")


def macro(name, value):
    return f"\\newcommand{{\\{name}}}{{{value}}}"


def main():
    with open(CSV_PATH, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    pilot = [r for r in rows if r["thi_nghiem"] == "Aplus"]
    ap2 = [r for r in rows if r["thi_nghiem"] == "Aplus2"]
    pc = Counter(r["nhan"] for r in pilot)
    ac = Counter(r["nhan"] for r in ap2)

    out = ["% Sinh bởi make_data.py từ ../ut_codes.csv. Không sửa tay."]
    out.append(macro("nPilot", len(pilot)))
    out.append(macro("nPilotRev", sum(1 for r in pilot if r["duyet_boi"])))
    out.append(macro("nAplusTwo", len(ap2)))
    out.append(macro("nAplusTwoRev", sum(1 for r in ap2 if r["duyet_boi"])))
    out.append(macro("nAll", len(rows)))
    out.append(macro("nAllRev", sum(1 for r in rows if r["duyet_boi"])))
    for lab in LABELS:
        key = lab.replace("_", "")
        out.append(macro(f"p{key}", pc[lab]))
        out.append(macro(f"a{key}", ac[lab]))
    out.append(macro("pNew", pc["ca_bien"] + pc["ca_loi"]))
    out.append(macro("aNew", ac["ca_bien"] + ac["ca_loi"]))
    lech = sum(1 for r in pilot if r["nhan"] == "khong_kiem_duoc" and "lệch đối tượng" in r["ly_do"])
    out.append(macro("pLech", lech))

    # Biểu đồ: một thanh xếp chồng cho mỗi feature pilot.
    per = {f: Counter(r["nhan"] for r in pilot if r["feature"] == f) for f in PILOT}
    biggest = max(sum(c.values()) for c in per.values())
    bars = []
    for i, f in enumerate(PILOT):
        y = -i * GAP
        x = 0.0
        total = sum(per[f].values())
        bars.append(f"\\node[featlabel] at (0,{y + BAR_H / 2 + 0.22:.2f}) {{{tex(f)} · {total} ca}};")
        for lab in LABELS:
            n = per[f][lab]
            if not n:
                continue
            w = BAR_MAX * n / biggest
            bars.append(f"\\fill[{COLOR[lab]}] ({x:.2f},{y - BAR_H / 2:.2f}) rectangle ({x + w:.2f},{y + BAR_H / 2:.2f});")
            bars.append(f"\\node[barval] at ({x + w / 2:.2f},{y:.2f}) {{{n}}};")
            x += w
    out.append("\\newcommand{\\pilotBars}{%\n" + "\n".join(bars) + "\n}")

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Đã ghi {OUT.relative_to(HERE)}: pilot {dict(pc)}, Aplus2 {dict(ac)}")


if __name__ == "__main__":
    main()
