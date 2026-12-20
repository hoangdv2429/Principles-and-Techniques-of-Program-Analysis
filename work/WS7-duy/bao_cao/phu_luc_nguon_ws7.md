# Dữ liệu và mã nguồn của phần thiết kế nghiên cứu (mục 3.1, 3.3, chương 4), RQ3 (mục 5.3) và thảo luận (chương 7)

Người viết: Lê Hoàng Duy (WS7) · Ngày: 17/12/2026 (sửa định dạng cho `ghep.py` ngày 20/12/2026).

> **Ghi chú khi ghép (xoá khi ghép):** tệp này gom toàn bộ tên tệp, mã commit giao thức và script đã tách ra khỏi phần thân Chương 3 (3.1, 3.3), Chương 4, Mục 5.3, Chương 7 và Phụ lục A theo thống nhất trên `#54`. Dùng 3 tiểu mục và danh sách gạch đầu dòng đồng bộ với `phu_luc_nguon.md` của WS4/WS6/WS3 để không phát sinh cảnh báo ghép bảng không đầu đề hay mục chỉ có 1 tiểu mục.

Đường dẫn tính từ gốc kho mã nguồn. Không script nào dưới đây gọi mô hình hay chấm lại benchmark; toàn bộ chạy bằng Python 3 với thư viện chuẩn.

## Câu hỏi nghiên cứu, đóng góp và thiết kế thực nghiệm (mục 3.1, 3.3 và chương 4)

- Bộ câu hỏi RQ1–RQ4, đóng góp C1–C4 và loại bằng chứng (Bảng 3.1–3.2): `PLAN.md` (mục 5), `work/WS7-duy/dong_gop.md`, `EXPERIMENTS.md`; kiểm tra lại bằng `python3 work/WS7-duy/dong_gop_so.py --check` và `python3 -I work/WS7-duy/bg09/kiem_chung.py`.
- Cấu hình thí nghiệm, mẫu, hạn mức và commit giao thức (mục 4.1–4.3, Bảng 4.1–4.2): `EXPERIMENTS.md`, `DECISIONS.md`, `results/E1/README.md`, `results/Aplus2/README.md`, `results/*/quota_events.tsv`; commit giao thức: `91d5a36` (nhánh thấy code nhưng không chạy test), `86d2e2d` (thí nghiệm chỉ dẫn "kịch bản là chuẩn"), `2e0602f` (lượt xác nhận). Kiểm tra lại bằng `python3 work/WS7-duy/check_experiments.py` và `python3 -I work/WS7-duy/bg18_quota.py`.
- Phép kiểm định và khoảng tin cậy từng thí nghiệm (mục 4.5, Bảng 4.4): `tools/e1/analyze.py` (E1); `work/WS1-hoang/y1-mo-rong/tinh.py`, `tinh_m2.py` (thí nghiệm chỉ dẫn "kịch bản là chuẩn"); `work/WS6-viet/xac_nhan/pipeline.py`, `analyze_final.py` và `work/WS7-duy/bg09/kiem_chung.py` (lượt xác nhận); `work/WS7-duy/aplus_vs_noise.py` (A+ so mức dao động); `work/WS7-duy/bao_cao/rq3_so.py` (RQ3). Chạy lại trọn bộ 26 bước bằng `bash work/WS7-duy/bg14/make_tables.sh`.
- Độ ổn định hai lượt E1 và mốc so sánh A+ (mục 4.6): `work/WS7-duy/stability.md`, `work/WS7-duy/aplus_vs_noise.md`; kiểm tra bằng `python3 work/WS7-duy/stability.py --check` và `python3 work/WS7-duy/aplus_vs_noise.py --check`.
- Ma trận đo hai tầng (mục 4.7, Bảng 4.5): `work/WS2-hien/fail_causes.csv`, `work/WS1-hoang/quan_sat/cong4.md`, `work/WS6-viet/xac_nhan/ket_qua.md`, `work/WS7-duy/ops.md`, `work/WS4-hao/pilot/`, `work/WS1-hoang/bg10/phieu_p1.md`; kiểm tra chi phí bằng `python3 work/WS7-duy/ops.py --check`.

## Kết quả RQ3 (mục 5.3)

- Xác suất `P(KC | pass)` và AUC theo từng dự án và gộp (mục 5.3.2–5.3.3, Bảng 5.8): `work/WS7-duy/bao_cao/rq3_so.md`, `results/E1/RESULTS.md`; chạy lại bằng `python3 -I work/WS7-duy/bao_cao/rq3_so.py`.
- Phân loại mutant sống theo vùng và trần lợi ích cổng 4 trên dữ liệu cũ (mục 5.3.4–5.3.5, Bảng 5.9): `work/WS1-hoang/phan-tich-ca/e1_dat_chua_kc.py`, `work/WS1-hoang/quan_sat/cong4.py` (được `rq3_so.py` chạy lại và đối chiếu khớp).

## Thảo luận và phụ lục đóng góp (chương 7 và phụ lục A)

- Tổng hợp kết quả, đính chính RQ1, đối chiếu độc lập lượt xác nhận và phân tích hậu nghiệm hai lần sinh (mục 7.1–7.4): `work/WS7-duy/dong_gop.md`, `work/WS7-duy/bg09/doi_chieu.md`, `work/WS1-hoang/m2/dan_y_m2.md`, `work/WS1-hoang/quan_sat/cong1.md`, `work/WS1-hoang/bg09-best2/`, `work/WS1-hoang/y1-mo-rong/giao_thuc.md`; kiểm tra bằng `python3 work/WS7-duy/dong_gop_so.py --check` và `python3 -I work/WS1-hoang/bg09-best2/tinh.py --check`.
- Ma trận CRediT đủ 7/7 thành viên và khai báo AI (Phụ lục A, Bảng A.1): tổng hợp từ 7 tệp tự khai báo `work/WS1-hoang/credit_hoang.md`, `work/WS2-hien/bg15_credit.md`, `work/WS3-thuyanh/bg15_credit.md`, `work/WS4-hao/credit_hao.md`, `work/WS5-luu/credit_luu.md`, `work/WS6-viet/bg15_credit.md`, `work/WS7-duy/credit.md`, đồng bộ với `CONTRIBUTIONS.md` và `AI_USAGE.md`.

## Phần dùng AI

Trợ lý AI hỗ trợ gom lại toàn bộ đường dẫn tệp, mã commit và script được tách ra khỏi phần thân các chương WS7 ngày 17/12/2026 và chuyển sang 3 tiểu mục danh sách ngày 20/12/2026 để khớp quy cách `ghep.py`; Lê Hoàng Duy đối chiếu đường dẫn và chịu trách nhiệm bản cuối.
