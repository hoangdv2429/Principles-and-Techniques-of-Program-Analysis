"""Trích 11 lượt trượt của A+ lượt 2 (results/Aplus2r2) và kiểm phan_loai_11_luot.csv với dữ liệu.

Chạy từ bất kỳ đâu, chỉ cần Python 3 (thư viện chuẩn), chỉ đọc dữ liệu có sẵn:

  python3 -I -B work/WS4-hao/gop_y_lan3/A/trich_11_luot.py         in danh sách, dấu hiệu máy, số "nếu đưa vào RQ1"; kiểm csv
  python3 -I -B work/WS4-hao/gop_y_lan3/A/trich_11_luot.py --ghi   ghi lại 4 cột trích (giữ nguyên các cột do người/AI điền)

Bốn cột trích từ dữ liệu: instance_id, project, buoc_hong, loi_chinh. Các cột nhan_de_xuat, can_cu, do_chac,
cung_kieu_RQ1, nhan_chot, duyet_boi do người/AI điền trong csv; script không gán nhãn và không điền duyet_boi.
nhan_de_xuat là đề xuất của AI, giữ nguyên để đối chiếu; nhan_chot là nhãn người duyệt chốt, số "nếu đưa vào RQ1" tính theo cột này.
Bước hỏng = bước `failed` đầu tiên trong exec.jsonl (cùng cách lấy với work/WS2-hien/fail_causes.md mục 3).
"""
import csv
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = HERE / "phan_loai_11_luot.csv"
FC = ROOT / "work/WS2-hien/fail_causes.csv"
COLS = ["instance_id", "project", "buoc_hong", "loi_chinh", "nhan_de_xuat", "can_cu", "do_chac", "cung_kieu_RQ1",
        "nhan_chot", "duyet_boi"]
TRICH = COLS[:4]
NHAN = {"goi_sai_api", "sai_gia_tri_ky_vong", "hieu_sai_yeu_cau", "khac"}   # work/WS2-hien/fail_causes.md mục 2
GAN = re.compile(r"\bcontext\.table\s*=(?!=)")                              # như work/WS1-hoang/quan_sat/context_table.py


def jsonl(path):
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def gon(s, n=260):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[:n - 1] + "…"


def dau_hieu(err, code, tail):
    """Dấu hiệu máy đọc được, để người duyệt đối chiếu; không phải nhãn."""
    d = []
    if "'NoneType' object has no attribute" in err:
        d.append("thuộc tính trên None")
    if GAN.search(code):
        d.append("test gán context.table")
    if "masking context attribute 'table'" in tail:
        d.append("behave cảnh báo ContextMaskWarning 'table'")
    i = code.find("getRequestUrl(")
    if 0 <= i < code.rfind(".execute("):
        d.append("getRequestUrl() đứng trước execute()")
    m = re.search(r'expected: "([^"]+)" but was: "([^"]+)"', gon(err, 10 ** 6))
    if m and m.group(2).count(m.group(1).split("?")[0]) >= 2:
        d.append("path bị ghép hai lần")
    if "Different number of parameters" in err:
        d.append("thừa tham số trong URL")
    if "Expecting message to be" in err:
        d.append("so nguyên văn thông điệp ngoại lệ")
    return d


def trich():
    rows = []
    for th in sorted((ROOT / "results/Aplus2r2/runs").glob("*/*/th")):
        code = {r["instance_id"]: "\n".join(f.get("code") or "" for f in r.get("produced_files") or [])
                for r in jsonl(th / "predictions.norm.jsonl")}
        ex = {r["item_id"]: r for r in jsonl(th / "exec.jsonl")}
        for r in jsonl(th / "instances.jsonl"):
            if r["passed"]:
                continue
            iid = r["instance_id"]
            step = next(s for s in ex[iid]["per_step"] if s.get("result") == "failed")
            err = str(step.get("error") or "")
            rows.append({"instance_id": iid, "project": r["project"], "buoc_hong": step["text"], "loi_chinh": gon(err),
                         "_outcome": r["outcome"], "_dau_hieu": dau_hieu(err, code[iid], ex[iid].get("stdout_tail") or "")})
    return sorted(rows, key=lambda r: (r["project"] != "python-docx", r["instance_id"]))


def cp(k, n, a=0.05):
    """Khoảng tin cậy Clopper-Pearson hai phía."""
    cdf = lambda x, p: sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(x + 1))

    def tim(f):
        lo, hi = 0.0, 1.0
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) else (lo, mid)
        return lo
    return (0.0 if k == 0 else tim(lambda p: 1 - cdf(k - 1, p) < a / 2),
            1.0 if k == n else tim(lambda p: cdf(k, p) > a / 2))


def tl(k, n):
    lo, hi = cp(k, n)
    return f"{k}/{n} = {100 * k / n:.1f}%, KTC 95% [{100 * lo:.1f}; {100 * hi:.2f}]"


def main():
    rows = trich()
    cu = {}
    if OUT.exists():
        cu = {r["instance_id"]: r for r in csv.DictReader(open(OUT, encoding="utf-8-sig"))}
    if "--ghi" in sys.argv[1:]:
        with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, COLS, lineterminator="\n")
            w.writeheader()
            for r in rows:
                w.writerow({c: r[c] if c in TRICH else cu.get(r["instance_id"], {}).get(c, "") for c in COLS})
        cu = {r["instance_id"]: r for r in csv.DictReader(open(OUT, encoding="utf-8-sig"))}

    print(f"Lượt trượt của Aplus2r2: {len(rows)}; theo dự án {dict(Counter(r['project'] for r in rows))}; "
          f"outcome {dict(Counter(r['_outcome'] for r in rows))}")
    fc = list(csv.DictReader(open(FC, encoding="utf-8-sig")))
    luot1 = {r["instance_id"] for r in fc if r["thi_nghiem"] == "Aplus2"}
    for r in rows:
        print(f"\n- {r['instance_id']}\n    bước: {r['buoc_hong']}\n    lỗi: {r['loi_chinh']}\n    dấu hiệu: "
              f"{'; '.join(r['_dau_hieu'])}\n    lượt 1 cũng trượt: {'có' if r['instance_id'] in luot1 else 'không'}"
              f"\n    nhãn đề xuất: {cu.get(r['instance_id'], {}).get('nhan_de_xuat') or '(chưa có)'}")
    pd = [r for r in rows if r["project"] == "python-docx"]
    ok = sum({"thuộc tính trên None", "test gán context.table"} <= set(r["_dau_hieu"]) for r in pd)
    print(f"\npython-docx: {ok}/{len(pd)} lượt vừa gán context.table vừa dừng ở lỗi thuộc tính trên None.")

    loi = []
    if set(cu) != {r["instance_id"] for r in rows}:
        loi.append("csv không có đúng 11 instance_id của dữ liệu")
    for r in rows:
        c = cu.get(r["instance_id"], {})
        loi += [f"{r['instance_id']}: cột {k} khác dữ liệu" for k in TRICH if c.get(k) != r[k]]
        if c.get("nhan_de_xuat") not in NHAN or c.get("nhan_chot") not in NHAN:
            loi.append(f"{r['instance_id']}: nhãn ngoài bộ mã")
    if loi:
        raise SystemExit("LỖI csv:\n  " + "\n  ".join(loi))
    print("csv khớp dữ liệu (11 dòng, 4 cột trích, nhãn thuộc bộ mã). "
          f"Đã có người duyệt: {sum(bool(c['duyet_boi'].strip()) for c in cu.values())}/{len(cu)}; "
          f"nhãn chốt khác đề xuất: {[i.split('/')[-1] for i, c in cu.items() if c['nhan_chot'] != c['nhan_de_xuat']]}.")

    # Số "nếu đưa vào RQ1": chỉ để người có quyền quyết định cân nhắc, không thay số trong báo cáo.
    moi = Counter(c["nhan_chot"] for c in cu.values())
    cu73, ap = Counter(r["nhan"] for r in fc), Counter(r["nhan"] for r in fc if r["nhanh"] == "A+")
    k0, n0, ka, na = cu73["goi_sai_api"], len(fc), ap["goi_sai_api"], sum(ap.values())
    k, n = moi["goi_sai_api"], len(cu)
    print(f"\nHiện nay:       RQ1 {tl(k0, n0)}; riêng A+ {ka}/{na}")
    print(f"Nếu đưa vào:    RQ1 {tl(k0 + k, n0 + n)}; riêng A+ {ka + k}/{na + n}; nhãn 11 lượt {dict(moi)}")
    if k < n:
        print(f"Nếu mọi lượt còn lại cũng thành goi_sai_api: RQ1 {tl(k0 + n, n0 + n)}; riêng A+ {ka + n}/{na + n}")
    ctx0 = sum("context.table" in r["giai_thich"] for r in fc)
    print(f"Nhóm context.table: {ctx0} hiện nay, +{ok} = {ctx0 + ok}")


if __name__ == "__main__":
    main()
