# Bảng thí nghiệm và phân tích

Người làm: Lê Hoàng Duy (BG-02, `BAN_GIAO.md`) · Ngày: 08/12/2026 · AI hỗ trợ: Claude Code gom đường dẫn, mốc commit và dựng bảng từ các README của từng thí nghiệm; Duy duyệt từng dòng (xem "Phần dùng AI" cuối file).

Mỗi dòng là một thí nghiệm hoặc một phân tích. Cột "Giao thức" ghi file và commit; mốc giờ lấy từ `git log` và dòng đầu của `*.run_agent.log` (giờ +07).

## Loại bằng chứng

Chỉ có ba giá trị:

| Loại | Nghĩa |
|---|---|
| *theo giao thức* | Giao thức (chọn mẫu, chỉ số, phép kiểm) đã commit trước khi sinh test hoặc chấm |
| *mô tả* | Đếm, tính trung bình, mã hoá; không kiểm định, không có phép chính định trước |
| *sau khi xem số* | Phép phân tích hoặc cách chia nhóm chọn sau khi đã thấy kết quả. Chỉ là gợi ý, không dùng làm bằng chứng nhân quả |

Khi một dòng gộp nhiều phép mà loại khác nhau, cột "Ghi chú" nói rõ phép nào thuộc loại nào, và dòng lấy loại **yếu hơn**.

## Bảng

| Tên | RQ | Thư mục | Giao thức (file, commit) | Kết quả (file) | Loại bằng chứng | Trạng thái | Ghi chú |
|---|---|---|---|---|---|---|---|
| E1 (A so với B, lượt 1) | RQ1, RQ2, RQ3 | `results/E1/` | `PLAN.md` mục 5, `tools/overnight/sample.py`, commit `ba7948a` (18/11 09:54); sinh bắt đầu 10:00 | `results/E1/README.md`; `results/E1/runs/*/*/th/instances.jsonl` | *theo giao thức* | xong | 180 instance, seed 20261118. Phép chính: McNemar và cluster-bootstrap (`PLAN.md` mục 5) |
| E1r2 (lượt 2 của E1) | RQ1, RQ2, RQ3 | `results/E1r2/` | cùng giao thức E1 (cùng `results/E1/inputs/`) | `results/E1r2/README.md`; `results/E1r2/runs/*/*/th/instances.jsonl` | *theo giao thức* | xong | Lặp để đo mức dao động. Chờ reset hạn mức tuần 25/11 |
| E1rep, độ ổn định giữa hai lượt | RQ2, RQ4 | `results/E1rep/` | `tools/e1/repeats.py`, commit `0997f59` (20/11) | `results/E1rep/RESULTS.md`; `work/WS7-duy/stability.md` | *mô tả* | xong | Kappa, McNemar từng nhánh. `stability.py` do Duy tính độc lập, khớp |
| E1rep, phép gộp hai lượt | RQ2 | `results/E1rep/` | không có; `BAN_GIAO.md` mục 6 ghi "phân tích phụ, không định trước" | `results/E1rep/RESULTS.md` | *sau khi xem số* | xong | Số "KC +4,7 điểm khi gộp" thuộc phép này |
| Aplus (pilot A so với A+) | RQ4 | `results/Aplus/` | không có giao thức viết trước; 3 feature chọn khi đã thấy nhánh A ở E1 lượt 1 | `results/Aplus/README.md` | *sau khi xem số* | xong | 13 instance. Chỉ dùng để thử luồng, không so sánh |
| Aplus2 (A+ mẫu vừa) | RQ4 | `results/Aplus2/` | `tools/aplus/select_batch.py`, commit `72eb62a` (20/11 09:27); sinh bắt đầu 17:05 | `results/Aplus2/README.md`; `results/Aplus2/runs/*/*/th/instances.jsonl` | *theo giao thức* | xong | 45 instance, seed 20261120. Chỉ phần chọn mẫu là định trước; so sánh với A xem dòng "A+ so với dao động" |
| Aplus2r2 (A+ lượt 2) | RQ4 | `results/Aplus2r2/` | `results/Aplus2r2/README.md`, commit `59a9def` (20/11 18:35); sinh bắt đầu 18:57 | `results/Aplus2r2/runs/*/*/th/instances.jsonl`; `results/Aplus2r2/quota_events.tsv` | *theo giao thức* | xong | **6/45 instance bị chặn hạn mức rồi sinh lại** (BG-18, xem mục dưới). Khác máy và tài khoản so với A |
| A+ so với mức dao động | RQ4 | `work/WS7-duy/` | không có; định nghĩa chọn sau khi có số | `work/WS7-duy/aplus_vs_noise.md` | *sau khi xem số* | xong, Duy duyệt 24/11 | Phép hoán vị và độ nhạy bỏ instance bị sinh lại đều chọn sau khi thấy A+ lượt 2 dao động ở algorand-sdk |
| Chi phí vận hành | RQ4 | `work/WS7-duy/` | không có | `work/WS7-duy/ops.md`; `work/WS7-duy/ops_table.csv` | *mô tả* | xong v1 | Token, thời gian, hạn mức; từ `timings.tsv`, `quota*.tsv`, `llm_calls.tsv` |
| Mã hoá ca UT và đồng thuận | RQ4 | `work/WS3-thuyanh/` | mẫu chọn bằng `sample.py` (seed 20261118); kappa đo trước khi bàn ca lệch | `work/WS3-thuyanh/agreement.md`; `work/WS3-thuyanh/ut_codes.csv` | *mô tả* | xong | AI đề xuất nhãn, người duyệt. Kappa gộp 0,632 trước thống nhất |
| Ca UT so với kết quả A+ | RQ4 | `work/WS3-thuyanh/` | không có; cách chia nhóm Thuỳ Anh chốt 02/12 sau khi xem bảng | `work/WS3-thuyanh/ut_vs_aplus.md` | *sau khi xem số* | xong | Không dùng làm bằng chứng nhân quả |
| E2 (B-buggy) | RQ2 | `results/E2/` | `results/E2/README.md`, `tools/e2/select.py`, commit `2ebedb0` (20/11 18:43); sinh bắt đầu 21/11 09:56. Giao thức gán nhãn `work/WS2-hien/e2-protocol.md`, commit `c6166bf` (22/11, sau khi sinh, trước khi nhãn được chốt) | `work/WS2-hien/e2_results.md`; `work/WS1-hoang/e2-khung.md` | *theo giao thức* | xong | 30 instance, seed 20261121. Nhãn chốt ở `main` `3e1584b` |
| E2ctrl (đối chứng của E2) | RQ2 | `results/E2ctrl/` | `work/WS1-hoang/e2-khung.md`, commit `514b2bd` (22/11 11:47); sinh bắt đầu 11:50 | `work/WS2-hien/e2_results.md` | *theo giao thức* | xong | Khác E2 ở máy, tài khoản và ngày sinh; không quy mọi chênh lệch cho mutant |
| y-kien-1-2 (E2p, E2pctrl, B-norun) | RQ2 | `work/WS1-hoang/y-kien-1-2/` | `work/WS1-hoang/y-kien-1-2/giao_thuc.md`, commit `91d5a36` (26/11 00:47, trước phiên sinh theo `DECISIONS.md` 27/11) | `work/WS1-hoang/y-kien-1-2/ket_qua.md` | *theo giao thức* | xong, sơ bộ 1 lượt | Nhãn chép lỗi do AI đề xuất, Hoàng duyệt. Ngoại lệ quy tắc 4 ghi ở `DECISIONS.md` |
| y1-mo-rong (E2p so với E2o) | RQ2 | `work/WS1-hoang/y1-mo-rong/` | `work/WS1-hoang/y1-mo-rong/giao_thuc.md`, commit `86d2e2d` (28/11 01:17) | `work/WS1-hoang/y1-mo-rong/ket_qua.txt`; `work/WS1-hoang/y1-mo-rong/ket_qua_m2.txt` | *theo giao thức* | xong | 320 cặp, ba đợt (thu, chinh, m2). Báo động giả đi kèm số bắt lỗi (`BAN_GIAO.md` mục 6) |
| Nguyên nhân lượt trượt | RQ1 | `work/WS2-hien/` | không có | `work/WS2-hien/fail_causes.md`; `work/WS2-hien/fail_causes.csv` | *mô tả* | xong | 72/73 trượt ở khâu gọi API hoặc framework; phạm vi E1 hai lượt và A+ (BG-05) |
| Phân tích ca E1 (phiên có chạy thử test) | RQ1, RQ2 | `work/WS1-hoang/phan-tich-ca/` | không có | `work/WS1-hoang/phan-tich-ca/ket_qua.md` | *sau khi xem số* | xong | Trạng thái duyệt theo README của thư mục |
| DevBench (2 repo Java) | RQ1 | `results/DevBench/`, `work/WS4-hao/` | không có; chọn repo ở `work/WS4-hao/chon_repo.md` | `work/WS4-hao/rq1_devbench.csv`; `work/WS4-hao/do_phu.csv`; `work/WS4-hao/bao_cao/so_lieu.md` | *mô tả* | xong | `idcenter` và `java_heap`; case study bổ sung, không phải benchmark chính; báo cáo ở chương 6 (6.D), 5.1 trỏ sang |
| Hậu kiểm của Việt | RQ2 | `work/WS6-viet/post_hoc_analysis/` | không có | `work/WS6-viet/post_hoc_analysis/README.md` | *sau khi xem số* | xong | Theo tên thư mục và README |
| Quan sát `context.table` | RQ1, RQ3 | `work/WS1-hoang/quan_sat/` | không có | `work/WS1-hoang/quan_sat/README.md` | *sau khi xem số* | xong | 98/105 lượt trượt python-docx (93%). Chỉ đếm; trần lợi ích, không phải hiệu quả |
| Cổng 1: bỏ ca UT `khong_kiem_duoc` | RQ3, RQ4 | `work/WS1-hoang/quan_sat/` | không có | `work/WS1-hoang/quan_sat/cong1.md` | *sau khi xem số* | xong | Trần lợi ích; 7 instance chọn sau khi thấy A+ kém ở đó |
| Cổng 2: kiểm tĩnh algorand-sdk | RQ3, RQ4 | `work/WS1-hoang/quan_sat/` | cách đo ghi ở README trước, commit `7c5b759` | `work/WS1-hoang/quan_sat/cong2_algorand.md` | *sau khi xem số* | xong | Luật chọn sau khi xem số, nên là trần lợi ích |
| Cổng 4: chấm mutation chọn lọc | RQ3, RQ4 | `work/WS1-hoang/quan_sat/` | cách đo ghi ở README trước, commit `c2f4451` | `work/WS1-hoang/quan_sat/cong4.md` | *sau khi xem số* | xong | Chỉ mô tả, chạy trên dữ liệu cũ |
| Thử sửa tự động `context.table` | RQ3 | `work/WS1-hoang/quan_sat/` | cách làm ghi trước ở README, commit `9648801` (02/12 17:55) | `work/WS1-hoang/quan_sat/sua_context_table.md` | *sau khi xem số* | xong | Mô phỏng quality gate, ngoài mọi giao thức |
| y1-mo-rong sau cổng 2 | RQ2, RQ3 | `work/WS1-hoang/quan_sat/` | không có | `work/WS1-hoang/quan_sat/y1mr_sau_cong2.md` | *sau khi xem số* | xong | Kết quả chính vẫn là `ket_qua.txt` của y1-mo-rong |
| BG-08, giao thức lượt xác nhận cổng 2 và 4 | RQ3, RQ4 | `work/WS6-viet/xac_nhan/` | `work/WS6-viet/xac_nhan/giao_thuc.md`, gộp 09/12 ở `main` `2e0602f` (PR #29; Hoàng duyệt có điều kiện và sửa chỉ số chính thành KC ngoài mẫu) | `work/WS6-viet/xac_nhan/approval.json`, `work/WS6-viet/xac_nhan/preflight.py` (điều kiện trước khi sinh); kết quả ở dòng BG-09 | *theo giao thức* | xong; dùng cho BG-09 | Giao thức, không có số riêng; số ở dòng BG-09. Mốc "viết trước" là commit `2e0602f`. Sinh test chỉ bắt đầu sau `approval.json` và `preflight.py` |
| BG-09, lượt xác nhận | RQ3, RQ4 | `work/WS6-viet/xac_nhan/`; receipt chấm ở `work/WS1-hoang/bg09-may-chinh/runs/` | giao thức BG-08 (`2e0602f`), gộp trước khi sinh | `work/WS6-viet/xac_nhan/ket_qua.md` (#83, #84); đối chiếu độc lập `work/WS7-duy/bg09/doi_chieu.md` (#82) | *theo giao thức* | xong (Hoàng duyệt cuối 16/12) | *Theo giao thức* chỉ cho KC_ngoài (chỉ số chính); kết quả phụ là *mô tả* (Pass, recall, cảnh báo cổng 4, báo động giả, chi phí, bảng theo project). 38 cặp (loại `v2algodclient_responses` :55, :95 theo #38). KC_ngoài control 15/38, gates 24/38; 9/29/0; p = 0,015625; KTC 95% [+11,11; +36,84] điểm %. So hai nhánh đều dùng A+: không so trực tiếp với "đặc tả chi tiết hơn" |
| BG-09 hậu nghiệm: sinh hai lần so với bộ cổng (câu hỏi bảo vệ 1) | RQ3, RQ4 | `work/WS1-hoang/bg09-best2/` | kế hoạch commit trước chấm (`10a5e75`, 15/12), nhưng phân tích chọn sau khi thấy BG-09 | `work/WS1-hoang/bg09-best2/README.md`; `work/WS1-hoang/bg09-best2/ket_qua.json` | *sau khi xem số* | xong 15/12 (#102) | Mô tả, không kiểm định: hai lần sinh một lần (control + lượt sinh đầu gates) chọn bản tốt nhất đạt KC_ngoài 15/38 (11,43M token) so với gates 24/38 (9,03M token) |
| UTQ-01 ngoài mẫu (50 ca chưa dùng) | RQ4 | `work/WS3-thuyanh/utq01/ngoai_mau/` | `work/WS3-thuyanh/utq01/ngoai_mau/ke_hoach.md` (gán nhãn bước 2 trước khi chạy luật bước 3, #138) | `work/WS3-thuyanh/utq01/ngoai_mau/ket_qua.md`; `work/WS3-thuyanh/utq01/ngoai_mau/nhan_50.csv` | *mô tả* | xong 17/12 (#138) | 50 ca ngoài tập 415 (`lap_examples` 46, `ca_bien` 4, `khong_kiem_duoc` 0); luật `do_utq01.py` báo 1/50 (báo nhầm `txt-font-props` `TC-UT-0013`), chưa đo được recall trên dữ liệu mới |
| BG-10, đánh giá của người dùng bộ phận | RQ4 | `work/WS4-hao/pilot/`; `work/WS1-hoang/bg10/` | phiếu và quy tắc chọn ca Hào duyệt 12/12, gộp trước `ket_qua.md` (`8bfcb8e`, #76) | gói `work/WS4-hao/pilot/goi/` (#85); phiếu P1 ẩn danh `work/WS1-hoang/bg10/phieu_p1.md` (#113); `work/WS5-luu/bg10/tong_hop.md` (#126); `work/WS4-hao/bao_cao/ch6_bg10.md` (#125) | *mô tả* | xong phần chính (17/12) | Gửi gói 16/12, P1 trả lời 16/12 (trước hạn 10:00 18/12): L1–L4 = 5, 5, 4, 5, đủ M1–M3, đồng ý ẩn danh, 2 ca (N1, N3). Chỉ 1 người đánh giá (người phát triển công cụ), không khái quát cho cả bộ phận |

## BG-18: số instance A+ lượt 2 bị chặn hạn mức

Kết luận: **6/45**, đều ở algorand-sdk.

- Giảng viên ghi 6/45. `DECISIONS.md` ngày 21/11 ghi "4 lượt bị chặn hạn mức": ghi nhầm hoặc cũ, không khớp dữ liệu gốc. Dòng cũ giữ nguyên (không sửa lịch sử); đính chính bằng dòng mới ở `DECISIONS.md`.
- Nguồn đếm, độc lập với `aplus_vs_noise.py`:
  - `results/Aplus2r2/quota_events.tsv`: 6 dòng `kind = quota`, 6 `instance_id` khác nhau, một lần `wait_until 2026-11-20 22:03`.
  - `results/Aplus2r2/Aplus2r2-zeki-algorand-sdk.run_agent.log`: vòng 1 (19:03) sinh 21 instance rồi dừng `rc=1` sau 405 giây; vòng 2 (22:03) sinh lại đúng 6 instance, `rc=0`.
  - `results/Aplus2r2/Aplus2r2-zeki-algorand-sdk.gen_status.json`: `n = 21`, `predicted = 21`, `rounds = 2`, `resets_waited = 1`. `Aplus2r2-zeki-python-docx.gen_status.json`: 24 instance, 1 vòng, không chặn.
- 6 instance: `atomic_transaction_composer.feature:7`, `v2algodclient_paths.feature:83` và `:94`, `v2algodclient_responses.feature:5`, `:15` và `:65`.
- Phạm vi: chỉ lượt 2 của A+. Số "10 instance bị sinh lại ở bất kỳ lượt nào" trong `work/WS7-duy/aplus_vs_noise.md` (A lượt 1: 1, A lượt 2: 3, A+ lượt 1: 0, A+ lượt 2: 6) là phạm vi khác.
- Chạy lại: xem lệnh đếm trong `work/WS7-duy/README.md` (dòng BG-18).

## Chạy lại kiểm tra đường dẫn

`python3 -I work/WS7-duy/check_experiments.py` kiểm mọi đường dẫn trong cột "Thư mục" và "Kết quả" tồn tại, và mọi dòng thuộc `work/WS1-hoang/quan_sat/` ghi *sau khi xem số*.

## Phần dùng AI

Claude Code đọc README các thư mục thí nghiệm, lấy mốc commit và giờ sinh từ `git log` và `run_agent.log`, dựng bảng và đếm BG-18. Duy cần tự đọc lại: (1) cột "Loại bằng chứng" của từng dòng, nhất là Aplus2, E2 và y-kien-1-2, vì chúng phụ thuộc mốc giờ commit so với giờ sinh; (2) cột "Ghi chú" lấy số từ README, không tính lại ở đây.
