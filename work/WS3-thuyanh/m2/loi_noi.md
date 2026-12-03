# Lời nói M2 · Chất lượng đặc tả UT (WS3, Đinh Thuỳ Anh)

Báo cáo M2 ngày 25/11/2026. Hai slide, khoảng 2 phút 30.

Mỗi slide có phần lời nói để đọc thành tiếng và một câu chuyển ý. Không cần thuộc từng chữ, chỉ cần giữ ý chính và các con số. Các con số lấy từ `work/WS3-thuyanh/ut_codes.csv` qua `make_data.py`. Nếu duyệt xong mà nhãn đổi, chạy lại `python3 make_data.py && latexmk -xelatex slides.tex` rồi sửa số trong lời nói cho khớp.

### Slide 1 · Bộ mã hoá · 1 phút 15

Em là Thuỳ Anh, em phụ trách xem đặc tả unit test do công cụ BA tạo sinh viết ra có chất lượng thế nào. Câu hỏi của em là: so với kịch bản gốc và bảng Examples, các ca UT này có thêm được gì không?

Để trả lời, em lập một bộ mã hoá gồm 5 nhãn. Với mỗi ca UT, em hỏi lần lượt 5 câu trên slide. Gặp câu trả lời "có" đầu tiên thì dừng, đó là nhãn của ca. Thứ tự này cũng là quy tắc ưu tiên khi một ca hợp nhiều nhãn. Ví dụ: ca không kiểm được thì dù có thêm gì cũng không giúp gì, nên nhãn "không kiểm được" đứng đầu.

Bên phải là ba luật cho các ca nằm ở ranh giới. Thứ nhất, ca dùng test double để ép lại một lỗi đã có trong kịch bản thì vẫn tính là lặp, vì không có đầu vào sai mới. Thứ hai, ca chỉ đổi tên hay đổi một giá trị cùng loại cũng là lặp. Thứ ba, kịch bản kiểm đường dẫn URL mà ca UT lại kiểm thứ khác thì tính là không kiểm được.

AI đề xuất nhãn cho từng ca, em đặt luật và duyệt nhãn: ca rõ ràng em duyệt theo nhóm, có script kiểm từng giá trị với kịch bản; ca ranh giới em xem riêng từng ca. Để chắc bộ mã hoá đủ rõ, bạn Hiền sẽ mã hoá lại độc lập 10% số ca, rồi em tính Cohen's kappa.

*Chuyển ý:* Áp bộ mã hoá này vào pilot thì được kết quả như sau.

### Slide 2 · Kết quả pilot · 1 phút 15

Em đã mã hoá và duyệt đủ 415 ca: 86 ca pilot và 329 ca A+ mẫu vừa. Pilot có 86 ca UT của 3 feature. Kết quả rõ: không có ca nào thêm ca biên hay ca lỗi mới.

Hai feature python-docx, 48 ca, đều chỉ nói lại bảng Examples: cùng đầu vào, cùng giá trị kỳ vọng. Feature algorand, 38 ca, thì kịch bản kiểm đường dẫn URL của request, còn ca UT lại kiểm nội dung trả về. Vì vậy cả 38 ca kiểm sai đối tượng.

Điều này khớp với kết quả chạy: ở pilot, nhánh A+ có 7 trên 13 instance pass, bằng đúng nhánh A. Đặc tả UT không mang thêm thông tin, nên khó mong nó giúp test tốt hơn.

Với A+ mẫu vừa, 329 ca, em đã duyệt xong. Kết quả có 11 ca biên, 0 ca lỗi và 1 ca mâu thuẫn với kịch bản. Con số 0 ca lỗi có hai lý do: công cụ chỉ viết ca cho lỗi đã nêu trong kịch bản, và luật của em không tính các ca ép lại lỗi cũ.

*Chuyển ý:* Em xin chuyển lời cho bạn tiếp theo.

## Câu hỏi có thể gặp

| Câu hỏi | Trả lời gợi ý |
| --- | --- |
| Sao không có ca lỗi nào? | Công cụ chỉ viết ca kiểm lỗi cho lỗi đã nêu trong kịch bản, ví dụ sai số tham số. Có 5 ca ép lại lỗi đó bằng test double; nếu tính chúng là ca lỗi thì sẽ có 5, nhưng em không tính vì không có đầu vào sai mới. |
| Ca mâu thuẫn là ca nào? | `doc-settings` TC-UT-0002: kịch bản nói Settings trống trả về False (tắt), ca UT kỳ vọng "không bật cũng không tắt". |
| "Không kiểm được" nghĩa là test không chạy à? | Không. Phần lớn là kiểm sai đối tượng: kịch bản kiểm URL, ca kiểm nội dung trả về. Viết thành test được, nhưng không kiểm điều kịch bản yêu cầu. |
| AI gán nhãn thì có tin được không? | AI chỉ đề xuất. Em duyệt theo nhóm với ca rõ ràng (script đối chiếu từng giá trị với kịch bản), xem riêng ca ranh giới, và Hiền mã hoá lại độc lập 10% số ca để đo kappa. Các ca nêu trong codebook được loại khỏi mẫu để Hiền không biết trước đáp án. |
| Làm lại thế nào? | Các script trong `work/WS3-thuyanh/`, cách chạy ghi trong README. |
