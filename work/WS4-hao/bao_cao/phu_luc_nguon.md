# Dữ liệu và mã nguồn của phần bối cảnh (chương 1), DevBench (mục 6.3) và ý kiến ban đầu của bộ phận (mục 6.4)

Đường dẫn tính từ gốc repo. Không script nào dưới đây gọi model hay chấm lại benchmark. Các script chỉ cần Python 3 với thư viện chuẩn, trừ bước đo JUnit (cần Docker và DevEval) và bước vẽ hình (cần XeLaTeX).

## Bối cảnh, AS-IS và TO-BE (chương 1)

- Biên bản phỏng vấn ẩn danh [B], gồm trả lời bổ sung ngày 14/12/2026 ở mục 8: `work/WS1-hoang/phong_van/bien_ban_phong_van.md`. Trả lời bổ sung [H]: `work/WS1-hoang/phong_van/tra_loi_bo_sung_H_14-12.md`.
- Mã hoá 27 đơn vị của biên bản thành sáu chủ đề (Bảng 3 của tệp): `work/WS4-hao/khao_sat/ma_hoa_chu_de.md`. Câu hỏi bổ sung gửi bộ phận: `work/WS4-hao/khao_sat/cau_hoi_bo_sung.md`.
- Đối chiếu hình AS-IS với bảng mã hoá và hình TO-BE: `work/WS4-hao/khao_sat/doi_chieu_as_is.md`, mục 3.
- Bảng chi tiết từng cổng của quy trình TO-BE (ai chạy, ngưỡng, kết quả đi đâu, ngoại lệ, nguồn từng ô): `work/WS4-hao/khao_sat/to_be.md`.
- Hình 1.2: `work/WS4-hao/bao_cao/hinh/to_be.tikz`; vẽ lại PDF, PNG bằng `bash work/WS4-hao/bao_cao/hinh/ve.sh`.
- Luật cổng 1 (UTQ-01) nhắc ở mục 1.5 và 6.4: báo nhầm trên 415 ca và đo 50 ca ngoài mẫu ở mục 6.1.6 (`work/WS3-thuyanh/bao_cao/ch6.md`); đo lại 108/109 ca sinh lại: `work/WS3-thuyanh/utq01/paths_109/ket_qua.md`. Chương 1 và mục 6.4 chỉ chép lại, không tính mới.

## Đặc tả UT trên tài liệu yêu cầu dạng PRD (mục 6.3)

- Bảng 6.7, 6.8, 6.9 và mọi số của mục: `python3 -I -B work/WS4-hao/bao_cao/so_lieu.py` (ra `work/WS4-hao/bao_cao/so_lieu.md`).
- Chọn repo và độ rõ PRD: `work/WS4-hao/chon_repo.md`, `work/WS4-hao/prd_review.md`. Bảng dữ liệu nền (build và test gốc của 5 repo): `work/WS5-luu/build_baseline.csv`. PRD gốc: `benchmark_data/java/<repo>/docs/PRD.md` trong repo DevEval, commit `bb593c1f`.
- Đầu vào cho công cụ BA tạo sinh: `work/WS4-hao/intake/idcenter.md`, `work/WS4-hao/intake/java_heap.md`. Kết quả lượt chạy công cụ (đặc tả UT, log vận hành, token, thời gian): `results/DevBench/`, xem `RUNINFO.md` trong thư mục đó.
- Quy tắc chuyển ca UT thành JUnit, viết trước khi có đặc tả: `work/WS4-hao/TASK.md`, Việc 4. JUnit và ghi chú từng ca (mức ánh xạ, nhãn `dac_ta_dung_prd`, cách hiểu, lần sửa ngày 25/11/2026): `work/WS4-hao/junit/idcenter/`, `work/WS4-hao/junit/java_heap/` (tệp `ghi_chu.csv`).
- Số chính thức: `work/WS5-luu/junit_hao/` (`ket_qua_ca_ut.csv`, `do_phu.csv`). Bản đo đối chiếu: `work/WS4-hao/run.sh`, `work/WS4-hao/parse_rq1.py`, kết quả ở `work/WS4-hao/rq1_devbench.csv` và `work/WS4-hao/do_phu.csv`. Đo lại (cần Docker và DevEval): `DEVEVAL=<thư mục DevEval> bash work/WS4-hao/run.sh`.
- Quy ước đếm lượt *sau* của java_heap (tổng 34, bỏ qua 12, 22 chạy và đạt): `DECISIONS.md`, ngày 01/12/2026.
- Số 72/73 của Req2Test-Bench dùng để so sánh: `work/WS2-hien/fail_causes.md`.

## Ý kiến ban đầu của người phát triển công cụ ở bộ phận (mục 6.4)

- Quy tắc chọn ca, chốt ngày 12/12 (commit `8bfcb8e`), trước báo cáo kết quả tổng hợp ngày 14/12; kết quả thô của 20 cặp python-docx đã có trong kho từ 11/12 (commit `af07bac8`): `work/WS4-hao/pilot/README.md`. Áp quy tắc: `python3 -B work/WS4-hao/pilot/chon_ca.py chon --vao work/WS4-hao/pilot/goi/cap.tsv --ra work/WS4-hao/pilot/goi` (ra `chon_ca.md`, `chon_ca.json`).
- Gói gửi người đánh giá: `work/WS4-hao/pilot/goi/` (`01_giai_thich.md`, `02_so_lieu.md`, `ca_N1.md`, `ca_N3.md`), dựng bằng `python3 -B work/WS4-hao/pilot/dung_goi.py`. Số tổng hợp trong gói chép nguyên từ `work/WS6-viet/xac_nhan/ket_qua.md`, mục 4 và 5.
- Phiếu đánh giá: `work/WS4-hao/pilot/phieu_danh_gia.md`. Câu trả lời của P1 (16/12/2026), chép nguyên: `work/WS1-hoang/bg10/phieu_p1.md`. Tổng hợp phiếu: `work/WS4-hao/pilot/tong_hop.md`.
- Người đánh giá tự chạy lại CLI của bộ kiểm chứng ở chế độ ngoại tuyến: `work/WS6-viet/gates_offline/replay_p1/summary.json` (xem thêm phụ lục của phần lượt xác nhận).
- Biên bản ghi nhận của bộ phận, ký ngày 18/12/2026 (bản ẩn danh; bản gốc nộp riêng cho giảng viên): `Confirmation/README.md`.
