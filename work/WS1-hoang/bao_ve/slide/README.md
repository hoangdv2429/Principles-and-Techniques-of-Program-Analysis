# Slide bảo vệ ghép của cả nhóm (BG-19)

- **Người làm:** Đỗ Việt Hoàng. **Ngày:** 17/12/2026, ghép lại 20/12/2026, sửa 23/12/2026 theo góp ý lần 3 của thầy.
- **Sản phẩm:** `slide_bao_ve.pptx`, 53 slide: 28 slide trình bày, 1 slide ẩn (25), 4 slide tài liệu tham khảo, 20 slide phụ lục. Khổ 4:3. Ngày trên bìa: 26/12/2026 theo thông báo của giảng viên. Đọc hết lời nói mất khoảng 21 phút (3,3 tiếng mỗi giây, chưa tính đổi người).
- **Trạng thái:** Hoàng đã soát tay và sửa (tối 20/12), các chỗ sửa đã đưa vào script. Đã chuyển sang PDF bằng LibreOffice 26.8 và xem cả 53 slide ngày 20/12. Sửa theo góp ý phản biện ngày 20/12, rồi soát lại từng câu hỏi nghiên cứu với bằng chứng và xếp lại để nối tiếp từ M2, và ghép bốn slide mới của Thuỳ Anh (tối 20/12): `THAY_DOI_2012.md`. Ngày 23/12 sửa 17 slide và lời nói theo góp ý lần 3 của thầy, không đổi số thứ tự slide (mục cuối của `THAY_DOI_2012.md`); chờ Hoàng duyệt. Chưa mở bằng PowerPoint; mở xem lại trên máy sẽ trình chiếu.

## Biên bản của bộ phận

Biên bản đã ký ngày 18/12/2026, mọi ô ở mức cao nhất; `bien_ban.json` ghi theo bản ký. Slide 25 và 27 lấy nội dung từ tệp này. Slide 23, 25 và 27 nêu thực trạng trước (cổng 1 đang thử ở dạng gợi ý; chỉ cổng 1 có mã trong công cụ, chủ repo gộp ngày 24/12; cổng 2–4 mới có đặc tả và đề xuất) rồi mới dẫn biên bản. Không viết cả bốn cổng đã áp dụng. Đổi nội dung thì sửa `bien_ban.json`, chạy `python ghep_slide.py`, rồi `python ghep_slide.py --chot`.

## Chuẩn: slide báo cáo tiến độ lần 1

Hoàng chọn `Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx` làm chuẩn cho cả mẫu và luồng nội dung (17/12).

- **Mẫu:** lấy nguyên layout, nền, logo, font Times New Roman, màu đỏ, hồng, xám; nhãn phần ở góc phải, tên người trình bày ở chân slide; ghi chú có thời lượng gợi ý, lời nói, người nói tiếp, "NẾU BỊ HỎI".
- **Luồng:** giữ khung năm phần của lần 1, thay bằng kết quả cuối. Từ tối 20/12 bài nối tiếp từ báo cáo tiến độ 2 (M2): slide 4 ghi kết luận nào đổi, lý thuyết đã trình bày gộp còn một slide, quy trình thực nghiệm chuyển xuống phụ lục (Hoàng duyệt).

Người nói (Hoàng, 24/12): mỗi phần một hoặc hai người, đổi một lần. Khai ở `LUOT_NOI` trong `ghep_slide.py`.

| Phần | Slide | Người nói |
|---|---|---|
| Mở đầu, 1 Bài toán | 1–4, 5–6 | Hoàng, Lưu |
| 2 Câu hỏi và cách giải quyết | 7–9, 10–11 | Thuỳ Anh, Hào |
| 3 Cơ sở lý thuyết | 12–13 | Hiền |
| 4 Kết quả | 14–18, 19–23 | Duy, Việt |
| 5 Kết luận và kế hoạch | 24–26 (25 ẩn), 27–29 | Hiền, Hoàng |

Bảng dưới: cột thứ ba là người soạn nội dung slide; câu hỏi về slide đó do người soạn trả lời.

| Slide lần 1 | Slide bảo vệ | Người soạn | Nội dung lấy từ |
|---|---|---|---|
| 1, 2 Bìa, Nội dung trình bày | 1, 2 | Hoàng | |
| 3 Bài toán tại bộ phận | 3 | Hào | slide 1 của Hào, rút gọn |
| (chưa có; theo slide 4, 10, 27 của M2) | 4 Từ M2 đến nay | Hoàng | `data.json`, bài M2, nguồn ở `NGUON_SO` |
| 4 Hiện trạng và quy trình | 5 | Lưu | slide 1, 2 của Lưu, gộp |
| (chưa có) | 6 Ý chính | Hoàng | trang Tóm tắt của báo cáo, `work/WS1-hoang/hinh1/hinh1.json` |
| 5 Bốn câu hỏi nghiên cứu | 7 | Duy | slide 1 của Duy; phần đóng góp chuyển sang slide 26; RQ4 ghi đã cập nhật theo góp ý của thầy |
| 6 Dữ liệu: chọn benchmark và lý do | 8 | Lưu | chương 4, slide 3 của Lưu |
| 7 Thiết kế thí nghiệm | 9 | Duy | slide 2 của Duy |
| 8 Quy trình thực nghiệm | 48 (phụ lục) | Duy | slide 8 lần 1, chương 4; thêm dải nhánh có cổng |
| 9 Phương pháp đo | 10 | Duy | slide 9 lần 1, chương 4 |
| (chưa có) | 11 Bộ kiểm chứng 4 cổng | Hào | slide 2 của Hào; câu về công cụ V1.0 theo `USAGE.md` |
| 10, 11, 12 Khái niệm Chương 9, ba bài báo gốc | 12 (gộp) | Hiền | slide 10–12 lần 1, đổi theo RQ đã chốt 07/12; bản đầy đủ ở slide 49, 50, 51 |
| 13 Từ ba bài gốc đến hai benchmark | 13 Từ tài liệu đến bốn khoảng trống | Hiền | slide 1 của Hiền, chương 2 |
| 14 Cải tiến so với Req2Test-Bench gốc | 14 | Hoàng | dựng thành hình; bảng đầy đủ ở slide 47 |
| 17 Kết quả E1 (biểu đồ và ba thẻ) | 15, 16, 17: RQ1, RQ2, RQ3 | Hiền, Việt, Duy | slide 3 của Hiền, slide 1 của Việt, slide 3 của Duy |
| (chưa có; ca đã nêu ở slide 29 của M2) | 18 Một ca cụ thể: test chạy đạt mà vẫn bỏ sót lỗi | Duy | `ca_sot_loi.json` |
| 19 Pilot E1+ | 19, 20: RQ4, đặc tả UT | Thuỳ Anh | slide 1, 2 của Thuỳ Anh (PR #171); slide 4 ở phụ lục 39; slide 3 (UTQ-01) ở phụ lục 38 |
| (chưa có) | 21 BG-09 | Việt | slide 2 của Việt |
| (chưa có) | 22, 23 DevBench, đánh giá của bộ phận | Hào | slide 3, 4 của Hào, nguyên chữ |
| 18 Kết quả theo câu hỏi nghiên cứu | 24 Tóm tắt bốn RQ (mỗi RQ một số chính, một giới hạn) | Hoàng | `data.json` |
| 20 Đối chiếu yêu cầu M1 | 25 (ẩn) | Hoàng | `data.json`, `bien_ban.json` |
| 21 Đóng góp và triết lý khoa học | 26 | Hiền | bảng 3.2 của Duy, slide 2 của Hiền |
| (chưa có) | 27 Đóng góp cho bộ phận và biên bản | Hoàng | chương 8.5, `bien_ban.json` |
| 22 Kế hoạch tới M2 | 28 Giới hạn và kế hoạch tiếp theo | Hoàng | chương 8.3, 8.4; mỗi giới hạn đi với một việc tiếp theo |
| 23 đến 32 Cảm ơn, tài liệu, phụ lục | 29 đến 53 | Hoàng | slide 41 đến 47: chi tiết phương pháp, dựng thêm ngày 20/12; slide 48 đến 51: slide chính chuyển xuống |

Bỏ hai slide của lần 1 vì không còn hợp: 15 "Công cụ đã chạy" (model và phiên bản nay ở chân slide 9) và 16 "Tiến độ thực nghiệm".

**Từng bạn kiểm slide của mình.** Slide 19, 22, 23 giữ nguyên chữ (trừ tiêu đề và các câu trong `THAY_CAU`). Các slide khác đã rút gọn. Bản gốc của những slide bị rút hoặc gộp nhiều nằm ở phụ lục, nguyên chữ: Lưu 1 và 3, Hào 2, Hiền 2, Thuỳ Anh 3 và 4 (slide 34 đến 39; slide 38 thêm một câu ở chân, khai trong `them_chu`). Ghi chú nào có dòng `[Soạn lại từ …]` là lời mới, người trình bày đọc lại.

## Đầu vào

| Phần | Nguồn |
|---|---|
| Slide, lời nói, câu hỏi dự kiến của sáu bạn | `work/WS<n>-<tên>/bao_ve/` |
| Lời nói cho slide của Hoàng và slide mới hoặc gộp | `loi_noi.md` |
| Số | `data.json`, do `so_lieu.py` đọc `work/WS1-hoang/bao_cao/ch8_so.md` và đếm theo dự án từ `results/E1`, `results/E1r2`; số khác lấy từ slide và chương của từng bạn, ghi ở `NGUON_SO` trong `ghep_slide.py` |
| Biên bản của bộ phận | `bien_ban.json` |
| Hỏi đáp của Hoàng | `../tra_loi_bao_ve.md` |
| Số thống kê, mẫu số, chi phí bổ sung | `thong_ke_them.json`, do `thong_ke_them.py` tính từ `results/E1`, `results/E1r2`, `work/WS6-viet/xac_nhan`, `work/WS1-hoang/bg09-may-chinh` |
| Ca cụ thể ở slide 18 | `ca_sot_loi.json`, do `ca_sot_loi.py` đọc từ `results/E1`, `results/E1r2` |
| Số test đạt mà bỏ sót lỗi (slide 4, 16, 26) | `work/WS1-hoang/ne-loi/ket_qua.json`, do `dem_ne_loi.py` đếm từ `y1-mo-rong` |
| Hình AS-IS, TO-BE | TikZ của Lưu và Hào, dàn lại hai hàng ở `hinh/*_slide.tikz`; `ve_hinh.py` báo lỗi nếu chữ khác bản gốc |
| Tài liệu tham khảo | `work/WS5-luu/bao_cao/latex/main.pdf` (số thứ tự) và `work/WS2-hien/refs.bib`; cột phải là RQ dùng tài liệu đó, lấy từ mục trích trong `ch2.md`, `ch3.md` |
| Thuật ngữ | `thuat_ngu.md`, dòng có dấu ¹ ² chép từ slide lần 1, lần 2 |

## Chạy lại

Cần Python 3 với `python-pptx`, `lxml`, `pillow`, `pymupdf`; font TeX Gyre (đo bề rộng chữ); `xelatex` và TikZ (chỉ cho `ve_hinh.py`).

```
python so_lieu.py       # -> data.json
python thong_ke_them.py # -> thong_ke_them.json
python ca_sot_loi.py    # -> ca_sot_loi.json
python ve_hinh.py       # -> hinh/*.png; chỉ khi TikZ gốc hoặc bản cho slide đổi
python tai_lieu.py      # -> tai_lieu.json; chạy lại khi danh mục trong main.pdf đổi
python ghep_slide.py    # -> slide_bao_ve.pptx, nguon_da_doc.json
```

- Cả sáu script có `--check`. `ghep_slide.py --check` kiểm: số từ hai chữ số trở lên trên slide chính và slide 41 đến 51 phải có trong nguồn đã ghi, slide chép nguyên đủ từng từ, số trong biểu đồ khớp, không có tên riêng (quy tắc 9), và bài của các bạn chưa đổi sau lần ghép. Nó không kiểm được ý của câu chữ đã rút gọn.
- Bạn nào sửa slide hay lời nói thì sửa ở thư mục của mình. Nếu slide đó đã rút gọn thì sửa cả hàm tương ứng trong `ghep_slide.py`, rồi ghép lại; không sửa tay file pptx.
- `THAY_CAU` trong `ghep_slide.py` ghi các câu phải sửa theo góp ý lần 3 mà file của chủ slide chưa sửa: script đổi câu khi đọc, không đụng file của họ. Chủ file sửa xong thì cặp câu đó hết tác dụng; nếu họ sửa bằng câu khác, script in `LƯU Ý` để đọc lại.
- Đổi thứ tự: sửa `THU_TU`; đổi người nói: sửa `LUOT_NOI` trong `ghep_slide.py`. Ẩn hay hiện một slide: sửa `AN`. PDF bỏ qua slide ẩn nên có 52 trang; số in trên slide vẫn là số của file pptx.

## Còn chờ

- PR ở repo công cụ: chủ repo gộp phần dùng được ngày 24/12; slide 23, 27 và lời nói của hai slide đó đã sửa theo.
- Các câu trong `THAY_CAU` chờ chủ file sửa: Hào (`slides.md`, `loi_noi.md`), Thuỳ Anh (`slides.pptx`, `loi_noi.md`; PR #180 đã có đúng câu này).
- Duy: các chỗ cần sửa đã gửi ở #54 ngày 20/12. Sửa xong thì ghép lại.
- Bài gốc thứ ba, NameRTS, đã có trong danh mục báo cáo; slide 12, 50 và 51 chưa ghi số của bài này. Lưu dựng lại PDF báo cáo thì chạy lại `tai_lieu.py` rồi `ghep_slide.py`.

## Phần dùng AI

Claude Code (máy chính) viết sáu script, dàn trang, rút gọn slide theo khung lần 1, nháp slide và lời nói của Hoàng cùng các lời nói ghi `[Soạn lại từ …]`. Hoàng đọc, sửa và duyệt; từng bạn duyệt phần mình trình bày. Phần dùng AI của sáu bạn ghi trong README của họ.

**Không đưa vào repo công bố** (như thư mục `bao_ve/`).

## Lỗi đã gặp

Các bản từ 17/12 tới sáng 20/12 bị sai màu: mẫu slide lần 1 nối `bg2` với màu tối và `tx2` với màu sáng, còn script dùng cách nối thông thường, nên nền xám thành đen và chữ đen gần như trắng. `ghep_slide.py` nay đặt lại cách nối (`CLR_MAP`) và `--check` báo lỗi nếu bị ngược.
