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

## 6. Duyệt sửa đổi giao thức E2 trước khi gộp MR #5

Ngày 22/11/2026, 22:55, Hoàng duyệt 4 dòng "chờ Hoàng" ở mục "Sửa đổi" của `work/WS2-hien/e2-protocol.md`, bản `5fee9ae`:

| Sửa đổi (Hiền đề xuất) | Quyết định | Đã xem kết quả E2? |
|---|---|---|
| Bản ghi mutant có `outcome` khác `failed`/`passed`: không diệt, loại 5, liệt kê | Duyệt | Chưa (trừ lượt chạy thử, khung mục 7) |
| Script: thay `--dry-run` bằng `--unlabeled`, không in số cần nhãn, thêm danh sách ca cần gán nhãn | Duyệt | Chưa (trừ lượt chạy thử, khung mục 7) |
| Mục 3.1: bỏ ví dụ `add_break()`, thay ví dụ `isAsciiPrintable` bằng ví dụ giả định `getTimeout()` | Duyệt | Chưa (trừ lượt chạy thử, khung mục 7) |
| Script: sửa lỗi `agree`, CSV có BOM, danh sách ca lệch C2/C3, độ nhạy khi bỏ hết cặp | Duyệt | Chưa (trừ lượt chạy thử, khung mục 7) |

- Không dòng nào đổi chỉ số chính, mốc so sánh hay ngưỡng diễn đạt (khung mục 10).
- Nhánh `ws2-hien` đã được rebase và force-push trước khi gộp. Bản đầu `ab36a25` mà giao thức trích dẫn ứng với `c6166bf` trên lịch sử mới, cùng nội dung thay đổi (`git range-diff` báo trùng).
- Hoàng yêu cầu gộp `ws1-hoang`, `devbench-zeki` (`e812718`) và `ws2-hien` (`5fee9ae`) bằng merge commit. Gộp giao thức không mở khoá E2 (mục 1).

## 7. Đính chính: repo là private
Ngoại lệ quy tắc 1 của `AGENTS.md`, một lần: ngày 22/11 Hoàng yêu cầu AI máy chính sửa dòng ghi repo "public" trong `ONBOARDING-Aplus2.md`. Chỉ sửa dòng đó. Repo là private, vẫn không commit file đăng nhập.

## 8. Khoá cách trộn bằng hash của script đóng gói
Ngày 22/11/2026, 23:22, Hoàng duyệt đề xuất của AI máy chính, bổ sung cho mục 2.

- **Lý do:** hash seed chưa khoá cách trộn. Đổi script thì cùng seed vẫn ra thứ tự khác.
- **Trước khi mở E2:** Duy push `work/WS7-duy/e2_pack.sha256` cùng hash seed. File gồm một dòng 64 ký tự hex, là SHA-256 của `work/WS7-duy/e2_pack.py` sau khi đổi CRLF thành LF (cùng cách tính ở giao thức mục 4.2, bước 3). Chưa push script.
- **Phải sửa script:** push hash mới kèm lý do trước khi tạo gói, giữ hash cũ trong lịch sử git. Lý do không nêu số liệu, instance hay trích dữ liệu E2, E2ctrl.
- **Sau khi nhãn được chốt:** push script theo giao thức mục 4.1, bước 7, và kiểm khớp hash cuối cùng.
- **Đã xem kết quả E2 khi quyết:** Chưa (trừ lượt chạy thử, khung mục 7). Không đổi chỉ số chính, mốc so sánh hay ngưỡng diễn đạt.
- Theo khung mục 10, thay đổi này cần một dòng ở mục "Sửa đổi" của giao thức (Hiền ghi).
