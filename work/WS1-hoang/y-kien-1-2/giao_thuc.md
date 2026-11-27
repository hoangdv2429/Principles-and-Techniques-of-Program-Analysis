# Giao thức ý kiến 1 và 2 (1 lượt, sơ bộ)

Viết và commit ngày 26/11/2026, **trước** lần sinh test thật đầu tiên. Không sửa sau khi thấy số. Mọi phân tích làm sau khi xem số ghi là "quan sát chi tiết". Cấu hình và cách làm ở `cau_hinh_goc.md`.

## Ý kiến 1: E2p và E2pctrl

- **Instance, mutant:** đúng 30 task và mutant của E2 (`tasks/E2.*.tasks.jsonl`). Cùng model, cùng cấu hình. Chỉ khác prompt (`prompt_e2p.diff`).
  - E2p: code có lỗi, cặp so là E2 cũ.
  - E2pctrl: code đúng, cặp so là E2ctrl cũ.
- **Số đo**, so từng cặp trên cùng instance:
  - **M1, bắt được lỗi cài.** Test đạt trên code đúng **và** bản ghi của đúng mutant đó là `failed` (định nghĩa "diệt lỗi đã cài" của `work/WS2-hien/e2-protocol.md` mục 3.2, mẫu số 30). Tính bằng `work/WS2-hien/e2_analysis.py`, chỉ chạy, không sửa.
  - **M2, chép lỗi.** Định nghĩa (b) của giao thức E2: test trượt trên code đúng **và** nhãn là `chep_loi`.
    - Nhãn do AI đề xuất, người duyệt (`nhan_e2p.csv`).
    - Chưa duyệt thì báo "chưa duyệt" và chỉ báo số trượt trên code đúng (a) làm cận trên.
  - **M3, báo động giả trên code đúng.** E2pctrl trượt trên code đúng, mẫu số 30.
    - Tách **lỗi nối** (test không nối được vào framework hoặc API, ví dụ `AttributeError`/`NoneType`, `ContextMaskWarning`, lỗi biên dịch, URL hoặc thứ tự tham số) và **lỗi oracle** (assert sai giá trị kỳ vọng).
    - Phân loại theo luật trong `phan_loai.py`; nhãn AI đề xuất, `duyet_boi` để trống. Việc này trùng phạm vi Việc 4 của Hiền.
- **Cách đọc, viết trước:**
  - "Tín hiệu tốt": M1 tăng **và** M3 phần lỗi oracle không tăng.
  - "Có đánh đổi": M1 tăng **và** M3 phần lỗi oracle tăng.
  - "Chưa thấy khác": |chênh M1| ≤ 2 ca. Quy tắc này xét trước hai quy tắc trên.
  - M1 giảm quá 2 ca: báo "M1 giảm", không gán nhãn nào khác.
  - Báo số đếm, bảng cặp 2 × 2 và p của McNemar chính xác (hai phía). Không kết luận ngoài các nhãn trên. Với n = 30 và 1 lượt, chỉ là sơ bộ.
- **Xem tay:** các test E2p không bắt được lỗi cài được so với test E2ctrl cũ của cùng instance, để xem chỗ khác có nằm đúng ở lỗi không ("có dấu hiệu bị chỉnh"). AI đề xuất, người duyệt.

## Ý kiến 2: B-norun

- **Instance:** 45 trong 123 instance python-docx của E1, phân tầng theo file feature, seed 20261126 (`chon_mau.py`, danh sách ở `tasks/Bnorun.ids.txt`, commit cùng giao thức).
- **Cấu hình:** giống hệt nhánh B (thấy code, prompt gốc, cùng model). Chỉ khác: agent không chạy được `behave` (`cau_hinh_goc.md`).
- **Số đo:** Pass@1 và KC@1 như E1, trên cùng 45 instance:
  - A: E1 và E1r2, gộp hai lượt như `results/E1rep`;
  - B: E1 và E1r2, gộp như A;
  - B-norun: 1 lượt.
  - Khoảng tin cậy 95% bootstrap theo feature (cụm = file feature, 10 000 lần, seed 20261126) cho hiệu B-norun − A và B − B-norun.
- **Cách đọc, viết trước** (theo Pass@1, đơn vị điểm %):
  - B − B-norun ≤ 3: lợi ích chủ yếu đến từ **thấy code**;
  - B-norun − A ≤ 3: lợi ích chủ yếu đến từ **chạy được test**;
  - còn lại (hoặc cả hai điều kiện cùng đúng): "**cả hai góp phần**".
  - KC@1 báo cạnh bên, không dùng để gán nhãn.
- **Điều kiện hợp lệ:** đếm như `phan-tich-ca/chay_thu.py`, **0 phiên** B-norun chạy được test. Có phiên chạy được thì ô này không hợp lệ: báo "chặn chưa kín" và không tính số.

## Vận hành (theo kế hoạch mục 1a và 7)

- **Thứ tự:** chạy thử (2 E2p, 1 E2pctrl, 3 Bnorun), rồi E2p và E2pctrl (60 phiên), rồi Bnorun (45 phiên). Trần là 130 phiên.
- **Chạy thử không tính vào số.** Thư mục của chạy thử tách riêng.
- **Hạn mức:**
  - `gen.py --max-resets 0`: bị chặn thì dừng, ghi rõ instance thiếu. Không dùng lượt reset.
  - Không tính số trên phần thiếu như thể đủ.
- **Mốc cắt 12:00 ngày 26/11/2026.**
