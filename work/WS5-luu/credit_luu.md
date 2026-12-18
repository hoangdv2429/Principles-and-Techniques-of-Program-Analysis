# BG-15 · Đóng góp và khai báo AI của Lưu (nháp)

Người làm: Ngô Văn Tấn Lưu · Nháp 13/12/2026, cập nhật 14/12 và 17/12/2026 · AI (Claude Code) soạn từ `work/WS5-luu/README.md`, `hien_trang/README.md`, `DECISIONS.md` và lịch sử commit, theo mẫu `work/WS4-hao/credit_hao.md`. **Lưu sửa cho đúng thực tế trước khi gửi Duy** (gom vào `work/WS7-duy/credit.md`, hạn T3 15/12 theo #54; Duy gom 16/12).

Ghi theo BAN_GIAO BG-15: ghi đúng thực tế, kể cả việc trễ hay người khác làm.

## Vai trò (CRediT)

| Vai trò | Việc cụ thể | Phần AI làm |
|---|---|---|
| Investigation (điều tra) | Build 5 repo Java DevBench trong Docker JDK 14.0.2, chạy test gốc, đo JaCoCo; bảng dữ liệu nền `build_baseline.csv` (Việc 2, 21/11, PR #2) | AI viết `Dockerfile`, `jacoco.init.gradle`, `run_in_container.sh`, `build.sh`, `parse_results.py`; Lưu chạy lại, đọc log, kiểm bảng |
| Validation (kiểm chứng) | Đo chính thức 52 JUnit của Hào (2 lượt trước/sau, độ phủ); so với bản đối chiếu của Hào: khớp 52/52 ca và độ phủ (Việc 4, 30/11, PR #19) | AI viết `junit_hao/run.sh`, `parse_junit.py`, `so_sanh.py`, thêm biến vào `build.sh`; Lưu xem log, đối chiếu số |
| Software (phần mềm) | Các script trên; `mau/make_template.py`, `mau/make_figure.py`, `mau/kiem_quy_cach.py`, `mau/xuat_pdf.py`; `m2/make_data.py`; `bg14/tim_ten.py`, `bg14/du_lieu_nang.py`; `bao_ve/make_slides.py` | AI viết mã; Lưu chạy và kiểm kết quả |
| Resources (tài nguyên chung) | Mẫu Word báo cáo `mau_bao_cao.docx` theo quy cách của trường, cả nhóm dùng (Việc 3, 30/11, PR #19) | AI viết script sinh mẫu và nội dung mẫu (lời cam đoan, trang ví dụ); Lưu mở bằng Word kiểm quy cách |
| Data curation (dữ liệu), BG-07 | Bảng 4 chỉ số hiện trạng từ biên bản phỏng vấn (`hien_trang/bang_hien_trang.md`, 11/12, #40) | AI chép số từ biên bản vào bảng; Lưu đối chiếu từng dòng với biên bản |
| Visualization (hình), BG-07 | Hình AS-IS và bảng các bước (`hien_trang/as_is.md`, 11/12, #44); hỏi Hoàng 4 điểm chưa rõ, sửa hình theo trả lời (13/12, #66, #71) | AI soạn hình Mermaid, bảng các bước, trích chữ slide, ghi điểm chưa rõ, sửa hình theo trả lời; Lưu đặt câu hỏi, đối chiếu với biên bản và slide |
| Writing, original draft (viết bản đầu) | Chương 1 mục 1.3, 1.4 (`bao_cao/ch1_1.3.md`, `ch1_1.4.md`, 12/12, #55); slide M2 và lời nói (21/11); slide bảo vệ và lời nói phần hiện trạng, AS-IS, dữ liệu nền DevBench (BG-19, `bao_ve/`, 14/12, #89) | AI đối chiếu nháp của Hào với nguồn và soạn nháp hai mục; AI soạn slide, vẽ hình và nháp lời nói M2, BG-19; Lưu duyệt từng câu |
| Writing, review & editing (ghép báo cáo), BG-11 | Khung Word đủ đề mục chương 1–8, script kiểm quy cách, script xuất PDF có cập nhật mục lục (`bao_cao/bao_cao.docx`, `mau/`, 13/12, #62, #71). Đổi sang ghép bằng LaTeX (Hoàng đồng ý 14/12): `bao_cao/latex/ghep.py` ghép chương của 7 người, kiểm đề mục, số bảng, tên cấm, dòng tràn lề, dựng PDF (14/12, #92). Thêm Hình 1.2 TikZ của Hào (15/12, #110); mục 5.1.5 và Phụ lục A (15/12, #112); dãn dòng 1,5, chương 8, hai hình SVG của Việt (16/12, #127); dựng lại sau #131, định nghĩa ký hiệu nguồn ở 1.3, đặt PDF vào `Report/` (17/12, #141) | AI viết `ghep.py`, `loc.lua`, `preamble.tex`, xuất PDF và dựng ảnh trang để kiểm; Lưu xem bản PDF kiểm quy cách và vị trí hình, bảng |
| Formal analysis (phân tích), BG-10 | Khung tổng hợp phiếu đánh giá (`bg10/tong_hop.md`, 14/12, #89; Hào chép sang `work/WS4-hao/pilot/tong_hop.md`). Điền tổng hợp từ phiếu P1 (về 16/12): điểm L1–L4, ý kiến M1–M3 chép nguyên văn, ý chính, đối chiếu với biên bản phỏng vấn (`bg10/tong_hop.md`, 16/12, #126) | AI dựng khung, chép nguyên văn từ phiếu, soạn ý chính và chạy script so từng câu trích với phiếu, biên bản; Lưu đọc và duyệt |
| Data curation (dữ liệu), BG-14 | Danh sách file còn tên và đề xuất dữ liệu tách sang Zenodo (`bg14/`, 13/12, #71), gửi Duy. Dựng repo công bố cùng Duy: không làm, vì kế hoạch đổi (quyết định 17/12, #132): repo nộp riêng tư giữ lịch sử đã lọc do máy chính dựng, hoãn Zenodo và công khai. `tim_ten.py` được dùng làm phép kiểm tên trong script ghép bài arXiv của Hoàng | AI viết script quét tên và đo dữ liệu nặng, soạn danh sách; Lưu duyệt, gửi Duy |
| Writing, original draft (viết bản đầu), BG-13 | Bài arXiv: mục Data Availability (`arxiv/data_availability.md`, 17/12, #140), viết theo hướng công bố sau khi giảng viên duyệt, chưa ghi DOI | AI soạn nháp tiếng Anh từ `EXTERNAL.md`, `make_tables.sh` (chạy lại trên bản sao sạch: 26 bước đạt), kế hoạch nộp, và chạy phép kiểm tên, chữ tiếng Việt; Lưu đọc và duyệt |

**Không ghi** Formal analysis cho bảng hiện trạng và hình AS-IS: hai sản phẩm này chỉ chép lại từ biên bản và slide, không tính số.

## Việc trễ, không làm hoặc người khác làm

- Việc 3 (mẫu Word) xong 30/11, trễ 4 ngày so với hạn 26/11.
- Việc 4: Lưu đọc README của Hào trước khi đo, nên phép đo không mù; số của Lưu do script riêng đọc thẳng JUnit XML và báo cáo JaCoCo.
- BG-07: Lưu không phỏng vấn; Hoàng phỏng vấn và viết biên bản (`DECISIONS.md` 07/12). Hình AS-IS chuyển từ Hào sang Lưu ngày 11/12 (`DECISIONS.md` 11/12, issue #41); Hào đối chiếu hình, không có điểm cần sửa (12/12).
- BG-07, 13/12: các điểm sửa hình AS-IS lấy từ trả lời của Hoàng (thành viên nhóm làm tại bộ phận, ký hiệu [H]), không phải lời người được phỏng vấn; ghi rõ trong `hien_trang/as_is.md`.
- BG-10: khung tổng hợp xong 14/12, trễ so với hạn 14:00 14/12.
- BG-13: phần bối cảnh ở Introduction do Hào viết (`work/WS4-hao/arxiv/industrial_context.md`, #125, dùng hình AS-IS của Lưu); Lưu không viết phần này.
- BG-14: không dựng repo công bố cùng Duy (kế hoạch đổi ngày 17/12, xem bảng trên).
- BG-11: chưa xuất bản Word cho `Report/` (tới 17/12).
- Chương 1: Hào soạn nháp mục 1.3 và 1.4 trước (11/12) từ bảng và hình của Lưu; Lưu viết lại hai mục ngày 12/12. Mục 1.1, 1.2, 1.5, 1.6 do Hào viết.

## Khai báo AI (một đoạn, dùng cho báo cáo)

Lưu dùng Claude Code (Anthropic) để viết script build và đo DevBench (Docker, Gradle init script cho JaCoCo, script đọc kết quả), script đo JUnit của Hào và so với bản đối chiếu, script sinh mẫu Word báo cáo và khung báo cáo, script kiểm quy cách và xuất PDF, script ghép báo cáo bằng LaTeX, slide và nháp lời nói M2 và slide bảo vệ, chép số từ biên bản phỏng vấn vào bảng hiện trạng, soạn hình AS-IS và nháp chương 1 mục 1.3, 1.4, script quét tên và đo dữ liệu nặng cho bản công bố, khung và bản tổng hợp phiếu đánh giá, và nháp tiếng Anh mục Data Availability. Lưu tự chạy lại các script, đọc log, đối chiếu từng số và từng dòng với nguồn, duyệt từng câu, và chịu trách nhiệm cho kết quả cuối. Mọi con số do script trong `work/WS5-luu/` sinh ra và chạy lại được, hoặc chép nguyên từ biên bản có ghi nguồn.
