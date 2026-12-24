# Dữ liệu và mã nguồn

## Bối cảnh (chương 1), DevBench (mục 6.3) và ý kiến ban đầu của bộ phận (mục 6.4)


Đường dẫn tính từ gốc repo. Không script nào dưới đây gọi model hay chấm lại benchmark. Các script chỉ cần Python 3 với thư viện chuẩn, trừ bước đo JUnit (cần Docker và DevEval) và bước vẽ hình (cần XeLaTeX).

### Bối cảnh, AS-IS và TO-BE (chương 1)

- Biên bản phỏng vấn ẩn danh [B], gồm trả lời bổ sung ngày 14/12/2026 ở mục 8: `work/WS1-hoang/phong_van/bien_ban_phong_van.md`. Trả lời bổ sung [H]: `work/WS1-hoang/phong_van/tra_loi_bo_sung_H_14-12.md`.
- Mã hoá 27 đơn vị của biên bản thành sáu chủ đề (Bảng 3 của tệp): `work/WS4-hao/khao_sat/ma_hoa_chu_de.md`. Câu hỏi bổ sung gửi bộ phận: `work/WS4-hao/khao_sat/cau_hoi_bo_sung.md`.
- Đối chiếu hình AS-IS với bảng mã hoá và hình TO-BE: `work/WS4-hao/khao_sat/doi_chieu_as_is.md`, mục 3.
- Bảng chi tiết từng cổng của quy trình TO-BE (ai chạy, ngưỡng, kết quả đi đâu, ngoại lệ, nguồn từng ô): `work/WS4-hao/khao_sat/to_be.md`.
- Hình 1.2: `work/WS4-hao/bao_cao/hinh/to_be.tikz`; vẽ lại PDF, PNG bằng `bash work/WS4-hao/bao_cao/hinh/ve.sh`.
- Luật cổng 1 (UTQ-01) nhắc ở mục 1.5 và 6.4: báo nhầm trên 415 ca và đo 50 ca ngoài mẫu ở mục 6.1.6 (`work/WS3-thuyanh/bao_cao/ch6.md`); đo lại 108/109 ca sinh lại: `work/WS3-thuyanh/utq01/paths_109/ket_qua.md`. Chương 1 và mục 6.4 chỉ chép lại, không tính mới.

### Đặc tả UT trên tài liệu yêu cầu dạng PRD (mục 6.3)

- Bảng 6.7, 6.8, 6.9 và mọi số của mục: `python3 -I -B work/WS4-hao/bao_cao/so_lieu.py` (ra `work/WS4-hao/bao_cao/so_lieu.md`).
- Chọn repo và độ rõ PRD: `work/WS4-hao/chon_repo.md`, `work/WS4-hao/prd_review.md`. Bảng dữ liệu nền (build và test gốc của 5 repo): `work/WS5-luu/build_baseline.csv`. PRD gốc: `benchmark_data/java/<repo>/docs/PRD.md` trong repo DevEval, commit `bb593c1f`.
- Đầu vào cho công cụ BA tạo sinh: `work/WS4-hao/intake/idcenter.md`, `work/WS4-hao/intake/java_heap.md`. Kết quả lượt chạy công cụ (đặc tả UT, log vận hành, token, thời gian): `results/DevBench/`, xem `RUNINFO.md` trong thư mục đó.
- Quy tắc chuyển ca UT thành JUnit, viết trước khi có đặc tả: `work/WS4-hao/TASK.md`, Việc 4. JUnit và ghi chú từng ca (mức ánh xạ, nhãn `dac_ta_dung_prd`, cách hiểu, lần sửa ngày 25/11/2026): `work/WS4-hao/junit/idcenter/`, `work/WS4-hao/junit/java_heap/` (tệp `ghi_chu.csv`).
- Số chính thức: `work/WS5-luu/junit_hao/` (`ket_qua_ca_ut.csv`, `do_phu.csv`). Bản đo đối chiếu: `work/WS4-hao/run.sh`, `work/WS4-hao/parse_rq1.py`, kết quả ở `work/WS4-hao/rq1_devbench.csv` và `work/WS4-hao/do_phu.csv`. Đo lại (cần Docker và DevEval): `DEVEVAL=<thư mục DevEval> bash work/WS4-hao/run.sh`.
- Quy ước đếm lượt *sau* của java_heap (tổng 34, bỏ qua 12, 22 chạy và đạt): `DECISIONS.md`, ngày 01/12/2026.
- Số 72/73 của Req2Test-Bench dùng để so sánh: `work/WS2-hien/fail_causes.md`.

### Ý kiến ban đầu của người phát triển công cụ ở bộ phận (mục 6.4)

- Quy tắc chọn ca, chốt ngày 12/12 (commit `8bfcb8e`), trước báo cáo kết quả tổng hợp ngày 14/12; kết quả thô của 20 cặp python-docx đã có trong kho từ 11/12 (commit `af07bac8`): `work/WS4-hao/pilot/README.md`. Áp quy tắc: `python3 -B work/WS4-hao/pilot/chon_ca.py chon --vao work/WS4-hao/pilot/goi/cap.tsv --ra work/WS4-hao/pilot/goi` (ra `chon_ca.md`, `chon_ca.json`).
- Gói gửi người đánh giá: `work/WS4-hao/pilot/goi/` (`01_giai_thich.md`, `02_so_lieu.md`, `ca_N1.md`, `ca_N3.md`), dựng bằng `python3 -B work/WS4-hao/pilot/dung_goi.py`. Số tổng hợp trong gói chép nguyên từ `work/WS6-viet/xac_nhan/ket_qua.md`, mục 4 và 5.
- Phiếu đánh giá: `work/WS4-hao/pilot/phieu_danh_gia.md`. Câu trả lời của P1 (16/12/2026), chép nguyên: `work/WS1-hoang/bg10/phieu_p1.md`. Tổng hợp phiếu: `work/WS4-hao/pilot/tong_hop.md`.
- Người đánh giá tự chạy lại CLI của bộ kiểm chứng ở chế độ ngoại tuyến: `work/WS6-viet/gates_offline/replay_p1/summary.json` (xem thêm phụ lục của phần lượt xác nhận).
- Biên bản ghi nhận của bộ phận, ký ngày 18/12/2026 (bản ẩn danh; bản gốc nộp riêng cho giảng viên): `Confirmation/README.md`.

## Tổng quan (chương 2), mục 3.2 và mục 5.1




Table: Nguồn dữ liệu và script tái lập của chương 2, mục 3.2 và mục 5.1.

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

## Thiết kế nghiên cứu (mục 3.1, 3.3, chương 4), RQ3 (mục 5.3) và thảo luận (chương 7)




Đường dẫn tính từ gốc kho mã nguồn. Không script nào dưới đây gọi mô hình hay chấm lại benchmark; toàn bộ chạy bằng Python 3 với thư viện chuẩn.

### Câu hỏi nghiên cứu, đóng góp và thiết kế thực nghiệm (mục 3.1, 3.3 và chương 4)

- Bộ câu hỏi RQ1–RQ4, đóng góp C1–C4 và loại bằng chứng (Bảng 3.1–3.2): `PLAN.md` (mục 5), `work/WS7-duy/dong_gop.md`, `EXPERIMENTS.md`; kiểm tra lại bằng `python3 work/WS7-duy/dong_gop_so.py --check` và `python3 -I work/WS7-duy/bg09/kiem_chung.py`.
- Cấu hình thí nghiệm, mẫu, hạn mức và commit giao thức (mục 4.1–4.3, Bảng 4.1–4.2): `EXPERIMENTS.md`, `DECISIONS.md`, `results/E1/README.md`, `results/Aplus2/README.md`, `results/*/quota_events.tsv`; commit giao thức: `91d5a36` (nhánh thấy code nhưng không chạy test), `86d2e2d` (thí nghiệm chỉ dẫn "kịch bản là chuẩn"), `2e0602f` (lượt xác nhận). Kiểm tra lại bằng `python3 work/WS7-duy/check_experiments.py` và `python3 -I work/WS7-duy/bg18_quota.py`.
- Phép kiểm định và khoảng tin cậy từng thí nghiệm (mục 4.5, Bảng 4.4): `tools/e1/analyze.py` (E1); `work/WS1-hoang/y1-mo-rong/tinh.py`, `tinh_m2.py` (thí nghiệm chỉ dẫn "kịch bản là chuẩn"); `work/WS6-viet/xac_nhan/pipeline.py`, `analyze_final.py` và `work/WS7-duy/bg09/kiem_chung.py` (lượt xác nhận); `work/WS7-duy/aplus_vs_noise.py` (A+ so mức dao động); `work/WS7-duy/bao_cao/rq3_so.py` (RQ3). Chạy lại trọn bộ 26 bước bằng `bash work/WS7-duy/bg14/make_tables.sh`.
- Độ ổn định hai lượt E1 và mốc so sánh A+ (mục 4.6): `work/WS7-duy/stability.md`, `work/WS7-duy/aplus_vs_noise.md`; kiểm tra bằng `python3 work/WS7-duy/stability.py --check` và `python3 work/WS7-duy/aplus_vs_noise.py --check`.
- Ma trận đo hai tầng (mục 4.7, Bảng 4.5): `work/WS2-hien/fail_causes.csv`, `work/WS1-hoang/quan_sat/cong4.md`, `work/WS6-viet/xac_nhan/ket_qua.md`, `work/WS7-duy/ops.md`, `work/WS4-hao/pilot/`, `work/WS1-hoang/bg10/phieu_p1.md`; kiểm tra chi phí bằng `python3 work/WS7-duy/ops.py --check`.

### Kết quả RQ3 (mục 5.3)

- Xác suất `P(KC | pass)` và AUC theo từng dự án và gộp (mục 5.3.2–5.3.3, Bảng 5.8): `work/WS7-duy/bao_cao/rq3_so.md`, `results/E1/RESULTS.md`; chạy lại bằng `python3 -I work/WS7-duy/bao_cao/rq3_so.py`.
- Phân loại mutant sống theo vùng và trần lợi ích cổng 4 trên dữ liệu cũ (mục 5.3.4–5.3.5, Bảng 5.9): `work/WS1-hoang/phan-tich-ca/e1_dat_chua_kc.py`, `work/WS1-hoang/quan_sat/cong4.py` (được `rq3_so.py` chạy lại và đối chiếu khớp).

### Thảo luận và phụ lục đóng góp (chương 7 và phụ lục A)

- Tổng hợp kết quả, đính chính RQ1, đối chiếu độc lập lượt xác nhận và phân tích hậu nghiệm hai lần sinh (mục 7.1–7.4): `work/WS7-duy/dong_gop.md`, `work/WS7-duy/bg09/doi_chieu.md`, `work/WS1-hoang/m2/dan_y_m2.md`, `work/WS1-hoang/quan_sat/cong1.md`, `work/WS1-hoang/bg09-best2/`, `work/WS1-hoang/y1-mo-rong/giao_thuc.md`; kiểm tra bằng `python3 work/WS7-duy/dong_gop_so.py --check` và `python3 -I work/WS1-hoang/bg09-best2/tinh.py --check`.
- Ma trận CRediT đủ 7/7 thành viên và khai báo AI (Phụ lục A, Bảng A.1): tổng hợp từ 7 tệp tự khai báo `work/WS1-hoang/credit_hoang.md`, `work/WS2-hien/bg15_credit.md`, `work/WS3-thuyanh/bg15_credit.md`, `work/WS4-hao/credit_hao.md`, `work/WS5-luu/credit_luu.md`, `work/WS6-viet/bg15_credit.md`, `work/WS7-duy/credit.md`, đồng bộ với `CONTRIBUTIONS.md` và `AI_USAGE.md`.

## RQ2 (mục 5.2) và lượt xác nhận (mục 6.2)


Các đường dẫn dưới đây tính từ thư mục gốc của kho mã nguồn. Để đối chiếu số liệu trong báo cáo, chạy các lệnh tại thư mục này trên dữ liệu và nhật ký đã lưu.

### RQ2 — Ảnh hưởng của mã nguồn và chỉ dẫn ưu tiên kịch bản

- Hai lượt E1, kết quả cặp: `results/E1rep/RESULTS.md`; phép tính theo giao thức: `tools/e1/analyze.py`; đối chiếu: `work/WS7-duy/dong_gop.md`.
- E2: `work/WS2-hien/e2_results.md`; nhánh không chạy thử: `work/WS1-hoang/y-kien-1-2/ket_qua.md`; thí nghiệm chỉ dẫn “kịch bản là chuẩn”: `work/WS1-hoang/y1-mo-rong/ket_qua.txt` và `work/WS1-hoang/y1-mo-rong/ket_qua_m2.txt`.
- Tái lập RQ2 từ gốc: `python3 -B work/WS6-viet/bao_cao/so_lieu.py`.

### Lượt xác nhận bộ kiểm chứng G2/G4

- Giao thức, kết quả và ghi chú hậu nghiệm: `work/WS6-viet/xac_nhan/giao_thuc.md`, `work/WS6-viet/xac_nhan/ket_qua.md`; biên bản kiểm độc lập: `work/WS7-duy/bg09/doi_chieu.md`.
- Kết quả theo giao thức: `python3 -B work/WS6-viet/xac_nhan/analyze_final.py`; phân tích mô tả theo đường sửa: `python3 -B work/WS6-viet/xac_nhan/repair_paths.py`.
- Đối chiếu hậu nghiệm cảnh báo trước sửa G4: `work/WS6-viet/xac_nhan/check_pre_g4.py`; chi tiết và phép tái lập phân loại sai khác: `work/WS6-viet/test_diff/summary.json`, `work/WS6-viet/test_diff/analyze_diff.py` (xem hướng dẫn trong README cùng thư mục).
- Đối chiếu hai lượt sinh có sẵn: `work/WS1-hoang/bg09-best2/ket_qua.json` và `work/WS1-hoang/bg09-best2/tinh.py` với `--check`; kiểm lại bảng số bổ sung: `python3 -B work/WS6-viet/test_diff/check_followup.py`.
- Trong lần chạy thử ngoại tuyến tại bộ phận, người phát triển công cụ đã nhập lại kết quả có sẵn mà không chạy lại kiểm thử hay chấm lại. Xem kết quả tổng hợp tại `work/WS6-viet/gates_offline/replay_p1/summary.json` và chi tiết từng trường hợp tại `work/WS6-viet/gates_offline/replay_p1/instances.tsv`.

Hình ngay sau Bảng 5.5 và Bảng 6.6 được sinh từ các dòng bảng bằng `python3 -B work/WS6-viet/bao_cao/figures/make_figures.py`; dùng `--check` để kiểm SVG mà không ghi lại. Không gọi model, không chấm lại benchmark.

## Đặc tả UT (mục 6.1) và đối chiếu với bài gốc (mục 5.1.5)


Đường dẫn tính từ gốc repo. Không script nào gọi model hay chấm lại benchmark; chỉ cần Python 3 với thư viện chuẩn.

### Mã hoá 415 ca UT và độ tin cậy của nhãn (mục 6.1.2 đến 6.1.4)

- Bộ mã hoá 5 nhãn, thứ tự ưu tiên và các luật ranh giới: `work/WS3-thuyanh/codebook.md`.
- Nhãn và lý do từng ca, cột `duyet_boi`: `work/WS3-thuyanh/ut_codes.csv`.
- Đặc tả UT gốc: thư mục `json/test_ut/` của từng feature trong `results/Aplus/` (pilot) và `results/Aplus2/` (mẫu vừa).
- Số của Bảng 6.1, 6.2: `python3 work/WS3-thuyanh/bao_cao/so_lieu_chuong.py` (ra `so_lieu_chuong.md`); danh sách ca theo nhãn: `python3 work/WS3-thuyanh/tach_theo_nhan.py` (ra `ut_theo_nhan.md`).
- Mẫu 51 ca mã hoá lại (seed 20261118): `work/WS3-thuyanh/sample.py`; đồng thuận (Bảng 6.3): `python3 work/WS3-thuyanh/agreement.py` (ra `agreement.md`), đọc hai bản mã hoá lại `work/WS2-hien/ut_recode.csv` và `work/WS1-hoang/recode_Aplus2/ut_recode_Aplus2.csv`.

### A+ so với A (mục 6.1.5)

- Kết quả từng instance: `results/E1/runs/*/*/th/instances.jsonl`, `results/E1r2/runs/*/*/th/instances.jsonl` (nhánh A), `results/Aplus2/` và `results/Aplus2r2/` (nhánh A+).
- Bảng 6.4, 6.5 và nối nhãn với kết quả: `python3 work/WS3-thuyanh/ut_vs_aplus.py` (ra `ut_vs_aplus.md`).
- Phân tích mức dao động giữa hai lượt: `work/WS7-duy/aplus_vs_noise.md`.
- Cách so với mức dao động được chọn sau khi xem số: `EXPERIMENTS.md`, dòng "A+ so với mức dao động".
- Hạn mức ở A+ lượt 2 (6/45 instance sinh lại): `results/Aplus2r2/quota_events.tsv`.

### Luật UTQ-01 (mục 6.1.6)

- Mô tả luật và số đo bằng mã của công cụ: `work/WS1-hoang/cong1-cong-cu/README.md`, `work/WS1-hoang/cong1-cong-cu/cong1_ket_qua.md`.
- Bản viết lại theo mô tả, đối chiếu với công cụ trên 415 ca: `python3 work/WS3-thuyanh/utq01/do_utq01.py` (ra `work/WS3-thuyanh/utq01/utq01_doi_chieu.md`).
- Đo ngoài mẫu 50 ca, theo thứ tự commit chọn mẫu, gán nhãn, chạy luật: `work/WS3-thuyanh/utq01/ngoai_mau/` (`ke_hoach.md`, `chon_mau.py`, `mau_50.csv`, `nhan_50.csv`, `chay_luat.py`, `ket_qua.md`). Đặc tả UT nguồn: `work/WS6-viet/xac_nhan/bg09/specs/export/`.
- Đo lại trên 109 ca sinh lại của hai feature `*_paths`, theo thứ tự commit kế hoạch, gán nhãn, chạy luật: `work/WS3-thuyanh/utq01/paths_109/` (`ke_hoach.md`, `danh_sach.py`, `ca_109.csv`, `nhan_109.csv`, `duyet_bang_tinh.csv`, `chay_luat.py`, `ket_qua.md`). Chạy lại: `python3 work/WS3-thuyanh/utq01/paths_109/chay_luat.py`.

### Đối chiếu với bài Req2Test-Bench gốc (mục 5.1.5)

- Số theo dự án đọc từ Hình 3 của bài: `python3 work/WS3-thuyanh/doi_chieu_bai_goc.py` (ra `doi_chieu_bai_goc.md`).
- Đo lại trên ảnh của Hình 3: `python3 work/WS3-thuyanh/kiem_hinh3.py` (ra `kiem_hinh3.md`).
