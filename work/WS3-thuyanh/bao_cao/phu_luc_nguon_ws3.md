# Dữ liệu và mã nguồn của phần RQ4 (đặc tả UT) và mục 5.1.5

Đường dẫn tính từ gốc repo. Phụ lục này là phần WS3 đề nghị ghép vào phụ lục dữ liệu và mã nguồn chung; không đổi tên tệp hay thư mục. Không script nào gọi model hay chấm lại benchmark; chỉ cần Python 3 với thư viện chuẩn.

## Mã hoá 415 ca UT và độ tin cậy của nhãn (mục 6.1.2 đến 6.1.4)

- Bộ mã hoá 5 nhãn, thứ tự ưu tiên và các luật ranh giới: `work/WS3-thuyanh/codebook.md`.
- Nhãn và lý do từng ca, cột `duyet_boi`: `work/WS3-thuyanh/ut_codes.csv`.
- Đặc tả UT gốc: thư mục `json/test_ut/` của từng feature trong `results/Aplus/` (pilot) và `results/Aplus2/` (mẫu vừa).
- Số của Bảng 6.1, 6.2: `python3 work/WS3-thuyanh/bao_cao/so_lieu_chuong.py` (ra `so_lieu_chuong.md`); danh sách ca theo nhãn: `python3 work/WS3-thuyanh/tach_theo_nhan.py` (ra `ut_theo_nhan.md`).
- Mẫu 51 ca mã hoá lại (seed 20261118): `work/WS3-thuyanh/sample.py`; đồng thuận (Bảng 6.3): `python3 work/WS3-thuyanh/agreement.py` (ra `agreement.md`), đọc `work/WS2-hien/ut_recode.csv` (Hiền) và `work/WS1-hoang/recode_Aplus2/ut_recode_Aplus2.csv` (anh Hoàng).

## A+ so với A (mục 6.1.5)

- Kết quả từng instance: `results/E1/runs/*/*/th/instances.jsonl`, `results/E1r2/runs/*/*/th/instances.jsonl` (nhánh A), `results/Aplus2/` và `results/Aplus2r2/` (nhánh A+).
- Bảng 6.4, 6.5 và nối nhãn với kết quả: `python3 work/WS3-thuyanh/ut_vs_aplus.py` (ra `ut_vs_aplus.md`).
- Phân tích mức dao động giữa hai lượt: `work/WS7-duy/aplus_vs_noise.md`.
- Cách so với mức dao động được chọn sau khi xem số: `EXPERIMENTS.md`, dòng "A+ so với mức dao động".
- Hạn mức ở A+ lượt 2 (6/45 instance sinh lại): `results/Aplus2r2/quota_events.tsv`.

## Luật UTQ-01 (mục 6.1.6)

- Mô tả luật và số đo bằng mã của công cụ: `work/WS1-hoang/cong1-cong-cu/README.md`, `work/WS1-hoang/cong1-cong-cu/cong1_ket_qua.md`.
- Bản viết lại theo mô tả, đối chiếu với công cụ trên 415 ca: `python3 work/WS3-thuyanh/utq01/do_utq01.py` (ra `work/WS3-thuyanh/utq01/utq01_doi_chieu.md`).
- Đo ngoài mẫu 50 ca, theo thứ tự commit chọn mẫu, gán nhãn, chạy luật: `work/WS3-thuyanh/utq01/ngoai_mau/` (`ke_hoach.md`, `chon_mau.py`, `mau_50.csv`, `nhan_50.csv`, `chay_luat.py`, `ket_qua.md`). Đặc tả UT nguồn: `work/WS6-viet/xac_nhan/bg09/specs/export/`.
- Đo lại trên 109 ca sinh lại của hai feature `*_paths`, theo thứ tự commit kế hoạch, gán nhãn, chạy luật: `work/WS3-thuyanh/utq01/paths_109/` (`ke_hoach.md`, `danh_sach.py`, `ca_109.csv`, `nhan_109.csv`, `duyet_bang_tinh.csv`, `chay_luat.py`, `ket_qua.md`). Chạy lại: `python3 work/WS3-thuyanh/utq01/paths_109/chay_luat.py`.

## Đối chiếu với bài Req2Test-Bench gốc (mục 5.1.5)

- Số theo dự án đọc từ Hình 3 của bài: `python3 work/WS3-thuyanh/doi_chieu_bai_goc.py` (ra `doi_chieu_bai_goc.md`).
- Đo lại trên ảnh của Hình 3: `python3 work/WS3-thuyanh/kiem_hinh3.py` (ra `kiem_hinh3.md`).
