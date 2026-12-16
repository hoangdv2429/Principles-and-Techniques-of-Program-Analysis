# Sản phẩm WS6 — Trần Tuấn Việt

## README Aplus2 — 22/11/2026

- Người hoàn thiện: Trần Tuấn Việt. Sản phẩm: [README Aplus2](../../results/Aplus2/README.md), theo ngoại lệ Việc 1 trong TASK.md.
- Bổ sung môi trường lịch sử và cấu hình máy hiện tại tách riêng, thời gian lô, số lượt gọi/lỗi, phân bố mẫu và kiểm tra A+ chỉ thêm một fact.
- Đầu vào, cách chạy lại phép kiểm số liệu, script nhúng và bản ghi đo máy: [aplus2-readme-evidence.md](aplus2-readme-evidence.md).
- AI hỗ trợ đọc log, tính số liệu, đo cấu hình hiện tại và soạn tài liệu. Không chạy lại benchmark, không sửa dữ liệu/kết quả. Chưa xác nhận cấu hình CPU/RAM hiện tại chính là cấu hình lúc chạy.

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

## BG-08 · Giao thức xác nhận cổng 2 và cổng 4 — 07/12/2026

- Bộ sản phẩm, nguồn dữ liệu, cách chạy lại và khai báo AI: [xac_nhan/README.md](xac_nhan/README.md).
- [Giao thức chờ Hoàng duyệt](xac_nhan/giao_thuc.md), [pipeline và tái lập](xac_nhan/HUONG_DAN.md).
- Đã kiểm dữ liệu cũ, chọn 40 instance chưa dùng theo ID và khóa mẫu mutant từ metadata kit. Chỉ kiểm ngoại tuyến, chưa sinh test hay tiêu hạn mức model thí nghiệm. Chưa thực hiện BG-09; cần Hoàng duyệt và merge main.

## BG-09 và nháp bàn giao 14/12/2026

Kết quả và tái lập: [ket_qua.md](xac_nhan/ket_qua.md), [analyze_final.py](xac_nhan/analyze_final.py). Việt chạy lại với export local; Duy kiểm độc lập. Nháp [BG-11](bao_cao/README.md), [BG-15](bg15_credit.md), [BG-19](bao_ve/README.md), [BG-13](arxiv/README.md) do ChatGPT hỗ trợ soạn từ nguồn repo, chờ Việt duyệt và BG-12. Không chạy thêm benchmark. BG-10 chờ gói Hào.
