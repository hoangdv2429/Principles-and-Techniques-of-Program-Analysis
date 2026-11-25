"""E1+: KC của A, A+, B theo feature (cộng 2 lượt mỗi nhánh), đặt cạnh nhãn đặc tả UT của Thuỳ Anh.

Chạy: python3 work/WS1-hoang/phan-tich-ca/aplus_theo_feature.py
"""
import collections
import csv
from common import ROOT, runs

A1, A2, P1, P2, B1, B2 = (runs(x) for x in ("A1", "A2", "A+1", "A+2", "B1", "B2"))
lab = collections.defaultdict(collections.Counter)
for r in csv.DictReader(open(ROOT + "/work/WS3-thuyanh/ut_codes.csv", encoding="utf-8-sig")):
    if r["thi_nghiem"] == "Aplus2":
        lab[r["feature"]][r["nhan"]] += 1
kc = lambda *rs: sum(int(bool(r["kill_complete"])) for r in rs)
ps = lambda *rs: sum(int(bool(r["passed"])) for r in rs)
byf = collections.defaultdict(lambda: collections.Counter())
for i in P1:
    f = i.split("/")[-1].split(".feature")[0]
    x = byf[f]
    x["n"] += 1
    x["kcA"] += kc(A1[i], A2[i]); x["kcP"] += kc(P1[i], P2[i]); x["kcB"] += kc(B1[i], B2[i])
    x["dPass"] += ps(P1[i], P2[i]) - ps(A1[i], A2[i])
print("| Feature | Instance | KC A (2 lượt) | KC A+ (2 lượt) | KC B (2 lượt) | Pass A+ − A | Nhãn đặc tả UT |")
print("|---|---|---|---|---|---|---|")
for f, x in sorted(byf.items(), key=lambda kv: kv[1]["kcP"] - kv[1]["kcA"]):
    print(f"| {f} | {x['n']} | {x['kcA']} | {x['kcP']} | {x['kcB']} | {x['dPass']:+d} | {dict(lab[f])} |")
