# Bảng số liệu hiện trạng (BG-07)

Nguồn duy nhất: `work/WS1-hoang/phong_van/bien_ban_phong_van.md` (một buổi phỏng vấn chung ngày 09/12/2026, 2 người P1 và P2; nội dung về công cụ chủ yếu từ P1). Số nào biên bản không có thì ghi "không có", không ước đoán.

## Bảng 1. Bốn chỉ số hiện trạng

| # | Chỉ số | Giá trị | Loại | Nguồn | Ghi chú |
|---|---|---|---|---|---|
| 1 | Số dự án hoặc module đang dùng công cụ | 1 dự án | có số | §3 | Dự án nội bộ của bộ phận, phục vụ chính việc phát triển công cụ; không phải dự án cho khách hàng |
| 2a | Thời gian viết đặc tả UT | 3–8 ngày công cho mỗi UT | có số (khoảng) | §3; §2 câu 1 | Đơn vị ngày công do Hoàng xác nhận (09/12). Câu 1 nói thêm: mỗi màn hình tính theo tuần, màn hình quan trọng có thể tới cả tháng |
| 2b | Thời gian viết UT code thủ công | không có | không có số | §3 | Biên bản chỉ ghi "tính bằng tuần" |
| 3 | Tỷ lệ ca UT bị sửa khi review | khoảng 10% | ước lượng | §3; §2 câu 2 | Câu 2: "thường dưới 10% sau khi review với khách hàng", phụ thuộc dự án và chất lượng nhân sự |
| 4 | Lỗi lọt qua UT trong 3 tháng | không có | chưa đo | §3 | Chỉ có mô tả định tính (§2 câu 3): edge case và trường hợp kiểu fuzzy test bị bỏ sót, lệch cách hiểu nghiệp vụ giữa các module; thường phát hiện ở IT/ST |

Tóm tắt: trong 4 chỉ số, 2 có số (chỉ số 1, 2a), 1 là ước lượng (chỉ số 3), 1 chưa đo (chỉ số 4); thời gian viết UT code thủ công (2b) không có số.

## Giới hạn khi dùng bảng

- Chỉ có 1 buổi, 2 người, phần về công cụ chủ yếu từ 1 người. Không khái quát cho cả bộ phận hay công ty.
- Bộ phận dùng công cụ trên 1 dự án nội bộ, nên các số trên chưa phản ánh dự án cho khách hàng.
- Tỷ lệ 10% là ước lượng của người được phỏng vấn, không phải số đo.

## Điểm chưa rõ trong biên bản

- "Mỗi UT" ở chỉ số 2a là một màn hình, một module hay một tài liệu đặc tả UT: biên bản không nói rõ.
- Chỉ số 3: §3 ghi "khoảng 10%", §2 câu 2 ghi "thường dưới 10%". Bảng giữ "khoảng 10%" theo §3 và ghi cả hai nguồn.
