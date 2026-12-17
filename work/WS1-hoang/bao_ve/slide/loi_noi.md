# Lời nói bảo vệ · Phần của Hoàng

BG-19 (#54). Tám slide, theo khung 5 phần của báo cáo tiến độ lần 1. `ghep_slide.py` chép phần dưới mỗi tiêu đề `### Slide N` vào ghi chú (notes) của slide. Số lấy từ `data.json` (sinh bởi `so_lieu.py`).

### Slide 1 · Trang bìa

Em chào thầy và các bạn. Nhóm M3 xin bảo vệ tiểu luận đề tài 1TT: sinh test từ yêu cầu bằng LLM agent, đặc tả UT và code giúp gì.

### Slide 2 · Nội dung trình bày

Bài trình bày giữ khung năm phần như hai lần báo cáo trước: bài toán, câu hỏi và cách giải quyết, cơ sở lý thuyết, kết quả, và kết luận.

### Slide 3 · Bài toán

Agent LLM đọc yêu cầu rồi viết được test chạy được, vậy test đó có bắt được lỗi không. Ba con số ở trên cho thấy vì sao phải hỏi. Ở lượt đầu của thí nghiệm E1, khi agent chỉ thấy kịch bản, 158 trên 180 test chạy đạt, nhưng chỉ 86 test diệt hết mutant mà test của lập trình viên diệt được.

Câu trả lời ngắn của nhóm có hai ý. Đặc tả UT một mình chưa cho thấy test bắt lỗi tốt hơn mức dao động giữa hai lượt chạy. Thêm bộ kiểm chứng thì số test diệt hết mutant ngoài mẫu phản hồi tăng từ 15 lên 24 trên 38, đổi lại token sinh và sửa cao hơn khoảng 63 phần trăm.

### Slide 4 · Khái niệm nền

Đề tài dựa trên bốn khái niệm của Chương 9, như đã trình bày ở lần 1. Oracle là cơ chế quyết định kết quả đúng hay sai; kỳ vọng của test phải lấy từ yêu cầu. Độ bao phủ đo phần mã được chạy, chưa phải phần được kiểm chứng. Kiểm thử đột biến là nền của KillComplete, và đánh giá độ đầy đủ so độ phủ với mutation score. Luận điểm chung: chạy đạt và phủ nhiều chưa đủ, phải đo khả năng bắt lỗi.

### Slide 5 · Cải tiến

Sang phần kết quả. So với Req2Test-Bench gốc, nhóm thêm bốn điểm: cho agent thấy code, chỉ dẫn lấy kịch bản làm chuẩn, thêm đặc tả UT của công cụ BA, và bộ kiểm chứng kèm bước sửa. Mỗi cải tiến có một thí nghiệm riêng để kiểm; hai nhánh của mỗi phép so dùng cùng instance, cùng mutant, cùng cách chấm. Riêng A+ chạy khác máy và khác ngày với A, nên được đọc như mô tả. Cột cuối cho biết kết quả nằm ở slide nào.

### Slide 6 · Bốn câu trả lời

Em tóm lại bốn câu trả lời. RQ1: test hỏng chủ yếu ở khâu nối với API và framework, 72 trên 73 lượt trượt, không phải ở giá trị kỳ vọng. RQ2: thấy code giúp test chạy được nhiều hơn ở cả hai lượt, nhưng mức tăng KillComplete nhỏ hơn và từng lượt chưa đạt ngưỡng thống kê. RQ3: Pass chưa đủ, chỉ khoảng một nửa test đã đạt diệt hết mutant. RQ4: đặc tả UT một mình chưa vượt mức dao động; thêm bộ kiểm chứng thì tăng từ 15 lên 24 trên 38, theo giao thức viết trước, và tốn thêm token. Ô trắng ở mỗi thẻ ghi loại bằng chứng của con số.

### Slide 7 · Dùng được gì, bước tiếp theo

Từ kết quả này, có bốn việc bộ phận dùng được ngay: cho agent chạy test, không dừng ở Pass, đọc lại khâu hỏng thay vì tin nhãn tự động, và thử bộ kiểm chứng ở chế độ cảnh báo. Nhóm đã chuyển cho bộ phận công cụ dòng lệnh của bộ kiểm chứng và luật gợi ý cho đặc tả UT. Người phát triển công cụ ở bộ phận đã tự chạy lại công cụ dòng lệnh trên dữ liệu công khai và ra đúng số của nhóm. Đây là đánh giá trên benchmark công khai, chưa phải triển khai trên dự án thật.

Bước tiếp theo là chạy với model khác, tách phần đóng góp của từng cổng, đo luật gợi ý ngoài mẫu, và thử trên module thật khi có thoả thuận về dữ liệu.

### Slide 8 · Cảm ơn

Phần trình bày của nhóm đến đây là hết. Em cảm ơn thầy và các bạn đã lắng nghe; nhóm xin nhận câu hỏi.
