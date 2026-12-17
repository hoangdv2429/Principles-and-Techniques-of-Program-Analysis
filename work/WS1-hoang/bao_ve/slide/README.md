# Slide bảo vệ ghép của cả nhóm (BG-19)

- **Người làm:** Đỗ Việt Hoàng. **Ngày:** 17/12/2026.
- **Sản phẩm:** `slide_bao_ve.pptx`, 41 slide: 30 slide trình bày, 3 slide tài liệu tham khảo, 8 slide phụ lục. Khổ 4:3. Ngày trên bìa: 26/12/2026 theo thông báo của giảng viên. Đọc hết lời nói mất khoảng 17 phút (3,3 tiếng mỗi giây, chưa tính đổi người).
- **Trạng thái:** nháp, chờ Hoàng duyệt. File chưa được mở bằng PowerPoint; mới kiểm cấu trúc file và xem thử bằng ảnh vẽ gần đúng. Mở bằng PowerPoint xem từng slide trước khi dùng.

## Biên bản của bộ phận đang là giả định

Theo yêu cầu của Hoàng (17/12), slide 26 và 28 viết **như đã có biên bản ký, mọi mục ở mức cao nhất**. Lúc dựng slide biên bản **chưa ký** (dự kiến 18/12). Khi có bản ký:

1. Mở `bien_ban.json`, sửa từng mục theo đúng ô được tích, đổi `trang_thai` thành `"đã ký"`.
2. Chạy `python ghep_slide.py`, rồi `python ghep_slide.py --chot`.

Chưa làm hai bước này thì `--chot` báo lỗi, và ghi chú của slide 1, 26, 28 có dòng nhắc. Không trình bày hai slide này nếu bản ký thật khác nội dung trên slide. Số đo trên slide không phụ thuộc biên bản.

## Chuẩn: slide báo cáo tiến độ lần 1

Hoàng chọn `Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx` làm chuẩn cho cả mẫu và luồng nội dung (17/12).

- **Mẫu:** lấy nguyên layout, nền, logo, font Times New Roman, màu đỏ, hồng, xám; nhãn phần ở góc phải, tên người trình bày ở chân slide; ghi chú có thời lượng gợi ý, lời nói, người nói tiếp, "NẾU BỊ HỎI".
- **Luồng:** đi từng slide theo lần 1, cùng tên, cùng dạng trình bày, thay bằng kết quả cuối.

| Slide lần 1 | Slide bảo vệ | Người nói | Nội dung lấy từ |
|---|---|---|---|
| 1, 2 Bìa, Nội dung trình bày | 1, 2 | Hoàng | |
| 3 Bài toán tại bộ phận | 3 | Hào | slide 1 của Hào, rút gọn |
| 4 Hiện trạng và quy trình | 4 | Lưu | slide 1, 2 của Lưu, gộp |
| (chưa có) | 5 Ý chính | Hoàng | trang Tóm tắt của báo cáo, `work/WS1-hoang/hinh1/hinh1.json` |
| 5 Bốn câu hỏi nghiên cứu | 6 | Duy | slide 1 của Duy; phần đóng góp chuyển sang slide 27 |
| 6 Dữ liệu: chọn benchmark và lý do | 7 | Lưu | chương 4, slide 3 của Lưu |
| 7 Thiết kế thí nghiệm | 8 | Duy | slide 2 của Duy |
| 8 Quy trình thực nghiệm | 9 | Duy | slide 8 lần 1, chương 4; thêm dải nhánh có cổng |
| 9 Phương pháp đo | 10 | Duy | slide 9 lần 1, chương 4 |
| (chưa có) | 11 Bộ kiểm chứng 4 cổng | Hào | slide 2 của Hào |
| 10 Khái niệm nền từ Chương 9 | 12 | Hiền | slide 10 lần 1 |
| 11, 12 Ba bài báo gốc | 13, 14 | Hiền | slide 11, 12 lần 1, đổi theo RQ đã chốt 07/12 |
| 13 Từ ba bài gốc đến hai benchmark | 15 Từ tài liệu đến bốn khoảng trống | Hiền | slide 1 của Hiền, chương 2 |
| 14 Cải tiến so với Req2Test-Bench gốc | 16 | Hoàng | cột "Trạng thái" đổi thành "Kết quả" |
| 17 Kết quả E1 (biểu đồ và ba thẻ) | 17, 18, 19: RQ1, RQ2, RQ3 | Hiền, Việt, Duy | slide 3 của Hiền, slide 1 của Việt, slide 3 của Duy |
| 19 Pilot E1+ | 20, 21: RQ4, đặc tả UT | Thuỳ Anh | slide 1, 2 của Thuỳ Anh; slide 3 thành thanh "Ý nghĩa cho bộ phận" |
| (chưa có) | 22 BG-09 | Việt | slide 2 của Việt |
| (chưa có) | 23, 24 DevBench, đánh giá của bộ phận | Hào | slide 3, 4 của Hào, nguyên chữ |
| 18 Kết quả theo câu hỏi nghiên cứu | 25 | Hoàng | `data.json` |
| 20 Đối chiếu yêu cầu M1 | 26 | Hoàng | `data.json`, `bien_ban.json` |
| 21 Đóng góp và triết lý khoa học | 27 | Hiền | bảng 3.2 của Duy, slide 2 của Hiền |
| (chưa có) | 28 Đóng góp cho bộ phận và biên bản | Hoàng | chương 8.5, `bien_ban.json` |
| 22 Kế hoạch tới M2 | 29 Kế hoạch tiếp theo và giới hạn | Hoàng | chương 8.3, 8.4 |
| 23 đến 32 Cảm ơn, tài liệu, phụ lục | 30 đến 41 | Hoàng | xem dưới |

Bỏ hai slide của lần 1 vì không còn hợp: 15 "Công cụ đã chạy" (model và phiên bản nay ở chân slide 8) và 16 "Tiến độ thực nghiệm".

**Từng bạn kiểm slide của mình.** Slide 20, 23, 24 giữ nguyên chữ (trừ tiêu đề). Các slide khác đã rút gọn. Bản gốc của những slide bị rút hoặc gộp nhiều nằm ở phụ lục, nguyên chữ: Lưu 1 và 3, Hào 2, Hiền 2, Thuỳ Anh 3 (slide 34 đến 38). Ghi chú nào có dòng `[Soạn lại từ …]` là lời mới, người trình bày đọc lại.

## Đầu vào

| Phần | Nguồn |
|---|---|
| Slide, lời nói, câu hỏi dự kiến của sáu bạn | `work/WS<n>-<tên>/bao_ve/` |
| Lời nói cho slide của Hoàng và slide mới hoặc gộp | `loi_noi.md` |
| Số | `data.json`, do `so_lieu.py` đọc `work/WS1-hoang/bao_cao/ch8_so.md` và đếm theo dự án từ `results/E1`, `results/E1r2`; số khác lấy từ slide và chương của từng bạn, ghi ở `NGUON_SO` trong `ghep_slide.py` |
| Biên bản của bộ phận | `bien_ban.json` |
| Hỏi đáp của Hoàng | `../tra_loi_bao_ve.md` |
| Hình AS-IS, TO-BE | TikZ của Lưu và Hào; `ve_hinh.py` chỉ đổi màu và font |
| Tài liệu tham khảo | `work/WS5-luu/bao_cao/latex/main.pdf` (số thứ tự) và `work/WS2-hien/refs.bib`; cột phải là RQ dùng tài liệu đó, lấy từ mục trích trong `ch2.md`, `ch3.md` |
| Thuật ngữ | `thuat_ngu.md`, dòng có dấu ¹ ² chép từ slide lần 1, lần 2 |

## Chạy lại

Cần Python 3 với `python-pptx`, `lxml`, `pillow`, `pymupdf`; font TeX Gyre (đo bề rộng chữ); `xelatex` và TikZ (chỉ cho `ve_hinh.py`).

```
python so_lieu.py       # -> data.json
python ve_hinh.py       # -> hinh/*.png; chỉ khi TikZ gốc đổi
python tai_lieu.py      # -> tai_lieu.json; chạy lại khi danh mục trong main.pdf đổi
python ghep_slide.py    # -> slide_bao_ve.pptx, nguon_da_doc.json
```

- Cả bốn script có `--check`. `ghep_slide.py --check` kiểm: số từ hai chữ số trở lên trên slide phải có trong nguồn đã ghi, slide chép nguyên đủ từng từ, số trong biểu đồ khớp, không có tên riêng (quy tắc 9), và bài của các bạn chưa đổi sau lần ghép. Nó không kiểm được ý của câu chữ đã rút gọn.
- Bạn nào sửa slide hay lời nói thì sửa ở thư mục của mình. Nếu slide đó đã rút gọn thì sửa cả hàm tương ứng trong `ghep_slide.py`, rồi ghép lại; không sửa tay file pptx.
- Đổi thứ tự hay người nói: sửa `THU_TU` trong `ghep_slide.py`.

## Còn chờ

- Biên bản ký ngày 18/12: xem mục đầu.
- Bài gốc thứ ba, NameRTS (arXiv:2605.25356), chưa có trong danh mục của báo cáo, nên trên slide không có số. Hiền và Lưu bổ sung thì chạy lại `tai_lieu.py`.
- Câu 6 của `../tra_loi_bao_ve.md` (UTQ-01 ngoài mẫu): có số thì sửa ở đó rồi ghép lại.

## Phần dùng AI

Claude Code (máy chính) viết bốn script, dàn trang, rút gọn slide theo khung lần 1, nháp slide và lời nói của Hoàng cùng các lời nói ghi `[Soạn lại từ …]`. Hoàng đọc, sửa và duyệt; từng bạn duyệt phần mình trình bày. Phần dùng AI của sáu bạn ghi trong README của họ.

**Không đưa vào repo công bố** (như thư mục `bao_ve/`).
