"""BG-16: tạo gói gửi Hiền để thống nhất 9 ca mã hoá lệch.

Đầu vào: agreement_thong_nhat.csv (9 ca, nhãn hai bên, lý do của Thuỳ Anh),
đặc tả UT trong results/<exp>/masterba/<feature>/json/test_ut/, kịch bản gốc
results/<exp>/intake/<feature>.md.

Đầu ra:
  bg16_gui_hien.md       đọc từng ca: đặc tả UT, hai nhãn, lý do, luật liên quan
  bg16_y_kien_hien.csv   Hiền điền ý kiến cho từng ca

Chạy ở gốc repo: python work/WS3-thuyanh/bg16_gui_hien.py
"""
import csv
import glob
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def load_item(exp, feature, test_id):
    found = []
    for p in sorted(glob.glob(str(ROOT / f"results/{exp}/masterba/{feature}/json/test_ut/DOC-TEST_UT-*.json"))):
        for it in json.load(open(p, encoding="utf-8"))["content"]["items"]:
            if it["test_id"] == test_id:
                found.append(it)
    if len(found) != 1:
        raise SystemExit(f"{exp}/{feature}/{test_id}: tìm thấy {len(found)} ca, cần đúng 1")
    return found[0]


def rule_section(num):
    """Lấy nguyên mục 4.<num> của codebook.md."""
    text = (HERE / "codebook.md").read_text(encoding="utf-8")
    start = text.index(f"### 4.{num} ")
    end = text.index("\n### ", start + 5) if f"### 4.{num + 1} " in text else text.index("\n## ", start)
    return text[start:end].strip()


def main():
    with open(HERE / "agreement_thong_nhat.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    md = [
        "# BG-16: thống nhất 9 ca mã hoá lệch (gửi Hiền)",
        "",
        "Sinh bởi `bg16_gui_hien.py` từ `agreement_thong_nhat.csv` và đặc tả UT trong `results/`.",
        "",
        "## Việc cần làm",
        "",
        "Lúc đo đồng thuận (51 ca: 10 ca pilot do Hiền mã hoá lại, 41 ca Aplus2 do anh Hoàng mã hoá lại), "
        f"có {len(rows)} ca hai người gán khác nhau. BAN_GIAO giao Thuỳ Anh và Hiền thống nhất cả {len(rows)} ca.",
        "",
        "Với từng ca bên dưới, Hiền đọc đặc tả UT, kịch bản gốc (phụ lục cuối file) và lý do của Thuỳ Anh, rồi điền vào `bg16_y_kien_hien.csv`:",
        "",
        "- `y_kien_hien`: `dong_y` (giữ nhãn Thuỳ Anh), `doi` (đổi sang nhãn khác), hoặc `ban_them` (cần bàn trực tiếp).",
        "- `nhan_de_nghi`: chỉ điền khi `doi`, một trong `lap_examples`, `ca_bien`, `ca_loi`, `mau_thuan`, `khong_kiem_duoc`.",
        "- `ly_do_hien`: một câu.",
        "",
        "Sau đó hai người họp ngắn để chốt các ca `doi` và `ban_them`. Thuỳ Anh ghi nhãn chốt vào `agreement_thong_nhat.csv`, chạy lại `agreement.py` để có số ca lệch sau thống nhất.",
        "",
        "**Lưu ý khi đọc:** 8/9 ca xoay quanh luật 4.5 bổ sung ngày 02/12 "
        "(\"kỳ vọng nói lại kết quả của Examples vẫn kiểm được\"). Luật này Thuỳ Anh viết **sau khi** đã thấy kết quả đo đồng thuận, "
        "nên Hiền xét cả hai điều: luật có hợp lý không, và áp luật vào từng ca có đúng không. "
        "Người mã hoá lại không ghi lý do, nên bảng chỉ có lý do của Thuỳ Anh.",
        "",
        "## Tóm tắt",
        "",
        "| # | Thí nghiệm | feature | test_id | Nhãn Thuỳ Anh | Nhãn người mã hoá lại | Người mã hoá lại |",
        "|---|---|---|---|---|---|---|",
    ]
    out_rows = []
    details = []
    for i, r in enumerate(rows, 1):
        who = "Hiền" if r["thi_nghiem"] == "Aplus" else "anh Hoàng"
        md.append(f"| {i} | {r['thi_nghiem']} | {r['feature']} | {r['test_id']} | {r['nhan_thuy_anh']} | {r['nhan_ma_hoa_lai']} | {who} |")
        it = load_item(r["thi_nghiem"], r["feature"], r["test_id"])
        details += [
            f"### Ca {i}: `{r['thi_nghiem']}` · `{r['feature']}` · `{r['test_id']}`",
            "",
            f"- **Precondition:** {esc(it.get('precondition', ''))}",
            f"- **Input:** {esc(it.get('input', ''))}",
            f"- **Steps:** {esc(' / '.join(it.get('steps', [])))}",
            f"- **Expected:** {esc(it.get('expected', ''))}",
            f"- Kịch bản gốc: phụ lục `{r['thi_nghiem']}/{r['feature']}`",
            "",
            f"| | Nhãn | Lý do |",
            "|---|---|---|",
            f"| Thuỳ Anh | `{r['nhan_thuy_anh']}` | {esc(r['ly_do'])} |",
            f"| {who} (mã hoá lại) | `{r['nhan_ma_hoa_lai']}` | (không ghi) |",
            "",
        ]
        out_rows.append({
            "so": i, "thi_nghiem": r["thi_nghiem"], "feature": r["feature"], "test_id": r["test_id"],
            "nhan_thuy_anh": r["nhan_thuy_anh"], "nhan_ma_hoa_lai": r["nhan_ma_hoa_lai"],
            "y_kien_hien": "", "nhan_de_nghi": "", "ly_do_hien": "",
        })

    md += ["", "## Luật liên quan trong codebook", "",
           "Trích nguyên văn từ `codebook.md`.", "", rule_section(5), "", rule_section(2), "",
           "Thứ tự ưu tiên khi một ca hợp nhiều nhãn: khong_kiem_duoc > mau_thuan > ca_loi > ca_bien > lap_examples.", "",
           "## Từng ca", ""] + details

    md += ["## Phụ lục: kịch bản gốc", ""]
    seen = []
    for r in rows:
        key = (r["thi_nghiem"], r["feature"])
        if key in seen:
            continue
        seen.append(key)
        intake = ROOT / f"results/{key[0]}/intake/{key[1]}.md"
        md += [f"<details><summary><code>{key[0]}/{key[1]}</code> ({intake.relative_to(ROOT)})</summary>", "",
               intake.read_text(encoding="utf-8").rstrip(), "", "</details>", ""]

    (HERE / "bg16_gui_hien.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    with open(HERE / "bg16_y_kien_hien.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]))
        w.writeheader()
        w.writerows(out_rows)
    print(f"Đã ghi bg16_gui_hien.md và bg16_y_kien_hien.csv ({len(out_rows)} ca)")


if __name__ == "__main__":
    main()
