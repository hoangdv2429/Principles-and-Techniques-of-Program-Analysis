"""Bước 2: dựng bảng duyệt 50 ca cho Thuỳ Anh từ `mau_50.csv` và `nhan_50.csv`.

Mỗi feature in kịch bản gốc (khối gherkin của intake, có số dòng); mỗi ca in
precondition, input, steps, expected, nhãn AI đề xuất và lý do.
Script không chạy luật UTQ-01 và không tính trùng từ.

Chạy từ gốc repo:  python3 work/WS3-thuyanh/utq01/ngoai_mau/lam_bang_duyet.py
Ghi: work/WS3-thuyanh/utq01/ngoai_mau/bang_duyet.md
"""
import csv, glob, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
EXPORT = ROOT / "work/WS6-viet/xac_nhan/bg09/specs/export"

mau = list(csv.DictReader(open(HERE / "mau_50.csv", encoding="utf-8")))
nhan = {r["stt"]: r for r in csv.DictReader(open(HERE / "nhan_50.csv", encoding="utf-8"))}

out = ["# Bảng duyệt 50 ca UT (UTQ-01 ngoài mẫu, bước 2)", "",
       "Sinh bởi `lam_bang_duyet.py`. Nhãn theo `work/WS3-thuyanh/codebook.md`. "
       "AI đề xuất nhãn; Thuỳ Anh đọc **từng ca**, đồng ý hoặc sửa, rồi tự ghi tên vào cột `duyet_boi` của `nhan_50.csv`. "
       "Chưa chạy UTQ-01 trên 50 ca này.", ""]
cur = None
for r in mau:
    d = EXPORT / f"{r['du_an']}--{r['feature']}" / r["luot_xuat"]
    if r["feature"] != cur:
        cur = r["feature"]
        md = open(glob.glob(str(d / "intake/*.md"))[0], encoding="utf-8").read()
        g = md.split("```gherkin", 1)[1].split("```", 1)[0]
        out += [f"## {cur} ({r['du_an']})", "", "Kịch bản gốc (số dòng tính trong khối gherkin):", "", "```"]
        out += [f"{i:3}| {ln}" for i, ln in enumerate(g.splitlines(), 1) if ln.strip()]
        out += ["```", ""]
    f = glob.glob(str(d / "json/test_ut/DOC-TEST_UT-*.json"))[0]
    it = next(i for i in json.load(open(f, encoding="utf-8"))["content"]["items"] if i["test_id"] == r["test_id"])
    n = nhan[r["stt"]]
    out += [f"### Ca {r['stt']} · `{r['test_id']}`", ""]
    for k in ("precondition", "input"):
        if it.get(k):
            out.append(f"- **{k}:** {it[k]}")
    out.append("- **steps:** " + " → ".join(it.get("steps", [])))
    out.append(f"- **expected:** {it.get('expected', '')}")
    out += ["", f"**AI đề xuất:** `{n['nhan']}` · {n['ly_do']}", "",
            "**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______", ""]
(HERE / "bang_duyet.md").write_text("\n".join(out), encoding="utf-8")
print("ghi", (HERE / "bang_duyet.md").relative_to(ROOT), len(out), "dòng")
