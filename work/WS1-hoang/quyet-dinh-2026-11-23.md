# Quyết định của Hoàng, 23/11/2026

AI trên máy chính ghi theo lời duyệt của Hoàng. Tiếp nối `quyet-dinh-2026-11-22.md`.

## 1. Ngoại lệ "một ví dụ thật" trong codebook của Thuỳ Anh (WS3)

Hoàng duyệt sáng 23/11, sau khi kiểm phát hiện của Thuỳ Anh.

- **Bối cảnh:** TASK WS3, Việc 1, yêu cầu mỗi nhãn có một ví dụ thật (`feature`, `test_id`). Thuỳ Anh báo không tìm được ví dụ `ca_loi`. Đã kiểm lại 415 ca UT: 86 ca pilot và 329 ca mẫu vừa, 18 feature.
- **Kết quả kiểm:**
  - Không có ví dụ `ca_loi` rõ ràng.
  - Có 9 ca kỳ vọng lỗi, đều ở `atomic_transaction_composer` (Aplus2).
    - 4 ca đã có trong intake.
    - 5 ca ép lại cùng lỗi bằng test double. Đây là ca ranh giới, Thuỳ Anh tự chốt luật.
  - Ví dụ `mau_thuan` hiện tại (`hdr-header-footer` TC-UT-0017) không mâu thuẫn với kịch bản: step gốc là `pass`, code đúng vẫn qua.
- **Nguyên nhân hợp lý:** prompt sinh đặc tả UT của công cụ BA tạo sinh chỉ viết ca cho lỗi đã nêu trong đầu vào và cấm tự thêm hành vi. Không liên quan đến lỗi biên dịch (đính chính lời giải thích ban đầu của Hoàng).
- **Ngoại lệ được duyệt** (thay yêu cầu ví dụ thật cho `ca_loi`, và cho `mau_thuan` nếu không tìm được ví dụ khác):
  1. Không bỏ nhãn, không ép ví dụ.
  2. Codebook ghi "chưa tìm thấy ví dụ thật trong 415 ca", kèm một ví dụ ghi rõ là giả định.
  3. Thuỳ Anh tự chốt và ghi luật cho 5 ca ranh giới, rồi sửa `codebook.md` dòng 14 và 66 (ví dụ `mau_thuan`).
- Danh sách ca ở trên không gửi cho Hiền trước khi Hiền mã hoá lại độc lập (Việc 3).
- Ghi kèm vào `work/WS3-thuyanh/TASK.md`, Việc 1 (ngoại lệ quy tắc 1 của `AGENTS.md`, chỉ dòng đó).

## 2. Kiểm tra gói E2 rỗng trước khi chốt nhãn

Hoàng duyệt ngày 23/11, sau khi Duy push gói `work/WS7-duy/e2-goi/` (`c334e56`). Gói không có ca nào cần gán nhãn.

- **Lý do:** gói rỗng do lỗi script thì sau khi gộp `e2_labels_agreed.csv`, E2 sẽ mở khoá và không gán nhãn mù được nữa. Cần kiểm trước khi chốt.
- **Ngoại lệ quy tắc 7 của `AGENTS.md`, một lần:** AI máy chính được đọc `instances.jsonl` của E2 và E2ctrl, và chạy `work/WS2-hien/e2_analysis.py run --unlabeled`. Kết quả ghi vào file tạm, xoá sau khi đọc.
- **Chỉ in một kết luận** (ĐÚNG, SAI, LỆCH hoặc KHÔNG KIỂM ĐƯỢC). Kết luận này gộp cả hai lượt, không in số đếm, instance hay outcome. Kiểm hai cách:
  - mục "Ca cần gán nhãn" của script của Hiền;
  - phép đếm riêng: đủ 30 instance mỗi lượt, đếm dòng `outcome ≠ pass`.
- **Kết quả: ĐÚNG.** Số ca cần gán nhãn bằng 0, hai cách khớp. Kết quả này không cho biết gì thêm ngoài điều gói rỗng đã cho thấy.
- Script kiểm không nằm trong repo. AI máy chính không đọc hay ghi lại thông tin nào khác của E2, E2ctrl.
