"""Cổng 1 (đặc tả), một dạng: bỏ ca UT `khong_kiem_duoc` trước khi đưa cho agent. Quan sát sau khi xem số (ut_vs_aplus.md).

  python3 -B work/WS1-hoang/quan_sat/cong1.py     (chạy từ gốc repo)

Ở mọi instance A+ có ca khong_kiem_duoc, mọi ca được đưa đều là khong_kiem_duoc, nên lọc xong fact đặc tả UT trống
và task A+ trở về đúng task A (task A+ = task A + 1 fact, DECISIONS.md 20/11). Vì vậy kết quả sau cổng = kết quả A
đã có (E1-A, E1r2-A) của chính instance đó; không sinh lại. Script kiểm điều kiện "mọi ca đều khong_kiem_duoc" và dừng nếu sai.
"""
import csv, glob, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent


def runs(root, prefix):
    out = {}
    for f in glob.glob(str(ROOT / f"results/{root}/runs/{prefix}*/*/th/instances.jsonl")):
        for l in open(f):
            r = json.loads(l); out[r["instance_id"]] = (r.get("outcome") == "pass", bool(r.get("kill_complete")))
    return out


ut = {(r["feature"], r["test_id"]): r for r in csv.DictReader(open(ROOT / "work/WS3-thuyanh/ut_codes.csv", encoding="utf-8-sig"))
      if r["thi_nghiem"] == "Aplus2"}
A = [runs("E1", "E1-A-"), runs("E1r2", "E1r2-A-")]
P = [runs("Aplus2", "Aplus2-"), runs("Aplus2r2", "Aplus2r2-")]
av = lambda rs, iid, j: sum(x[iid][j] for x in rs) / len(rs)
loc, chua_duyet, allid = [], 0, []
for l in open(ROOT / "results/Aplus2/Aplus.tasks.jsonl"):
    t = json.loads(l); iid = t["instance_id"]; allid.append(iid)
    feat = Path(iid.rsplit(":", 1)[0]).stem
    ids = sorted(set(re.findall(r"TC-UT-\d{4}", json.dumps(t["environment"]))))
    k = [i for i in ids if ut[(feat, i)]["nhan"] == "khong_kiem_duoc"]
    if k:
        if len(k) != len(ids):
            raise SystemExit(f"{iid}: không phải mọi ca đều khong_kiem_duoc, cần sinh lại")
        loc.append(iid); chua_duyet += sum(not ut[(feat, i)]["duyet_boi"].strip() for i in k)
S = lambda src, ids, j: sum(av(src, i, j) for i in ids)
n = len(allid)
L = ["# Cổng 1 (đặc tả): bỏ ca UT `khong_kiem_duoc`", "",
     "Sinh bởi `cong1.py`. Quan sát sau khi xem số; không sinh lại vì task sau cổng trùng task A. A, A+ mỗi bên 2 lượt, trung bình theo instance.", "",
     f"- Instance bị cổng chặn toàn bộ đặc tả UT: {len(loc)}/{n} (nhãn chưa được Thuỳ Anh duyệt trong số này: {chua_duyet} ca).", "",
     "| Phạm vi | Pass A | Pass A+ | Pass A+ sau cổng 1 | KC A | KC A+ | KC A+ sau cổng 1 |", "|---|---|---|---|---|---|---|"]
for name, ids in ((f"{len(loc)} instance bị chặn", loc), (f"Cả {n} instance A+", allid)):
    m = len(ids)
    after = lambda j: (sum(av(A, i, j) for i in ids if i in loc) + sum(av(P, i, j) for i in ids if i not in loc)) / m
    L.append(f"| {name} | {S(A, ids, 0) / m:.1%} | {S(P, ids, 0) / m:.1%} | {after(0):.1%} | {S(A, ids, 1) / m:.1%} | {S(P, ids, 1) / m:.1%} | {after(1):.1%} |")
L += ["", "Đọc: ở các instance bị chặn, cổng đưa A+ về đúng mức A (tránh thiệt hại do đặc tả kiểm sai đối tượng, không thêm thông tin). "
      "Trên cả 45 instance, A+ sau cổng nhỉnh hơn A; phần nhỉnh đó đến từ các instance không bị chặn, n nhỏ, không kiểm định. "
      "Nhóm bị chặn được chọn sau khi đã thấy A+ kém ở đó, nên con số là ước lượng lạc quan."]
(HERE / "cong1.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
