# Phụ lục A. Bảng đóng góp thành viên (CRediT) và khai báo sử dụng công cụ AI

> **Ghi chú khi ghép (xoá khi ghép):** tệp này cung cấp mục đóng góp CRediT và khai báo AI để đưa vào bản báo cáo PDF (đáp ứng lời cam đoan ở đầu báo cáo và yêu cầu P0 của đánh giá lần 2 ngày 15/12, do `ghep.py` đang lược bỏ mục meta "Phần dùng AI" cuối từng chương). Lưu đưa tệp này vào phần phụ lục (`gen/phu_luc.tex`) khi chạy `ghep.py`. Nguồn: `work/WS7-duy/credit.md` và các tệp tự ghi của từng thành viên.

Phụ lục này tổng hợp đóng góp của các thành viên nhóm M3 theo hệ phân loại CRediT và khai báo minh bạch phạm vi sử dụng công cụ trí tuệ nhân tạo (AI) trong toàn bộ quá trình nghiên cứu, phân tích và soạn thảo báo cáo.

## A.1. Ma trận đóng góp theo chuẩn CRediT

Ký hiệu trong bảng: **x** = thành viên tự ghi nhận vai trò; **không** = thành viên ghi rõ không nhận vai trò theo quy tắc tách bạch vai trò duyệt nhãn khỏi phân tích; ô trống = không ghi nhận. Bảng đã tổng hợp đủ cả 7/7 thành viên sau khi Đỗ Việt Hoàng xác nhận phần tự ghi ngày 16/12/2026 (`work/WS1-hoang/credit_hoang.md`).

*Bảng A.1. Ma trận đóng góp của các thành viên nhóm M3 theo chuẩn CRediT (đủ 7/7 thành viên, cập nhật 17/12/2026).*

| Vai trò CRediT | Hoàng | Duy | Hiền | Thuỳ Anh | Hào | Lưu | Việt |
|---|---|---|---|---|---|---|---|
| Conceptualization | x | | x | | | | |
| Methodology | x | | x | x | x | | x |
| Software | x | x | | | x | x | x |
| Validation | x | x | x | x | x | x | x |
| Formal analysis | x | x | x | | không | x (BG-10) | x |
| Investigation | x | | x | | x | x | x |
| Resources | x | | | | | x | |
| Data curation | x | x | x | x | x | x | x |
| Writing – original draft | x | x | x | x | x | x | x |
| Writing – review & editing | x | x | x | x | | x | x |
| Visualization | x (slide M2) | | x | | x | x | |
| Supervision | x | | | | | | |
| Project administration | x | x | không | | x (BG-10) | | |

*Ghi chú quy tắc phân vai:* người chỉ duyệt nhãn do AI đề xuất không đứng tên ở vai trò *Formal analysis* (Hào ghi "không" cho nhãn `dac_ta_dung_prd` và mã hoá biên bản; Thuỳ Anh ghi nhãn ca UT ở *Data curation*; Hiền nhận *Formal analysis* cho tính tỷ lệ khâu hỏng và KTC bằng script; Lưu giữ vai trò *Formal analysis* cho tổng hợp phiếu đánh giá BG-10 sau khi phiếu P1 đã về ngày 16/12/2026).

## A.2. Khai báo sử dụng công cụ AI chung của nhóm

Nhóm phân biệt rạch ròi hai vai trò của mô hình AI trong đề tài:

1. **Mô hình là đối tượng thực nghiệm:** mô hình sinh đặc tả kiểm thử đơn vị (trong công cụ BA tạo sinh), mô hình sinh mã kiểm thử và mô hình thực hiện phiên sửa trong Codex CLI 0.161.0 (`gpt-6.1-sol`) được chạy theo đúng giao thức đã đóng băng để tạo dữ liệu thực nghiệm, không phải trợ lý viết báo cáo.
2. **Trợ lý AI hỗ trợ nghiên cứu và soạn thảo:** các thành viên sử dụng trợ lý AI (chủ yếu Claude Code / Claude của Anthropic; riêng Trần Tuấn Việt dùng thêm Codex và ChatGPT) để hỗ trợ viết script tính toán, đọc và lọc log thực nghiệm, đề xuất nhãn ban đầu, vẽ biểu đồ/sơ đồ và soạn bản nháp văn bản. Riêng máy chính (Claude Code trên WSL của Hoàng) đóng gói lô, chấm mutation cho mọi thí nghiệm và BG-09, và chạy một phiên Codex rà soát repo ngày 14/12 theo ngoại lệ quy tắc 4 (không phải thí nghiệm, không sinh test).

Các nguyên tắc kiểm soát tính trung thực được áp dụng xuyên suốt:

- **Kiểm chứng số liệu tái lập:** mọi con số đưa vào báo cáo đều có script tương ứng trong kho mã của người đứng tên, chạy lại trực tiếp trên dữ liệu thực nghiệm mà không gọi mô hình; bảng tổng hợp `make_tables.sh` chạy lại toàn bộ chuỗi kiểm tra.
- **Người duyệt mọi nhãn và đo đồng thuận độc lập:** mọi nhãn phân loại do AI đề xuất (73 ca trượt RQ1, 415 ca đặc tả UT, nhãn chép lỗi M2, mã hoá biên bản phỏng vấn) đều do thành viên phụ trách duyệt (415 ca UT: 24 ca duyệt từng ca, 391 ca theo nhóm; xem mục 6.1.8); riêng phần mã hoá lại 51 ca UT để đo đồng thuận liên người đánh giá (κ) được thực hiện hoàn toàn thủ công, không dùng AI và không xem nhãn của người kia.
- **Trách nhiệm học thuật:** mỗi thành viên tự rà soát mã nguồn, chạy lại script, đối chiếu kết quả với dữ liệu gốc, duyệt câu chữ và chịu trách nhiệm cho phần việc đứng tên mình.

## A.3. Tóm tắt phạm vi sử dụng công cụ AI theo từng thành viên

- **Đỗ Việt Hoàng (WS1):** dùng Claude Code (Anthropic) trên máy chính để đóng gói các lô sinh test, chạy chấm mutation và ghi receipt; viết công cụ chạy và chấm của nhóm, luật UTQ-01 trong nhánh của công cụ BA tạo sinh và các script tính số; cụ thể hoá ý tưởng thí nghiệm của Hoàng thành giao thức; soạn nháp chương 8, tài liệu điều phối và tin nhắn; kiểm nhánh trước khi gộp. Một phiên Codex được dùng một lần để rà soát repo (14/12). RQ1–RQ4 và C1–C4 do Hoàng tự viết và chốt. Hoàng duyệt giao thức, nhãn và câu chữ, tự phỏng vấn bộ phận, tự liên hệ P1 và tự gán tay 41 ca mã hoá lại; Hoàng chịu trách nhiệm cho kết quả cuối. Mọi số trong các thư mục của Hoàng do script trong `work/WS1-hoang/` hoặc `tools/` sinh ra.
- **Nguyễn Thị Thu Hiền (WS2):** dùng Claude Code soạn nháp phần công trình liên quan, triết lý, chương 2, mục 3.2, mục 5.1, bảng đối chiếu BG-20 và đề xuất nhãn `fail_causes` ban đầu. Hiền duyệt toàn bộ 73/73 nhãn `fail_causes` (Thuỳ Anh rà soát độc lập 73/73), tự mã hoá lại thủ công 10 ca UT pilot không dùng AI và tự kiểm lại mọi con số từ script.
- **Đinh Thuỳ Anh (WS3):** dùng Claude (Claude Code, claude.ai) đề xuất nhãn ban đầu cho 415 ca UT, viết script kiểm tra, dựng bảng, slide và soạn nháp phần chương 5.1, chương 6 và tóm tắt tài liệu. Thuỳ Anh quyết định bộ mã, luật ranh giới, duyệt chốt 415 ca UT (24 ca duyệt từng ca, 391 ca duyệt theo nhóm), thực hiện rà soát độc lập 73/73 ca trượt và thống nhất 9 ca lệch với Hiền.
- **Đoàn Chính Hào (WS4):** dùng Claude Code tóm tắt PRD DevBench, đề xuất thang độ rõ và nhãn `dac_ta_dung_prd`, hỗ trợ chuyển ca UT sang 52 phương thức JUnit, viết script đếm, soạn nháp chương 1, chương 6 (DevBench, BG-10), dựng hình TO-BE và đề xuất mã cho 27 đơn vị biên bản phỏng vấn. Hào đọc lại PRD, kiểm nghĩa từng JUnit, duyệt từng nhãn/mã và chịu trách nhiệm bản cuối.
- **Ngô Văn Tấn Lưu (WS5):** dùng Claude Code viết script build và đo DevBench (Docker/Gradle/JaCoCo), script đo đối chiếu 52 JUnit, script dựng khung báo cáo Word/LaTeX và kiểm quy cách, soạn hình AS-IS, nháp mục 1.3–1.4, slide và script quét tên cho BG-14. Lưu tự chạy lại toàn bộ script, đối chiếu số với nguồn gốc và duyệt câu chữ.
- **Trần Tuấn Việt (WS6):** dùng Codex và ChatGPT hỗ trợ viết script kiểm dữ liệu E2, pipeline BG-09, script phân tích cuối (`analyze_final.py`) và tái lập RQ2 (`so_lieu.py`), biểu đồ, CLI v0.3, script chạy lại ngoại tuyến (`replay.py`), đề xuất nhãn so khác biệt 21 candidate, đối chiếu FPR hậu nghiệm từ outcome lưu trữ và soạn nháp mục 5.2, mục 6.2, slide và bản tiếng Anh. Việt tự chạy kiểm chứng đầu-cuối các script trên dữ liệu gốc, tự chạy replay ngoại tuyến, tự duyệt nhãn 21 candidate, thực hiện kiểm tra kỹ thuật gói BG-10 và chịu trách nhiệm xác nhận cuối.
- **Lê Hoàng Duy (WS7):** dùng Claude Code (và trợ lý AI trên máy Duy) viết script số liệu vận hành, độ ổn định, so sánh A+ với mức dao động, RQ3, kiểm chứng độc lập BG-09, `make_tables.sh`, đóng gói gán nhãn E2 mù lượt, soạn nháp đóng góp C1–C4, chương 3 (3.1, 3.3), 4, 5.3, 7, phụ lục này và kiểm nhánh điều phối. Duy chạy lại mọi script, đối chiếu số với nguồn gốc, duyệt câu chữ và chịu trách nhiệm bản cuối.
