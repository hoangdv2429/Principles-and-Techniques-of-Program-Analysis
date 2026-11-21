# Sản phẩm WS6 — Trần Tuấn Việt

## Rà soát thiết kế E2 — 21/11/2026

- Người phụ trách: Trần Tuấn Việt (`viettt`); Việt đã chọn giữ mẫu E2 cho mục tiêu thăm dò ngày 21/11/2026, chờ Hoàng chốt thiết kế.
- Báo cáo: [e2-review.md](e2-review.md).
- Script đọc/tính độc lập: [check_e2_inputs.py](check_e2_inputs.py).
- Bằng chứng theo 30 instance: [e2-input-evidence.json](e2-input-evidence.json).
- Đầu vào: `results/E2/README.md`, `results/E2/inputs/`, task và kết quả E1/E1r2 nhánh B; kit 1.1 và source views tại `/home/recollector/.req2test/{kits,views}/`. Sau phép tính riêng mới đối chiếu `tools/e2/select.py` và `tools/overnight/viewb.py`.
- Chạy lại từ gốc repo: `python3 work/WS6-viet/check_e2_inputs.py`. Cần Python 3 và zstd có sẵn; script chỉ in JSON ra stdout. So nội dung JSON với file bằng chứng; không cần chạy benchmark, tạo môi trường hay sinh test. Đường dẫn kit/views hiện cố định cho máy này; máy khác cần cùng dữ liệu và điều chỉnh DATA trong bản script thuộc thư mục WS6 của mình.
- AI hỗ trợ: viết phép đọc/tính, tra bằng chứng file/dòng, so source, soạn báo cáo và đề xuất; ghi lại lựa chọn giữ mẫu theo xác nhận của Việt. Xác nhận lựa chọn không thay thế việc Việt tự kiểm tra toàn bộ bằng chứng.
- Không mở kết quả chấm E2, prediction hay log sinh/chấm E2; không chạy E2; không sửa thiết kế hoặc dữ liệu đầu vào. Workspace lịch sử không còn source nên báo cáo chỉ xác minh tĩnh đường chèn và byte gói nguồn.

Danh mục này chỉ ghi sản phẩm của lượt rà soát hiện tại, không xác nhận hoàn tất các việc WS6 khác.
