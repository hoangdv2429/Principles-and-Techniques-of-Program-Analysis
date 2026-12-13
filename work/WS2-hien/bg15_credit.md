# BG-15 · Bảng đóng góp CRediT của Nguyễn Thị Thu Hiền

Người làm: Nguyễn Thị Thu Hiền · Ngày: 11/12/2026; cập nhật 12/12/2026 · Việc: BG-15 (`BAN_GIAO.md`, hạn 24/12) · Trạng thái: đã sửa theo review, Hiền duyệt 12/12/2026 và gửi Duy gom vào `work/WS7-duy/credit.md`.

## Vai trò

| CRediT | Việc đã làm | Sản phẩm / bằng chứng |
|---|---|---|
| Conceptualization | Góp khung related work theo 5 mảng; nối khoảng trống mảng oracle và công nghiệp với RQ4 | `related_work.md`, `bg06_tim_kiem.md` |
| Methodology | Viết giao thức phân tích E2 từ khung của Hoàng (chỉ số chính, kiểm định, quy tắc quyết định); viết mục triết lý và phương pháp luận | `e2-protocol.md`, `triet_ly.md` |
| Investigation | Phân loại 73 lượt trượt của E1/A+; rà soát độc lập A+; mã hoá lại 10 ca pilot (10/86 ca UT pilot, không gồm 41 ca Aplus2 do Hoàng mã hoá thay); thống nhất 9 ca lệch với Thuỳ Anh | `fail_causes.csv`, `aplus_review.md`, `ut_recode.csv`, `work/WS3-thuyanh/bg16_y_kien_hien.csv`, `work/WS3-thuyanh/agreement_thong_nhat.csv` |
| Data curation | Tạo và giữ `fail_causes.csv`, nhãn E2, bảng số RQ1 | `work/WS2-hien/*.csv`, `bao_cao/ch5_1.md` |
| Formal analysis | Tính tỷ lệ theo khâu 72/73, KTC chính xác; đối chiếu Pass/KC của A+ với A | `fail_causes.md`, `aplus_recompute.py` |
| Validation | Kiểm độ ổn định bằng lượt lặp (đọc kết quả của Duy), kiểm hash nhãn E2, rà soát chéo với Thuỳ Anh | `e2_labels.sha256`, `work/WS3-thuyanh/review_fail_causes.md` (phía Thuỳ Anh) |
| Writing – original draft | Related work (chương 2), mục triết lý (3.2), kết quả RQ1 (5.1.1, 5.1.2, 5.1.4); bảng BG-20 | `related_work.md`, `triet_ly.md`, `bao_cao/ch2.md`, `ch3.md`, `ch5_1.md`, `bg20_khac_gi.md` |
| Writing – review & editing | Sửa theo review BG-03 ngày 11/12; góp ý để Thuỳ Anh sửa lý do 2 ca BG-16 (Thuỳ Anh thực hiện) | commit `1258821` (BG-03); commit `32be01d` + `work/WS3-thuyanh/bg16_y_kien_hien.csv` (BG-16) |
| Visualization | Bảng phân bố nhãn, bảng RQ1, sơ đồ lọc BG-06 | `fail_causes.md`, `ch5_1.md`, `bg06_tim_kiem.md` |

Không đứng tên: Project administration (Duy), Software (Việt/máy chính), Funding acquisition (không có).

## Phần AI làm

- Claude Code trên máy của Hiền soạn bản nháp related work, triết lý, chương 2/3, các mục 5.1.1/5.1.2/5.1.4, bảng BG-20, ghi chú BG-06; đề xuất nhãn `fail_causes` và nhãn UT ban đầu.
- Mọi nhãn `fail_causes` do Hiền duyệt 73/73; Thuỳ Anh rà soát độc lập 73/73. Nhãn UT do Thuỳ Anh quyết; Hiền chỉ mã hoá lại bằng tay 10 ca pilot, không dùng AI; 41 ca Aplus2 do Hoàng mã hoá lại.
- Số trong các bản nháp lấy từ file đã có script (`RESULTS.md`, `fail_causes.csv`, `aplus_review.md`, `agreement.md`); Hiền kiểm lại trước khi dùng.
- AI không chạy model, không sinh test, không chấm mutation, không sửa nhãn của người khác.

## Ghi chú cho Duy

- Nếu bảng CRediT của nhóm dùng mức chi tiết hơn (ví dụ tách "Formal analysis" và "Statistical analysis"), phần Formal analysis ở trên là chỗ tách.
- BG-16: Hiền thống nhất 9/9 ca lệch với Thuỳ Anh; Hiền không mã hoá lại 41 ca Aplus2 (anh Hoàng làm thay), nên không ghi Hiền vào vai trò "phân tích" của 41 ca đó. Trong 41 ca, 8 ca lệch đã được thống nhất.
