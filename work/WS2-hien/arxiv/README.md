# WS2 · BG-13 (English draft, bản cắt gọn)

Người làm: Nguyễn Thị Thu Hiền · Ngày: 16/12/2026; cập nhật 18/12/2026; Hiền đã duyệt bản 18/12/2026 · Việc: BG-13 (issue #54; PR phần tiếng Anh; Hoàng ghép bản arXiv/LaTeX `Paper/`, chưa tự nộp theo quyết định 17/12).

Bản tiếng Anh cho các phần Hiền phụ trách trong báo cáo. Ngày 16/12/2026 cắt gọn lần đầu theo yêu cầu #54 (ước 2.500 từ); ngày 18/12/2026 rà soát tiếp theo góp ý 17/12 trên #54: bỏ mã nội bộ (`BG-xx`, `y1-mo-rong`, `B-norun`, `Aplus2*`, `E1r2`) khỏi phần thân, tách đường dẫn tệp/script sang `work/WS2-hien/bao_cao/phu_luc_nguon_ws2.md` (và phần nguồn dưới đây), rút gọn còn **2.190 từ** (background 838, philosophy 553, rq1 799; trước đó 2.573 từ). Không thêm kết quả mới; giữ nguyên các số của nghiên cứu và khoá trích dẫn đã duyệt; đồng bộ thuật ngữ với phần arXiv của Duy và Việt (`binding`, `protocol-specified`, `post-hoc`, `descriptive`, `outside-sample KillComplete (KC_outside)`, `run 1/run 2`, `the department's tool developer`, `a generative BA tool`, `confirmatory run`, `prompt experiment on buggy code`). Hoàng ghép và đồng bộ trích dẫn với `refs.bib`.

| File | Nội dung | Tương ứng báo cáo |
|---|---|---|
| `background_related_work.md` | Background and related work: 4 mảng, khoảng trống RQ1–RQ4, đối chiếu 5 công trình gần nhất, giới hạn tìm tài liệu (12 bài: 1.046 → 527 → 12; chỉ arXiv + Crossref); có thêm REST-at và NameRTS | Chương 2 |
| `philosophy_methodology.md` | Methodological stance: hậu thực chứng, bác bỏ được, đăng ký trước/khoá phân tích, Design Science Research với kết quả lượt xác nhận và trạng thái đánh giá của bộ phận, tam giác hoá | Chương 3.2 |
| `rq1.md` | RQ1: thang 5 khâu, E1, A+, trả lời 72/73, DevBench dẫn chiếu, giới hạn | Chương 5.1 |

## Nguồn và kiểm lại

- Nguồn dữ liệu, script và đường dẫn đã tách khỏi phần thân: `work/WS2-hien/bao_cao/phu_luc_nguon_ws2.md`.
- Ch2: `work/WS2-hien/bao_cao/ch2.md`, `bg06_tim_kiem.md`, `related_work.md`, `refs.bib` (39 khoá).
- Ch3.2: `work/WS2-hien/bao_cao/ch3.md`, `triet_ly.md`; kết quả lượt xác nhận từ `work/WS6-viet/xac_nhan/ket_qua.md` (38 cặp, 15/38 → 24/38, +23,68 điểm, p = 0,015625, KTC [+11,11; +36,84]; token +63%, thiếu một phiên gates).
- Ch5.1: `work/WS2-hien/bao_cao/ch5_1.md`, `ch5_1_so_lieu.py`; `fail_causes.csv`; 72/73, KTC [92,6; 99,97].
- Đánh giá của bộ phận: gói gửi ngày 16/12; phiếu đã về ngày 16/12 (trước hạn 10:00 18/12), kết quả ở phần RQ4 (Hào). Bản tiếng Anh ghi trạng thái này trong `philosophy_methodology.md`.
- Đã kiểm lại ngày 18/12: 0 mã nội bộ (`BG-xx`, `y1-mo-rong`, `B-norun`, `Aplus2*`, `E1r2`, `E2ctrl`) và 0 đường dẫn repo trong ba mục; đủ 35 khoá trích dẫn của background (gồm REST-at, NameRTS) và 3 khoá của philosophy, tất cả có trong `refs.bib`; các số của E1, A+, lượt xác nhận và đánh giá của bộ phận khớp bản tiếng Việt; không thêm số mới.

## Dùng AI (quy tắc 11)

AI (Claude Code) dịch, rút gọn ngày 16/12 từ chương 2, 3.2, 5.1 và các file arXiv đã duyệt; đồng bộ thuật ngữ với Duy/Việt; ngày 18/12 hỗ trợ thay mã nội bộ bằng tên dễ hiểu, bỏ đường dẫn tệp khỏi phần thân và rút gọn thêm. Hiền đã đọc duyệt lại bản cắt gọn ngày 18/12/2026 trước khi Hoàng ghép. Không có số mới ngoài báo cáo. Giữ quy tắc 9: dùng "the department", "a generative BA tool"; không ghi tên công ty/công cụ của bộ phận. Trích dẫn dùng khoá trong `work/WS2-hien/refs.bib`.

## Việc còn lại của Hoàng khi ghép

- Chèn trích dẫn theo khoá trong `refs.bib` (các file đã để khoá, khớp `refs.bib`).
- Cân đối độ dài 10–12 trang; có thể gộp `philosophy_methodology.md` vào Study Design.
- Kiểm lại tên gọi thống nhất: "binding", "KillComplete", "UT specification".
