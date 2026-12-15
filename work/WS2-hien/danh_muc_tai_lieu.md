# Danh mục tài liệu theo hướng dẫn tiểu luận

Người làm: Nguyễn Thị Thu Hiền · Ngày: 15/12/2026 · Việc: P2 theo rà soát #54 (comment 7727057437) · Trạng thái: đã chuẩn bị file style; **cần Lưu chép vào `work/WS5-luu/bao_cao/latex/` và biên dịch thử** (máy Hiền không có TeX Live/BibTeX).

## 1. Quy định trong hướng dẫn

Theo `Reference/thong-bao/HuongDanTieuLuan 2026.pdf`, mục III.1.3:

- Trích dẫn trong bài ghi số thứ tự tài liệu trong ngoặc vuông: `[x,y,z]`.
- Danh mục Tài liệu tham khảo ở cuối báo cáo đánh số `[1]`, `[2]`, …
- Tài liệu có 2 hoặc 3 tác giả ghi tên tất cả; **nhiều hơn 3 tác giả ghi tên người đầu tiên kèm cụm từ "và cộng sự"**.
- Sách: tên tác giả, tên sách, nơi xuất bản, nhà xuất bản, năm. Bài báo tạp chí: tên tác giả, "tên bài báo", tên tạp chí, số, pp, tháng năm. Bài hội nghị: tên tác giả, "tên bài báo", tên hội nghị, địa điểm, thời gian, pp.
- Chỉ liệt kê những tài liệu được trích dẫn trong báo cáo.

Quy cách nhóm đã áp dụng ở bản Word: `work/WS5-luu/README.md` mục "Quy cách đã áp dụng" (dòng trích dẫn dạng [x,y,z]; danh mục tự đánh [1], [2]…; tác giả trên 3 người ghi "và cộng sự").

## 2. Khoảng trống hiện tại ở bản LaTeX

Theo `work/WS5-luu/bao_cao/latex/README.md` mục "Known gaps / deferred":

> Danh mục tài liệu theo kiểu `unsrtnat` (ghi "and", liệt kê đủ tác giả), chưa đúng mẫu "và cộng sự" của hướng dẫn.

`main.tex` đang dùng `\bibliographystyle{unsrtnat}` và `preamble.tex` dùng `natbib` với `numbers,square,comma,sort&compress`, nên số thứ tự `[1]` đã đúng; phần lệch nằm ở cách in tác giả và tiêu đề.

## 3. File đã làm

[`vn-guide.bst`](vn-guide.bst): bản sao `unsrtnat.bst` của gói `natbib`, sửa đúng phần lệch:

- `format.names`: in họ tên tác giả theo kiểu viết tắt tên (ví dụ `T. Ma`, `H. S. Wang`); 2 tác giả `A and B`; 3 tác giả `A, B, and C`; **trên 3 tác giả chỉ in tác giả đầu và thêm ` và cộng sự`**;
- `format.title`: đặt tên bài trong dấu ngoặc kép kiểu `` ``…'' `` như mẫu "tên bài báo";
- giữ nguyên thứ tự trích dẫn (`unsrt`) và các trường `journal` in nghiêng, `volume/number/pages/year` như `unsrtnat`.

File dùng UTF-8 cho cụm "và cộng sự" (bản đang biên dịch bằng XeLaTeX nên xử lý được; nếu BibTeX bản cũ không giữ được ký tự UTF-8 thì báo Hiền chỉnh sang mã TeX).

## 4. Cách dùng (thuộc thư mục của Lưu, Hiền không sửa)

1. Chép `work/WS2-hien/vn-guide.bst` vào `work/WS5-luu/bao_cao/latex/vn-guide.bst`.
2. Trong `work/WS5-luu/bao_cao/latex/main.tex`, đổi `\bibliographystyle{unsrtnat}` thành `\bibliographystyle{vn-guide}`.
3. Chạy `python3 work/WS5-luu/bao_cao/latex/ghep.py` và kiểm danh mục trong `main.pdf`: tài liệu >3 tác giả phải hiện "và cộng sự"; số `[n]` và thứ tự trích dẫn khớp trước/sau.

Lưu ý: khi tên tác giả chuyển sang dạng viết tắt tên, chữ có dấu trong tên (Schäfer, Mündler, Höst…) cần kiểm trực tiếp trong PDF sau khi build.

## 5. Nguồn và phạm vi

- `work/WS2-hien/refs.bib` (39 khoá, cập nhật 15/12/2026) giữ nguyên; không cần sửa khoá hay trường tác giả để chuyển kiểu danh mục.
- File `.bst` này chỉ là style; không sửa nội dung của người khác. Việc đổi `main.tex` và build thuộc Lưu.
- Không có TeX Live/BibTeX trên máy này nên chưa biên dịch thử; đã kiểm cú pháp thay đổi thủ công trên `unsrtnat.bst`.
