# Quyết định của Hoàng, 25/11/2026

AI trên máy chính ghi theo lời duyệt của Hoàng. Tiếp nối `quyet-dinh-2026-11-24.md`.

## 1. Script đếm log phiên Codex trong `phan-tich-ca/`

Hoàng yêu cầu sáng 25/11.

- **Bối cảnh:**
  - Một phân tích ca trượt (làm ngoài repo) đưa ra suy đoán "nhánh B tốt hơn vì chạy thử được test".
  - Máy chính kiểm suy đoán này bằng log phiên Codex của E1 và E1r2. Log chỉ có trên máy chính, trong `codex-home/sessions`, và không được commit (quy tắc 3 của `AGENTS.md`).
  - Theo quy tắc 10, số đưa lên slide phải có script trong thư mục của người làm. Chưa có script thì slide chỉ nêu xu hướng, không ghi số.
- **Ngoại lệ mục "Máy chính" của `AGENTS.md`:**
  - AI máy chính viết `work/WS1-hoang/phan-tich-ca/chay_thu.py` và sinh `phien_chay_thu.tsv`, `chay_thu.md`.
  - TSV chỉ có cờ đếm và tên file phiên. Không có nội dung phiên, lệnh hay mã tài khoản.
- **Phạm vi:**
  - Chỉ đếm phiên có chạy thử test, rồi ghép với kết quả chấm.
  - Không phân loại nguyên nhân lượt trượt. Việc đó vẫn là Việc 4 của Hiền (hạn 30/11, Thuỳ Anh rà soát, xem `PHAN_CONG.md`). Bảng này chuyển cho Hiền làm đầu vào.
- **Số chạy ra** (gộp E1 và E1r2, xem `phan-tich-ca/chay_thu.md`):
  - Nhánh B: 218/218 phiên chạy được test thì đạt; 16/16 lượt trượt là phiên không chạy được.
  - Nhánh A: python-docx 0/246 phiên chạy được test.
  - Số đếm tay trước khi có script là 214/214, vì sót 5 instance khi ghép phiên. Dùng số của script.
