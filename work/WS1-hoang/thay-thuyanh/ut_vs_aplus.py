"""Việc 5 của Thuỳ Anh (Hoàng làm thay 02/12/2026, DECISIONS.md): nối nhãn ca UT với kết quả A+ so với A.

  python3 -B work/WS1-hoang/thay-thuyanh/ut_vs_aplus.py     (chạy từ gốc repo)

Câu hỏi (TASK WS3 Việc 5): instance được đưa nhiều ca biên, ca lỗi thì A+ có hơn A không?
- Ca UT đưa cho từng instance: mã TC-UT-xxxx trong fact đặc tả UT của task A+ (results/Aplus2/Aplus.tasks.jsonl).
- Nhãn: work/WS3-thuyanh/ut_codes.csv, dòng Aplus2 (khoá feature + test_id). Dòng chưa duyệt vẫn dùng, có đếm riêng.
- Kết quả: A = E1-A, E1r2-A (2 lượt); A+ = Aplus2, Aplus2r2 (2 lượt). Mỗi instance lấy trung bình 2 lượt của Pass và
  KillComplete (kill_complete), hiệu = A+ − A.
Chỉ mô tả, không kiểm định (45 instance, rất ít ca mới). Ghi ut_vs_aplus.md.
"""
import csv, glob, json, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
MOI = {"ca_bien", "ca_loi"}


def runs(root, prefix):
    out = {}
    for f in glob.glob(str(ROOT / f"results/{root}/runs/{prefix}*/*/th/instances.jsonl")):
        for l in open(f):
            r = json.loads(l)
            out[r["instance_id"]] = (r.get("outcome") == "pass", bool(r.get("kill_complete")))
    return out


lab = {(r["feature"], r["test_id"]): r for r in csv.DictReader(open(ROOT / "work/WS3-thuyanh/ut_codes.csv", encoding="utf-8-sig"))
       if r["thi_nghiem"] == "Aplus2"}
A = [runs("E1", "E1-A-"), runs("E1r2", "E1r2-A-")]
P = [runs("Aplus2", "Aplus2-"), runs("Aplus2r2", "Aplus2r2-")]
rows, unrev = [], set()
for l in open(ROOT / "results/Aplus2/Aplus.tasks.jsonl"):
    t = json.loads(l)
    iid = t["instance_id"]
    feat = Path(iid.rsplit(":", 1)[0]).stem
    ids = sorted(set(re.findall(r"TC-UT-\d{4}", json.dumps(t["environment"]))))
    c = Counter()
    for i in ids:
        r = lab.get((feat, i))
        if r is None:
            raise SystemExit(f"thiếu nhãn {feat} {i}")
        c[r["nhan"]] += 1
        if not r["duyet_boi"].strip():
            unrev.add((feat, i))
    av = lambda runs_, j: sum(x[iid][j] for x in runs_) / len(runs_)
    rows.append(dict(iid=iid, feat=feat, n=len(ids), moi=sum(c[k] for k in MOI), kkd=c["khong_kiem_duoc"],
                     mt=c["mau_thuan"], dp=av(P, 0) - av(A, 0), dk=av(P, 1) - av(A, 1),
                     a=(av(A, 0), av(A, 1)), p=(av(P, 0), av(P, 1))))


def nhom(name, rs):
    if not rs:
        return f"| {name} | 0 | | | | | |"
    n = len(rs); m = lambda k: sum(r[k] for r in rs) / n
    pa = sum(r["a"][0] for r in rs) / n; pp = sum(r["p"][0] for r in rs) / n
    ka = sum(r["a"][1] for r in rs) / n; kp = sum(r["p"][1] for r in rs) / n
    return (f"| {name} | {n} | {pa:.0%} → {pp:.0%} | {100 * m('dp'):+.1f} | {ka:.0%} → {kp:.0%} | {100 * m('dk'):+.1f} | "
            f"{sum(r['dk'] > 0 for r in rs)}/{sum(r['dk'] < 0 for r in rs)} |")


H = "| Nhóm instance | n | Pass A → A+ | Hiệu Pass (điểm %) | KC A → A+ | Hiệu KC (điểm %) | KC: A+ hơn / kém (số instance) |\n|---|---|---|---|---|---|---|"
md = ["# Nhãn ca UT so với kết quả A+ (Việc 5)", "",
      "Sinh bởi `ut_vs_aplus.py`. Hoàng làm thay Việc 5 của Thuỳ Anh ngày 02/12/2026; AI máy chính viết script. Chỉ mô tả, không kiểm định.",
      "A, A+ mỗi bên 2 lượt, lấy trung bình theo instance. Ca mới = `ca_bien` hoặc `ca_loi`.", "",
      f"- 45 instance, {sum(r['n'] for r in rows)} lượt đưa ca UT (một ca có thể đưa cho nhiều instance cùng feature).",
      f"- Instance có ít nhất 1 ca mới: {sum(r['moi'] > 0 for r in rows)}/45; có ít nhất 1 ca `khong_kiem_duoc`: {sum(r['kkd'] > 0 for r in rows)}/45; có ca `mau_thuan`: {sum(r['mt'] > 0 for r in rows)}/45.",
      f"- Ca UT dùng ở đây mà Thuỳ Anh chưa duyệt: {len(unrev)}.", "", "## Theo có hay không ca mới", "", H,
      nhom("Có ≥1 ca mới", [r for r in rows if r["moi"] > 0]),
      nhom("Không có ca mới", [r for r in rows if r["moi"] == 0]),
      nhom("Tất cả", rows), "", "## Theo có hay không ca `khong_kiem_duoc`", "", H,
      nhom("Có ≥1 ca khong_kiem_duoc", [r for r in rows if r["kkd"] > 0]),
      nhom("Không có", [r for r in rows if r["kkd"] == 0]), "",
      "## Từng instance có ca mới", "", "| instance | số ca UT | ca mới | khong_kiem_duoc | Pass A → A+ | KC A → A+ |", "|---|---|---|---|---|---|"]
md += [f"| `{r['iid']}` | {r['n']} | {r['moi']} | {r['kkd']} | {r['a'][0]:.1f} → {r['p'][0]:.1f} | {r['a'][1]:.1f} → {r['p'][1]:.1f} |"
       for r in rows if r["moi"] > 0]
md += ["", "## Từng instance có ca khong_kiem_duoc", "", "| instance | số ca UT | khong_kiem_duoc | Pass A → A+ | KC A → A+ |", "|---|---|---|---|---|"]
md += [f"| `{r['iid']}` | {r['n']} | {r['kkd']} | {r['a'][0]:.1f} → {r['p'][0]:.1f} | {r['a'][1]:.1f} → {r['p'][1]:.1f} |"
       for r in rows if r["kkd"] > 0]
md += ["", "Đọc: nhóm có ca mới quá nhỏ (4 instance, 2 feature) và đã đạt 100% ở A, nên không trả lời được câu hỏi. "
       "Nhóm có ca `khong_kiem_duoc` (7 instance) là quan sát sau khi xem số, n nhỏ, chỉ nêu như gợi ý: đặc tả UT kiểm sai đối tượng có thể kéo A+ xuống."]
(HERE / "ut_vs_aplus.md").write_text("\n".join(md) + "\n")
print("\n".join(md))
