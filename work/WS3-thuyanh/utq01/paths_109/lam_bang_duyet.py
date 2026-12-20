"""Bước 2 (đo lại UTQ-01 trên 109 ca *_paths): dựng bảng duyệt cho Thuỳ Anh từ `ca_109.csv` và `nhan_109.csv`.

Mỗi feature in các bước `Then` của kịch bản gốc (khối gherkin của intake, có số dòng);
mỗi ca in precondition, input, steps, expected, nhãn AI đề xuất và lý do.
Script không chạy luật UTQ-01 và không tính trùng từ.

Chạy từ gốc repo:  python3 work/WS3-thuyanh/utq01/paths_109/lam_bang_duyet.py
Ghi: work/WS3-thuyanh/utq01/paths_109/bang_duyet.md (đầy đủ) và bang_gon.md (mỗi ca một dòng)
"""
import re
import csv, glob, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
EXPORT = ROOT / "work/WS6-viet/xac_nhan/bg09/specs/export"

ca = list(csv.DictReader(open(HERE / "ca_109.csv", encoding="utf-8")))
nhan = {r["stt"]: r for r in csv.DictReader(open(HERE / "nhan_109.csv", encoding="utf-8"))}
assert len(ca) == len(nhan) == 109

out = ["# Bảng duyệt 109 ca UT (đo lại UTQ-01 trên hai feature `*_paths`, bước 2)", "",
       "Sinh bởi `lam_bang_duyet.py`. Nhãn theo `work/WS3-thuyanh/codebook.md`, nhất là luật 4.5 (kiểm lệch đối tượng). "
       "AI đề xuất nhãn; Thuỳ Anh đọc **từng ca**, đồng ý hoặc sửa. Ca đánh dấu ⚠ là ca gần ranh giới: "
       "ca có nói tới request hoặc tiêu chí truy vấn, cần đọc kỹ hơn. Chưa chạy UTQ-01 trên 109 ca này.", ""]
gon = ["# Bảng gọn 109 ca: mỗi ca một dòng", "",
       "Bản đầy đủ (precondition, input, steps) ở `bang_duyet.md`. Câu cần trả lời cho từng ca: "
       "**ca có nêu đường dẫn hoặc request cụ thể như bước `Then` của kịch bản không?** "
       "Không thì là `khong_kiem_duoc` (kiểm lệch đối tượng, codebook 4.5).", "",
       f"Tìm trong toàn văn input, steps, expected của 109 ca: số ca có chữ `path`, `URL` hoặc `/v2`: {{so_path}}.", "",
       "| Ca | Feature | test_id | Ca kiểm gì (expected, rút gọn) | AI đề xuất | Thuỳ Anh |", "|---|---|---|---|---|---|"]
so_path = 0
cur = None
for r in ca:
    d = EXPORT / f"{r['du_an']}--{r['feature']}" / r["luot_xuat"]
    if r["feature"] != cur:
        cur = r["feature"]
        md = open(glob.glob(str(d / "intake/*.md"))[0], encoding="utf-8").read()
        g = md.split("```gherkin", 1)[1].split("```", 1)[0].splitlines()
        thens = [(i, ln.strip()) for i, ln in enumerate(g, 1) if ln.strip().startswith(("Then", "And expect"))]
        out += [f"## {cur} ({r['du_an']}): {sum(1 for x in ca if x['feature'] == cur)} ca", "",
                f"Kịch bản gốc có {len(thens)} bước `Then`, bước nào cũng kiểm đường dẫn hoặc request (số dòng tính trong khối gherkin):", "", "```"]
        out += [f"{i:3}| {t}" for i, t in thens]
        out += ["```", ""]
    f = glob.glob(str(d / "json/test_ut/DOC-TEST_UT-*.json"))[0]
    it = next(i for i in json.load(open(f, encoding="utf-8"))["content"]["items"] if i["test_id"] == r["test_id"])
    n = nhan[r["stt"]]
    out += [f"### Ca {r['stt']} · `{r['test_id']}`" + (" ⚠" if n["gan_ranh_gioi"] else ""), ""]
    for k in ("precondition", "input"):
        if it.get(k):
            out.append(f"- **{k}:** {it[k]}")
    out.append("- **steps:** " + " → ".join(it.get("steps", [])))
    out.append(f"- **expected:** {it.get('expected', '')}")
    toan = " ".join([str(it.get("input", "")), str(it.get("expected", ""))] + list(it.get("steps", [])))
    so_path += bool(re.search(r"\bpath\b|\burl\b|/v2", toan, re.I))
    e = it.get("expected", "").replace("|", "/")
    e = e if len(e) <= 170 else e[:167].rsplit(" ", 1)[0] + " …"
    gon.append(f"| {r['stt']} | {r['feature'].replace('client_paths', '')} | {r['test_id'][-4:]}{' ⚠' if n['gan_ranh_gioi'] else ''} | {e} | kkd | ☐ |")
    out += ["", f"**AI đề xuất:** `{n['nhan']}` · {n['ly_do']}", "",
            "**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______", ""]
gon = [x.replace("{so_path}", str(so_path)) for x in gon]
gon += ["", "kkd = `khong_kiem_duoc`. ⚠ = ca gần ranh giới: có nói tới request hoặc tiêu chí truy vấn, nhưng không nêu đường dẫn, tên tham số hay chuỗi truy vấn."]
(HERE / "bang_gon.md").write_text("\n".join(gon) + "\n", encoding="utf-8")
(HERE / "bang_duyet.md").write_text("\n".join(out), encoding="utf-8")
print("ghi", (HERE / "bang_duyet.md").relative_to(ROOT), len(out), "dòng")
