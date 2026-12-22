#!/usr/bin/env python3
"""Kiểm số và liên kết của hồ sơ Industrial_Evaluation/ (quy tắc 10, 9 của AGENTS.md).

Thư mục này không tính số mới: mọi số chép từ tệp nguồn. Script kiểm hai việc:
  1. mỗi số có trong hồ sơ và có đúng trong tệp nguồn; quy tắc chọn ca commit trước kết quả (git);
  2. mọi liên kết tương đối trỏ tới tệp có thật, và không trỏ tới tệp bị lọc khỏi repo nộp.
Quy tắc 9 (tên công ty, tên công cụ) do bước kiểm nhánh của máy chính quét; script này không chép các tên đó.

Chạy từ gốc repo: python3 -I -B Industrial_Evaluation/kiem_so.py
Chỉ cần Python 3, thư viện chuẩn. Trả mã 1 nếu có lỗi.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HS = ROOT / "Industrial_Evaluation"

# (mô tả, tệp hồ sơ, chuỗi trong hồ sơ, tệp nguồn, mẫu regex trong nguồn)
SO = [
    ("DevBench 52/40/38", "thu_nghiem.md", "40 ca nối được vào code và chạy; 38 ca đạt",
     "work/WS4-hao/bao_cao/so_lieu.md", r"\| tong \| 52 \| 52 \| 40 \| 40 \| 38 \| 14 \| 12/14 \|"),
    ("DevBench 12/14 ở khâu nối", "thu_nghiem.md", "12/14 ca không đạt dừng ở khâu nối",
     "work/WS4-hao/bao_cao/so_lieu.md", r"12/14"),
    ("DevBench 43/52 đúng PRD", "thu_nghiem.md", "43/52 ca bám đúng PRD",
     "work/WS4-hao/bao_cao/ch6_devbench.md", r"43/52 ca `co`"),
    ("Độ phủ +19,8 idcenter", "thu_nghiem.md", "+19,8 điểm (idcenter)",
     "work/WS4-hao/bao_cao/so_lieu.md", r"\| idcenter \|[^\n]*\| \+19,8 \|"),
    ("Độ phủ +27,0 java_heap", "thu_nghiem.md", "+27,0 điểm (java_heap)",
     "work/WS4-hao/bao_cao/so_lieu.md", r"\| java_heap \|[^\n]*\| \+27,0 \|"),
    ("Khớp 52/52 với Lưu", "thu_nghiem.md", "khớp 52/52 ca",
     "work/WS4-hao/bao_cao/so_lieu.md", r"khớp 52/52"),
    ("KC_ngoài 15/38 → 24/38", "thu_nghiem.md", "KC_ngoài tăng từ 15/38 lên 24/38",
     "work/WS6-viet/xac_nhan/ket_qua.md", r"KC_ngoài tăng từ 15/38 lên 24/38"),
    ("Token cao hơn khoảng 63%", "thu_nghiem.md", "cao hơn khoảng 63%",
     "work/WS6-viet/xac_nhan/ket_qua.md", r"cao hơn khoảng 63%"),
    ("UTQ-01: 153 báo, 102/107", "thu_nghiem.md", "luật báo 153 ca, bắt được 102/107",
     "work/WS3-thuyanh/bao_cao/ch6.md", r"Luật báo 153 ca\.[^\n]*102/107"),
    ("UTQ-01: 51/153 báo nhầm", "as_is_to_be.md", "51/153",
     "work/WS3-thuyanh/bao_cao/ch6.md", r"102/153 \(66,7%\): 51 ca bị báo"),
    ("UTQ-01 ngoài mẫu: 1/50", "thu_nghiem.md", "luật báo 1/50 ca và ca đó là báo nhầm",
     "work/WS3-thuyanh/bao_cao/ch6.md", r"Luật báo 1/50 ca, và ca đó là báo nhầm"),
    ("UTQ-01 đo lại: 108/109", "thu_nghiem.md", "luật bắt 108/109",
     "work/WS3-thuyanh/utq01/paths_109/ket_qua.md", r"Bắt được: 108/109"),
    ("Replay: cohort 38", "thu_nghiem.md", "38 instance của lượt xác nhận",
     "work/WS6-viet/gates_offline/replay_p1/summary.json", r'"cohort": ?38'),
    ("Replay: G2 2, G4 15 khớp", "thu_nghiem.md", "cổng 2 là 2/38 và cổng 4 là 15/38",
     "work/WS6-viet/gates_offline/replay_p1/summary.json",
     r'"reference": \{\s*"G2": 2,\s*"G4": 15\s*\},\s*"replay": \{\s*"G2": 2,\s*"G4": 15\s*\}'),
    ("Replay: Python 3.15.3", "thu_nghiem.md", "Python 3.15.3",
     "work/WS6-viet/gates_offline/replay_p1/summary.json", r'"python": "3\.15\.3"'),
    ("Phiếu L1 = 5", "danh_gia.md", "| L1 | Tin test đã qua các cổng hơn test sinh một lần không qua cổng | 5 |",
     "work/WS1-hoang/bg10/phieu_p1.md", r"\| L1 \|[^|]*\| 5 \|"),
    ("Phiếu L2 = 5", "danh_gia.md", "| L2 | Báo cáo của các cổng hữu ích cho người review test | 5 |",
     "work/WS1-hoang/bg10/phieu_p1.md", r"\| L2 \|[^|]*\| 5 \|"),
    ("Phiếu L3 = 4", "danh_gia.md", "| L3 | Chi phí thêm (thời gian chờ, token) của các cổng là chấp nhận được | 4 |",
     "work/WS1-hoang/bg10/phieu_p1.md", r"\| L3 \|[^|]*\| 4 \|"),
    ("Phiếu L4 = 5", "danh_gia.md", "| L4 | Có thể đưa bộ kiểm chứng vào quy trình của bộ phận | 5 |",
     "work/WS1-hoang/bg10/phieu_p1.md", r"\| L4 \|[^|]*\| 5 \|"),
    ("Mã hoá 27 đơn vị", "khao_sat.md", "27 đơn vị",
     "work/WS4-hao/khao_sat/ma_hoa_chu_de.md", r"27 đơn vị U01–U27"),
    ("Hiện trạng: 1 dự án nội bộ", "khao_sat.md", "| 1 dự án nội bộ |",
     "work/WS5-luu/bao_cao/ch1_1.3.md", r"\| 1 dự án nội bộ \|"),
    ("Hiện trạng: 3–8 ngày công", "khao_sat.md", "3–8 ngày công cho mỗi UT",
     "work/WS5-luu/bao_cao/ch1_1.3.md", r"3–8 ngày công cho mỗi UT"),
    ("Hiện trạng: khoảng 10%", "khao_sat.md", "| khoảng 10% |",
     "work/WS5-luu/bao_cao/ch1_1.3.md", r"\| khoảng 10% \|"),
    ("Biên bản ký 18/12/2026", "README.md", "ngày 18/12/2026",
     "Confirmation/README.md", r"\*\*18/12/2026\*\*"),
    ("Áp dụng tính từ 15/12/2026", "README.md", "tính từ 15/12/2026",
     "Confirmation/README.md", r"tính từ ngày 15/12/2026"),
    ("Chỉ cổng 1 có mã trong công cụ", "README.md", "chỉ **cổng 1** có mã trong công cụ",
     "Confirmation/README.md", r"Chỉ cổng 1 có mã trong công cụ"),
    ("PR công cụ chưa gộp tới 18/12", "README.md", "tới 18/12/2026 chủ repo chưa gộp PR này",
     "Confirmation/README.md", r"Tới 18/12/2026, PR chứa commit `eeb6b36` chưa được chủ repo công cụ gộp"),
]

# Tệp không có trong repo nộp (Hoàng quyết 16/12 và 17/12)
BI_LOC = re.compile(r"BAN_GIAO\.md|ke-hoach-nop-cuoi\.md|/bao_ve/|/temp/")


def main():
    loi = []
    for mo_ta, tep, chuoi, nguon, mau in SO:
        hs = (HS / tep).read_text(encoding="utf-8")
        ng = (ROOT / nguon).read_text(encoding="utf-8")
        co_hs = chuoi in hs
        co_ng = re.search(mau, ng) is not None
        print(f"{'ĐẠT' if co_hs and co_ng else 'LỖI'}  {mo_ta}")
        if not co_hs:
            loi.append(f"{tep}: thiếu chuỗi '{chuoi}'")
        if not co_ng:
            loi.append(f"{nguon}: không thấy mẫu của '{mo_ta}'")

    # Quy tắc chọn ca (commit 8bfcb8e) phải có trước báo cáo kết quả của lượt xác nhận
    def git(*args):
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    ngay_qt = git("show", "-s", "--format=%ct", "8bfcb8e")
    tep_qt = git("show", "--name-only", "--format=", "8bfcb8e").split()
    them_kq = git("log", "--diff-filter=A", "--format=%ct", "--", "work/WS6-viet/xac_nhan/ket_qua.md").split()
    dat = (ngay_qt.isdigit() and "work/WS4-hao/pilot/README.md" in tep_qt and them_kq
           and int(ngay_qt) < int(them_kq[-1]) and "commit `8bfcb8e`" in (HS / "danh_gia.md").read_text(encoding="utf-8"))
    print(f"{'ĐẠT' if dat else 'LỖI'}  Quy tắc chọn ca commit trước ket_qua.md (git)")
    if not dat:
        loi.append("git: commit 8bfcb8e không sửa pilot/README.md hoặc không có trước ket_qua.md")

    for f in sorted(HS.glob("*.md")):
        s = f.read_text(encoding="utf-8")
        for m in re.finditer(r"\]\(([^)#]+)\)", s):
            dich = m.group(1)
            if dich.startswith("http"):
                continue
            if not (f.parent / dich).exists():
                loi.append(f"{f.name}: liên kết gãy {dich}")
            if BI_LOC.search(dich):
                loi.append(f"{f.name}: liên kết tới tệp bị lọc {dich}")
        for m in BI_LOC.finditer(s):
            loi.append(f"{f.name}: nhắc tệp bị lọc '{m.group(0)}'")

    print(f"\n{len(SO)} số và 1 phép kiểm git; {len(loi)} lỗi")
    for l in loi:
        print("  -", l)
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
