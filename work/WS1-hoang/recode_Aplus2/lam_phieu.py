"""Dựng phiếu mã hoá lại 41 ca UT Aplus2 cho Hoàng (thay Hiền, quyết định 02/12/2026). KHÔNG có nhãn.

  python3 -B work/WS1-hoang/recode_Aplus2/lam_phieu.py     (chạy từ gốc repo)

Đọc work/WS3-thuyanh/recode_sample_Aplus2.csv (danh sách ca, không nhãn), results/Aplus2/intake/<feature>.md
(kịch bản gốc) và đặc tả UT results/Aplus2/masterba/<feature>/json/test_ut/*.json.
Không đọc work/WS3-thuyanh/ut_codes.csv hay review_*.md.
Ghi phieu.md: nhóm theo feature, mỗi feature in kịch bản gốc một lần rồi tới các ca cần gán.
Tạo ut_recode_Aplus2.csv (cột nhan trống) nếu chưa có; không ghi đè.
"""
import csv, glob, json
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(ROOT / "work/WS3-thuyanh/recode_sample_Aplus2.csv", encoding="utf-8-sig")))
items = {}
for f in glob.glob(str(ROOT / "results/Aplus2/masterba/*/json/test_ut/*.json")):
    feat = Path(f).parts[-4]
    for it in json.load(open(f))["content"]["items"]:
        items[(feat, it["test_id"])] = it
by_feat = OrderedDict()
for r in rows:
    by_feat.setdefault(r["feature"], []).append(r)

HOI = """Với mỗi ca, hỏi lần lượt; câu đầu tiên trả lời **có** cho ra nhãn (codebook mục 2):

1. Ca **không biến được thành phép kiểm cụ thể** cho đúng điều bước `Then` kiểm (kiểm thứ khác, hoặc kỳ vọng mơ hồ)? → `khong_kiem_duoc`
2. Kỳ vọng của ca **ngược** với kết quả kịch bản ghi? → `mau_thuan`
3. Ca dùng **đầu vào sai** và mong **báo lỗi**, mà kịch bản chưa có lỗi đó? → `ca_loi`
4. Ca dùng **đầu vào đúng nhưng mới**, có thể làm chương trình chạy khác (rỗng, 0, mép, trạng thái mới, tổ hợp tuỳ chọn mới)? → `ca_bien`
   (chỉ thay một giá trị cùng loại, ví dụ đổi tên người, thì không tính: đi tiếp câu 5)
5. Còn lại: ca chỉ **nói lại** đầu vào và kết quả đã có trong kịch bản. → `lap_examples`

Ca hợp lệ khác cần nhớ (codebook mục 4): ca gộp hoặc tách dòng Examples, ca kiểm lỗi đã có trong kịch bản, ca dùng test double để ép lại lỗi đã có, đều là `lap_examples`."""

md = ["# Phiếu mã hoá lại 41 ca UT Aplus2", "",
      "Không có nhãn nào trong phiếu. Làm tay, không dùng AI, không mở `work/WS3-thuyanh/ut_codes.csv` hay `review_*.md`.",
      "Ghi nhãn vào cột `nhan` của `ut_recode_Aplus2.csv` (cùng thư mục). Định nghĩa đầy đủ: `work/WS3-thuyanh/codebook.md`.", "",
      HOI, "", "Chỉ đọc `precondition`, `input`, `steps`, `expected` của ca và kịch bản gốc bên dưới (cả file, mọi scenario). "
      "Không xem code sản phẩm, test sinh ra hay kết quả chạy.", "", "## Mục lục", ""]
for feat, rs in by_feat.items():
    md.append(f"- {feat}: " + ", ".join(r["test_id"] for r in rs))
for feat, rs in by_feat.items():
    md += ["", "---", "", f"## {feat} ({len(rs)} ca)", "", "### Kịch bản gốc", "",
           (ROOT / f"results/Aplus2/intake/{feat}.md").read_text().strip(), ""]
    for r in rs:
        it = items[(feat, r["test_id"])]
        md += [f"### {feat} · {r['test_id']}", ""]
        for k in ("precondition", "input", "steps", "expected"):
            v = it.get(k)
            if v in (None, "", []):
                continue
            if isinstance(v, list):
                md.append(f"- **{k}:**")
                md += [f"  {i}. {x}" for i, x in enumerate(v, 1)]
            else:
                md.append(f"- **{k}:** {v}")
        md += ["", "Nhãn: `________`", ""]
import sys
ph = HERE / "phieu.md"
if ph.exists() and "--ghi-de" not in sys.argv:
    print("phieu.md đã có (có thể đã ghi nhãn tay), không ghi đè; thêm --ghi-de nếu chắc chắn")
else:
    ph.write_text("\n".join(md) + "\n")
out = HERE / "ut_recode_Aplus2.csv"
if not out.exists():
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["thi_nghiem", "feature", "test_id", "nhan"])
        for r in rows:
            w.writerow([r["thi_nghiem"], r["feature"], r["test_id"], ""])
print(len(rows), "ca,", len(by_feat), "feature")
