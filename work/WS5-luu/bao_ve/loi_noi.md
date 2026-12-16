# Lời nói bảo vệ · Hiện trạng, AS-IS, dữ liệu nền DevBench (Lưu)

BG-19 (#54). Ba slide, khoảng 1 phút 50 (tính khoảng 3,3 âm tiết mỗi giây). Hoàng ghép thứ tự; đề xuất đặt sau phần bối cảnh của Hào và ngay trước case study DevBench của Hào (câu chuyển ý cuối giả định thứ tự này).

Mỗi slide có lời nói để đọc thành tiếng và một câu chuyển ý. Không cần thuộc từng chữ, chỉ cần giữ ý chính và con số. `make_slides.py` chép phần lời nói của từng slide vào ghi chú (notes) của `slides.pptx`.

### Slide 1 · Hiện trạng có số liệu · 40 giây

Em là Lưu. Nhóm hỏi bộ phận bốn chỉ số hiện trạng; thời gian hỏi riêng cho đặc tả UT và UT code, nên bảng có năm dòng, chép nguyên từ biên bản phỏng vấn. Chỉ hai dòng có số: công cụ đang dùng ở một dự án nội bộ, và viết đặc tả UT mất ba đến tám ngày công cho mỗi UT, tức mỗi feature của một module. Tỷ lệ ca UT bị sửa khi review chỉ là ước lượng, khoảng mười phần trăm; hỏi lại thì bộ phận vẫn giữ con số này. Thời gian viết UT code thủ công không có số, và lỗi lọt qua UT chưa được đo. Vì vậy bảng này cho biết bộ phận thấy chi phí ở đâu, nhưng chưa đủ để tính công cụ tiết kiệm được bao nhiêu.

*Chuyển ý:* Các con số này nằm trong một quy trình cụ thể.

### Slide 2 · Quy trình hiện tại (AS-IS) · 40 giây

Tài liệu đi từ yêu cầu khách hàng qua BRD, SRS, thiết kế cơ bản, rồi thiết kế chi tiết kèm đặc tả UT; các tài liệu này do người làm kết hợp với công cụ BA tạo sinh. Mỗi tài liệu qua review của BA lead, trưởng nhóm và khách hàng, xong mới sang bước sau; bị trả lại thì quay về bước vừa làm, hoặc xa hơn nếu ảnh hưởng lớn. UT code do người làm kết hợp với AI viết, và có vòng review riêng. Điểm quan trọng nhất: không có bước nào kiểm riêng đặc tả UT so với điều kiện nghiệm thu. Đó là chỗ bộ kiểm chứng của nhóm chèn vào.

*Chuyển ý:* Để đo bộ kiểm chứng trên dữ liệu công khai, nhóm cần một mốc.

### Slide 3 · Dữ liệu nền DevBench · 30 giây

Đó là dữ liệu nền DevBench. Năm repo Java đều build được trong Docker JDK 14, bốn mốt trên bốn mốt unit test gốc đạt. Độ phủ dòng từ bốn lăm đến bảy ba phần trăm, và ở bốn trên năm repo độ phủ nhánh thấp hơn độ phủ dòng. Em dùng đúng script này để đo chính thức năm mươi hai JUnit mà bạn Hào chuyển từ đặc tả UT, và kết quả khớp năm hai trên năm hai ca với bản đối chiếu của Hào.

*Chuyển ý:* Em xin chuyển lời cho bạn Hào trình bày case study DevBench.

## Câu hỏi có thể gặp

| Câu hỏi | Trả lời gợi ý |
| --- | --- |
| Số hiện trạng có tin được không? | Đó là câu trả lời trong một buổi phỏng vấn, chủ yếu từ một người phát triển công cụ. Nhóm chép nguyên, số nào không có thì ghi "không có", không ước đoán. Loại bằng chứng: mô tả. |
| "Mỗi UT" là đơn vị gì? | Một UT cho một feature của module. Buổi phỏng vấn chưa nói rõ; nhóm hỏi bổ sung và người được phỏng vấn trả lời ngày 14/12 (biên bản §8). |
| Sao không có thời gian viết UT code? | Biên bản chỉ ghi "tính bằng tuần". Nhóm hỏi bổ sung nhưng người được phỏng vấn không trả lời câu này; thành viên nhóm làm tại bộ phận chỉ nói tính theo module, không có số. Nhóm không ước đoán. |
| Hình AS-IS lấy từ đâu? | Ba nguồn: biên bản phỏng vấn, slide quy trình ở báo cáo tiến độ lần 1, và trả lời bổ sung của một thành viên nhóm đang làm tại bộ phận (cũng là người phỏng vấn). Mỗi ý trên hình ghi nguồn. |
| Sao không vẽ vòng lỗi IT/ST? | Vòng đó nằm sau UT code, ngoài phạm vi hình; nhóm nêu bằng chữ trong chương 1. |
| Sao dùng JDK 14? | Docker của DevEval dùng JDK 14; các repo dùng JaCoCo 0.8.7, chỉ chạy được tới JDK 16. |
| "Khớp 52/52" nghĩa là gì? | Hai người đo độc lập bằng hai script khác nhau: từng ca có cùng kết quả biên dịch, chạy, đạt, và cùng độ phủ. Em đọc README của Hào trước khi đo, nên đây không phải đo mù. |
