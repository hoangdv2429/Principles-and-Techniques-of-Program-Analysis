# BG-15 – CRediT và khai báo AI (Trần Tuấn Việt)

Bản cập nhật 15/12/2026, gửi Duy tổng hợp BG-15. Các vai trò dựa trên sản phẩm và bằng chứng đã có; Việt chịu trách nhiệm xác nhận cuối trước khi nộp.

| Vai trò | Bằng chứng |
|---|---|
| Methodology | Rà soát thiết kế E2 sau khi lô đã chạy, không dẫn tới sửa thiết kế; đề xuất giữ mẫu E2 cho mục tiêu thăm dò (Hoàng chốt 21/11 trong `DECISIONS.md`); thiết kế giao thức BG-08, lấy mẫu held-out và chỉ số KC_ngoài, dưới duyệt Hoàng |
| Software | Script kiểm dữ liệu E2, BG-08, pipeline BG-09, resume/checkpoint, script phân tích cuối và wrapper tái lập RQ2 `bao_cao/so_lieu.py` trong WS6 |
| Investigation | Máy thứ hai: sinh Aplus2r2, E2, BA DevBench, phần m2 y1-mo-rong; thực hiện BG-09, bàn giao request; máy chính chấm mutation, không nhận phần đó |
| Data curation | Metadata và log WS6, mẫu/manifest BG-08, bảng chi phí BG-09 đã lọc |
| Formal analysis | Rà soát E2, phân tích hậu nghiệm WS6, phân tích BG-09; không nhận phân tích chính E2 của Hiền hay kiểm chứng độc lập của Duy |
| Validation | Kiểm đầu vào E2, kiểm pool/hash và chạy lại `analyze_final.py` với export local; chạy `so_lieu.py` trên máy Việt (rc=0, issue #51); review kỹ thuật và approve gói BG-10 (#85), không duyệt nhãn hợp đồng. Đối chiếu độc lập BG-09 do Duy |
| Writing – original draft | README Aplus2, báo cáo WS6, giao thức và kết quả BG-09, nháp mục 5.2 và phần BG-09 chương 6, nội dung slide/lời bảo vệ và hai mục tiếng Anh của WS6 (AI hỗ trợ soạn) |
| Writing – review & editing | Đính chính BG-09 theo biên bản Duy, bổ sung diễn giải theo review (#88), rà báo cáo WS6 và chỉnh đầu đề bảng/CRediT (#95); review gói BG-10 (#85) |

AI: Codex và trợ lý ChatGPT hỗ trợ viết script, đọc log, phân tích, soạn báo cáo, slide và nháp tiếng Anh; model thực nghiệm sinh đặc tả UT/test/sửa theo giao thức. AI không thay quyết định của Hoàng, không nhận là người duyệt nhãn hay kiểm chứng độc lập. Việt đã chạy `analyze_final.py` với export cục bộ và `so_lieu.py`, cung cấp kết quả chạy. Phần BG-10 của Việt chỉ là review kỹ thuật artefact, không phải thu phiếu P1, duyệt nhãn hợp đồng hay chạy lại generator. Không nhận BG-22 đã chạy (chuyển hướng phát triển). Slide và hai mục tiếng Anh đã được rà nội dung bằng AI ngày 15/12; Việt cần tự đọc và xác nhận trước khi nộp, BG-12 vẫn do Duy kiểm độc lập.
