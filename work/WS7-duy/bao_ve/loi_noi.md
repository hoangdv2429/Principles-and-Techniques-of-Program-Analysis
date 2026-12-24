# Lời nói bảo vệ, phần của Duy (BG-19)

Khoảng 3 phút cho 3 slide. Số đọc từ `slides.md`; không thêm số ngoài slide.

### Slide 1 · Câu hỏi và đóng góp · 60 giây

Em là Duy. Nhóm đặt bốn câu hỏi trên cùng một thang: một test do agent sinh phải đi qua sinh, biên dịch, nối vào framework, chạy, rồi mới tới chỗ đạt, và cuối cùng là bắt được lỗi, mà nhóm đo bằng KillComplete. RQ1 hỏi test hỏng ở khâu nào: nhãn của benchmark ghi cả 73 lượt trượt là lỗi assertion, nhưng đọc từng ca thì 72 lượt hỏng ở khâu gọi API hay framework. Đó là đóng góp C2. RQ2 hỏi cho agent thấy code thì sao: Pass tăng rõ ở cả hai lượt, nhưng KC từng lượt chưa đạt ngưỡng, nên nhóm không nói thấy code làm test bắt lỗi tốt hơn. Đó là C1. C3 là chỉ dẫn "kịch bản là chuẩn" tăng bắt lỗi cài thêm 10,9 điểm, đổi lại nhiều lượt trượt trên code đúng hơn. RQ4 là đặc tả UT của công cụ BA tạo sinh: một mình nó chưa cho khác biệt vượt mức dao động; phần bộ kiểm chứng anh Việt trình bày.

*Chuyển ý:* Mỗi con số này đi kèm một nhãn cho biết tin được tới đâu.

### Slide 2 · Thiết kế · 60 giây

Mỗi thí nghiệm đổi một điều kiện so với đối chứng: ở E1 là thấy code và chạy được test hay không; rồi có chỉ dẫn hay không, có đặc tả UT hay không, có qua cổng hay không. Đơn vị là instance, ghép cặp giữa hai nhánh, và cụm là file feature vì các scenario cùng file không độc lập. Mỗi kết quả mang một trong ba nhãn: theo giao thức, nghĩa là phép thử viết và commit trước khi sinh; mô tả, nghĩa là chỉ đếm; và sau khi xem số, chỉ là gợi ý. Model không tất định, nên nhóm chạy lặp: hai lượt cùng nhánh đã khác nhau ở 12 đến 19 instance theo KC. Vì vậy không đọc chênh lệch ở từng instance từ một lượt.

*Chuyển ý:* Vậy một test đã đạt thì tin được tới đâu?

### Slide 3 · RQ3 và giới hạn · 60 giây

Trong các test đã đạt ở E1, chỉ khoảng 54 đến 58 phần trăm diệt hết mutant mà test của lập trình viên diệt được. Độ phủ so với test tham chiếu dự báo khá tốt, nhưng khi dùng thật thì không có test tham chiếu. Mutant sống phần lớn vì test không chạy tới code: 93 phần trăm ở python-docx. Đây là lý do nhóm đề xuất cổng 4, chấm mutation trên một mẫu nhỏ. Về giới hạn: chỉ một model và hai project; A và A+ chạy khác máy và khác ngày; mutant không phải lỗi thật; và ở BG-09, cải thiện là của cả quy trình, không tách được cho từng cổng.

## Câu hỏi có thể gặp

| Câu hỏi | Trả lời gợi ý |
|---|---|
| Sao không nói KC tăng có ý nghĩa ở E1? | Phép chính là McNemar từng lượt; KC từng lượt có p = 0,096 và 0,064. Phép gộp hai lượt là phân tích phụ, chọn sau khi xem số. |
| "Sau khi xem số" thì còn giá trị gì? | Là gợi ý và trần lợi ích, không phải hiệu quả. Phép xác nhận trên dữ liệu chưa dùng là BG-09, viết giao thức trước. |
| Sao A+ không giúp? | Nhóm không nói không giúp. Với 45 instance, thuận lợi nhất cũng cần chênh khoảng 13 điểm mới đạt p < 0,05; A+ còn khác A về máy và ngày chạy. |
| KC có phải là bắt lỗi thật? | Không hẳn: KC đo bắt mutant mà test của lập trình viên bắt được. Mutant là lỗi sinh tự động. |
