# WS2 · BG-13 (English draft)

Người làm: Nguyễn Thị Thu Hiền · Ngày: 15/12/2026 · Việc: BG-13 (issue #54; PR phần tiếng Anh hạn tối 18/12; Hoàng ghép bản arXiv, nộp 19/12).

Bản tiếng Anh cho các phần Hiền phụ trách trong báo cáo, không thêm kết quả mới; mọi số lấy từ chương 2, 3.2, 5.1 đã qua rà soát BG-12 (bản cập nhật 15/12/2026, gồm kết quả BG-09 đã có trong `work/WS6-viet/xac_nhan/ket_qua.md`). Hoàng ghép, rút gọn còn 10–12 trang và đồng bộ trích dẫn với `refs.bib`.

| File | Nội dung | Tương ứng báo cáo |
|---|---|---|
| `background_related_work.md` | Background and related work: 4 mảng, khoảng trống RQ1–RQ4, bảng đối chiếu 5 công trình, giới hạn tìm tài liệu (12 bài: 1.046 → 527 → 12; chỉ arXiv + Crossref) | Chương 2 |
| `philosophy_methodology.md` | Methodological stance: hậu thực chứng, bác bỏ được, đăng ký trước/khoá phân tích, DSR với kết quả BG-09, tam giác hoá | Chương 3.2 |
| `rq1.md` | RQ1: thang 5 khâu, E1, A+, trả lời 72/73, DevBench dẫn chiếu, giới hạn | Chương 5.1 |

## Nguồn và kiểm lại

- Ch2: `work/WS2-hien/bao_cao/ch2.md`, `bg06_tim_kiem.md`, `related_work.md`, `refs.bib` (39 khoá).
- Ch3.2: `work/WS2-hien/bao_cao/ch3.md`, `triet_ly.md`; kết quả BG-09 từ `work/WS6-viet/xac_nhan/ket_qua.md` (38 cặp, 15/38 → 24/38, +23,68 điểm, p = 0,015625, KTC [+11,11; +36,84]; token +63%, thiếu một phiên gates).
- Ch5.1: `work/WS2-hien/bao_cao/ch5_1.md`, `ch5_1_so_lieu.py`; `fail_causes.csv`; 72/73, KTC [92,6; 99,97].
- Trạng thái BG-10 trong bản này: gói gửi 15/12, phiếu 10:00 18/12, chưa có kết quả.

## Dùng AI

AI (Claude Code) dịch và rút gọn từ chương 2, 3.2, 5.1 sang tiếng Anh; Hiền đã đọc và duyệt ngày 15/12/2026. Không có số mới ngoài báo cáo. Giữ quy tắc 9: dùng "the department", "the generative BA tool"; không ghi tên công ty/công cụ của bộ phận. Trích dẫn dùng khoá trong `work/WS2-hien/refs.bib`.

## Việc còn lại của Hoàng khi ghép

- Chèn trích dẫn theo khoá trong `refs.bib` (các file đã để khoá, khớp `refs.bib`); nếu bản arXiv dẫn `results/E1/RESULTS.md` cho E1/McNemar thì thêm khoá tương ứng.
- Cân đối độ dài 10–12 trang; có thể gộp `philosophy_methodology.md` vào Study Design.
- Kiểm lại tên gọi thống nhất: "wiring", "KillComplete", "UT specification".
