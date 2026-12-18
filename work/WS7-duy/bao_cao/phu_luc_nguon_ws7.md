# Phụ lục nguồn dữ liệu và script tái lập (Chương 3.1/3.3, 4, 5.3, 7 — WS7)

Người lập: Lê Hoàng Duy (WS7) · Ngày: 17/12/2026.

> **Ghi chú khi ghép (xoá khi ghép):** tệp này gom toàn bộ tên tệp, mã commit giao thức và script đã tách ra khỏi phần thân Chương 3 (3.1, 3.3), Chương 4, Mục 5.3 và Chương 7 theo thống nhất trên `#54` ngày 17/12, để Lưu ghép vào phụ lục nguồn dữ liệu chung của báo cáo cùng với `work/WS6-viet/bao_cao/phu_luc_nguon.md`.

## Bảng đối chiếu nguồn dữ liệu và script cho các chương của WS7

| Mục báo cáo | Nội dung / Bảng | Tệp dữ liệu và báo cáo nguồn | Script tái lập (chạy từ gốc kho mã) |
|---|---|---|---|
| Chương 3 (3.1, 3.3 · Bảng 3.1–3.2) | Bộ câu hỏi RQ1–RQ4, đóng góp C1–C4 và loại bằng chứng | `PLAN.md` (mục 5), `work/WS7-duy/dong_gop.md`, `EXPERIMENTS.md` | `python3 work/WS7-duy/dong_gop_so.py --check`; `python3 -I work/WS7-duy/bg09/kiem_chung.py` |
| Chương 4 (4.1–4.3 · Bảng 4.1–4.2) | Cấu hình E1, A+, nhánh không chạy test, chỉ dẫn "kịch bản là chuẩn", lượt xác nhận, hạn mức | `EXPERIMENTS.md`, `DECISIONS.md`, `results/E1/README.md`, `results/Aplus2/README.md`, `results/*/quota_events.tsv`; commit giao thức: `91d5a36` (nhánh không chạy test), `86d2e2d` (chỉ dẫn "kịch bản là chuẩn"), `2e0602f` (lượt xác nhận) | `python3 work/WS7-duy/check_experiments.py`; `python3 -I work/WS7-duy/bg18_quota.py` |
| Chương 4 (4.5 · Bảng 4.4) | Phép kiểm định và khoảng tin cậy từng thí nghiệm | `tools/e1/analyze.py` (E1); `work/WS1-hoang/y1-mo-rong/tinh.py`, `tinh_m2.py` (chỉ dẫn "kịch bản là chuẩn"); `work/WS6-viet/xac_nhan/pipeline.py`, `analyze_final.py` & `work/WS7-duy/bg09/kiem_chung.py` (lượt xác nhận); `work/WS7-duy/aplus_vs_noise.py` (A+ so dao động); `work/WS7-duy/bao_cao/rq3_so.py` (RQ3) | `bash work/WS7-duy/bg14/make_tables.sh` (chạy lại trọn bộ 26 bước) |
| Chương 4 (4.6 · Mức dao động) | Độ ổn định hai lượt E1 và mốc so A+ | `work/WS7-duy/stability.md`, `work/WS7-duy/aplus_vs_noise.md` | `python3 work/WS7-duy/stability.py --check`; `python3 work/WS7-duy/aplus_vs_noise.py --check` |
| Chương 4 (4.7 · Bảng 4.5) | Ma trận đo hai tầng (benchmark và bộ phận) | `work/WS2-hien/fail_causes.csv`, `work/WS1-hoang/quan_sat/cong4.md`, `work/WS6-viet/xac_nhan/ket_qua.md`, `work/WS7-duy/ops.md`, `work/WS4-hao/pilot/`, `work/WS1-hoang/bg10/phieu_p1.md` | `python3 work/WS7-duy/ops.py --check`; `bash work/WS7-duy/bg14/make_tables.sh` |
| Chương 5.3 (5.3.2–5.3.3 · Bảng 5.8) | P(KC \| pass) và AUC theo project và gộp | `work/WS7-duy/bao_cao/rq3_so.md`, `results/E1/RESULTS.md` | `python3 -I work/WS7-duy/bao_cao/rq3_so.py` |
| Chương 5.3 (5.3.4–5.3.5 · Bảng 5.9) | Mutant sống theo vùng và trần cổng 4 trên dữ liệu cũ | `work/WS1-hoang/phan-tich-ca/e1_dat_chua_kc.py`, `work/WS1-hoang/quan_sat/cong4.py` | `python3 -I work/WS7-duy/bao_cao/rq3_so.py` (gọi kiểm tra lại cả hai script) |
| Chương 7 (7.1–7.4) | Tổng hợp kết quả, đính chính RQ1, đối chiếu độc lập lượt xác nhận và phân tích hậu nghiệm hai lần sinh | `work/WS7-duy/dong_gop.md`, `work/WS7-duy/bg09/doi_chieu.md`, `work/WS1-hoang/m2/dan_y_m2.md`, `work/WS1-hoang/quan_sat/cong1.md`, `work/WS1-hoang/bg09-best2/`, `work/WS1-hoang/y1-mo-rong/giao_thuc.md` | `python3 work/WS7-duy/dong_gop_so.py --check`; `python3 -I work/WS1-hoang/bg09-best2/tinh.py --check` |
| Phụ lục A (`phu_luc_credit_ai.md`) | Ma trận CRediT đủ 7/7 thành viên và khai báo AI | `work/WS1-hoang/credit_hoang.md`, `work/WS2-hien/bg15_credit.md`, `work/WS3-thuyanh/bg15_credit.md`, `work/WS4-hao/credit_hao.md`, `work/WS5-luu/credit_luu.md`, `work/WS6-viet/bg15_credit.md`, `work/WS7-duy/credit.md`, `CONTRIBUTIONS.md`, `AI_USAGE.md` | Tổng hợp trực tiếp từ 7 tệp tự khai báo |

## Phần dùng AI

Trợ lý AI hỗ trợ gom lại toàn bộ đường dẫn tệp, mã commit và script được tách ra khỏi phần thân các chương WS7 ngày 17/12/2026; Lê Hoàng Duy đối chiếu đường dẫn và chịu trách nhiệm bản cuối.
