# Aplus2: A+ mẫu vừa (E1+)

- **Mẫu:** 15 feature, 45 instance (`inputs/features.tsv`), chọn bằng `tools/aplus/select_batch.py`, seed 20261120.
  - Bỏ 3 feature của pilot.
  - Phân tầng theo project: 11 feature python-docx, 4 feature algorand-sdk.
  - Phân tầng theo kết quả nhánh A ở E1 lượt 1: có fail / pass nhưng chưa đủ KC / đủ KC.
- **Đầu vào:**
  - `intake/`: đầu vào cho master-ba, làm theo đúng mẫu của pilot (4 dòng đầu, rồi file feature).
  - `inputs/A.tasks.jsonl`: task A gốc của E1.
- **Ai chạy:**
  - Một thành viên có Linux + ChatGPT Plus chạy master-ba và sinh test (xem `ONBOARDING-Aplus2.md`), rồi đẩy lên nhánh `aplus2-<tên>`.
  - Người điều phối gộp nhánh và chạy đánh giá mutation trên máy chính để đồng nhất với E1.
- **So sánh:** A+ với A (E1 lượt 1 và E1r2) và với B trên cùng 45 instance. Có thể gộp thêm 13 instance của pilot (cùng cấu hình).
- **Lưu ý:** với algorand-sdk, A+ thấy thêm các scenario khác của cùng feature (xem `DECISIONS.md` ngày 19/11).
