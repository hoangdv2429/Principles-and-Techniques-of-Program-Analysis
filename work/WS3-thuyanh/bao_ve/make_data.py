"""Số cho slide bảo vệ (BG-19). Tự đếm từ dữ liệu gốc, ghi data.json cho make_slides.js.

Chạy ở gốc repo: python work/WS3-thuyanh/bao_ve/make_data.py
Nguồn: work/WS3-thuyanh/ut_codes.csv, agreement.md, agreement_thong_nhat.csv; results/Aplus2r2/quota_events.tsv; results/{E1,E1r2}/runs/*-A-*, results/{Aplus2,Aplus2r2}/runs/*
(instances.jsonl); work/WS2-hien/fail_causes.csv. Cùng cách đếm với bao_cao/so_lieu_chuong.py.
"""
import csv
import glob
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def load(pattern):
    out = {}
    for f in sorted(glob.glob(str(ROOT / pattern))):
        for line in open(f, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                out[r["instance_id"]] = r
    if not out:
        raise SystemExit(f"DỪNG: không thấy {pattern}")
    return out


codes = list(csv.DictReader(open(HERE.parent / "ut_codes.csv", encoding="utf-8")))
lab = Counter(r["nhan"] for r in codes)
lech = sum(1 for r in codes if r["nhan"] == "khong_kiem_duoc" and "lệch đối tượng" in r["ly_do"])

A1 = load("results/E1/runs/E1-A-*/*/th/instances.jsonl")
A2 = load("results/E1r2/runs/E1r2-A-*/*/th/instances.jsonl")
P1 = load("results/Aplus2/runs/Aplus2-*/*/th/instances.jsonl")
P2 = load("results/Aplus2r2/runs/Aplus2r2-*/*/th/instances.jsonl")
ids = sorted(P1)
assert sorted(P2) == ids and all(i in A1 and i in A2 for i in ids)
kc = {k: sum(1 for i in ids if arm[i].get("kill_complete")) for k, arm in
      [("A1", A1), ("A2", A2), ("P1", P1), ("P2", P2)]}
ps = {k: sum(1 for i in ids if arm[i].get("passed")) for k, arm in
      [("A1", A1), ("A2", A2), ("P1", P1), ("P2", P2)]}
flip = lambda x, y: sum(1 for i in ids if bool(x[i].get("kill_complete")) != bool(y[i].get("kill_complete")))

fc = [r for r in csv.DictReader(open(ROOT / "work/WS2-hien/fail_causes.csv", encoding="utf-8-sig")) if r["nhanh"] == "A+"]

data = {
    "n_cases": len(codes),
    "labels": {k: lab.get(k, 0) for k in ["lap_examples", "khong_kiem_duoc", "ca_bien", "mau_thuan", "ca_loi"]},
    "lech_doi_tuong": lech,
    "n_inst": len(ids),
    "kc": kc,
    "pass": ps, "pass_avg_A": (ps["A1"] + ps["A2"]) / 2, "pass_avg_P": (ps["P1"] + ps["P2"]) / 2,
    "kc_avg_A": (kc["A1"] + kc["A2"]) / 2, "kc_avg_P": (kc["P1"] + kc["P2"]) / 2,
    "flip_A": flip(A1, A2), "flip_P": flip(P1, P2),
    "aplus_fail": len(fc), "aplus_fail_noi": sum(1 for r in fc if r["nhan"] == "goi_sai_api"),
    # 14 lượt đã phân loại = chạy thử A+ (Aplus) + A+ lượt 1 (Aplus2); lượt trượt của A+ lượt 2 chưa phân loại
    "aplus_fail_tach": dict(Counter(r["thi_nghiem"] for r in fc)),
    "aplus_fail_r2_chua_pl": sum(1 for i in ids if not P2[i].get("passed")),
}
assert not any(r["thi_nghiem"] == "Aplus2r2" for r in fc), "fail_causes.csv đã có A+ lượt 2: sửa lại lời slide"
# kappa gộp lấy từ agreement.md (sinh bởi agreement.py, đo trước thống nhất)
row = next(l for l in open(HERE.parent / "agreement.md", encoding="utf-8") if l.startswith("| Gộp |"))
c = [x.strip() for x in row.strip().strip("|").split("|")]
data["agree"] = f"{c[3]}/{c[2]}"
data["kappa"] = f"{float(c[6]):.2f}".replace(".", ",")
# số ca lệch trước và sau thống nhất (BG-16): agreement_thong_nhat.csv
tn = list(csv.DictReader(open(HERE.parent / "agreement_thong_nhat.csv", encoding="utf-8")))
data["lech_truoc"] = len(tn)
data["lech_sau"] = sum(1 for r in tn if r.get("hien_dong_y", "").strip().lower() not in ("co", "có"))
# số instance A+ lượt 2 bị chặn hạn mức rồi sinh lại (BG-18)
q = [r for r in csv.DictReader(open(ROOT / "results/Aplus2r2/quota_events.tsv", encoding="utf-8"), delimiter="\t") if r["kind"] == "quota"]
data["quota_inst"] = len({r["instance_id"] for r in q})
(HERE / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(data, ensure_ascii=False))
