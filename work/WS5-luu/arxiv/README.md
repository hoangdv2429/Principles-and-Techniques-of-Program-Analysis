# BG-13 · Phần tiếng Anh bản arXiv (phần của Lưu)

- **Người làm:** Ngô Văn Tấn Lưu (WS5). **Ngày:** 17/12/2026 (hạn PR tối T5 17/12, #54).
- **Tệp:** `data_availability.md`, mục Data Availability, khoảng 320 từ. Không có đầu đề: `ghep.py` của Hoàng (`work/WS1-hoang/arxiv/`) tự thêm đầu đề mục.
- **Theo quyết định 17/12** (`DECISIONS.md`, `BAN_GIAO.md` mục 9): viết theo hướng công bố sau khi giảng viên duyệt; chưa ghi DOI, chưa ghi địa chỉ repo.
- **Nguồn từng ý:**
  - 26 bước, chỉ cần Python 3, không gọi model: `work/WS7-duy/bg14/make_tables.sh`. Lưu chạy lại trên bản sao sạch của `main` @ `2d7c0e1` ngày 17/12: "26 bước đạt, 0 bước lỗi". Trên máy Lưu (macOS) sau khi chạy `work/WS2-hien/fail_causes.csv` bị ghi lại khác ký tự đầu tệp và xuống dòng, nên bài không ghi câu "0 tệp đổi".
  - 38 instance của lượt xác nhận, chạy lại ngoại tuyến: `work/WS6-viet/gates_offline/` (#128).
  - Commit benchmark: `EXTERNAL.md` (Req2Test-Bench v1.1.0 `c0d7138`, DevEval `bb593c1f`).
  - Phần không chia sẻ được và giới hạn sinh lại: `work/WS1-hoang/ke-hoach-nop-cuoi.md` mục 2, biên bản phỏng vấn ẩn danh (P1 đồng ý cho dùng nội dung), phiếu P1 (đồng ý dùng ẩn danh).
  - Đổi tên tệp, thư mục có tên trước khi công khai: `work/WS5-luu/bg14/README.md`.
- **Kiểm:** quy tắc 9 bằng mẫu của `work/WS5-luu/bg14/tim_ten.py` (không có); không có chữ tiếng Việt, không có ngoặc vuông chờ điền.
- **Phần dùng AI:** Claude Code soạn nháp tiếng Anh từ các nguồn trên và chạy các phép kiểm; Lưu đọc lại và chịu trách nhiệm bản cuối.
- **Phần bối cảnh ở Introduction:** Hào đã viết (`work/WS4-hao/arxiv/industrial_context.md`, #125, dùng hình AS-IS của Lưu); Lưu không viết tệp riêng.
