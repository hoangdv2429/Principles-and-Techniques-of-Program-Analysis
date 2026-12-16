# WS2 · BG-13 (English draft, bản cắt gọn)

Người làm: Nguyễn Thị Thu Hiền · Ngày: 16/12/2026 · Việc: BG-13 (issue #54; PR phần tiếng Anh hạn tối 18/12; Hoàng ghép bản arXiv, nộp 19/12).

Bản tiếng Anh cho các phần Hiền phụ trách trong báo cáo, **cắt gọn ngày 16/12/2026 theo yêu cầu #54** (ước 2.500 từ; Duy giữ Introduction, Hiền giữ Related work). Cả ba file cộng 2.573 từ (background 1.058, philosophy 624, rq1 891). Không thêm kết quả mới; giữ nguyên các số và khoá trích dẫn đã duyệt; đồng bộ thuật ngữ với phần arXiv của Duy và Việt (`binding`, `protocol-specified`, `post-hoc`, `descriptive`, `outside-sample KillComplete (KC_outside)`, `run 1/run 2`, `the department's tool developer`, `a generative BA tool`). Hoàng ghép và đồng bộ trích dẫn với `refs.bib`.

| File | Nội dung | Tương ứng báo cáo |
|---|---|---|
| `background_related_work.md` | Background and related work: 4 mảng, khoảng trống RQ1–RQ4, đối chiếu 5 công trình gần nhất, giới hạn tìm tài liệu (12 bài: 1.046 → 527 → 12; chỉ arXiv + Crossref) | Chương 2 |
| `philosophy_methodology.md` | Methodological stance: hậu thực chứng, bác bỏ được, đăng ký trước/khoá phân tích, DSR với kết quả BG-09 và trạng thái BG-10, tam giác hoá | Chương 3.2 |
| `rq1.md` | RQ1: thang 5 khâu, E1, A+, trả lời 72/73, DevBench dẫn chiếu, giới hạn | Chương 5.1 |

## Nguồn và kiểm lại

- Ch2: `work/WS2-hien/bao_cao/ch2.md`, `bg06_tim_kiem.md`, `related_work.md`, `refs.bib` (39 khoá).
- Ch3.2: `work/WS2-hien/bao_cao/ch3.md`, `triet_ly.md`; kết quả BG-09 từ `work/WS6-viet/xac_nhan/ket_qua.md` (38 cặp, 15/38 → 24/38, +23,68 điểm, p = 0,015625, KTC [+11,11; +36,84]; token +63%, thiếu một phiên gates).
- Ch5.1: `work/WS2-hien/bao_cao/ch5_1.md`, `ch5_1_so_lieu.py`; `fail_causes.csv`; 72/73, KTC [92,6; 99,97].
- BG-10: gói gửi ngày 16/12; phiếu đã về ngày 16/12 (trước hạn 10:00 18/12), kết quả ở phần RQ4 (Hào). Bản tiếng Anh ghi trạng thái này trong `philosophy_methodology.md`.
- Đã kiểm lại: đủ 33 khoá trích dẫn của background và 3 khoá của philosophy; các số chính giữ nguyên so với bản tiếng Việt; không còn từ "wiring".

## Dùng AI (quy tắc 11)

AI (Claude Code) dịch, rút gọn ngày 16/12 từ chương 2, 3.2, 5.1 và các file arXiv đã duyệt; đồng bộ thuật ngữ với Duy/Việt; tính lại số từ file nguồn và kiểm lại danh sách khoá trích dẫn so với `refs.bib`. Hiền cần đọc duyệt lại bản cắt gọn trước khi Hoàng ghép. Không có số mới ngoài báo cáo. Giữ quy tắc 9: dùng "the department", "a generative BA tool"; không ghi tên công ty/công cụ của bộ phận. Trích dẫn dùng khoá trong `work/WS2-hien/refs.bib`.

## Việc còn lại của Hoàng khi ghép

- Chèn trích dẫn theo khoá trong `refs.bib` (các file đã để khoá, khớp `refs.bib`); nếu bản arXiv dẫn `results/E1/RESULTS.md` cho E1/McNemar thì thêm khoá tương ứng.
- Cân đối độ dài 10–12 trang; có thể gộp `philosophy_methodology.md` vào Study Design.
- Kiểm lại tên gọi thống nhất: "binding", "KillComplete", "UT specification".
