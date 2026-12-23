#!/usr/bin/env python3
"""Góp ý lần 3, mục 4: p = 0,0156 của lượt xác nhận (BG-09) là p nhỏ nhất phép hoán dấu cho được.

Tự tính từ dữ liệu gốc, không gọi analyze_final.py:
  - mẫu: work/WS6-viet/xac_nhan/heldout.ids, effective_pools.jsonl, mutant_sample.json;
    hai instance loại đối xứng (quyết định 10/12) như ket_qua.md mục 1;
  - kết quả chấm: work/WS1-hoang/bg09-may-chinh/runs/BG09-*-{control,gates}-final-*/
    instances.jsonl và mutation.jsonl (receipt full của máy chính).
KC_ngoài của một instance = test pass trên code đúng và diệt mọi mutant trong pool trừ 10 mutant mẫu.
Cụm = file feature. Phép hoán dấu chính xác, hai phía, trên các cụm có tổng chênh khác 0.

  python3 -I -B work/WS4-hao/gop_y_lan3/R2/p_min.py
"""
import itertools
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
XN = ROOT / "work/WS6-viet/xac_nhan"
RUNS = ROOT / "work/WS1-hoang/bg09-may-chinh/runs"
LOAI = {"algorand-sdk/features/unit/v2algodclient_responses.feature:55",
        "algorand-sdk/features/unit/v2algodclient_responses.feature:95"}


def dong(p):
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]


def main():
    ids = [i for i in (XN / "heldout.ids").read_text(encoding="utf-8").split() if i not in LOAI]
    pool = {r["instance_id"]: set(r["mutant_ids"]) for r in dong(XN / "effective_pools.jsonl")}
    mau = {r["instance_id"]: set(r["mutant_ids"])
           for r in json.loads((XN / "mutant_sample.json").read_text(encoding="utf-8"))["rows"]}
    kc = defaultdict(dict)
    for nhanh in ("control", "gates"):
        for run in sorted(RUNS.glob(f"BG09-*-{nhanh}-final-*")):
            kq = defaultdict(dict)
            for m in dong(run / "mutation.jsonl"):
                kq[m["instance_id"]][m["mutant_id"]] = m["outcome"]
            for r in dong(run / "instances.jsonl"):
                i = r["instance_id"]
                if i not in ids:
                    continue
                assert nhanh not in kc[i], i
                ngoai = pool[i] - mau[i]
                kc[i][nhanh] = bool(r["passed"]) and all(kq[i].get(m) == "failed" for m in ngoai)
    assert set(kc) == set(ids) and len(ids) == 38 and all(len(v) == 2 for v in kc.values())

    cum = defaultdict(int)
    for i in ids:
        cum[i.rsplit(":", 1)[0]] += int(kc[i]["gates"]) - int(kc[i]["control"])
    khac0 = [v for v in cum.values() if v]
    k = len(khac0)
    quan_sat = abs(sum(khac0))
    dem = sum(abs(sum(s * v for s, v in zip(dau, khac0))) >= quan_sat
              for dau in itertools.product((-1, 1), repeat=k))
    p = Fraction(dem, 2 ** k)
    p_min = Fraction(2, 2 ** k)   # hai phía: chỉ cấu hình quan sát và cấu hình đảo hết dấu đạt |tổng| lớn nhất

    print(f"Số cặp: {len(ids)}; KC_ngoài control {sum(v['control'] for v in kc.values())}/38, "
          f"gates {sum(v['gates'] for v in kc.values())}/38")
    print(f"Số cụm feature: {len(cum)}; cụm có tổng chênh khác 0: {k}; tổng chênh từng cụm: {sorted(khac0)}")
    print(f"Mọi cụm khác 0 cùng dấu: {'có' if all(v > 0 for v in khac0) or all(v < 0 for v in khac0) else 'không'}")
    print(f"p nhỏ nhất có thể với {k} cụm (hai phía) = 2/2^{k} = 2/{2 ** k} = {float(p_min):.6f}")
    print(f"p tính được = {dem}/{2 ** k} = {float(p):.6f}; bằng p nhỏ nhất: {'có' if p == p_min else 'không'}")
    print("p báo cáo (work/WS6-viet/xac_nhan/ket_qua.md mục 2) = 2/128 = 0,015625")


if __name__ == "__main__":
    main()
