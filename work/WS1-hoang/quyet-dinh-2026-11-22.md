# Quyết định tối 22/11/2026 (Hoàng duyệt, AI máy chính ghi)

Căn cứ: review MR #3, #4, #5. Hoàng đồng ý theo các đề nghị. Tài liệu này chưa dựa trên kết quả E2 nào.

## 1. Khoá E2
E2 và E2ctrl khoá tới khi nhãn thống nhất được chốt. Gộp giao thức không mở khoá (`AGENTS.md`, quy tắc 7).

## 2. Giao Duy chuẩn bị gói gán nhãn
Làm sau khi `e2-protocol.md` được gộp, theo giao thức và khung (S2–S5):
1. Sinh seed và salt ngẫu nhiên, giữ ngoài repo. Commit `sha256("<seed>:<salt>")` trước khi trộn.
2. Chạy bước thống kê chưa có nhãn. Kết quả giữ ngoài repo, không báo cho ai.
3. Tạo gói ẩn danh ở `work/WS7-duy/e2-goi/`:
   - kịch bản lấy từ `requirement` trong `results/E2/inputs/Bbuggy.tasks.jsonl`;
   - `exec.jsonl` nối bằng `item_id`;
   - chỉ chép các trường được liệt kê, đã làm sạch theo S4.
4. Trước khi giao, quét gói để chắc không còn ngày chấm, tên run, `Bbuggy`, `E2ctrl`.
5. Sau khi nhãn được chốt: push seed, salt, script và bảng giải mã. Hiền nối thành `e2_labels_final.csv` trong thư mục của Hiền.

## 3. Trả lời mục 12 của giao thức E2

| Điểm | Quyết định |
|---|---|
| 1. TASK lệch khung | Theo khung. TASK Việc 2 đã sửa |
| 2. `khong_ro` | Đồng ý (S6) |
| 3. Kappa khi nhãn hiếm | Đồng ý (S7) |
| 4. Seed 20261122 | Không dùng. Duy sinh seed bí mật, công bố hash trước (S3) |
| 5. Độ nhạy theo người gán | Đồng ý (S8) |
| 6. Ai chạy bước 1 | Duy, giữ kết quả tới khi nhãn được chốt (S2) |

Khung không có kiểm định cho KillComplete, nên giao thức để chỉ số này ở mức mô tả.

## 4. Điểm độ rõ PRD của Hào
Hào đọc lại và tự xác nhận hoặc sửa từng số đếm và từng điểm, ghi tên và ngày duyệt. Vẫn khai phần AI đã đề xuất.

## 5. Phần máy chính được sửa
Ngoại lệ quy tắc 1 của `AGENTS.md`, Hoàng duyệt 22/11, cho đúng các file sau:
- `AGENTS.md` (quy tắc 7);
- khung E2 và file dữ kiện;
- `results/E2ctrl/README.md`;
- Việc 2 trong TASK của Hiền;
- `tools/aplus/batch_run.sh`;
- gói DevBench (`tools/aplus/devbench_run.sh`, `HANDOFF.md`).

Hoàng duyệt thêm sau đó, cùng tối 22/11:
- thêm Việc 5 vào TASK của Duy và Việc 7 vào TASK của Hiền;
- `tools/aplus/gen_only.sh`;
- gộp nhánh `ws1-hoang` vào `main` bằng merge commit.
