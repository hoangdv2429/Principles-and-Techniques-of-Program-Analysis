#!/usr/bin/env python3
"""Tách 415 ca UT đã mã hoá theo 5 nhãn.

Chạy từ thư mục gốc repo:
    python3 work/WS3-thuyanh/tach_theo_nhan.py
Đọc ut_codes.csv (nhãn, lý do) và đặc tả UT trong results/<thí nghiệm>/masterba/ (input, expected).
Ghi ra:
    work/WS3-thuyanh/ut_theo_nhan.md   mỗi nhãn một mục, theo thứ tự hỏi trong codebook
    work/WS3-thuyanh/ut_theo_nhan.csv  cùng nội dung, sắp theo nhãn
Không sửa ut_codes.csv. Có nhãn, nên không gửi cho người mã hoá lại.
"""
import csv
import glob
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

LABELS = [
    ("khong_kiem_duoc", "Không kiểm được (kể cả kiểm lệch đối tượng)"),
    ("mau_thuan", "Kỳ vọng ngược với kịch bản gốc"),
    ("ca_loi", "Thêm đầu vào sai, mong báo lỗi, mà kịch bản gốc chưa có"),
    ("ca_bien", "Thêm đầu vào đúng nhưng mới, mà kịch bản gốc chưa có"),
    ("lap_examples", "Chỉ chép lại Examples"),
]
EXPS = [("Aplus", "Pilot"), ("Aplus2", "A+ mẫu vừa")]


def esc(s):
    return s.replace("|", "\\|").replace("\n", " ")


def load_items():
    items = {}
    for exp, _ in EXPS:
        for p in glob.glob(str(ROOT / f"results/{exp}/masterba/*/json/test_ut/DOC-TEST_UT-*.json")):
            feat = Path(p).parts[-4]
            for it in json.load(open(p, encoding="utf-8"))["content"]["items"]:
                items[(exp, feat, it["test_id"])] = it
    return items


def main():
    items = load_items()
    codes = list(csv.DictReader(open(HERE / "ut_codes.csv", encoding="utf-8")))
    order = {l: i for i, (l, _) in enumerate(LABELS)}
    exp_name = dict(EXPS)
    unknown = {c["nhan"] for c in codes} - set(order)
    assert not unknown, f"nhãn lạ: {unknown}"

    rows = []
    for c in codes:
        it = items[(c["thi_nghiem"], c["feature"], c["test_id"])]  # dừng nếu thiếu đặc tả
        rows.append({**c, "input": it.get("input", ""), "expected": it.get("expected", "")})
    rows.sort(key=lambda r: (order[r["nhan"]], r["thi_nghiem"], r["feature"], r["test_id"]))

    cnt = Counter((r["thi_nghiem"], r["nhan"]) for r in rows)
    rev = sum(1 for r in rows if r["duyet_boi"].strip())

    out = [
        "# Ca UT theo 5 nhãn",
        "",
        f"Sinh bởi `tach_theo_nhan.py` từ `ut_codes.csv` và đặc tả UT trong `results/<thí nghiệm>/masterba/`. "
        f"Đã duyệt {rev}/{len(rows)}. File có nhãn: không gửi cho người mã hoá lại.",
        "",
        "| Thứ tự hỏi | Nhãn | Nghĩa | " + " | ".join(n for _, n in EXPS) + " | Tổng |",
        "|---|---|---|" + "---|" * len(EXPS) + "---|",
    ]
    for i, (l, m) in enumerate(LABELS, 1):
        per = [cnt[(e, l)] for e, _ in EXPS]
        out.append(f"| {i} | [`{l}`](#{l}) | {m} | " + " | ".join(map(str, per)) + f" | {sum(per)} |")
    tot = [sum(cnt[(e, l)] for l, _ in LABELS) for e, _ in EXPS]
    out.append("| | **Tổng** | | " + " | ".join(f"**{t}**" for t in tot) + f" | **{sum(tot)}** |")

    for l, m in LABELS:
        sel = [r for r in rows if r["nhan"] == l]
        out += ["", f"## {l}", "", f"{m}. {len(sel)} ca.", ""]
        if not sel:
            out.append(f"Chưa có ca nào mang nhãn này trong {len(rows)} ca.")
            continue
        out += ["| Thí nghiệm | Feature | Test ID | Input | Expected | Lý do |", "|---|---|---|---|---|---|"]
        for r in sel:
            out.append(f"| {exp_name[r['thi_nghiem']]} | {r['feature']} | {r['test_id']} | "
                       f"{esc(r['input'])} | {esc(r['expected'])} | {esc(r['ly_do'])} |")
    (HERE / "ut_theo_nhan.md").write_text("\n".join(out) + "\n", encoding="utf-8")

    with open(HERE / "ut_theo_nhan.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["nhan", "thi_nghiem", "feature", "test_id", "input", "expected", "ly_do", "duyet_boi"])
        for r in rows:
            w.writerow([r["nhan"], r["thi_nghiem"], r["feature"], r["test_id"],
                        r["input"], r["expected"], r["ly_do"], r["duyet_boi"]])
    print(f"{len(rows)} ca:", ", ".join(f"{l} {sum(cnt[(e, l)] for e, _ in EXPS)}" for l, _ in LABELS))


if __name__ == "__main__":
    main()
