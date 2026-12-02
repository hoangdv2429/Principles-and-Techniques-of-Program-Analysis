# WS1 · Đỗ Việt Hoàng · điều phối

| Sản phẩm | Ngày | Đầu vào | Cách chạy lại | Phần dùng AI |
|---|---|---|---|---|
| `e2-khung.md` | 22/11/2026 | `e2-khung-dukien.md`, thiết kế E2, rà soát WS6, review giao thức | tài liệu, không cần chạy | AI soạn câu chữ theo quyết định của Hoàng |
| `e2-khung-dukien.md` | 21/11/2026 | thiết kế E2, dữ liệu E1/E1r2 | tài liệu, không cần chạy | AI soạn dữ kiện |
| `quyet-dinh-2026-11-22.md` | 22/11/2026 | review MR #3, #4, #5 | tài liệu, không cần chạy | AI đề nghị và ghi, Hoàng duyệt |
| `e2_labels.csv`, `e2_labels.sha256` | 23/11/2026 | gói `work/WS7-duy/e2-goi/` (không có ca nào) | hash: lệnh ở giao thức E2 mục 4.2 bước 3 | gói không có ca nên file nhãn chỉ có dòng tiêu đề, không có nhãn nào. AI tạo theo yêu cầu của Hoàng, Hoàng review |
| `quyet-dinh-2026-11-23.md` | 23/11/2026 | phát hiện của Thuỳ Anh, đặc tả UT pilot và mẫu vừa, prompt UT của công cụ BA | tài liệu, không cần chạy | AI kiểm dữ liệu và ghi, Hoàng duyệt |
| `ghi-chu-bo-sung-A-plus.md` | 22/11/2026 | `results/*/quota.tsv`, `results/Aplus2*/RUNINFO.md`, `DECISIONS.md` | tài liệu, không cần chạy | AI soạn và đối chiếu log theo yêu cầu của Hoàng |
| `quyet-dinh-2026-11-24.md` | 24/11/2026 | tiến độ slide M2 trên `main`, `AGENTS.md`, `PHAN_CONG.md` | tài liệu, không cần chạy | AI soạn theo lời duyệt của Hoàng |
| `m2/` (slide mở đầu, E1, kết luận; khung chung; nguồn số; ghép deck) | 24/11/2026 | `results/E1*`, `results/Aplus2*`, `results/E2*`, script của WS2, WS7 (xem `m2/README.md`) | `python3 -B m2/make_data.py`, rồi `bash m2/ghep.sh` | AI máy chính soạn (ngoại lệ ở `quyet-dinh-2026-11-24.md`), chờ Hoàng duyệt |
| `quyet-dinh-2026-11-25.md` | 25/11/2026 | yêu cầu của Hoàng về script cho số phân tích ca | tài liệu, không cần chạy | AI soạn theo lời duyệt của Hoàng |
| `phan-tich-ca/` (phiên E1 có chạy thử test không) | 25/11/2026 | `codex-home/sessions` (chỉ máy chính, không commit), `results/E1*/…run_agent.log`, `results/E1*/runs/*/*/th/instances.jsonl` | `python3 -B phan-tich-ca/chay_thu.py dem` (xem `phan-tich-ca/README.md`) | AI máy chính viết (ngoại lệ ở `quyet-dinh-2026-11-25.md`), chờ Hoàng duyệt |
| `phan-tich-ca/` (phân tích ca E1, E1+, E2; kiểm 7 suy đoán; đối chiếu với phân tích của Việt) | 24–25/11/2026 | `results/E1*`, `results/Aplus*`, `results/E2*` (sau khi nhãn E2 chốt 23/11), `work/WS3-thuyanh/ut_codes.csv` | `python3 phan-tich-ca/tao_ket_qua.py` (xem `phan-tich-ca/kiem_suy_doan.md`) | AI (phiên claude.ai của Hoàng) viết script, chạy và soạn; phân loại nguyên nhân lượt trượt là sơ bộ, Hiền phân loại chính thức (Việc 4); chờ Hoàng duyệt |
| `m2/dan_y_m2.md` (dàn ý slide M2 theo khung 5 phần của lần 1) | 25/11/2026 | slide lần 1, `phan-tich-ca/`, kết quả của các WS | tài liệu, không cần chạy | AI soạn theo trao đổi với Hoàng; deck dựng ngoài repo |
| `y1-mo-rong/` (ý kiến 1 mở rộng, 320 cặp E2o/E2p; nhãn M2) | 28/11–02/12/2026 | mẫu E1, Codex trên máy chính và máy Việt (xem `y1-mo-rong/README.md`) | xem `y1-mo-rong/README.md` | AI máy chính thiết kế, chạy, đề xuất nhãn M2; Hoàng duyệt giao thức (28/11) và 45 nhãn M2 (02/12) |
| `quan_sat/` (lượt trượt python-docx do `context.table`; thử sửa tự động và chấm lại 105 lượt) | 02/12/2026 | `results/E1*`, `results/Aplus*`, `results/E2*`, `y-kien-1-2/runs`, `y1-mo-rong/runs` | `python3 -B work/WS1-hoang/quan_sat/context_table.py` | AI viết script và soạn; quan sát sau kết quả, chờ Hoàng duyệt |
| `recode_Aplus2/` (mã hoá lại 41 ca UT Aplus2) | 02/12/2026 | `work/WS3-thuyanh/recode_sample_Aplus2.csv`, `codebook.md`, `results/Aplus2/` | `python3 -B work/WS1-hoang/recode_Aplus2/lam_phieu.py` | AI dựng phiếu không nhãn; Hoàng gán tay, không AI |
