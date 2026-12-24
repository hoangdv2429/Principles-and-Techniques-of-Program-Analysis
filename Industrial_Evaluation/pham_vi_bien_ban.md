# Giải thích phạm vi mức "đã hoặc đang áp dụng" trong biên bản 18/12/2026

Người làm: Đoàn Chính Hào · 23/12/2026 · Theo góp ý lần 3 của thầy (mục 2, dòng 3). Bản nháp nửa trang để Hoàng gửi kèm bản gốc biên bản cho thầy qua kênh riêng. Ngày 24/12/2026 Hoàng điền các ý mà kho không có nguồn. Phần dùng AI: Claude Code soạn từ các nguồn ghi ở cuối tệp; Hào đọc và duyệt.

**Cổng 1 đang ở mức thử, dạng gợi ý cho người review.** Biên bản chọn mức "đã hoặc đang áp dụng vào quy trình", nhưng phạm vi của mức này hẹp hơn tên gọi:

| Câu hỏi | Trả lời |
|---|---|
| Áp dụng cái gì | Chỉ cổng 1, là luật gợi ý UTQ-01 trong báo cáo chất lượng của công cụ BA tạo sinh. Luật nêu ca UT nên xem lại, không chặn. Cổng 2, 3 và 4 mới có đặc tả và vị trí đề xuất trong quy trình; cổng 2 và cổng 4 có thêm kết quả thực nghiệm. |
| Từ ngày nào | 15/12/2026, ngày mã của luật được ghi vào một nhánh của kho công cụ. Pull request chuyển sang chờ review ngày 17/12; tới 18/12 chủ kho chưa gộp. Ngày 24/12 chủ kho gộp phần dùng được của pull request vào nhánh chính, mã và test của nhóm giữ nguyên (Hoàng xác nhận). |
| Ai dùng | Hai người ở bộ phận đã chạy cổng 1: P1, người phát triển công cụ, và P2, người phụ trách kỹ thuật kiêm quản lý dự án. Đây là lời Hoàng xác nhận ngày 24/12, kho không có log của hai lần chạy này. Kho chỉ có minh chứng một người phát triển công cụ (P1) tự chạy lại phần kiểm **cổng 2 và cổng 4** ngày 16/12, không phải cổng 1. |
| Trên tài liệu nào | Các phép đo của nhóm với cổng 1 đều dùng đặc tả UT sinh từ benchmark công khai: 415 ca đã gán nhãn, 50 ca ngoài mẫu và 109 ca sinh lại. Nhóm không dùng tài liệu hay mã của bộ phận (thoả thuận bảo mật). Nhóm không nêu thông tin hay số liệu nào về việc dùng công cụ trên tài liệu nội bộ của bộ phận, và không tính việc đó là bằng chứng. |

**Điều biên bản không chứng minh.** Mức áp dụng là ý kiến của bộ phận. Chưa có số đo hiệu quả trên dự án của công ty, như thời gian review hay số cảnh báo đúng. Nhóm không kết luận là cả bốn cổng đã được áp dụng.

**Nguồn:** `Confirmation/README.md` (nội dung ẩn danh và giới hạn); `work/WS1-hoang/cong1-cong-cu/README.md` (luật, hai đợt, tình trạng pull request); `work/WS1-hoang/bao_cao/ch8.md` mục 8.5; `nhat_ky.md` dòng 15–20/12; báo cáo mục 6.1.6 (ba phép đo của luật).
