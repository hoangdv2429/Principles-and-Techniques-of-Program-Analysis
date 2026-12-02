"""Việc 6 của Thuỳ Anh (Hoàng làm thay 02/12/2026, DECISIONS.md): rà soát work/WS2-hien/fail_causes.csv.

  python3 -B work/WS1-hoang/thay-thuyanh/fail_causes_review.py     (chạy từ gốc repo)

Với từng ca: tìm lại bản ghi exec.jsonl gốc, lấy bước trượt đầu tiên và code test, xếp nhóm bằng luật máy
(độc lập với nhãn của Hiền), rồi so với nhãn của Hiền theo định nghĩa ở work/WS2-hien/fail_causes.md mục 2–3.
Ghi fail_causes_review.csv: thi_nghiem,luot,nhanh,instance_id,dong_y,nhan_de_xuat,ly_do,de_xuat_boi,duyet_boi
(AI đề xuất, Hoàng duyệt). Ca luật máy không xếp được thì in ra để đọc tay, dong_y để trống.
"""
import csv, glob, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent


def find(r):
    t, l, n = r["thi_nghiem"], r["luot"], r["nhanh"]
    proj = r["instance_id"].split("/")[0]
    if t == "E1":
        e = "E1" if l == "1" else "E1r2"; pat = f"results/{e}/runs/{e}-{n}-{proj}-c*/{proj}/th"
    else:
        pat = f"results/{t}/runs/*/{proj}/th"
    for d in glob.glob(str(ROOT / pat)):
        code = {}
        for line in open(Path(d) / "predictions.norm.jsonl"):
            p = json.loads(line)
            code[p["instance_id"]] = "\n".join(f.get("code") or "" for f in p.get("produced_files") or [])
        for line in open(Path(d) / "exec.jsonl"):
            x = json.loads(line)
            if x["item_id"] == r["instance_id"]:
                return x, code.get(r["instance_id"], "")
    sys.exit(f"không thấy bản ghi {r['instance_id']}")


def classify(x, code):
    bad = [s for s in x.get("per_step") or [] if s.get("result") == "failed"]
    err = str(bad[0].get("error")) if bad else str(x.get("stdout_tail") or "")[-600:]
    if re.search(r"\bcontext\.table\s*=(?!=)", code) and re.search(r"NoneType|wrong table|different table", err, re.I):
        return "goi_sai_api", "gán context.table (thuộc tính dành riêng của behave), bị đặt lại ở bước sau", err
    m = re.search(r'expected: "([^"]*)"\s*but was: "([^"]*)"', err)
    if m:
        e, a = m.groups()
        if a.startswith(e) and re.search(r"[?&][\w-]+=(false|0)$", a[len(e):]):
            return "goi_sai_api", "truyền giá trị mặc định (false/0) qua setter nên SDK thêm tham số kịch bản không có", err
        if e and a.count(e.split("?")[0]) >= 2 or "/v2/v2/" in a:
            return "goi_sai_api", "dựng URL sai (path lặp: gọi getRequestUrl trước execute hoặc base URL thừa /v2)", err
        se, sa = e.split("?"), a.split("?")
        if len(se) == 2 and len(sa) == 2 and se[0] == sa[0] and sorted(se[1].split("&")) == sorted(sa[1].split("&")):
            return "goi_sai_api", "so chuỗi URL thô, thứ tự tham số do thứ tự gọi setter (cùng tập tham số)", err
    return None, "", err


# 11 ca luật máy không xếp được, AI máy chính đọc tay bản ghi gốc và code ngày 02/12 (Hoàng duyệt cùng bảng):
CT = "goi_sai_api", "gán context.table (code có `context.table = ...`), bước sau so với context.table đã bị behave đặt lại; thông báo assert tự viết"
URL2 = "goi_sai_api", "gọi getRequestUrl trước execute nên path lặp hai lần"
TAY = {
    ("E1", "1", "B", "python-docx/features/doc-add-table.feature:7"): CT,
    ("E1", "1", "B", "python-docx/features/tbl-item-access.feature:21"): CT,
    ("E1", "2", "A", "python-docx/features/doc-add-table.feature:7"): CT,
    ("E1", "2", "B", "python-docx/features/doc-add-table.feature:7"): CT,
    ("Aplus2", "1", "A+", "python-docx/features/doc-add-table.feature:7"): CT,
    ("E1", "2", "A", "algorand-sdk/features/unit/atomic_transaction_composer.feature:7"):
        ("goi_sai_api", "SDK ném IllegalArgumentException 'ForeignArray arg type not matching': truyền sai kiểu tham số cho addMethodArgument"),
    ("E1", "2", "A", "python-docx/features/doc-coreprops.feature:7"):
        ("sai_gia_tri_ky_vong", "đúng API, kỳ vọng datetime không có tzinfo trong khi giá trị thật có tzinfo UTC (cùng thời điểm): sai định dạng giá trị kỳ vọng"),
    ("Aplus", "1", "A+", "algorand-sdk/features/unit/v2indexerclient_paths.feature:100"): URL2,
    ("Aplus", "1", "A+", "algorand-sdk/features/unit/v2indexerclient_paths.feature:62"): URL2,
    ("Aplus2", "1", "A+", "algorand-sdk/features/unit/v2algodclient_paths.feature:34"): URL2,
    ("Aplus2", "1", "A+", "algorand-sdk/features/unit/v2algodclient_paths.feature:58"):
        ("goi_sai_api", "truyền header-only=false qua setter nên SDK thêm tham số kịch bản không có"),
}

OLD = {}
if (HERE / "fail_causes_review.csv").exists():  # giữ cột duyet_boi đã điền
    for o in csv.DictReader(open(HERE / "fail_causes_review.csv", encoding="utf-8-sig")):
        OLD[(o["thi_nghiem"], o["luot"], o["nhanh"], o["instance_id"])] = o["duyet_boi"]
rows = list(csv.DictReader(open(ROOT / "work/WS2-hien/fail_causes.csv", encoding="utf-8-sig")))
out, tay = [], []
for r in rows:
    x, code = find(r)
    lab, why, err = classify(x, code)
    k = (r["thi_nghiem"], r["luot"], r["nhanh"], r["instance_id"])
    if lab is None and k in TAY:
        lab, why = TAY[k]; why += " (đọc tay)"
    if lab is None:
        tay.append((r, err)); dong_y, ly = "", "luật máy không xếp được; đọc tay"
        lab = ""
    else:
        dong_y = "co" if lab == r["nhan"] else "khong"
        ly = f"Bước trượt đầu: {err[:160]!s}. Nhóm: {why}."
    out.append([r["thi_nghiem"], r["luot"], r["nhanh"], r["instance_id"], dong_y, lab or r["nhan"], ly, "ai", OLD.get(k, "")])
with open(HERE / "fail_causes_review.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["thi_nghiem", "luot", "nhanh", "instance_id", "dong_y", "nhan_de_xuat", "ly_do", "de_xuat_boi", "duyet_boi"])
    w.writerows(out)
from collections import Counter
print(Counter(o[4] for o in out))
for r, err in tay:
    print("\n== TAY", r["thi_nghiem"], r["luot"], r["nhanh"], r["instance_id"], "| Hiền:", r["nhan"])
    print("   lỗi:", err[:400].replace("\n", " "))
    print("   Hiền:", r["giai_thich"][:300])
