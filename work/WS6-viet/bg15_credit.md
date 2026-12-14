# BG-15 – CRediT và khai báo AI (Trần Tuấn Việt)

Bản nháp 14/12/2026, Việt cần tự xác nhận trước khi Duy tổng hợp. Không nhận công của người khác.

| Vai trò | Bằng chứng |
|---|---|
| Methodology | Rà soát thiết kế E2 sau khi lô đã chạy, không dẫn tới sửa thiết kế; đề xuất giữ mẫu E2 cho mục tiêu thăm dò (Hoàng chốt 21/11 trong `DECISIONS.md`); thiết kế giao thức BG-08, lấy mẫu held-out và chỉ số KC_ngoài, dưới duyệt Hoàng |
| Software | Script kiểm dữ liệu E2, BG-08, pipeline BG-09, resume/checkpoint và script phân tích cuối trong WS6 |
| Investigation | Máy thứ hai: sinh Aplus2r2, E2, BA DevBench, phần m2 y1-mo-rong; thực hiện BG-09, bàn giao request; máy chính chấm mutation, không nhận phần đó |
| Data curation | Metadata và log WS6, mẫu/manifest BG-08, bảng chi phí BG-09 đã lọc |
| Formal analysis | Rà soát E2, phân tích hậu nghiệm WS6, phân tích BG-09; không nhận phân tích chính E2 của Hiền hay kiểm chứng độc lập của Duy |
| Validation | Kiểm đầu vào E2, kiểm pool/hash và chạy lại analyze_final.py với export local; đối chiếu độc lập BG-09 do Duy |
| Writing – original draft | README Aplus2, báo cáo WS6, giao thức và kết quả BG-09, nháp mục 5.2 và phần BG-09 chương 6 |
| Writing – review & editing | Đính chính BG-09 theo biên bản Duy; phần khác chỉ ghi khi thực sự hoàn tất |

AI: Codex và trợ lý ChatGPT hỗ trợ viết script, đọc log, phân tích, soạn báo cáo, slide và nháp tiếng Anh; model thực nghiệm sinh đặc tả UT/test/sửa theo giao thức. AI không thay quyết định của Hoàng, không nhận là người duyệt nhãn hay kiểm chứng độc lập. Việt đã chạy analyze_final.py với export cục bộ và cung cấp kết quả. Các nháp mới cần Việt đọc/duyệt. Không ghi BG-10 hoàn tất trước khi kiểm gói. Không nhận BG-22 đã chạy (chuyển hướng phát triển).
