# WS6 BG-13

Trần Tuấn Việt, bản cập nhật 15/12/2026. Hai mục tiếng Anh từ chương 5.2 và phần BG-09 chương 6; không thêm kết quả mới. Nguồn: ../bao_cao/ch5_2.md, ../bao_cao/ch6_bg09.md, ../xac_nhan/ket_qua.md; tái lập như ../bao_cao/README.md. AI ChatGPT hỗ trợ soạn và rà nội dung ngày 15/12; đã đối chiếu các số với báo cáo và phân biệt phép theo giao thức, hậu nghiệm, mô tả; chờ Việt xác nhận nội dung cuối, Duy rà BG-12 và Hoàng ghép bản chung. Bổ sung giới hạn đối chứng cùng ngân sách, kênh feedback sandbox và thiết kế không có nhánh gates thiếu UT theo rà soát lần 2; đối chiếu số phụ với ket_qua.md, không chạy thêm thực nghiệm. Chưa phải bản arXiv chính thức.

Cập nhật 15/12 sau #101: đồng bộ mô tả McNemar/KTC E1, kết quả B-norun và giới hạn E2 với mục 5.2; thêm phân tích hậu nghiệm đường sửa G2/G4 và giới hạn tỷ lệ cảnh báo theo mục 6.2. Nguồn đường sửa: `../xac_nhan/repair_paths.py` (máy chính xác nhận rc=0 tại comment #54 chiều 15/12). AI ChatGPT biên tập, đối chiếu với các bảng và đoạn kết quả trên main; không chạy thêm thực nghiệm, không bổ sung phép kiểm định. Không đưa số từ PR #102 đang mở vào bản này; chỉ cập nhật khi đã gộp và được Hoàng duyệt. Việt cần tự đọc và xác nhận; chưa nộp arXiv.

Cập nhật 16/12 (#114): giữ nội dung #107 trên main; bổ sung phạm vi G2/G4, lý do chọn hai nhánh được Hoàng xác nhận sau khi viết giao thức, phân tích 21 candidate đã duyệt và kết quả đối chiếu hai lần sinh của Hoàng (#102 đã gộp). Nguồn: `../test_diff/summary.json` (Việt chạy và commit `6c33eed8`), `../../WS1-hoang/bg09-best2/ket_qua.json` và biên bản kiểm của Duy ở #102; `../test_diff/check_followup.py` kiểm các số bổ sung từ dữ liệu đã commit. ChatGPT hỗ trợ biên tập/đối chiếu, không chạy thêm model, runner hay mutation, không thêm phép kiểm định. Bản đóng góp chờ Duy/Hoàng rà và ghép; chưa nộp arXiv.

Cập nhật 17/12 theo issue #54: ChatGPT thay mã nội bộ trong hai mục tiếng Anh bằng tên dễ hiểu, rút gọn các chi tiết đã có ở báo cáo, giữ kết quả chính và các giới hạn quan trọng. Data Availability chung: Lưu ghép nội dung `data_availability_ws6.md`, chỉ dẫn nguồn và tái lập tới phụ lục của phần WS6; chưa tuyên bố công khai hay DOI. Không chạy thêm thí nghiệm hoặc thay dữ liệu; Việt cần đọc và xác nhận nội dung, Hoàng ghép paper.

## Kiến trúc V1.0 · Trần Tuấn Việt · 19/12/2026

Theo #54, `architecture.md` trình bày phương pháp và công cụ, `verification_gates.md` giữ thiết kế so sánh, kết quả và giới hạn. Đối chiếu với `Code/README.md`, `Code/gates.py`, `Code/run_review.py`, `USAGE.md` và mục 6.2. Codex hỗ trợ soạn, dịch nhãn, xuất hình và kiểm tra ghép. Không chạy thêm thí nghiệm.

Từ gốc kho mã, chạy `python3 work/WS6-viet/arxiv/architecture.py` với Graphviz, DejaVu Sans và Inkscape. Script lấy các nút và cạnh từ `Code/architecture.svg`, dàn lại nhãn tiếng Anh cho một cột trong `architecture.pdf` và xuất bản tiếng Việt từ SVG gốc. Trên nhánh tích hợp #123, chạy `python3 -I -B work/WS1-hoang/arxiv/latex.py --pdf` để kiểm tra bài ghép.
