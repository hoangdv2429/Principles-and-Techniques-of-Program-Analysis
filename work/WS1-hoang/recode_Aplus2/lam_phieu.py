"""Dựng phiếu mã hoá lại 41 ca UT Aplus2 cho Hoàng (thay Hiền, quyết định 02/12/2026). KHÔNG có nhãn.

  python3 -B work/WS1-hoang/recode_Aplus2/lam_phieu.py     (chạy từ gốc repo)

Đọc work/WS3-thuyanh/recode_sample_Aplus2.csv (danh sách ca, không nhãn) và đặc tả UT trong
results/Aplus2/masterba/<feature>/json/test_ut/*.json. Không đọc work/WS3-thuyanh/ut_codes.csv hay file review_*.
Ghi: phieu.md (nội dung từng ca + đường dẫn intake) và ut_recode_Aplus2.csv (cột nhan để trống).
"""
import csv, glob, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(ROOT / "work/WS3-thuyanh/recode_sample_Aplus2.csv", encoding="utf-8-sig")))
items = {}
for f in glob.glob(str(ROOT / "results/Aplus2/masterba/*/json/test_ut/*.json")):
    feat = Path(f).parts[-4]
    for it in json.load(open(f))["content"]["items"]:
        items[(feat, it["test_id"])] = it
md = ["# Phiếu mã hoá lại 41 ca UT Aplus2 (không có nhãn)", "",
      "Làm tay theo `work/WS3-thuyanh/codebook.md`, hỏi câu 1→5, câu đầu tiên \"có\" quyết định nhãn.",
      "Căn cứ: toàn bộ `results/Aplus2/intake/<feature>.md`. Không dùng AI, không mở `work/WS3-thuyanh/ut_codes.csv` hay `review_*.md`.",
      "Ghi nhãn vào cột `nhan` của `ut_recode_Aplus2.csv`.", ""]
for r in rows:
    it = items[(r["feature"], r["test_id"])]
    md += [f"## {r['feature']} · {r['test_id']}", "", f"Intake: `results/Aplus2/intake/{r['feature']}.md`", ""]
    for k in ("title", "precondition", "input", "steps", "expected"):
        v = it.get(k)
        if v in (None, "", []):
            continue
        if isinstance(v, list):
            md.append(f"- **{k}:**"); md += [f"  - {x}" for x in v]
        else:
            md.append(f"- **{k}:** {v}")
    md.append("")
(HERE / "phieu.md").write_text("\n".join(md))
out = HERE / "ut_recode_Aplus2.csv"
if out.exists():
    raise SystemExit(f"{out} đã có, không ghi đè (có thể đã điền nhãn)")
with open(out, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["thi_nghiem", "feature", "test_id", "nhan"])
    for r in rows:
        w.writerow([r["thi_nghiem"], r["feature"], r["test_id"], ""])
print(len(rows), "ca")
