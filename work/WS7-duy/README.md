# WS7 · Số liệu vận hành và độ ổn định (Lê Hoàng Duy)

| Sản phẩm | Ngày | Đầu vào | Chạy lại | Trạng thái |
|---|---|---|---|---|
| `ops.py`, `ops.md`, `ops_table.csv`, `ops_masterba.csv`: bảng vận hành v1 (việc 1) | 21/11/2026 | `results/{E1,E1r2,Aplus,Aplus2,Aplus2r2}/` gồm `timings.tsv`, `quota.tsv`, `quota_events.tsv`, `llm_calls.tsv`, `*.gen_status.json`, `logs/batch.log`, `logs/eval.log` | `python work/WS7-duy/ops.py` (kiểm tra: `--check`) | xong v1 |
| `stability.py`, `stability.md`: độ ổn định 2 lượt E1, kiểm chứng độc lập (việc 2) | 21/11/2026 | `results/E1/runs/*/*/th/instances.jsonl`, `results/E1r2/runs/*/*/th/instances.jsonl`; đối chiếu sau với `results/E1rep/RESULTS.md` | `python work/WS7-duy/stability.py` (kiểm tra: `--check`) | xong |
| `aplus_vs_noise.py`, `aplus_vs_noise.md`: A+ so với mức dao động giữa các lượt (việc 3) | 23/11/2026 | `instances.jsonl` của `results/{E1,E1r2}` (nhánh A), `results/{Aplus2,Aplus2r2}`; `quota_events.tsv` của 4 thí nghiệm | `python work/WS7-duy/aplus_vs_noise.py` (kiểm tra: `--check`) | xong, Duy đã duyệt 24/11 |
| `m2/script.md`: lời nói cho slide 9, 13, 15, 21 và phụ lục 35–36 của deck M2 chung (việc 4) | 25/11/2026 | deck `bao-cao-tien-do-2-1TT-25-11-v4.pptx` (Hoàng dựng, số theo `main` `861025c` và `work/WS1-hoang/phan-tich-ca/ket_qua.md`); `stability.md`, `ops.md`, `aplus_vs_noise.md` | số trong lời nói kiểm bằng `--check` của ba script (bảng nguồn cuối `m2/script.md`) | xong. Duy đã đọc và dùng khi trình bày M2; M2 đã qua, đóng việc 4 |
| `e2-seed.sha256`, `e2_pack.sha256`, `e2-goi/`: gói gán nhãn E2 mù lượt (việc 5) | 23/11/2026 | `results/E2/`, `results/E2ctrl/` (chỉ ca cần gán nhãn), `results/E2/inputs/{Bbuggy.tasks.jsonl,mutants.json,sample.tsv}`; danh sách ca từ `work/WS2-hien/e2_analysis.py` | sau khi nhãn được chốt: `python work/WS7-duy/e2_pack.py pack ...` với seed đã công bố (lệnh đầy đủ ở đầu `e2_pack.py`) | xong. Nhãn chốt ở `main` `3e1584b`; đã công bố `e2-seed.txt` (một dòng `<seed>:<salt>`), `e2_pack.py`, `e2-key.csv` (giao thức mục 4.1 bước 7) |

## Giai đoạn cuối (`BAN_GIAO.md`, từ 08/12/2026)

Trạng thái cập nhật 15/12/2026 (theo lịch nộp 19/12 ở `#54`). Việc điều phối: kiểm nhánh và gộp PR bằng merge commit sau 5 phép kiểm, báo Hoàng mỗi tối 3 dòng, biên bản ở `hop/`.

| Mã | Hạn (#54) | Việc của Duy | Trạng thái 15/12 | Còn phải làm |
|---|---|---|---|---|
| BG-01 | 09/12 | Sửa `README.md`, `PLAN.md` mục 5 sang bộ RQ1–RQ4 | **xong 09/12** (#31) | – |
| BG-02 | 10/12 | `EXPERIMENTS.md` ở gốc repo | **xong** (#31; cập nhật BG-08/09/10 ở `#99`), `check_experiments.py` đạt | Cập nhật dòng BG-10 khi có phiếu P1 / mốc 12:00 18/12 |
| BG-18 | 10/12 | Chốt số instance A+ lượt 2 bị chặn hạn mức rồi sinh lại | **xong 08/12:** **6/45** (`bg18_quota.py`, 3 nguồn khớp) | – |
| BG-04 | 13/12 | `dong_gop.md` (C1–C4, ma trận đo hai tầng) | **xong** (#43; cập nhật BG-09 ở `#99`, `dong_gop_so.py --check` đạt) | – |
| BG-08 | 11/12 | Cùng Việt rà giao thức lượt xác nhận cổng 2 và 4 | **xong 09/12** (#29) | – |
| BG-09 | 14/12 | Kiểm chứng độc lập số chính | **xong 14/12** (`bg09/kiem_chung.py`, `bg09/doi_chieu.md`, #82) | – |
| BG-11 | 16/12 | Chương 3 (3.1, 3.3), 4, 5.3, 7 (`bao_cao/`) | **xong P0 15/12** (#99 + cập nhật threat 7.4.2–7.4.3, đầu đề 5 bảng, `phu_luc_credit_ai.md`) | Rà theo bản PDF ghép mới của Lưu |
| BG-12 | 16–18/12 | Rà soát cách viết số liệu từng chương theo checklist mục 6 | **vòng 1 xong 15/12** (`bg12/ra_soat_vong1.md`) | Rà vòng cuối trước 12:00 18/12 (kèm ch8, BG-10) |
| BG-15 | 16/12 | Gom bảng CRediT và khai báo AI (`credit.md`, `bao_cao/phu_luc_credit_ai.md`) | **bản gom 6/7 người xong 15/12** (#100 + phụ lục báo cáo) | Chờ Hoàng tự ghi, chốt dòng "[ghi khi xong]" và xác nhận nhóm trước 18/12 |
| BG-14 | 16–18/12 | `make_tables.sh`, làm sạch repo, tag `v1.0-report` (cùng Lưu) | **`make_tables.sh` xong 15/12** (#100, 25/26 đạt; chờ `#104` và `#106`) | Chạy lại 26/26; cùng Lưu dựng repo công bố một commit và tag `v1.0-report` ngày 18/12 |
| BG-19 | 16/12 | Slide bảo vệ và lời nói phần Duy (`bao_ve/`) | **xong 15/12** (#100) | Tập dượt theo lịch Hoàng báo |
| BG-13 | 18/12 | Phần tiếng Anh của Duy cho bản arXiv (`arxiv/`) | **nháp xong 15/12** (5 mục + README) | Rà cùng Hoàng khi ghép bản arXiv chung (nộp 19/12) |

Gộp PR từ 08/12: #28 (Hiền, BG-01 và BG-05, `597b67b`) và #30 (Thuỳ Anh, BG-16 và BG-17, `53748fe`). Số trong #30 kiểm lại: `agreement.py` và KC theo dự án của nhánh A khớp. Chưa kiểm: số theo dự án của bài gốc ở BG-17 (cần `pdfplumber` và PDF).

Cột trạng thái trong `BAN_GIAO.md` đã cập nhật 08/12 cho BG-01, 02, 05, 16, 17, 18 (PR #31).

Chỉ cần Python 3 (thư viện chuẩn). Không chạy benchmark hay Codex.

## Phần dùng AI

- Việc 1: Claude Code (Claude Opus 5.5) đọc định dạng log, viết `ops.py` và bản nháp `ops.md`. Mục cần chú ý: khử trùng phiên trong `quota.tsv`, quy ước lấy chênh lệch phần trăm hạn mức, cách cắt thời gian chờ.
- AI đã kiểm chéo (người làm cần tự xác nhận trước khi commit): số instance khớp `gen_status.json` (180 mỗi nhánh mỗi lượt E1, 45 ở A+ mẫu vừa); Δ khung tuần khớp với phép trừ tay phần trăm đầu/cuối (xem `ops.md`, mục "Quy ước tính hạn mức").
- Việc 2: Claude Code chốt định nghĩa, viết `stability.py` và chạy ra số trước, rồi mới mở `results/E1rep/RESULTS.md` và `tools/e1/repeats.py` để đối chiếu. Mọi số đều khớp; chỗ khác duy nhất là cách gọi tên "đổi chiều" (xem `stability.md`). Người làm cần tự đọc lại các định nghĩa và kết luận.
- Việc 5: Claude Code viết `e2_pack.py` và chạy thử trên E1-A / E1r2-A (180 instance, diff mutant giả) trước khi mở E2: đóng gói hai lần ra giống hệt, đã xoá ngày giờ chấm ở các ca algorand, assertion giữ nguyên, quét đạt và bắt được dấu vết cài thử. Hash seed và hash script được push (commit `7c20e03`, PR #8) trước khi mở E2. Seed do script sinh, chỉ in hash, không đưa vào chat AI. AI chạy bước thống kê chưa có nhãn và đóng gói; kết quả thống kê, seed và bảng giải mã ở ngoài repo, không in số theo lượt. Kiểm thêm: danh sách ca trong gói khớp mục "Ca cần gán nhãn" của `e2_analysis.py`; không có dòng log nào chỉ xuất hiện ở một lượt (≥ 3 instance). Gói không có ca nào cần gán nhãn, nên `e2-goi/` chỉ có `e2_labels.csv` với dòng tiêu đề (giao thức mục 4.2 bước 5 đã tính trường hợp này). Đã kiểm đây không phải do đọc thiếu dữ liệu: mỗi lượt có đủ thư mục run và 30 instance, không có ca loại 5.
- Việc 5, bước công bố (23/11, sau khi nhãn chốt ở `3e1584b`): AI kiểm hash của `e2_pack.py` khớp `e2_pack.sha256`, hash của `e2-seed.txt` khớp `e2-seed.sha256`, rồi dựng lại gói từ seed đã công bố: gói và `e2-key.csv` giống hệt bản đã giao và bản giữ ngoài repo. Kiểm lại: `python work/WS7-duy/e2_pack.py hash-file work/WS7-duy/e2_pack.py`, `python work/WS7-duy/e2_pack.py hash-secret work/WS7-duy/e2-seed.txt`.
- Việc 4: Claude Code đọc deck chung, soạn lời nói cho slide 9, 13, 15, 21; đối chiếu các số do Duy tự làm với `stability.md`, `ops.md`, `aplus_vs_noise.md` (khớp), rồi soạn `m2/script.md`. Duy đã đọc và dùng bản này khi trình bày M2.
- Việc 3: Claude Code chọn định nghĩa, viết `aplus_vs_noise.py`, chạy ra số, đối chiếu số đạt với `report.md` của benchmark (khớp) và soạn `aplus_vs_noise.md`. Phép độ nhạy bỏ instance bị chặn hạn mức rồi sinh lại là hậu kiểm, thêm sau khi xem số. Duy đã đọc và duyệt định nghĩa, các bảng và phần đọc kết quả (24/11/2026).
- Giai đoạn cuối (08/12): Claude Code viết `bg18_quota.py` và `check_experiments.py`, dựng `EXPERIMENTS.md` từ README các thư mục thí nghiệm, mốc commit (`git log`) và giờ sinh (`run_agent.log`), sửa `PLAN.md` mục 5 theo bộ RQ đã duyệt, kiểm 5 phép cho PR #28 và #30 (chạy lại `fail_causes.py`, `agreement.py`, và tự tính KC theo dự án từ `instances.jsonl`). Duy cần tự xác nhận trước khi gộp: cột "Loại bằng chứng" trong `EXPERIMENTS.md`, và đối chiếu số 6/45 của BG-18 với `results/Aplus2r2/`.
- Giai đoạn cuối (14–15/12): trợ lý AI (Claude Code và Antigravity) hỗ trợ soạn nháp các chương báo cáo (`bao_cao/`), bổ sung threat 7.4.2–7.4.3 và đầu đề bảng, dựng `bg14/make_tables.sh`, gom bảng CRediT (`credit.md`, `bao_cao/phu_luc_credit_ai.md`), quét và soạn biên bản BG-12 vòng 1 (`bg12/`), soạn slide/lời nói `bao_ve/` và bản nháp tiếng Anh BG-13 (`arxiv/`). Duy kiểm lại số liệu bằng script, duyệt từng tệp và chịu trách nhiệm bản cuối.
