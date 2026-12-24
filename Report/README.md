# Report · Báo cáo tiểu luận đề tài 1TT (nhóm M3, IT5440)

- **Người làm:** Ngô Văn Tấn Lưu (WS5) dựng khung và các bản tới 19/12/2026; Đỗ Việt Hoàng (WS1) dựng lại và thêm bản Word ngày 20/12/2026, dựng lại ngày 23/12 và 24/12/2026.
- **Tệp:** `bao_cao_1TT_M3.pdf`, 125 trang. Đây là bản sao của `work/WS5-luu/bao_cao/latex/main.pdf`; không sửa tay.
- **Bản Word:** `bao_cao_1TT_M3.docx`, cùng nội dung với PDF, sinh từ cùng các chương bằng [`work/WS1-hoang/bao_cao/word/`](../work/WS1-hoang/bao_cao/word/). Số chương, bảng, hình và tài liệu tham khảo trùng bản PDF; số trang khác vì Word ngắt trang khác. Mục lục là mục lục thật của Word: bấm Ctrl+A rồi F9 để cập nhật số trang theo máy đang mở.
- **Đầu vào:** các chương markdown trong `work/WS<n>-<tên>/bao_cao/` của từng thành viên.
- **Chạy lại** (cần pandoc ≥ 3, XeLaTeX, latexmk, bibtex, font Times New Roman; chi tiết ở `work/WS5-luu/bao_cao/latex/README.md`):
  ```bash
  python3 work/WS5-luu/bao_cao/latex/ghep.py
  cp work/WS5-luu/bao_cao/latex/main.pdf Report/bao_cao_1TT_M3.pdf
  # rồi dựng bản Word: xem work/WS1-hoang/bao_cao/word/README.md
  ```
- **Mới ở bản 20/12:** các chương đã dọn mã nội bộ; Phụ lục B đủ phần nguồn dữ liệu của mọi người; danh mục tài liệu theo mẫu của trường; bảng CRediT không còn tràn khỏi trang; sửa các chỗ chưa khớp giữa các chương 2, 8 và phụ lục.
- **Dựng lại tối 20/12:** thêm kết quả đo lại luật cổng 1 trên 109 ca của Thuỳ Anh (mục 6.1.6, 6.1.8); dùng đúng font Times New Roman; trả lại dấu hiệu tập hợp "G_i \ S_i" ở Bảng 4.3, bản trước bị mất khi ghép.
- **Dựng lại 23/12:** các sửa theo góp ý lần 3 của giảng viên (bảng ở `REVIEW_RESPONSE.md`), tám tài liệu mới ở chương 2, câu về 11 lượt trượt của A+ lượt 2.
- **Dựng lại 24/12 (bản nộp cuối):** ghi việc gộp cổng 1 ngày 24/12, câu về NDA, tên thành viên ở lời cam đoan; đính chính thời điểm chốt quy tắc chọn ca (chương 3, mục 6.4, mục 8.1, Phụ lục B); sửa câu ở trang Tóm tắt về nhánh thấy code và chạy được test.
- **Góp ý trên bản Word:** ghi bằng comment hoặc Track Changes, rồi sửa vào chương nguồn. Lần dựng sau sẽ ghi đè tệp Word.
- **Phần dùng AI:** Claude Code viết script ghép, dựng PDF và dựng bản Word. Ngày 20/12, Codex đọc soát chéo (chỉ đọc) và Claude Code đối chiếu từng điểm với tệp nguồn trước khi sửa. Nội dung các chương do từng thành viên viết và khai báo ở Phụ lục A. Hoàng xem bản PDF trước khi nộp.
