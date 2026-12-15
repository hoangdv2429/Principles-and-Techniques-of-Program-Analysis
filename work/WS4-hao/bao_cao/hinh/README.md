# Hình 1.2 · Quy trình TO-BE với bộ kiểm chứng 4 cổng

- **Người làm:** Đoàn Chính Hào. **Ngày:** 14/12/2026.
- **Nội dung:** theo `../../khao_sat/to_be.md` bản 14/12 (vòng review tài liệu cho cổng 1, vòng review UT code cho cổng 2–4 [H câu 3]; cổng 1 gợi ý, cổng 2–4 cảnh báo theo [B §8 câu 1] và quyết định 15/12 (#96); cổng chạy tự động, TL xem kết quả [H câu 3]).
- **Kiểu:** cùng màu, khối và mũi tên với Hình 1.1 (AS-IS) của Lưu (`work/WS5-luu/bao_cao/latex/gen/as_is.tikz`); vẽ hai hàng để chữ đủ to trên khổ A4 dọc. Màu cam đánh dấu phần TO-BE thêm vào.

| Tệp | Dùng cho |
|---|---|
| `to_be.tikz` | Báo cáo LaTeX: `\input` trực tiếp (cần thư viện `positioning, shapes.geometric, arrows.meta, calc, fit, backgrounds`) |
| `to_be.tex` | Bản đứng riêng để biên dịch thử |
| `to_be.pdf`, `to_be.png` | Xem nhanh; slide BG-19 và bản Word |
| `ve.sh` | Vẽ lại PDF, PNG từ `to_be.tikz` |

Chạy lại: `bash work/WS4-hao/bao_cao/hinh/ve.sh` (cần xelatex, TikZ, font TeX Gyre, pdftoppm).

**AI:** Claude Code vẽ hình theo `to_be.md` và theo mẫu của Lưu; Hào duyệt.
