#!/usr/bin/env python3
"""Việc 5: nối nhãn ca UT (ut_codes.csv) với kết quả A+ từng instance.

Chạy từ thư mục gốc repo:
    python3 work/WS3-thuyanh/ut_vs_aplus.py
Ghi ra work/WS3-thuyanh/ut_vs_aplus.md.

Câu hỏi (TASK.md, Việc 5): instance được đưa nhiều ca biên, ca lỗi thì A+ có hơn A không?

Đầu vào (chỉ đọc):
- Ca UT đưa cho từng instance: các dòng "- TC-UT-NNNN:" trong fact cuối của mỗi task A+
  (results/Aplus/pilot.Aplus.tasks.jsonl, results/Aplus2/Aplus.tasks.jsonl).
- Nhãn: work/WS3-thuyanh/ut_codes.csv. Khoá nối: thi_nghiem + feature (tên file .feature) + test_id.
- Kết quả: instances.jsonl của
    A lượt 1  results/E1/runs/E1-A-*/        A lượt 2  results/E1r2/runs/E1r2-A-*/
    A+ pilot  results/Aplus/runs/Aplus-pilot-*/   (1 lượt)
    A+ mẫu vừa lượt 1  results/Aplus2/runs/Aplus2-*/   lượt 2  results/Aplus2r2/runs/Aplus2r2-*/
Không mở results/E2/.

Chỉ mô tả: đếm và trung bình, không kiểm định (nhóm có ca biên chỉ có vài instance).
Điểm một nhánh trên một instance = trung bình các lượt của nhánh đó (0, 0.5 hoặc 1 khi có 2 lượt).
"""
import csv
import glob
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RES = ROOT / "results"
LABELS = ["khong_kiem_duoc", "mau_thuan", "ca_loi", "ca_bien", "lap_examples"]
SHORT = {"khong_kiem_duoc": "kkd", "mau_thuan": "mt", "ca_loi": "lỗi", "ca_bien": "biên", "lap_examples": "lặp"}

# Nhóm instance theo ca UT được đưa, xét theo thứ tự này.
GROUPS = [
    ("co_ca_moi", "Có ít nhất 1 ca biên hoặc ca lỗi"),
    ("co_mau_thuan", "Có ca mâu thuẫn (không có ca mới)"),
    ("chi_khong_kiem_duoc", "Mọi ca đều không kiểm được"),
    ("lap_va_khong_kiem_duoc", "Có cả ca lặp và ca không kiểm được"),
    ("chi_lap_examples", "Mọi ca đều chỉ lặp Examples"),
]


def group_of(c):
    if c["ca_bien"] + c["ca_loi"] > 0:
        return "co_ca_moi"
    if c["mau_thuan"] > 0:
        return "co_mau_thuan"
    n = sum(c.values())
    if c["khong_kiem_duoc"] == n:
        return "chi_khong_kiem_duoc"
    if c["khong_kiem_duoc"] > 0:
        return "lap_va_khong_kiem_duoc"
    return "chi_lap_examples"


def runs(pattern):
    out = {}
    for f in glob.glob(str(RES / pattern / "*/th/instances.jsonl")):
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            out[r["instance_id"]] = r
    return out


def tasks(path, exp):
    out = []
    for line in open(path, encoding="utf-8"):
        r = json.loads(line)
        iid = r["instance_id"]
        feat = iid.split("/")[-1].split(".feature")[0]
        ids = re.findall(r"^- (TC-UT-\d{4}):", r["environment"]["facts"][-1], re.M)
        assert ids, f"không thấy ca UT nào trong task {iid}"
        out.append((exp, iid, feat, ids))
    return out


def mean(xs):
    return sum(xs) / len(xs) if xs else float("nan")


def score(rs, fld):
    return mean([1.0 if r[fld] else 0.0 for r in rs])


def st(r):
    return "KC" if r["kill_complete"] else ("pass" if r["passed"] else "fail")


def main():
    codes = list(csv.DictReader(open(HERE / "ut_codes.csv", encoding="utf-8")))
    lab = {(c["thi_nghiem"], c["feature"], c["test_id"]): c["nhan"] for c in codes}
    unrev = sum(1 for c in codes if not c["duyet_boi"].strip())

    A1, A2 = runs("E1/runs/E1-A-*"), runs("E1r2/runs/E1r2-A-*")
    AP = {"Aplus": [runs("Aplus/runs/Aplus-pilot-*")],
          "Aplus2": [runs("Aplus2/runs/Aplus2-*"), runs("Aplus2r2/runs/Aplus2r2-*")]}
    T = (tasks(RES / "Aplus/pilot.Aplus.tasks.jsonl", "Aplus")
         + tasks(RES / "Aplus2/Aplus.tasks.jsonl", "Aplus2"))

    rows = []
    for exp, iid, feat, ids in T:
        miss = [i for i in ids if (exp, feat, i) not in lab]
        assert not miss, f"{iid}: ca UT chưa mã hoá {miss}"
        c = Counter({l: 0 for l in LABELS})
        c.update(lab[(exp, feat, i)] for i in ids)
        a = [A1[iid], A2[iid]]
        ap = [run[iid] for run in AP[exp]]
        rows.append(dict(exp=exp, iid=iid, feat=feat, ids=ids, c=c, g=group_of(c), a=a, ap=ap))

    used = {(r["exp"], r["feat"], i) for r in rows for i in r["ids"]}
    used_lab = Counter(lab[k] for k in used)
    name = {"Aplus": "Pilot", "Aplus2": "A+ mẫu vừa"}

    md = ["# Việc 5 · Nhãn ca UT so với kết quả A+", "",
          "Sinh bởi `ut_vs_aplus.py`. Không sửa tay.", "",
          "Câu hỏi: instance được đưa nhiều ca biên, ca lỗi thì A+ có hơn A không?", "",
          "## Cách nối", "",
          "- Mỗi task A+ có một fact cuối liệt kê các ca UT đưa cho instance đó (`- TC-UT-NNNN:`). "
          "Khoá nối với `ut_codes.csv` là thí nghiệm + feature (tên file `.feature`) + `test_id`.",
          f"- {len(rows)} instance: {sum(r['exp'] == 'Aplus' for r in rows)} pilot (A+ 1 lượt) và "
          f"{sum(r['exp'] == 'Aplus2' for r in rows)} A+ mẫu vừa (A+ 2 lượt: `Aplus2`, `Aplus2r2`). "
          "A có 2 lượt (`E1`, `E1r2`) trên mọi instance.",
          "- Điểm của một nhánh trên một instance là trung bình các lượt của nhánh đó. "
          "KC = KillComplete, Pass = test chạy đạt trên code đúng.",
          f"- Nhãn: {len(codes)} ca trong `ut_codes.csv`, chưa duyệt {unrev}. "
          f"Có {len(used)} ca được đưa cho ít nhất một instance; số còn lại thuộc scenario không được chọn vào mẫu.",
          "- Chỉ mô tả: đếm và trung bình, không kiểm định.",
          "- Loại bằng chứng: **quan sát mô tả, sau khi xem số**. Phép nối không có giao thức viết trước; "
          "cách chia nhóm instance do Thuỳ Anh chốt ngày 02/12 sau khi đã xem bảng. Không dùng làm bằng chứng nhân quả.", "",
          "## Ca UT được đưa cho instance, theo nhãn", "",
          "| Nhãn | Số ca được đưa | Số ca đã mã hoá |", "|---|---|---|"]
    allc = Counter(c["nhan"] for c in codes)
    for l in LABELS:
        md.append(f"| `{l}` | {used_lab[l]} | {allc[l]} |")
    md.append(f"| **Tổng** | **{len(used)}** | **{len(codes)}** |")

    def table(sub, title):
        out = ["", f"## {title}", "",
               "| Nhóm instance | Số instance | KC A | KC A+ | A+ − A (KC) | Pass A | Pass A+ | A+ − A (Pass) | KC: A+ hơn / bằng / kém |",
               "|---|---|---|---|---|---|---|---|---|"]
        for g, gname in GROUPS + [("_all", "**Tất cả**")]:
            rs = sub if g == "_all" else [r for r in sub if r["g"] == g]
            if not rs:
                continue
            ka, kp = mean([score(r["a"], "kill_complete") for r in rs]), mean([score(r["ap"], "kill_complete") for r in rs])
            pa, pp = mean([score(r["a"], "passed") for r in rs]), mean([score(r["ap"], "passed") for r in rs])
            d = [score(r["ap"], "kill_complete") - score(r["a"], "kill_complete") for r in rs]
            hb = f"{sum(x > 0 for x in d)} / {sum(x == 0 for x in d)} / {sum(x < 0 for x in d)}"
            out.append(f"| {gname} | {len(rs)} | {ka:.0%} | {kp:.0%} | {kp - ka:+.0%} | {pa:.0%} | {pp:.0%} | {pp - pa:+.0%} | {hb} |")
        return out

    # Tóm tắt: chỉ nêu số đếm, không diễn giải nguyên nhân.
    new = sorted((r for r in rows if r["g"] == "co_ca_moi"), key=lambda r: (r["exp"], r["iid"]))
    dk = lambda r: score(r["ap"], "kill_complete") - score(r["a"], "kill_complete")
    md += ["", "## Tóm tắt số", "",
           f"- {len(new)}/{len(rows)} instance được đưa ít nhất 1 ca biên hoặc ca lỗi: "
           + (", ".join(f"{r['iid'].split('/features/')[-1]} ({name[r['exp']]})" for r in new) or "không có") + ".",
           f"- Số instance được đưa ca lỗi: {sum(r['c']['ca_loi'] > 0 for r in rows)}; "
           f"ca mâu thuẫn: {sum(r['c']['mau_thuan'] > 0 for r in rows)}.",
           f"- Ở các instance có ca biên, KC của A+ so với A: hơn {sum(dk(r) > 0 for r in new)}, "
           f"bằng {sum(dk(r) == 0 for r in new)}, kém {sum(dk(r) < 0 for r in new)}.",
           "- Nhóm nhỏ nên các bảng dưới chỉ để mô tả, không đủ để kết luận về tác động của ca biên."]

    md += table([r for r in rows if r["exp"] == "Aplus2"], "A+ mẫu vừa (45 instance, mỗi nhánh 2 lượt)")
    md += table([r for r in rows if r["exp"] == "Aplus"], "Pilot (13 instance, A+ 1 lượt)")
    md += table(rows, "Gộp pilot và A+ mẫu vừa")

    md += ["", "## Từng instance", "",
           "Cột ca UT: số ca được đưa theo nhãn. Kết quả từng lượt: KC, pass hoặc fail.", "",
           "| Thí nghiệm | Instance | Nhóm | Ca UT | A lượt 1 / 2 | A+ lượt 1 / 2 |", "|---|---|---|---|---|---|"]
    gorder = {g: i for i, (g, _) in enumerate(GROUPS)}
    for r in sorted(rows, key=lambda r: (gorder[r["g"]], r["exp"], r["iid"])):
        cc = ", ".join(f"{SHORT[l]} {r['c'][l]}" for l in LABELS if r["c"][l])
        md.append(f"| {name[r['exp']]} | {r['iid'].split('/features/')[-1]} | `{r['g']}` | {cc} | "
                  f"{' / '.join(st(x) for x in r['a'])} | {' / '.join(st(x) for x in r['ap'])} |")

    (HERE / "ut_vs_aplus.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    gc = Counter(r["g"] for r in rows)
    print(f"{len(rows)} instance; nhóm: {dict(gc)}; ca được đưa {len(used)}: {dict(used_lab)}")


if __name__ == "__main__":
    main()
