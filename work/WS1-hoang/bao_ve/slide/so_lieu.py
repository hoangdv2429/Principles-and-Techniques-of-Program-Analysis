"""Số cho slide mở đầu và kết luận của Hoàng (BG-19). Quy tắc 10: không gõ số tay.

Đọc ../../bao_cao/ch8_so.md (sinh bởi ch8_so.py) và ../../bg10/phieu_p1.md qua ch8_so.md.
Thiếu dòng nào thì dừng. Đầu ra: data.json.

  python3 -I -B work/WS1-hoang/bao_ve/slide/so_lieu.py           # ghi data.json
  python3 -I -B work/WS1-hoang/bao_ve/slide/so_lieu.py --check   # chỉ so với data.json đã commit
"""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CH8 = HERE.parents[1] / "bao_cao/ch8_so.md"


def theo_du_an():
    """Đếm Pass và KC của E1 theo dự án từ dữ liệu gốc: [dự án, lượt, chỉ số, n, A, B, chỉ A, chỉ B, p McNemar chính xác]."""
    ra = []
    for luot, thu_muc in (("1", "E1"), ("2", "E1r2")):
        d = {}
        for f in sorted((HERE.parents[3] / "results" / thu_muc / "runs").glob("*/*/th/instances.jsonl")):
            nhanh = f.relative_to(HERE.parents[3] / "results" / thu_muc / "runs").parts[0].split("-")[1]
            for ln in f.read_text(encoding="utf-8").splitlines():
                r = json.loads(ln)
                d[nhanh, r["instance_id"]] = (r["project"], bool(r["passed"]), bool(r["passed"] and r["kill_complete"]))
        for da in ("python-docx", "algorand-sdk"):
            ids = [i for (n, i), v in d.items() if n == "A" and v[0] == da]
            for j, ten in ((1, "Pass"), (2, "KC")):
                a, b = ([d[n, i][j] for i in ids] for n in "AB")
                ca, cb = sum(x and not y for x, y in zip(a, b)), sum(y and not x for x, y in zip(a, b))
                n = ca + cb
                p = min(1, 2 * sum(math.comb(n, k) for k in range(min(ca, cb) + 1)) / 2 ** n) if n else 1
                ra.append([da, luot, ten, len(ids), sum(a), sum(b), ca, cb,
                           "< 0,001" if p < 0.001 else f"{p:.3f}".replace(".", ",")])
    return ra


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
    for k in "12":
        d[f"kc{k}_a"], d[f"kc{k}_b"], d[f"kc{k}_p"] = tim(
            rf"^\| KC \| {k} \| (\d+)/180 \| (\d+)/180 \|.*\| = ([\d,]+) \|$", "RQ2 · E1")
    d["n_e1"] = tim(r"^(\d+) instance, 80 file feature", "RQ2 · E1")
    d["kc_gop"], d["kc_gop_ktc"] = tim(r"^\| KC \| [\d,]+% \| [\d,]+% \| (\+[\d,]+) điểm \| (\[.*\]) \|$", "RQ2 · E1")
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
    d["m1_o"], d["m1_p"], d["m1_hieu"] = (*tim(r"M1 E2o (\d+)/320 .*E2p (\d+)/320", "RQ2 · y1-mo-rong"),
                                            tim(r"Hiệu: \+([\d,]+) điểm", "RQ2 · y1-mo-rong"))
    d["m1_pval"] = tim(r"^- Hiệu: .* p = ([\d,]+)$", "RQ2 · y1-mo-rong")
    d["gia_o"], d["gia_p"] = tim(r"báo động giả\): E2o (\d+)/320 · E2p (\d+)/320", "RQ2 · y1-mo-rong")
    d["norun"] = list(tim(r"Pass A ([\d,]+)% · B-norun ([\d,]+)% · B ([\d,]+)%", "RQ2 · y1-mo-rong"))
    n = int(d["n_e1"])  # phần trăm cho biểu đồ RQ2
    d["pt_e1"] = {f"{c}{k}_{v}": round(100 * int(d[f"{c}{k}_{v}"]) / n, 1) for c in ("pass", "kc") for k in "12" for v in "ab"}
    d["du_an"] = theo_du_an()
    for k in "12":  # tổng hai dự án phải bằng số gộp trong ch8_so.md
        for ten, kh in (("Pass", "pass"), ("KC", "kc")):
            for cot, v in ((4, "a"), (5, "b")):
                if sum(r[cot] for r in d["du_an"] if r[1:3] == [k, ten]) != int(d[f"{kh}{k}_{v}"]):
                    raise SystemExit(f"đếm theo dự án lệch ch8_so.md: {ten} lượt {k}")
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
