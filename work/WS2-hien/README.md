# WS2 · Nguyễn Thị Thu Hiền · tài liệu, thống kê, rà soát 1

Việc chi tiết: `TASK.md`. Quy tắc: `AGENTS.md`.

| Sản phẩm | Việc | Ngày | Đầu vào | Cách chạy lại | Phần dùng AI | Trạng thái |
|---|---|---|---|---|---|---|
| `e2-protocol.md` | 2 | 22/11/2026 | `work/WS1-hoang/e2-khung.md`, `e2-khung-dukien.md`, `results/E2/README.md`, `results/E2ctrl/README.md`, `results/E2/inputs/{sample.tsv,mutants.json}`, `work/WS6-viet/e2-review.md`; cấu trúc trường dữ liệu E1/E1r2 | – | AI soạn bản nháp từ khung | Chờ Hoàng trả lời mục 12 (điểm 2–6) và gộp PR để chốt |
| `e2_analysis.py` | 2 | 22/11/2026 | `results/E2/inputs/{sample.tsv,mutants.json}`; run E2, E2ctrl (sau khi chốt); nhãn đã thống nhất | xem `e2-protocol.md` mục 9; chạy thử: `python work/WS2-hien/e2_analysis.py run --treat results/E1 --treat-prefix E1-B- --ctrl results/E1r2 --ctrl-prefix E1r2-B- --dry-run` | AI viết, chạy thử trên E1/E1r2 và dữ liệu giả; chưa chạy trên E2 | Chờ chốt giao thức |
| `e2_precision.py` | 2 | 22/11/2026 | không đọc dữ liệu | `python work/WS2-hien/e2_precision.py` | AI viết; số khớp `scipy.stats` và `e2-khung-dukien.md` mục 4 | Xong |

Không mở kết quả chấm E2 hay E2ctrl khi làm các sản phẩm trên (quy tắc 7).
