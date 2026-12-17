# Slide bảo vệ ghép của cả nhóm (BG-19)

- **Người làm:** Đỗ Việt Hoàng. **Ngày:** 17/12/2026.
- **Sản phẩm:** `slide_bao_ve.pptx`, 32 slide: 27 slide trình bày, 3 slide tài liệu tham khảo, 2 slide thuật ngữ. Khổ 4:3.
- **Trạng thái:** nháp, chờ Hoàng duyệt. File chưa được mở bằng PowerPoint; mới kiểm cấu trúc file và xem thử bằng ảnh vẽ gần đúng. Mở bằng PowerPoint xem từng slide trước khi dùng.

## Chuẩn trình bày

Hoàng chọn slide báo cáo tiến độ lần 1 làm chuẩn (17/12), nên lấy nguyên:

- **Mẫu:** layout, nền, logo, font Times New Roman, màu đỏ, hồng, xám của `Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx`; nhãn phần ở góc phải, tên người trình bày ở chân slide.
- **Mạch 5 phần:** Bài toán · Câu hỏi và cách giải quyết · Cơ sở lý thuyết · Kết quả · Kết luận, rồi "Xin cảm ơn", tài liệu tham khảo, phụ lục. Hai phần cuối của lần 1 là "Tiến độ hiện tại" và "Kế hoạch", nay là "Kết quả" và "Kết luận".
- **Ghi chú (notes):** thời lượng gợi ý, lời nói, người nói tiếp, và "NẾU BỊ HỎI".

## Đầu vào

| Phần | Nguồn |
|---|---|
| Slide, lời nói, câu hỏi dự kiến của sáu bạn | `work/WS<n>-<tên>/bao_ve/` |
| Slide của Hoàng (1, 2, 3, 11, 14, 25, 26, 27) | `loi_noi.md`; số từ `data.json`, do `so_lieu.py` đọc `work/WS1-hoang/bao_cao/ch8_so.md`; slide 11 theo slide 10 của lần 1 |
| Hỏi đáp của Hoàng | `../tra_loi_bao_ve.md` |
| Hình AS-IS, TO-BE | TikZ của Lưu và Hào; `ve_hinh.py` chỉ đổi màu và font |
| Tài liệu tham khảo | `work/WS5-luu/bao_cao/latex/main.pdf` (số thứ tự) và `work/WS2-hien/refs.bib` |
| Thuật ngữ | `thuat_ngu.md`, dòng có dấu ¹ ² chép từ slide lần 1, lần 2 |

Chữ trên slide của sáu bạn giữ nguyên; chỉ dàn trang lại, đổi màu, viết hoa chữ đầu dòng, và đổi "slide 3" của Duy sang số slide trong bản ghép. Slide TO-BE của Hào tách thành hai slide. Câu chuyển ý trong lời nói được bỏ, thay bằng dòng `[Tiếp theo: …]`, vì thứ tự ghép khác.

## Chạy lại

Cần Python 3 với `python-pptx`, `lxml`, `pillow`, `pymupdf`; font TeX Gyre (đo bề rộng chữ); `xelatex` và TikZ (chỉ cho `ve_hinh.py`).

```
python so_lieu.py       # -> data.json
python ve_hinh.py       # -> hinh/*.png; chỉ khi TikZ gốc đổi
python tai_lieu.py      # -> tai_lieu.json; chạy lại khi danh mục trong main.pdf đổi
python ghep_slide.py    # -> slide_bao_ve.pptx
```

- Cả bốn script có `--check`. `ghep_slide.py --check` so từng từ trên slide với bản gốc của từng người, so số trong biểu đồ, và tìm tên riêng theo quy tắc 9.
- Bạn nào sửa slide thì sửa ở thư mục của mình rồi chạy lại `ghep_slide.py`; không sửa tay file pptx.
- Đổi thứ tự: sửa danh sách `THU_TU` trong `ghep_slide.py`.

## Còn chờ

- Thư của bộ phận ký ngày 18/12: chưa nhắc trên slide. Có bản ký thì sửa slide 26 và câu 10 của `../tra_loi_bao_ve.md`.
- Câu 6 của `../tra_loi_bao_ve.md` (UTQ-01 ngoài mẫu): có số thì sửa ở đó rồi ghép lại.

## Phần dùng AI

Claude Code (máy chính) viết bốn script, dàn trang, nháp slide và lời nói của Hoàng. Hoàng đọc, sửa và duyệt. Nội dung của sáu bạn do từng người làm; phần dùng AI của họ ghi trong README của họ.

**Không đưa vào repo công bố** (như thư mục `bao_ve/`).
