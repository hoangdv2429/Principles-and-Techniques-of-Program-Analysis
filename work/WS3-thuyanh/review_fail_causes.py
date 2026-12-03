#!/usr/bin/env python3
"""Việc 6: rà soát bảng nguyên nhân lượt trượt của Hiền (work/WS2-hien/fail_causes.csv).

Chạy từ thư mục gốc repo (cần có work/WS2-hien/fail_causes.csv, tức nhánh đã gộp main):
    python3 work/WS3-thuyanh/review_fail_causes.py           # ghi review_fail_causes.md, không đụng CSV
    python3 work/WS3-thuyanh/review_fail_causes.py --csv     # ghi thêm fail_causes_review.csv (đề xuất của AI)

Script đối chiếu lại từ dữ liệu gốc, không dùng fail_causes.py của Hiền:
1. Phạm vi: mọi instance passed = false của E1 lượt 1, 2 (A, B), A+ pilot, A+ mẫu vừa lượt 1 phải có đúng một dòng.
2. Bằng chứng: lỗi ở bước trượt đầu tiên (exec.jsonl, per_step) và tên bước phải có trong cột bang_chung.
3. Kiểu lỗi: nhận dạng từ lỗi và code test (predictions.norm.jsonl), rồi so với nhãn của Hiền.
Sau khi Thuỳ Anh đã sửa tay fail_causes_review.csv thì không chạy lại với --csv.
"""
import csv
import glob
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SRC = ROOT / "work/WS2-hien/fail_causes.csv"
RUNS = {("E1", "1", "A"): "E1/runs/E1-A-*", ("E1", "1", "B"): "E1/runs/E1-B-*",
        ("E1", "2", "A"): "E1r2/runs/E1r2-A-*", ("E1", "2", "B"): "E1r2/runs/E1r2-B-*",
        ("Aplus", "1", "A+"): "Aplus/runs/Aplus-pilot-*", ("Aplus2", "1", "A+"): "Aplus2/runs/Aplus2-*"}

# Kiểu lỗi: (nhãn đề xuất, có phải ca ranh giới, lý do)
KIND = {
    "ctx_table_none": ("goi_sai_api", False,
                       "Đồng ý. Code gán `context.table = …` để giữ bảng giữa các bước; behave đặt lại `context.table` theo từng bước "
                       "nên ở bước trượt nó là None, lỗi `{err}`. Lỗi do dùng sai thuộc tính của framework."),
    "ctx_table_assert": ("goi_sai_api", False,
                         "Đồng ý. Assert so với `context.table` (code có gán `context.table = …`); ở bước này behave đã đặt `context.table` "
                         "về None nên assert trượt (`{err}`). Cùng nguyên nhân với nhóm NoneType, đúng thứ tự ưu tiên 1 của Hiền."),
    "double_path": ("goi_sai_api", False,
                    "Đồng ý. Code gọi `getRequestUrl()` trước `execute()`; path trong request bị lặp hai lần (`{err}`). Lỗi ở cách gọi SDK."),
    "false_param": ("goi_sai_api", True,
                    "Đồng ý. Code gọi setter với giá trị false nên SDK vẫn thêm tham số (`{err}`), trong khi "
                    "Examples không có tham số này khi giá trị là false. Lỗi nằm ở cách dùng setter; cũng có thể coi là đọc thiếu "
                    "quy ước của kịch bản, nhưng kỳ vọng của test vẫn đúng với Examples nên không phải hieu_sai_yeu_cau."),
    "url_order": ("goi_sai_api", True,
                  "Đồng ý. Cùng tập tham số, chỉ khác thứ tự; code so chuỗi URL thô thay vì "
                  "`TestingUtils.verifyPathUrls`. Định nghĩa của Hiền có chỗ chồng nhau: `goi_sai_api` ghi 'so sánh URL thô', "
                  "`sai_gia_tri_ky_vong` ghi 'thứ tự phần tử'. Ở đây giá trị kỳ vọng lấy đúng từ kịch bản nên nghiêng về "
                  "`goi_sai_api`; đề nghị Hiền ghi rõ ranh giới trong fail_causes.md."),
    "abi_type": ("goi_sai_api", False,
                 "Đồng ý. Code giải mã tham số application/asset thành long rồi truyền vào `addMethodArgument`; SDK báo "
                 "`{err}`. Lỗi ở kiểu tham số truyền cho SDK."),
    "tz": ("sai_gia_tri_ky_vong", False,
           "Đồng ý. Hằng số kỳ vọng là datetime không có tzinfo, giá trị thật có tzinfo UTC, cùng thời điểm (`{err}`). "
           "API đọc đúng, chỉ định dạng giá trị kỳ vọng sai."),
}
KIND_NAME = {
    "ctx_table_none": "`context.table` là None (lỗi NoneType)",
    "ctx_table_assert": "`context.table` là None (assert trượt)",
    "double_path": "`getRequestUrl()` trước `execute()`",
    "false_param": "Setter với giá trị false vẫn thêm tham số",
    "url_order": "So chuỗi URL thô, khác thứ tự tham số",
    "abi_type": "Sai kiểu tham số ABI",
    "tz": "Hằng số datetime thiếu tzinfo",
}


def norm(s):
    return re.sub(r"\s+", " ", (s or "").replace('""', '"')).strip()


def load(pattern):
    inst, exe, pred = {}, {}, {}
    for d in glob.glob(str(ROOT / "results" / pattern / "*/th")):
        for line in open(f"{d}/instances.jsonl", encoding="utf-8"):
            r = json.loads(line); inst[r["instance_id"]] = r
        for line in open(f"{d}/exec.jsonl", encoding="utf-8"):
            r = json.loads(line); exe[r["item_id"]] = r
        for line in open(f"{d}/predictions.norm.jsonl", encoding="utf-8"):
            r = json.loads(line); pred[r["instance_id"]] = r
    return inst, exe, pred


def kind_of(err, code):
    if "NoneType" in err and re.search(r"context\.table\s*=", code):
        return "ctx_table_none"
    if re.search(r"context\.table\s*=", code) and re.search(r"\b(assert\w*|is)\b.*context\.table", code):
        return "ctx_table_assert"
    m = re.search(r"(/v2/[^\s\"?]+)\1", err)
    if m and "getRequestUrl" in code:
        return "double_path"
    if re.search(r"[?&][\w-]+=false", err):
        return "false_param"
    if "IllegalArgumentException" in err and "arg type not matching" in err:
        return "abi_type"
    if "tzinfo" in err:
        return "tz"
    exp_ = re.search(r'expected: "([^"]+)"', err)
    got = re.search(r'but was: "([^"]+)"', err)
    if exp_ and got:
        a, b = exp_.group(1).split("?"), got.group(1).split("?")
        if len(a) == 2 and len(b) == 2 and a[0] == b[0] and a[1] != b[1] \
                and sorted(a[1].split("&")) == sorted(b[1].split("&")):
            return "url_order"
    return None


def main():
    write_csv = "--csv" in sys.argv
    raw = SRC.read_bytes()
    rows = list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))
    data = {k: load(p) for k, p in RUNS.items()}

    fails = {(k, i) for k, (inst, _, _) in data.items() for i, r in inst.items() if not r["passed"]}
    have = [((r["thi_nghiem"], r["luot"], r["nhanh"]), r["instance_id"]) for r in rows]
    assert len(have) == len(set(have)), "có dòng trùng"
    missing, extra = sorted(fails - set(have)), sorted(set(have) - fails)

    out, kinds = [], Counter()
    for r in rows:
        key = (r["thi_nghiem"], r["luot"], r["nhanh"])
        inst, exe, pred = data[key]
        iid = r["instance_id"]
        steps = [s for s in exe[iid]["per_step"] if s["result"] == "failed"]
        assert steps, f"{iid}: không có bước trượt"
        err = steps[0]["error"] or ""
        code = "\n".join(p["code"] for p in pred[iid]["produced_files"])
        bc = norm(r["bang_chung"])
        ok_err = norm(err)[:60] in bc
        ok_step = norm(steps[0]["text"])[:40] in bc
        k = kind_of(err, code)
        kinds[k] += 1
        short = norm(err)[:120]
        if k is None or not (ok_err and ok_step):
            dong_y, nhan, ly = "chua_ro", r["nhan"], "Script không nhận dạng được hoặc bằng chứng không khớp exec.jsonl; cần đọc tay."
        else:
            nhan, border, tmpl = KIND[k]
            dong_y = "co" if nhan == r["nhan"] else "khong"
            ly = ("[ranh giới] " if border else "") + tmpl.format(err=short)
            if dong_y == "khong":
                ly = f"Không đồng ý nhãn {r['nhan']}. " + ly
        out.append(dict(thi_nghiem=r["thi_nghiem"], luot=r["luot"], nhanh=r["nhanh"], instance_id=iid,
                        dong_y=dong_y, nhan_de_xuat=nhan, ly_do=ly, _k=k, _hien=r["nhan"],
                        _ok=ok_err and ok_step, _step=steps[0]["text"]))

    if write_csv:
        with open(HERE / "fail_causes_review.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["thi_nghiem", "luot", "nhanh", "instance_id", "dong_y", "nhan_de_xuat", "ly_do"])
            for o in out:
                w.writerow([o[c] for c in ("thi_nghiem", "luot", "nhanh", "instance_id", "dong_y", "nhan_de_xuat", "ly_do")])

    dy = Counter(o["dong_y"] for o in out)
    md = ["# Việc 6 · Rà soát bảng nguyên nhân lượt trượt của Hiền", "",
          f"Sinh bởi `review_fail_causes.py`. Đầu vào: `work/WS2-hien/fail_causes.csv`, sha256 `{hashlib.sha256(raw).hexdigest()[:16]}…`, {len(rows)} dòng.", "",
          "## Kiểm tra", "",
          f"- Phạm vi: {len(fails)} instance `passed = false` trong E1 lượt 1, 2 (A, B), A+ pilot và A+ mẫu vừa lượt 1; "
          f"bảng của Hiền có {len(rows)} dòng. Thiếu: {len(missing)}. Thừa: {len(extra)}.",
          f"- Bằng chứng: lỗi ở bước trượt đầu tiên và tên bước có trong `bang_chung` ở {sum(o['_ok'] for o in out)}/{len(out)} dòng.",
          f"- Đề xuất: đồng ý {dy['co']}, không đồng ý {dy['khong']}, chưa rõ {dy['chua_ro']}. "
          f"Ca ranh giới (đồng ý nhưng ghi chú): {sum(o['ly_do'].startswith('[ranh giới]') for o in out)}.",
          "- Ngoài phạm vi: `results/Aplus2r2` (A+ mẫu vừa lượt 2) không có trong bảng. Hiền ghi lý do trong `fail_causes.md`, mục 1. "
          "Đề nghị nhóm thống nhất có cần thêm hay không, vì E1 thì lấy cả 2 lượt.", "",
          "## Theo kiểu lỗi", "",
          "| Kiểu lỗi | Số dòng | Nhãn của Hiền | Nhãn đề xuất | Đồng ý |", "|---|---|---|---|---|"]
    for k in KIND:
        sub = [o for o in out if o["_k"] == k]
        if sub:
            md.append(f"| {KIND_NAME[k]} | {len(sub)} | {', '.join(sorted({o['_hien'] for o in sub}))} | {KIND[k][0]} | "
                      f"{sum(o['dong_y'] == 'co' for o in sub)}/{len(sub)} |")
    md += ["", "## Từng dòng", "", "| Thí nghiệm | Lượt | Nhánh | Instance | Kiểu lỗi | Nhãn Hiền | Đồng ý | Lý do |",
           "|---|---|---|---|---|---|---|---|"]
    for o in sorted(out, key=lambda o: (list(KIND).index(o["_k"]) if o["_k"] in KIND else 99, o["thi_nghiem"], o["luot"], o["nhanh"], o["instance_id"])):
        md.append(f"| {o['thi_nghiem']} | {o['luot']} | {o['nhanh']} | {o['instance_id'].split('/features/')[-1]} | "
                  f"{KIND_NAME.get(o['_k'], '?')} | {o['_hien']} | {o['dong_y']} | {o['ly_do'].replace('|', '/')} |")
    (HERE / "review_fail_causes.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{len(rows)} dòng; thiếu {len(missing)}, thừa {len(extra)}; kiểu lỗi {dict(kinds)}; đồng ý {dict(dy)}")


if __name__ == "__main__":
    main()
