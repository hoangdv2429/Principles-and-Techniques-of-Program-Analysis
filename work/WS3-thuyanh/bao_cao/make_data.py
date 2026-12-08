"""Sinh gen/data.tex cho slide báo cáo WS3 (02/12). Mọi con số trên slide lấy từ đây.

Nguồn:
- ../ut_codes.csv                       nhãn 415 ca (Việc 1, 2, 4)
- ../ut_vs_aplus.py (dùng lại hàm)      ca UT đưa cho từng instance, kết quả A và A+ (Việc 5)
- ../agreement.py   (dùng lại hàm)      kappa giữa nhãn của Thuỳ Anh và hai file mã hoá lại trên main (Việc 3)
Chạy từ thư mục này, trong repo đã gộp main:  python3 make_data.py
"""
import csv
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS3 = HERE.parent
sys.path.insert(0, str(WS3))
import agreement as ag  # noqa: E402
import ut_vs_aplus as uv  # noqa: E402

OUT = HERE / "gen" / "data.tex"
LABELS = ["lap_examples", "khong_kiem_duoc", "ca_bien", "mau_thuan", "ca_loi"]
COLOR = {"lap_examples": "cLap", "ca_bien": "cBien", "ca_loi": "cLoi",
         "mau_thuan": "cMau", "khong_kiem_duoc": "cKkd"}
BAR_W = 14.0   # cm, cả 415 ca
BAR_H = 0.9


def macro(name, value):
    return f"\\newcommand{{\\{name}}}{{{value}}}"


def pct(x):
    return f"{round(100 * x)}\\%"


def main():
    rows = list(csv.DictReader(open(WS3 / "ut_codes.csv", encoding="utf-8")))
    n = len(rows)
    c = Counter(r["nhan"] for r in rows)
    lech = sum(1 for r in rows if r["nhan"] == "khong_kiem_duoc" and "lệch đối tượng" in r["ly_do"].lower())
    out = ["% Sinh bởi make_data.py. Không sửa tay."]
    out += [macro("nAll", n), macro("nRev", sum(1 for r in rows if r["duyet_boi"].strip())),
            macro("nLap", c["lap_examples"]), macro("nKkd", c["khong_kiem_duoc"]), macro("nBien", c["ca_bien"]),
            macro("nLoi", c["ca_loi"]), macro("nMau", c["mau_thuan"]), macro("nLech", lech),
            macro("pLap", pct(c["lap_examples"] / n)),
            macro("lapTenths", round(10 * c["lap_examples"] / n))]

    # Thanh 100% cho 415 ca
    bar, x = [], 0.0
    for lab in LABELS:
        k = c[lab]
        if not k:
            continue
        w = BAR_W * k / n
        bar.append(f"\\fill[{COLOR[lab]}] ({x:.3f},0) rectangle ({x + w:.3f},{BAR_H});")
        if w > 0.9:
            bar.append(f"\\node[barval] at ({x + w / 2:.3f},{BAR_H / 2}) {{{k}}};")
        x += w
    out.append("\\newcommand{\\allBar}{%\n" + "\n".join(bar) + "\n}")

    # Lưới chấm: mỗi chấm là 1 ca, theo thứ tự nhãn
    COLS, STEP, R = 30, 0.255, 0.095
    dots, i = [], 0
    for lab in ["lap_examples", "khong_kiem_duoc", "ca_bien", "ca_loi", "mau_thuan"]:
        for _ in range(c[lab]):
            col, row = i % COLS, i // COLS
            dots.append(f"\\fill[{COLOR[lab]}] ({col * STEP:.2f},{-row * STEP:.2f}) circle ({R});")
            i += 1
    out.append("\\newcommand{\\dotGrid}{%\n" + "\n".join(dots) + "\n}")
    out.append(macro("lapTenthsWord", {6: "6", 7: "7", 8: "8"}.get(round(10 * c["lap_examples"] / n), str(round(10 * c["lap_examples"] / n)))))

    # Kappa (Việc 3)
    codes = {(r["thi_nghiem"], r["feature"], r["test_id"]): dict(r) for r in rows}
    # kappa trước thống nhất: dùng nhãn cũ của 9 ca lệch (agreement_thong_nhat.csv)
    tn = WS3 / "agreement_thong_nhat.csv"
    if tn.exists():
        for r in csv.DictReader(open(tn, encoding="utf-8")):
            codes[(r["thi_nghiem"], r["feature"], r["test_id"])]["nhan"] = r["nhan_thuy_anh"]
    pairs = []
    for sample, src, _, _ in ag.PARTS:
        rec = {(r["thi_nghiem"], r["feature"], r["test_id"]): r["nhan"] for r in ag.read(src)}
        for r in ag.read(WS3 / sample):
            k = (r["thi_nghiem"], r["feature"], r["test_id"])
            pairs.append((codes[k]["nhan"], rec[k]))
    _, _, kap = ag.kappa(pairs)
    same_k = sum(a == b for a, b in pairs)
    out += [macro("kN", len(pairs)), macro("kSame", same_k), macro("kTenths", round(10 * same_k / len(pairs))),
            macro("kapVal", f"{kap:.2f}".replace(".", ","))]

    # Việc 5
    A1, A2 = uv.runs("E1/runs/E1-A-*"), uv.runs("E1r2/runs/E1r2-A-*")
    M = [uv.runs("Aplus2/runs/Aplus2-*"), uv.runs("Aplus2r2/runs/Aplus2r2-*")]
    P = [uv.runs("Aplus/runs/Aplus-pilot-*")]
    T = (uv.tasks(uv.RES / "Aplus/pilot.Aplus.tasks.jsonl", "Aplus")
         + uv.tasks(uv.RES / "Aplus2/Aplus.tasks.jsonl", "Aplus2"))
    lab = {(r["thi_nghiem"], r["feature"], r["test_id"]): r["nhan"] for r in rows}
    withnew, same = 0, 0
    for exp, iid, feat, ids in T:
        if any(lab[(exp, feat, i)] in ("ca_bien", "ca_loi") for i in ids):
            withnew += 1
            runs_ap = M if exp == "Aplus2" else P
            same += uv.score([r[iid] for r in runs_ap], "kill_complete") == uv.score([A1[iid], A2[iid]], "kill_complete")
    mv = [iid for exp, iid, _, _ in T if exp == "Aplus2"]
    kcA = uv.mean([uv.score([A1[i], A2[i]], "kill_complete") for i in mv])
    kcP = uv.mean([uv.score([m[i] for m in M], "kill_complete") for i in mv])
    out += [macro("nInst", len(T)), macro("nInstNew", withnew), macro("nInstNewSame", same),
            macro("nMv", len(mv)), macro("kcA", pct(kcA)), macro("kcAp", pct(kcP))]

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Đã ghi {OUT.relative_to(HERE)}: {dict(c)}; kappa {kap:.3f} trên {len(pairs)} ca; "
          f"{withnew}/{len(T)} instance có ca mới, A+ = A ở {same}; KC A {kcA:.2f}, A+ {kcP:.2f}")


if __name__ == "__main__":
    main()
