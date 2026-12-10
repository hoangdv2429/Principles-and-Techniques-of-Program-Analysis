# BG-07 · Mã hoá chủ đề từ biên bản phỏng vấn (khung, chưa có dữ liệu)

Người làm: Đoàn Chính Hào · Khung dựng 07/12/2026; bảng mã định trước 09/12/2026 · AI (Claude Code) dựng khung và đề xuất mã định trước theo `BAN_GIAO.md` BG-07; Hào duyệt mã và tự mã hoá.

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

**Mã định trước (diễn dịch).** Soạn ngày 09/12/2026, **trước khi có biên bản**, từ 6 câu hỏi ở Bảng 1, 4 cổng của bộ kiểm chứng (`to_be.md`) và RQ4. AI đề xuất, Hào duyệt từng mã (cột "Duyệt"). Commit bảng này trước khi đọc biên bản, để thời điểm commit chứng minh mã được đặt trước khi xem dữ liệu.

**Mã quy nạp.** Ý trong biên bản không khớp mã nào ở dưới thì Hào đặt mã mới, tên bắt đầu bằng `M_`, ghi ngày thêm. Không sửa định nghĩa mã định trước sau khi đọc biên bản; nếu cần thì thêm mã mới và ghi lý do. Mã định trước không có đoạn nào trong biên bản thì để trống hai cột trích, không xoá.

| Mã | Định nghĩa (một câu) | Câu hỏi, cổng | Duyệt | Trích P1 (vị trí) | Trích P2 (vị trí) |
|---|---|---|---|---|---|
| **A. Hiện trạng** | | | | | |
| `A1_nguoi_viet_ut` | Ai viết đặc tả UT và UT hiện nay: người, công cụ, hay người sửa đầu ra của công cụ | Q1 | | | |
| `A2_cong_suc_ut` | Thời gian hoặc công sức viết đặc tả UT hay UT cho một màn hình hoặc module, có số hay chỉ ước lượng | Q1 | | | |
| `A3_review_sua` | Ca UT bị reviewer sửa hoặc bỏ: tần suất, loại sửa, lý do | Q2 | | | |
| `A4_loi_lot` | Loại lỗi lọt qua UT và bị phát hiện ở bước sau | Q3 | | | |
| **B. Cách dùng công cụ** | | | | | |
| `B1_dung_dac_ta` | Đặc tả UT do công cụ sinh được đưa vào bước nào của quy trình, ai dùng | Q4 | | | |
| `B2_sua_dau_ra` | Người dùng sửa, bổ sung hay bỏ đầu ra của công cụ trước khi dùng | Q4; cổng 1 | | | |
| `B3_cho_chua_ro` | Cách bộ phận xử lý chỗ yêu cầu mơ hồ hoặc câu hỏi mở của công cụ: ai trả lời, khi nào | Q4; cổng 1 | | | |
| **C. Niềm tin vào test** | | | | | |
| `C1_bang_chung_tin` | Bằng chứng người được phỏng vấn cần để tin một test do agent sinh (chạy đạt, độ phủ, bắt lỗi, người đọc lại…) | Q5; cổng 3, 4 | | | |
| `C2_chan_hay_bao` | Cổng kiểm tra nên chặn hay chỉ cảnh báo, và ai được bỏ qua cảnh báo | Q5; cả 4 cổng | | | |
| `C3_vai_tro_review` | Vai trò người review khi test do agent sinh: đọc hết, đọc ca bị cảnh báo, hay không đọc | Q5; cổng 3, 4 | | | |
| `C4_nghi_ngai` | Lo ngại cụ thể về test do agent sinh (test chỉnh theo code sai, test đạt mà không kiểm gì…) | Q5; cổng 3, 4 | | | |
| **D. Chi phí** | | | | | |
| `D1_chi_phi_chap_nhan` | Mức thời gian chờ và token được coi là chấp nhận được, có ngưỡng hay không | Q6 | | | |
| `D2_so_voi_lam_tay` | So sánh chi phí của công cụ và agent với làm tay | Q6; RQ4 | | | |
| **E. Áp dụng** | | | | | |
| `E1_rao_can` | Điều cản trở đưa công cụ và test do agent sinh vào quy trình (bảo mật, định dạng tài liệu, công cụ hiện có…) | RQ4 | | | |
| `E2_dau_vao_that` | Khác biệt giữa tài liệu yêu cầu thật của bộ phận và đầu vào thí nghiệm (kịch bản Gherkin, PRD) | chương 1 mục 1.6 | | | |
| **Mã quy nạp** (thêm khi mã hoá) | | | | | |
| | | | | | |

## Bảng 3. Chủ đề

| Chủ đề | Gồm các mã | P1 | P2 | Dùng cho (AS-IS, TO-BE cổng nào, RQ4, chương 1) |
|---|---|---|---|---|
| | | | | |

## Đầu ra khi có biên bản

- Bảng 1–3 điền đủ; câu nào biên bản không có thì ghi lại để Hoàng hỏi bổ sung.
- Hình AS-IS (`as_is.md`) vẽ từ Bảng 3; khung TO-BE (`to_be.md`) điền các cột "cần biên bản".
- Số liệu hiện trạng là việc của Lưu (`work/WS5-luu/hien_trang/`); ở đây chỉ trích dẫn, không đếm lại.
