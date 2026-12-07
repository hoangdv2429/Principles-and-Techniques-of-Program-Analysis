# BG-07 · Mã hoá chủ đề từ biên bản phỏng vấn (khung, chưa có dữ liệu)

Người làm: Đoàn Chính Hào · Khung dựng 07/12/2026 · AI (Claude Code) dựng khung theo `BAN_GIAO.md` BG-07; Hào mã hoá.

**Trạng thái: chờ biên bản.** Hoàng đã phỏng vấn 2 người phụ trách công cụ ở bộ phận (07/12/2026), biên bản ẩn danh (P1, P2) chưa có trong repo. Không phỏng vấn thêm (BAN_GIAO BG-07).

## Quy tắc

- Chỉ dùng biên bản ẩn danh của Hoàng. Không ghi tên công ty, tên người, tên dự án, tên công cụ (quy tắc 9). Người được phỏng vấn gọi là P1, P2.
- Trích nguyên văn ngắn từ biên bản, ghi vị trí (đoạn hoặc dòng). Không diễn giải thay lời người được phỏng vấn.
- Câu biên bản không trả lời thì ghi "không có", không suy đoán.
- **Mã hoá do Hào làm tay** (giống quy tắc 8 với phần mã hoá: AI không gán mã thay). AI chỉ được dựng bảng và kiểm định dạng.
- Báo cáo ghi rõ: chỉ 2 người, cùng phụ trách công cụ, không khái quát cho cả bộ phận; một người mã hoá, không có số đồng thuận.

## Cách mã hoá

Theo các bước phân tích chủ đề của Braun và Clarke (2006): đọc làm quen → gán mã ban đầu → gom mã thành chủ đề → rà lại chủ đề với biên bản → đặt tên và định nghĩa chủ đề → viết. Mã gán theo câu hoặc đoạn; một đoạn có thể mang nhiều mã. (Cần thêm mục `braun2006thematic` vào `refs.bib`: báo Hiền, BG-06.)

## Bảng 1. Biên bản trả lời được câu hỏi nào (câu hỏi giảng viên gợi ý, BAN_GIAO BG-07)

| # | Câu hỏi | P1 trả lời? | P2 trả lời? | Vị trí trong biên bản | Ghi chú (câu chưa có thì Hoàng hỏi bổ sung nếu được) |
|---|---|---|---|---|---|
| Q1 | Ai viết đặc tả UT, mất bao lâu cho một màn hình hoặc module | | | | |
| Q2 | Tỷ lệ ca UT bị reviewer sửa | | | | |
| Q3 | Lỗi nào thường lọt qua UT | | | | |
| Q4 | Đặc tả UT do công cụ sinh đang được dùng thế nào | | | | |
| Q5 | Cần bằng chứng gì để tin test do agent sinh | | | | |
| Q6 | Chi phí chờ và token bao nhiêu là chấp nhận được | | | | |

Giá trị cột "trả lời?": `co`, `mot_phan`, `khong`.

## Bảng 2. Bảng mã

| Mã | Định nghĩa (một câu) | Trích P1 (vị trí) | Trích P2 (vị trí) | Câu hỏi liên quan |
|---|---|---|---|---|
| | | | | |

## Bảng 3. Chủ đề

| Chủ đề | Gồm các mã | P1 | P2 | Dùng cho (AS-IS, TO-BE cổng nào, RQ4, chương 1) |
|---|---|---|---|---|
| | | | | |

## Đầu ra khi có biên bản

- Bảng 1–3 điền đủ; câu nào biên bản không có thì ghi lại để Hoàng hỏi bổ sung.
- Hình AS-IS (`as_is.md`) vẽ từ Bảng 3; khung TO-BE (`to_be.md`) điền các cột "cần biên bản".
- Số liệu hiện trạng là việc của Lưu (`work/WS5-luu/hien_trang/`); ở đây chỉ trích dẫn, không đếm lại.
