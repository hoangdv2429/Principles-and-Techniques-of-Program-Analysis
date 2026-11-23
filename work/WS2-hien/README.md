# WS2 · Nguyễn Thị Thu Hiền · tài liệu, thống kê, rà soát 1

Việc chi tiết: `TASK.md`. Quy tắc: `AGENTS.md`.

| Sản phẩm | Việc | Ngày | Đầu vào | Cách chạy lại | Phần dùng AI | Trạng thái |
|---|---|---|---|---|---|---|
| `e2-protocol.md` | 2 | 22/11/2026 | `work/WS1-hoang/e2-khung.md` (S1–S8), `e2-khung-dukien.md`, `quyet-dinh-2026-11-22.md`, `work/WS7-duy/TASK.md`, `results/E2/README.md`, `results/E2ctrl/README.md`, `results/E2/inputs/{sample.tsv,mutants.json,Bbuggy.tasks.jsonl}`, `work/WS6-viet/e2-review.md`; cấu trúc trường dữ liệu E1/E1r2 | – | AI soạn bản nháp từ khung và bản sửa theo S1–S8, quyết định 22/11; Hiền duyệt | Đã chốt (`fbf1666`), Hiền đã duyệt bản này. Sửa sau chốt do AI máy chính soạn theo yêu cầu của Hoàng, Hiền duyệt 23/11/2026 |
| `e2_analysis.py` | 2 | 22/11/2026 | `results/E2/inputs/{sample.tsv,mutants.json}`; run E2, E2ctrl (sau khi chốt); nhãn đã thống nhất | xem `e2-protocol.md` mục 9; chạy thử: `python work/WS2-hien/e2_analysis.py run --treat results/E1 --treat-prefix E1-B- --ctrl results/E1r2 --ctrl-prefix E1r2-B- --unlabeled` | AI viết và sửa (`--unlabeled`, outcome mutant lạ, KillComplete chỉ mô tả, sửa lỗi `agree`/BOM/độ nhạy rỗng), chạy thử trên E1/E1r2 và dữ liệu giả; chưa chạy trên E2 | Chờ chốt giao thức |
| `e2_precision.py` | 2 | 22/11/2026 | không đọc dữ liệu | `python work/WS2-hien/e2_precision.py` | AI viết; số khớp `scipy.stats` và `e2-khung-dukien.md` mục 4 | Xong |
| `e2_labels.csv`, `e2_labels.sha256` | 2 | 23/11/2026 | gói ẩn danh `work/WS7-duy/e2-goi/` (chỉ dòng tiêu đề, không có ca) | hash: lệnh ở `e2-protocol.md` mục 4.2, bước 3; so với Hoàng: `python work/WS2-hien/e2_analysis.py agree work/WS2-hien/e2_labels.csv <file nhãn của Hoàng>` (báo n = 0) | AI tạo file tiêu đề, tính hash, chạy `agree`; không có nhãn nào để AI đề xuất | Xong: hash push trước (`8461ad9`), file push sau |
| `e2_labels_agreed.csv` | 2 | 23/11/2026 | `e2_labels.csv` của Hiền và của Hoàng (đều 0 ca) | không cần chạy: 0 ca nên chỉ có dòng tiêu đề `ma_an,nhan_cuoi` | AI tạo file | Chờ gộp vào `main` (gộp là chốt nhãn, mở khoá E2) |

Không mở kết quả chấm E2 hay E2ctrl khi làm các sản phẩm trên (quy tắc 7).
