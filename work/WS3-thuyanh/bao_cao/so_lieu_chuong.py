"""Số liệu cho phần của Thuỳ Anh trong chương 5.1 (mục A+) và chương 6 (A+, đặc tả UT).

Chỉ đọc dữ liệu gốc, tự đếm, ghi ra so_lieu_chuong.md cùng nguồn của từng số
(quy tắc 10: số nào trong chương cũng chạy lại được từ script trong thư mục của người viết).

Nguồn:
  results/{E1,E1r2}/runs/*-A-*/*/th/instances.jsonl          nhánh A, 2 lượt
  results/{E1,E1r2}/runs/*-B-*/*/th/instances.jsonl          nhánh B, 2 lượt (tham chiếu)
  results/Aplus2/runs/Aplus2-*/*/th/instances.jsonl          A+ mẫu vừa, lượt 1
  results/Aplus2r2/runs/Aplus2r2-*/*/th/instances.jsonl      A+ mẫu vừa, lượt 2
  results/Aplus/runs/Aplus-pilot-*/*/th/instances.jsonl      A+ pilot
  results/Aplus2r2/quota_events.tsv                          lượt bị chặn hạn mức (BG-18)
  work/WS2-hien/fail_causes.csv                              khâu hỏng của lượt trượt (Hiền phân loại, Thuỳ Anh rà soát)
  work/WS4-hao/gop_y_lan3/A/phan_loai_11_luot.csv            11 lượt A+ lượt 2 trượt, phân loại sau khi chốt số (23/12)
  work/WS3-thuyanh/ut_codes.csv                              415 nhãn ca UT

Chạy ở gốc repo:
  python work/WS3-thuyanh/bao_cao/so_lieu_chuong.py
hoặc chỉ định gốc repo:
  python work/WS3-thuyanh/bao_cao/so_lieu_chuong.py --root <đường dẫn repo>
"""
import argparse
import csv
import glob
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(root, pattern):
    files = sorted(glob.glob(str(root / pattern)))
    if not files:
        raise SystemExit(f"DỪNG: không thấy {pattern}")
    out = {}
    for f in files:
        for line in open(f, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                if r["instance_id"] in out:
                    raise SystemExit(f"DỪNG: trùng {r['instance_id']} trong {pattern}")
                out[r["instance_id"]] = r
    return out


def pct(k, n):
    return f"{k}/{n} = {100 * k / n:.1f}%".replace(".", ",")


def mcnemar(b, c):
    m = b + c
    if m == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(m, i) for i in range(min(b, c) + 1)) / 2 ** m)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(HERE.parents[2]))
    root = Path(ap.parse_args().root).resolve()

    A1 = load(root, "results/E1/runs/E1-A-*/*/th/instances.jsonl")
    A2 = load(root, "results/E1r2/runs/E1r2-A-*/*/th/instances.jsonl")
    B1 = load(root, "results/E1/runs/E1-B-*/*/th/instances.jsonl")
    B2 = load(root, "results/E1r2/runs/E1r2-B-*/*/th/instances.jsonl")
    P1 = load(root, "results/Aplus2/runs/Aplus2-*/*/th/instances.jsonl")
    P2 = load(root, "results/Aplus2r2/runs/Aplus2r2-*/*/th/instances.jsonl")
    PP = load(root, "results/Aplus/runs/Aplus-pilot-*/*/th/instances.jsonl")

    ids = sorted(P1)
    if sorted(P2) != ids:
        raise SystemExit("DỪNG: A+ lượt 1 và lượt 2 không cùng tập instance")
    for name, arm in [("A1", A1), ("A2", A2), ("B1", B1), ("B2", B2)]:
        miss = [i for i in ids if i not in arm]
        if miss:
            raise SystemExit(f"DỪNG: {name} thiếu {len(miss)} instance của A+, ví dụ {miss[0]}")
    pids = sorted(PP)
    for name, arm in [("A1", A1), ("A2", A2)]:
        miss = [i for i in pids if i not in arm]
        if miss:
            raise SystemExit(f"DỪNG: {name} thiếu {len(miss)} instance pilot, ví dụ {miss[0]}")

    def cnt(arm, field, sel=ids):
        return sum(1 for i in sel if arm[i].get(field))

    def disc(x, y, field, sel=ids):
        b = sum(1 for i in sel if x[i].get(field) and not y[i].get(field))
        c = sum(1 for i in sel if not x[i].get(field) and y[i].get(field))
        return b, c

    n = len(ids)
    projs = sorted({i.split("/")[0] for i in ids})
    md = ["# Số liệu cho chương 5.1 (A+) và chương 6 (A+, đặc tả UT)", "",
          "Sinh bởi `bao_cao/so_lieu_chuong.py` từ dữ liệu gốc (danh sách nguồn ở đầu script). "
          "File này chỉ có số và nguồn; câu chữ của chương do Thuỳ Anh viết.", ""]

    # 1. Pass và KC trên 45 instance A+ mẫu vừa
    md += [f"## 1. Pass và KillComplete trên {n} instance A+ mẫu vừa", "",
           "Nhánh A và B lấy đúng các instance này từ E1 (lượt 1) và E1r2 (lượt 2). "
           "A+ lượt 1 là `Aplus2`, A+ lượt 2 là `Aplus2r2`. Loại bằng chứng: *theo giao thức* (nhánh và mẫu định trước); "
           "so sánh A với A+ là *mô tả* vì khác máy, tài khoản và ngày chạy.", "",
           "| Chỉ số | Phạm vi | A lượt 1 | A lượt 2 | A+ lượt 1 | A+ lượt 2 | B lượt 1 | B lượt 2 |",
           "|---|---|---|---|---|---|---|---|"]
    for field, lab in [("passed", "Pass"), ("kill_complete", "KillComplete")]:
        for scope in ["tất cả"] + projs:
            sel = ids if scope == "tất cả" else [i for i in ids if i.startswith(scope + "/")]
            md.append(f"| {lab} | {scope} ({len(sel)}) | " +
                      " | ".join(pct(cnt(a, field, sel), len(sel)) for a in (A1, A2, P1, P2, B1, B2)) + " |")
    md += ["", "### Cặp lệch (McNemar chính xác hai phía, chỉ để đọc chiều, không phải phép kiểm định đăng ký trước)", "",
           "| Chỉ số | So sánh | Bên trái đạt, bên phải trượt | Bên trái trượt, bên phải đạt | p |", "|---|---|---|---|---|"]
    for field, lab in [("passed", "Pass"), ("kill_complete", "KillComplete")]:
        for (xn, x), (yn, y) in [(("A+ lượt 1", P1), ("A lượt 1", A1)), (("A+ lượt 1", P1), ("A lượt 2", A2)),
                                 (("A+ lượt 2", P2), ("A lượt 1", A1)), (("A+ lượt 2", P2), ("A lượt 2", A2)),
                                 (("A lượt 1", A1), ("A lượt 2", A2)), (("A+ lượt 1", P1), ("A+ lượt 2", P2))]:
            b, c = disc(x, y, field)
            md.append(f"| {lab} | {xn} so với {yn} | {b} | {c} | {mcnemar(b, c):.3f} |")
    md += ["", "Hai dòng cuối mỗi chỉ số là **mức dao động giữa hai lượt cùng nhánh**: số instance đổi kết quả chỉ vì chạy lại. "
           "Khác biệt A+ so với A nhỏ hơn hoặc bằng mức này thì chưa phát hiện được tác dụng của đặc tả UT.", ""]
    # Ngưỡng phát hiện: số instance lệch cùng một chiều (chiều kia 0) ít nhất để McNemar chính xác đạt p < 0,05
    k_min = next(k for k in range(1, n + 1) if mcnemar(k, 0) < 0.05)
    so = lambda x, d: f"{x:.{d}f}".replace(".", ",")
    md += [f"**Ngưỡng phát hiện với {n} instance.** McNemar chính xác trong trường hợp thuận lợi nhất cần tối thiểu {k_min} instance lệch "
           f"cùng một chiều, 0 instance lệch chiều ngược lại, để đạt p < 0,05 (p = {so(mcnemar(k_min, 0), 4)}; {k_min - 1}/0 cho p = {so(mcnemar(k_min - 1, 0), 4)}). "
           f"{k_min}/{n} là {so(100 * k_min / n, 1)} điểm phần trăm.", ""]

    # 2. Pilot
    m = len(pids)
    md += [f"## 2. A+ pilot ({m} instance, 3 feature)", "",
           "| Chỉ số | A lượt 1 | A lượt 2 | A+ pilot |", "|---|---|---|---|"]
    for field, lab in [("passed", "Pass"), ("kill_complete", "KillComplete")]:
        md.append(f"| {lab} | " + " | ".join(pct(cnt(a, field, pids), m) for a in (A1, A2, PP)) + " |")
    md.append("")

    # 3. Khâu hỏng của lượt A+ trượt
    fc = [{k.lstrip("﻿"): v for k, v in r.items()}
          for r in csv.DictReader(open(root / "work/WS2-hien/fail_causes.csv", encoding="utf-8-sig"))]
    ap_ = [r for r in fc if r["nhanh"] == "A+"]
    by_exp = Counter(r["thi_nghiem"] for r in ap_)
    labs = Counter(r["nhan"] for r in ap_)
    ctx = sum(1 for r in ap_ if "context.table" in r["giai_thich"])
    fail_p1 = n - cnt(P1, "passed")
    fail_pp = m - cnt(PP, "passed", pids)
    if by_exp.get("Aplus2", 0) != fail_p1 or by_exp.get("Aplus", 0) != fail_pp:
        raise SystemExit(f"DỪNG: fail_causes.csv có {dict(by_exp)} lượt A+ trượt, "
                         f"instances.jsonl có Aplus2 {fail_p1}, Aplus pilot {fail_pp}")
    md += ["## 3. Khâu hỏng của các lượt A+ trượt (cho mục 5.1)", "",
           f"Từ `work/WS2-hien/fail_causes.csv` (Hiền phân loại, Thuỳ Anh rà soát và đồng ý 73/73). "
           f"Đã kiểm số dòng A+ khớp số lượt trượt trong `instances.jsonl`.", "",
           f"- Số lượt A+ trượt đã phân loại: {len(ap_)} (pilot {by_exp.get('Aplus', 0)}, mẫu vừa lượt 1: {by_exp.get('Aplus2', 0)}). "
           f"{n - cnt(P2, 'passed')} lượt trượt của mẫu vừa lượt 2 (`Aplus2r2`) chưa phân loại khi chốt số.",
           "- Theo nhãn: " + ", ".join(f"`{k}` {v}" for k, v in labs.most_common()) + ".",
           f"- Trong đó {ctx}/{len(ap_)} lượt đã phân loại hỏng vì dùng `context.table` (biến behave tự đặt lại giữa các bước).", ""]
    # 3b. 11 lượt A+ lượt 2 trượt, phân loại sau khi chốt số (23/12; AI đề xuất, Thuỳ Anh duyệt)
    f11 = root / "work/WS4-hao/gop_y_lan3/A/phan_loai_11_luot.csv"
    r11 = list(csv.DictReader(open(f11, encoding="utf-8-sig")))
    fail2 = sorted(i for i in ids if not P2[i].get("passed"))
    if sorted(r["instance_id"] for r in r11) != fail2:
        raise SystemExit(f"DỪNG: {f11.name} không khớp {len(fail2)} lượt trượt của Aplus2r2")
    lab11 = Counter(r["nhan_chot"] for r in r11)
    duyet11 = Counter(r["duyet_boi"] for r in r11)
    md += ["### 3b. 11 lượt trượt của A+ lượt 2, phân loại sau khi chốt số", "",
           f"Từ `work/WS4-hao/gop_y_lan3/A/phan_loai_11_luot.csv` (23/12: AI đề xuất, người duyệt ghi ở cột `duyet_boi`). "
           f"Đã kiểm {len(r11)} dòng khớp đúng {len(fail2)} instance trượt của `Aplus2r2`. Chưa gộp vào số 14 ở trên.", "",
           "- Theo nhãn chốt: " + ", ".join(f"`{k}` {v}" for k, v in lab11.most_common()) + ".",
           "- Người duyệt: " + ", ".join(f"{k} {v}" for k, v in duyet11.most_common()) + ".", ""]

    # 4. Nhãn 415 ca UT
    codes = list(csv.DictReader(open(HERE.parent / "ut_codes.csv", encoding="utf-8")))
    order = ["lap_examples", "khong_kiem_duoc", "ca_bien", "mau_thuan", "ca_loi"]
    tot = Counter(r["nhan"] for r in codes)
    md += [f"## 4. Nhãn {len(codes)} ca UT (`ut_codes.csv`)", "",
           "| Nhãn | Pilot | A+ mẫu vừa | Tổng |", "|---|---|---|---|"]
    per = {e: Counter(r["nhan"] for r in codes if r["thi_nghiem"] == e) for e in ("Aplus", "Aplus2")}
    nper = {e: sum(per[e].values()) for e in per}
    for lab in order:
        md.append(f"| `{lab}` | {per['Aplus'][lab]} | {per['Aplus2'][lab]} | {pct(tot[lab], len(codes))} |")
    md.append(f"| Tổng | {nper['Aplus']} | {nper['Aplus2']} | {len(codes)} |")
    kdd = [r for r in codes if r["nhan"] == "khong_kiem_duoc"]
    lech = sum(1 for r in kdd if "lệch đối tượng" in r["ly_do"])
    md += ["", f"- `khong_kiem_duoc` vì kiểm lệch đối tượng: {lech}/{len(kdd)} (đếm chữ \"lệch đối tượng\" trong `ly_do`).",
           f"- Đã duyệt: {sum(1 for r in codes if r['duyet_boi'].strip())}/{len(codes)}.",
           "- Đồng thuận mã hoá (κ trước và sau thống nhất, số ca lệch): xem `agreement.md` (sinh bởi `agreement.py`).",
           "- Nối nhãn với kết quả A+: xem `ut_vs_aplus.md` (sinh bởi `ut_vs_aplus.py`).", ""]

    # 5. BG-18
    q = [r for r in csv.DictReader(open(root / "results/Aplus2r2/quota_events.tsv", encoding="utf-8"), delimiter="\t")
         if r["kind"] == "quota"]
    qi = sorted({r["instance_id"] for r in q})
    md += ["## 5. A+ lượt 2 bị chặn hạn mức (BG-18)", "",
           f"`results/Aplus2r2/quota_events.tsv`: {len(q)} dòng `kind = quota`, {len(qi)} instance khác nhau, "
           f"tức {len(qi)}/{n} instance bị chặn rồi sinh lại. Khớp số Duy chốt ở `EXPERIMENTS.md` (BG-18).", ""]
    md += [f"  - `{i}`" for i in qi] + [""]

    out = HERE / "so_lieu_chuong.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print(f"Đã ghi {out.name}: A+ {n} instance, pilot {m}, A+ trượt {len(ap_)}, BG-18 {len(qi)}/{n}")


if __name__ == "__main__":
    main()
