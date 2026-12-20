"""Số bổ sung cho slide phụ lục, tính lại từ dữ liệu đã lưu (không gọi model, không chạy benchmark).

Đây là phép tính độ nhạy chọn SAU KHI XEM SỐ (20/12/2026, theo góp ý soát slide). Phép chính của E1 vẫn là McNemar từng lượt.
- E1: hoán dấu theo cụm file feature (thống kê: tổng chênh B − A); Holm cho cả sáu phép định trước của ba giao thức.
- KC: số mutant tham chiếu mỗi instance, số cặp bị bỏ khi chấm, số instance bị loại.
- Lượt xác nhận: cỡ pool, số cụm, đường sửa; chi phí đọc từ model_cost_observed.csv.

  python3 -I -B thong_ke_them.py            # ghi thong_ke_them.json
  python3 -I -B thong_ke_them.py --check    # chỉ so với file đã ghi
"""
import csv
import json
import math
import random
import re
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SEED, LAN = 20261220, 100_000


def e1(thu_muc):
    d = {}
    for f in sorted((ROOT / "results" / thu_muc / "runs").glob("*/*/th/instances.jsonl")):
        nhanh = f.parts[-4].split("-")[1]
        for ln in f.read_text(encoding="utf-8").splitlines():
            r = json.loads(ln)
            d[nhanh, r["instance_id"]] = r
    return d


def mcnemar(ca, cb):
    n = ca + cb
    return min(1, 2 * sum(math.comb(n, k) for k in range(min(ca, cb) + 1)) / 2 ** n) if n else 1.0


def hoan_dau(tong):
    """Hai phía, lật dấu cả cụm; chính xác khi có tối đa 20 cụm khác 0 (cùng quy ước với giao thức lượt xác nhận)."""
    v = [abs(x) for x in tong if x]
    goc = abs(sum(tong))
    if len(v) <= 20:
        phan_bo = {0: 1}
        for x in v:
            moi = defaultdict(int)
            for s, c in phan_bo.items():
                moi[s + x] += c
                moi[s - x] += c
            phan_bo = moi
        return sum(c for s, c in phan_bo.items() if abs(s) >= goc) / 2 ** len(v), len(v), "chính xác"
    r = random.Random(SEED)
    hit = sum(abs(sum(x if r.random() < 0.5 else -x for x in v)) >= goc for _ in range(LAN))
    return (hit + 1) / (LAN + 1), len(v), f"{LAN} lần"


def tinh():
    ra = {"e1": [], "kc": {}}
    for k, thu_muc in ((1, "E1"), (2, "E1r2")):
        d = e1(thu_muc)
        ids = sorted(i for n, i in d if n == "A")
        assert len(ids) == 180 and all(("B", i) in d for i in ids)
        kq = (ROOT / "results" / thu_muc / "RESULTS.md").read_text(encoding="utf-8")
        for ten, lay, nhan in (("Pass", lambda r: bool(r["passed"]), "Pass@1"),
                               ("KC", lambda r: bool(r["passed"] and r["kill_complete"]), "KillComplete@1")):
            a, b = ([lay(d[n, i]) for i in ids] for n in "AB")
            cum = defaultdict(int)
            for i, x, y in zip(ids, a, b):
                cum[i.rsplit(":", 1)[0]] += y - x
            ca, cb = sum(x and not y for x, y in zip(a, b)), sum(y and not x for x, y in zip(a, b))
            p_cum, khac0, cach = hoan_dau(list(cum.values()))
            m = re.search(rf"^\| {nhan} \| (\d+)/180 .*? \| (\d+)/180 .*? \| \+([\d.]+)% \| \[([+-][\d.]+)%, ([+-][\d.]+)%\]", kq, re.M)
            assert (int(m[1]), int(m[2])) == (sum(a), sum(b)), (thu_muc, ten)
            ra["e1"].append(dict(luot=k, chi_so=ten, a=sum(a), b=sum(b), chi_a=ca, chi_b=cb, hieu=float(m[3]), ktc=[float(m[4]), float(m[5])],
                                 mcnemar=mcnemar(ca, cb), hoan_dau_cum=p_cum, cum=len(cum), cum_khac_0=khac0, cach=cach))
        if k == 1:
            g = {}
            for (_, i), r in d.items():
                g.setdefault(i, set()).add(r["n_gt_kills"])
            assert all(len(v) == 1 for v in g.values())
            for da in ("python-docx", "algorand-sdk", ""):
                v = [next(iter(s)) for i, s in g.items() if i.startswith(da)]
                ra["kc"][da or "gộp"] = dict(n=len(v), nho_nhat=min(v), trung_vi=st.median(v), lon_nhat=max(v))
        ra["kc"][f"luot{k}"] = dict(luot_cham=len(d), instance_bi_loai=sum(r["exclusion"] is not None for r in d.values()),
                                    cap_bi_bo=sum(r.get("n_dropped") or 0 for r in d.values()),
                                    truot_tinh_0=sum(not r["passed"] for r in d.values()))
    for k, thu_muc in ((1, "E1"), (2, "E1r2")):  # n = 180 tách thành: đạt KC, đạt nhưng sót mutant, trượt
        for n in "AB":
            r = {m["chi_so"]: m[n.lower()] for m in ra["e1"] if m["luot"] == k}
            ra.setdefault("phan_bo", []).append(dict(cot=f"Lượt {k} · {n}", dat_kc=r["KC"], dat_sot=r["Pass"] - r["KC"], truot=180 - r["Pass"]))
    m = re.search(r"^\| algorand-sdk \| (\d+) \(\d+%\) \| (\d+) \(", (ROOT / "work/WS7-duy/bao_cao/rq3_so.md").read_text(encoding="utf-8"), re.M)
    ra["mutant_song_algorand"] = [int(m[1]), int(m[1]) + int(m[2])]

    # Holm trên cả sáu phép định trước của ba giao thức: E1 (4), kịch bản là chuẩn (1), lượt xác nhận (1)
    y1 = re.search(r"hai phía\): ([\d.]+)", (ROOT / "work/WS1-hoang/y1-mo-rong/ket_qua.txt").read_text(encoding="utf-8"))
    h1 = json.loads((ROOT / "work/WS1-hoang/hinh1/hinh1.json").read_text(encoding="utf-8"))["b"]
    sau = [(r["mcnemar"], f"e1 lượt {r['luot']} {r['chi_so']}") for r in ra["e1"]] + [(float(y1[1]), "kịch bản là chuẩn"), (h1["p"], "xác nhận")]
    lon, ra["holm_6"] = 0.0, {}
    for j, (p, ten) in enumerate(sorted(sau)):
        lon = max(lon, min(1, (len(sau) - j) * p))
        ra["holm_6"][ten] = lon

    def so(x, n=3):
        return f"{x:.{n}f}".replace(".", ",").replace("-", "−")

    def pp(x):
        return "< 0,001" if x < 0.001 else so(x)
    ra["hien"] = {}  # chuỗi in lên slide
    for r in ra["e1"]:
        a, b = (("+" if v > 0 else "") + so(v, 1) for v in r["ktc"])
        ra["hien"][f"{r['chi_so']}{r['luot']}"] = dict(
            hieu=f"+{so(r['hieu'], 1)}", ktc=f"[{a}; {b}]", lech=f"{r['chi_a']} / {r['chi_b']}", p=pp(r["mcnemar"]),
            holm=pp(ra["holm_6"][f"e1 lượt {r['luot']} {r['chi_so']}"]), cum=pp(r["hoan_dau_cum"]), cum_khac_0=str(r["cum_khac_0"]))
    ra["hien"]["y1"] = dict(holm=pp(ra["holm_6"]["kịch bản là chuẩn"]))
    ra["hien"]["xn"] = dict(holm=pp(ra["holm_6"]["xác nhận"]))

    xn = ROOT / "work/WS6-viet/xac_nhan"
    pool = [len(json.loads(x)["mutant_ids"]) for x in (xn / "effective_pools.jsonl").read_text(encoding="utf-8").splitlines()]
    cham = [json.loads(x) for f in (ROOT / "work/WS1-hoang/bg09-may-chinh/runs").glob("**/instances.jsonl")
            for x in f.read_text(encoding="utf-8").splitlines()]
    ra["xac_nhan"] = dict(pool_chon=len(pool), pool_nho_nhat=min(pool), pool_trung_vi=st.median(pool), pool_lon_nhat=max(pool), luot_cham=len(cham),
                          instance_bi_loai=sum(r["exclusion"] is not None for r in cham), cap_bi_bo=sum(r.get("n_dropped") or 0 for r in cham))
    cp = defaultdict(lambda: [0, 0, 0, 0.0])
    with open(xn / "model_cost_observed.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for k in (f"{r['arm']} {r['stage']}", r["arm"]):
                o = cp[k]
                o[0] += int(r["sessions"]); o[1] += int(r["missing_token_sessions"]); o[2] += int(r["total_tokens"]); o[3] += float(r["session_seconds"])
    ra["chi_phi"] = {k: dict(phien=a, thieu_token=b, token=c, trieu=so(c / 1e6, 2), phut=so(d / 60, 1)) for k, (a, b, c, d) in sorted(cp.items())}
    ra["chi_phi"]["hai lần sinh, triệu token"] = so((cp["control initial"][2] + cp["gates initial"][2]) / 1e6, 2)
    ra["chi_phi"]["tăng token tối thiểu, %"] = round(100 * (cp["gates"][2] / cp["control"][2] - 1))
    return ra


if __name__ == "__main__":
    s = json.dumps(tinh(), ensure_ascii=False, indent=1) + "\n"
    f = HERE / "thong_ke_them.json"
    if "--check" in sys.argv:
        ok = f.read_text(encoding="utf-8") == s
        print("thong_ke_them.json khớp dữ liệu" if ok else "LỆCH: chạy lại thong_ke_them.py")
        sys.exit(not ok)
    f.write_text(s, encoding="utf-8")
    print(s, end="")
