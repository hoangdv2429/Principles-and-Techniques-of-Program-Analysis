# Phụ lục nguồn dữ liệu và script tái lập (Chương 2, mục 3.2, mục 5.1 — WS2)

Người viết: Nguyễn Thị Thu Hiền (WS2) · Ngày: 18/12/2026; 23/12/2026 sửa theo góp ý lần 3 của thầy (bỏ ghi chú nội bộ ở mục 5.1.3, thêm script đếm số ca tới phép kiểm của mục 5.1.4).

> **Ghi chú khi ghép (xoá khi ghép):** tệp này gom toàn bộ tên tệp, đường dẫn và script đã tách ra khỏi phần thân Chương 2, Mục 3.2 và Mục 5.1 theo thống nhất trên `#54`, để Lưu ghép vào phụ lục nguồn dữ liệu chung của báo cáo cùng với `work/WS6-viet/bao_cao/phu_luc_nguon.md` và `work/WS7-duy/bao_cao/phu_luc_nguon_ws7.md`.

*Bảng B.1. Nguồn dữ liệu và script tái lập của chương 2, mục 3.2 và mục 5.1.*

| Mục báo cáo | Nội dung / Bảng | Tệp dữ liệu và báo cáo nguồn | Script tái lập (chạy từ gốc kho mã) |
|---|---|---|---|
| Chương 2 (2.1 · Bảng 2.1) | Từ khoá, tiêu chí nhận/loại, sáu truy vấn arXiv ngày 10/12/2026, quy trình lọc 1.046 → 527 → 222 → 149 → 20 → 10 bài, chọn 2; cộng 7 bài bắt buộc và 3 bài chọn theo khoảng trống thành 12 bài | `work/WS2-hien/bg06_tim_kiem.md`, `work/WS2-hien/bg06_bai_moi.md`, `work/WS2-hien/danh_muc_tai_lieu.md`, `work/WS2-hien/related_work.md` | Không cần chạy lại; số arXiv đếm bằng API ngày 10/12/2026, metadata đối chiếu Crossref/arXiv |
| Chương 2 (2.2–2.5) | Bốn mảng nghiên cứu và khoảng trống RQ1–RQ4 | `work/WS2-hien/related_work.md`, `work/WS2-hien/bg06_bai_moi.md`, `Reference/tong_quan.md`, `Reference/references.bib`, `work/WS2-hien/refs.bib` | Không cần chạy |
| Chương 2 (2.6 · Bảng 2.2) | So sánh với năm công trình gần nhất (Req2Test-Bench, Konstantinou et al., TestGen-LLM, ACH, SWT-Bench) và ghi chú E2 0/30 | `work/WS2-hien/bg20_khac_gi.md`, `work/WS2-hien/e2_results.md`, `work/WS2-hien/e2-protocol.md`, `work/WS2-hien/e2_analysis.py` | Không cần chạy; số E2 đã kiểm ở `work/WS2-hien/e2_results.md` |
| Chương 2 (2.7 · Bảng 2.3) | Tóm tắt khoảng trống theo RQ và hạn chế tìm kiếm tài liệu | `work/WS2-hien/related_work.md`, `work/WS2-hien/bg06_tim_kiem.md`, `Reference/tong_quan.md` | Không cần chạy |
| Chương 3.2.1 | Hậu thực chứng, đối chứng cặp, lặp lượt, KTC E1, phân bố khâu hỏng 72/73 | `results/E1/RESULTS.md`, `results/E1rep/RESULTS.md`, `work/WS6-viet/xac_nhan/giao_thuc.md` (mục 1), `work/WS7-duy/stability.md`, `work/WS7-duy/aplus_vs_noise.md`, `work/WS2-hien/fail_causes.md` | `python3 work/WS2-hien/ch5_1_so_lieu.py`; `bash work/WS7-duy/bg14/make_tables.sh` |
| Chương 3.2.2–3.2.3 | Bác bỏ được, đăng ký trước và khoá giao thức phân tích | `work/WS6-viet/xac_nhan/giao_thuc.md` (mục 6), `EXPERIMENTS.md`, `work/WS1-hoang/y1-mo-rong/giao_thuc.md`, `work/WS2-hien/e2-protocol.md`, `work/WS7-duy/aplus_vs_noise.md`, `work/WS1-hoang/quan_sat/README.md` | Không cần chạy |
| Chương 3.2.4 | Design Science Research, bốn cổng, kết quả lượt xác nhận (hai instance bị loại đối xứng: `v2algodclient_responses.feature:55`, `:95`) và trạng thái đánh giá của bộ phận | `work/WS6-viet/xac_nhan/gates.py`, `work/WS6-viet/xac_nhan/ket_qua.md`, `work/WS7-duy/bg09/doi_chieu.md`, `work/WS1-hoang/quan_sat/`, `work/WS4-hao/pilot/` | `python3 -B work/WS6-viet/xac_nhan/pipeline.py`; `python3 -B work/WS6-viet/xac_nhan/analyze_final.py` |
| Chương 3.2.5 | Tam giác hoá: đọc 73 ca trượt, mã hoá 415 ca UT, tái mã hoá 51 ca (κ = 0,63), chọn mẫu A+ | `work/WS2-hien/fail_causes.md`, `work/WS2-hien/fail_causes.csv`, `work/WS3-thuyanh/ut_codes.csv`, `work/WS3-thuyanh/agreement.md`, `work/WS2-hien/ut_recode.csv`, `results/Aplus2/README.md`, `work/WS1-hoang/quan_sat/cong1.md` | `python3 work/WS2-hien/ch5_1_so_lieu.py` (số E1 và 72/73) |
| Chương 5.1.1–5.1.4 (Bảng 5.1–5.3) | Định nghĩa 5 khâu, Pass@1 E1, phân bố khâu hỏng, 72/73, DevBench dẫn chiếu; ví dụ `doc-add-table.feature:7`, hai ca trượt `v2algodclient_paths.feature:34`, `:58` | `work/WS2-hien/ch5_1_so_lieu.py`, `work/WS2-hien/fail_causes.md`, `work/WS2-hien/fail_causes.csv`, `results/E1/runs/*/*/th/instances.jsonl`, `results/E1r2/runs/*/*/th/instances.jsonl`, `work/WS3-thuyanh/bao_cao/so_lieu_chuong.py`, `work/WS2-hien/aplus_review.md`, `work/WS3-thuyanh/review_fail_causes.md`, `work/WS4-hao/bao_cao/so_lieu.md` | `python3 work/WS2-hien/ch5_1_so_lieu.py`; `python3 work/WS3-thuyanh/bao_cao/so_lieu_chuong.py` (mục 1–4); `python3 -I -B work/WS4-hao/gop_y_lan3/R1/dem_72_ca.py` (số ca tới phép kiểm trong 72 ca nối) |

Ghi chú:

- Mục 5.1.3 (nhánh A+) và mục 5.1.5: bản nguồn `work/WS3-thuyanh/bao_cao/ch5_1.md`; số chạy lại bằng `python3 work/WS3-thuyanh/bao_cao/so_lieu_chuong.py`.
- Bản tiếng Anh `work/WS2-hien/arxiv/` (Background and related work; Methodological stance; RQ1) rút từ Chương 2, Mục 3.2 và Mục 5.1; phần thân bản tiếng Anh không ghi đường dẫn tệp hay mã nội bộ.
- Các bảng 2.2, 2.3 và 5.1–5.3 giữ nguyên số liệu; không thêm số mới.

## Phần dùng AI

Trợ lý AI hỗ trợ rà soát và tách đường dẫn tệp, tên script, mã nội bộ khỏi phần thân Chương 2, Mục 3.2, Mục 5.1 và ba mục tiếng Anh ngày 18/12/2026; Hiền duyệt bản này ngày 18/12/2026 và chịu trách nhiệm bản cuối.
