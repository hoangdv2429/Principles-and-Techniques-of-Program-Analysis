# BG-10 · Tổng hợp phiếu đánh giá của người dùng bộ phận

Người làm: Ngô Văn Tấn Lưu (tổng hợp) · Khung 14/12/2026 · Hào commit vào `work/WS4-hao/pilot/tong_hop.md` (`BAN_GIAO.md` BG-10; `work/WS1-hoang/bg10/quyet_dinh.md` mục 3b). AI (Claude Code) dựng khung theo phiếu; Lưu duyệt.

- **Nguồn:** nội dung phiếu đã ẩn danh do Hoàng chuyển (chỉ Hoàng liên hệ P1). Phiếu: [`phieu_danh_gia.md`](phieu_danh_gia.md). Gói P1 đã xem: [`goi/`](goi/) (PR #85).
- **Trạng thái:** *chưa có phiếu.* Hạn nhận phiếu 12:00 T3 15/12/2026; mốc dự phòng 12:00 T6 18/12/2026.

## Quy tắc tổng hợp

- **Chép nguyên** điểm và câu trả lời của P1. Phần "Ý chính" là tóm tắt của Lưu, ghi tách riêng, không thay câu gốc.
- **Một người trả lời:** không tính trung bình hay tỷ lệ. Báo từng điểm, kèm câu "đây là ý kiến của một người, không khái quát cho cả bộ phận".
- **Loại bằng chứng:** *mô tả* (`quyet_dinh.md` mục 4).
- Ô nào P1 bỏ trống thì ghi "không trả lời", không suy đoán.
- Không ghi tên P1, tên công ty hay tên công cụ (quy tắc 9). Câu trả lời có tên thì thay bằng "bộ phận", "công cụ BA tạo sinh" và ghi chú chỗ đã thay.
- Nếu P1 trả lời M2 bằng "như câu 1 hôm trước", chép câu trả lời câu 1 trong 7 câu hỏi bổ sung (`work/WS4-hao/khao_sat/cau_hoi_bo_sung.md`) và ghi nguồn.

## Thông tin phiếu

| Mục | Giá trị |
|---|---|
| Ngày nhận phiếu | *[điền]* |
| Số ca trong gói P1 xem | *[điền, lấy từ `goi/`]* |
| P1 có xem hết gói không | *[điền nếu phiếu nói; không nói thì "không nêu"]* |
| Đồng ý sử dụng (Phần 3) | *[có / không]* |

**Nếu P1 không đồng ý sử dụng:** dừng ở đây, không chép nội dung phiếu vào repo; báo Hào và Hoàng để dùng câu dự phòng (`quyet_dinh.md` mục 4).

## Phần 1. Mức đồng ý (L1–L4)

Thang: 1 = rất không đồng ý · 2 = không đồng ý · 3 = trung lập · 4 = đồng ý · 5 = rất đồng ý

| # | Ý kiến | Điểm (1–5) | Lý do P1 ghi (chép nguyên) |
|---|---|---|---|
| L1 | Tôi tin test đã qua các cổng hơn test sinh một lần không qua cổng. | *[ ]* | *[ ]* |
| L2 | Báo cáo của các cổng hữu ích cho người review test. | *[ ]* | *[ ]* |
| L3 | Chi phí thêm (thời gian chờ, token) của các cổng là chấp nhận được. | *[ ]* | *[ ]* |
| L4 | Có thể đưa bộ kiểm chứng vào quy trình của bộ phận. | *[ ]* | *[ ]* |

## Phần 2. Câu hỏi mở (M1–M3)

### M1. Nên giữ cổng nào, bỏ cổng nào? Vì sao?

- **Trả lời (chép nguyên):** *[ ]*
- **Ý chính (Lưu tóm tắt):** *[ ]*

### M2. Mỗi cổng nên chặn (không cho đi tiếp) khi nào, và khi nào chỉ cảnh báo?

- **Trả lời (chép nguyên):** *[ ]*
- **Ý chính (Lưu tóm tắt):** *[ ]*
- Liên quan: câu 1 của 7 câu hỏi bổ sung và ô "ngưỡng chặn" của TO-BE (`work/WS4-hao/khao_sat/to_be.md`).

### M3. Còn thiếu gì để bộ phận dùng thật?

- **Trả lời (chép nguyên):** *[ ]*
- **Ý chính (Lưu tóm tắt):** *[ ]*

## Ghi chú khi đọc

*[Điểm cần lưu ý khi Hào viết đoạn chương 6: câu bỏ trống, chỗ đã thay tên, câu trả lời trái với số trong gói, v.v. Không có thì ghi "không có".]*

Hai giới hạn phải ghi trong báo cáo dù phiếu nói gì (`quyet_dinh.md` mục 4):
- P1 là người phát triển công cụ BA tạo sinh, có thể thiên về công cụ của mình.
- Bộ kiểm chứng là phần nhóm thêm vào; L1–L4 hỏi về bộ kiểm chứng, không hỏi về chất lượng công cụ.

## Cho chương 6 (Hào viết)

- **Có phiếu:** dùng câu mẫu ở `quyet_dinh.md` mục 4, kèm điểm L1–L4 và ý chính M1–M3 ở trên.
- **Chưa có phiếu lúc 12:00 T6 18/12:** dùng câu dự phòng ở `quyet_dinh.md` mục 4; file này giữ trạng thái "chưa có phiếu".
