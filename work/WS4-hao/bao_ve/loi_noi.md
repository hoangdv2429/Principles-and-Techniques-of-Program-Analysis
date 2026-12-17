# Lời nói bảo vệ · Bối cảnh, TO-BE, case study DevBench, BG-10 (Hào)

BG-19 (#54). Bốn slide, khoảng 3 phút (tính khoảng 3,3 tiếng mỗi giây). Số trong lời nói lấy từ `slides.md`; số trong phần hỏi đáp lấy từ chương 6.3 (`../bao_cao/so_lieu.md`). Không cần thuộc từng chữ, chỉ cần giữ ý chính và con số.

Thứ tự đề xuất khi ghép, khớp câu chuyển ý của Lưu: Hào slide 1 (bối cảnh) → Lưu slide 1–2 (hiện trạng, AS-IS) → Hào slide 2 (TO-BE) → Lưu slide 3 (dữ liệu nền DevBench) → Hào slide 3 (case study DevBench). Slide 4 (BG-10) đặt sau phần BG-09 của Việt. Hoàng ghép thì có thể đổi; khi đó sửa câu chuyển ý.

### Slide 1 · Bối cảnh · 45 giây

Em là Hào. Đề tài làm cùng một bộ phận phát triển phần mềm tại công ty. Bộ phận đang phát triển một công cụ BA tạo sinh: từ yêu cầu của khách hàng, công cụ viết lần lượt các tài liệu đến đặc tả kiểm thử, trong đó có đặc tả UT. Sau đó một agent lập trình đọc yêu cầu, có hoặc không có đặc tả UT, rồi viết test. Câu bộ phận muốn biết là: đặc tả UT có làm test bắt lỗi tốt hơn không, tốn bao nhiêu, và cần kiểm gì để tin một test đạt. Đó là RQ4. Nguồn là một buổi phỏng vấn hai người, chủ yếu từ người phát triển chính công cụ. Vì tài liệu và mã nguồn của bộ phận thuộc thoả thuận bảo mật, mọi kết quả là đánh giá công cụ trên benchmark công khai, không phải triển khai tại doanh nghiệp.

*Chuyển ý:* Bạn Lưu trình bày hiện trạng và quy trình hiện tại.

### Slide 2 · TO-BE · 45 giây

Từ quy trình hiện tại, nhóm đề xuất chèn bộ kiểm chứng bốn cổng vào giữa đặc tả UT và test do agent sinh, giữ nguyên chuỗi tài liệu và hai vòng review. Cổng 1 kiểm đặc tả, kết quả về vòng review tài liệu; cổng 2 đến 4 kiểm test, kết quả về vòng review UT code. Cổng chạy tự động, trưởng nhóm xem kết quả. Về ngưỡng, người được phỏng vấn muốn chặn khi đặc tả có thể sai, và chỉ cảnh báo khi nguồn chuẩn không bị ảnh hưởng. Nhóm vẫn để cổng 1 ở mức gợi ý, vì luật hiện báo nhầm 51 trên 153 cảnh báo và chưa đo ngoài mẫu. Một số ý trên hình là hiểu biết nội bộ của một thành viên nhóm, chưa được bộ phận xác nhận; trên slide ghi rõ nguồn.

*Chuyển ý:* Bạn Lưu trình bày dữ liệu nền DevBench.

### Slide 3 · Case study DevBench · 45 giây

Ở Req2Test-Bench, yêu cầu là kịch bản Gherkin có cấu trúc. Tài liệu thật thường là văn xuôi, nên em thử công cụ trên PRD của hai repo DevBench, rồi dịch 52 ca UT thành JUnit. Cả 52 biên dịch được, 40 nối được vào code và chạy, 38 đạt. Khâu hỏng chính là nối: 12 ca đòi những thành phần mà code không có, vì công cụ biến yêu cầu đo hiệu năng thành module riêng. Hai ca trượt nằm đúng ở một chỗ PRD tự mâu thuẫn; công cụ đã hỏi lại chỗ này ở bước SRS, nhưng đặc tả UT vẫn chốt một cách hiểu mà không đánh dấu. Độ phủ dòng tăng khoảng 20 đến 27 điểm, nhưng chưa chấm mutation nên chưa biết test bắt lỗi tới đâu. Đây là case study hai repo, chỉ mô tả.

*Chuyển ý:* (Slide 4 đặt sau phần BG-09 của anh Việt.) Kết quả BG-09 được đưa cho người ở bộ phận đánh giá.

### Slide 4 · BG-10 · 45 giây

Sau lượt xác nhận BG-09, nhóm gửi gói kết quả cho người phát triển công cụ ở bộ phận: số tổng hợp, cả cải thiện lẫn chi phí, và hai ca chọn theo quy tắc ghi trước khi có kết quả. Người đánh giá cho bốn điểm 5, 5, 4, 5: tin test qua cổng hơn, báo cáo cổng hữu ích cho người review, chi phí chấp nhận được, và có thể đưa vào quy trình. Ý kiến là giữ cả bốn cổng, nhưng BG-09 chỉ đo cổng 2 và 4. Người đánh giá kỳ vọng cổng giúp giảm token, trong khi số đo cho thấy token tăng khoảng 63 phần trăm, nên nhóm ghi đây là kỳ vọng. Điều kiện để dùng thật là có dự án sẵn sàng dùng quy trình AI. Đây là ý kiến của một người có lợi ích gắn với công cụ, không phải xác nhận triển khai.

*Chuyển ý:* Em xin hết phần của em. (Câu nối sang người kế tiếp sửa khi Hoàng chốt thứ tự.)

## Câu hỏi có thể gặp

| Câu hỏi | Trả lời gợi ý |
| --- | --- |
| Sao gọi là "bộ phận đánh giá" mà không có pilot? | Không có pilot trên dự án thật vì thoả thuận bảo mật. Báo cáo chỉ gọi là "đánh giá công cụ của bộ phận trên benchmark công khai"; ý kiến của người phát triển công cụ về gói kết quả là phần BG-10 (mục 6.4). |
| Hình TO-BE dựa vào đâu? | Biên bản phỏng vấn [B §5, §8] và trả lời bổ sung của một thành viên nhóm làm tại bộ phận [H]. Mỗi ô ghi nguồn; việc chia cổng theo hai vòng review là nhóm đọc, chưa được P1 xác nhận. Vai trò kép của nguồn [H] ghi ở mục 1.6 và chương 7. |
| P1 muốn chặn, sao nhóm vẫn để gợi ý? | Luật kiểm đặc tả (UTQ-01) báo nhầm khoảng một phần ba và chưa đo ngoài mẫu (mục 6.1.6). Chặn sai thì mất cả phần đặc tả có ích. Chỉ chuyển sang chặn khi đo ngoài mẫu cho tỷ lệ báo nhầm thấp. |
| Sao DevBench chỉ 2 repo? | Chọn 2 trong 5 repo Java có PRD rõ nhất và chạy test không cần dịch vụ ngoài. Đây là case study, không khái quát. |
| Ai dịch ca UT thành JUnit? | AI dịch và đề xuất mức ánh xạ, nhãn đúng PRD; Hào duyệt từng ca. Không có người thứ hai gán nhãn, nên không có số đồng thuận. Lưu đo chính thức độc lập bằng script riêng, khớp 52/52. |
| 38 đạt có nghĩa test tốt? | Chưa. Trong 38 ca có 10 ca chỉ kiểm được một phần kỳ vọng; và chưa chấm mutation, nên chỉ biết test chạy tới code nào (độ phủ), chưa biết bắt lỗi. |
| Một người cho điểm thì có ý nghĩa gì? | Chỉ là ý kiến chuyên gia của một người, không khái quát cho bộ phận, không tính trung bình. Giá trị ở chỗ người đó là người sẽ phải đưa công cụ vào quy trình, và lý do họ ghi (điều kiện ở M3, kỳ vọng ở L2). |
| P1 phát triển công cụ, có thiên vị không? | Có thể. Vì vậy phiếu chỉ hỏi về bộ kiểm chứng (phần nhóm thêm), không hỏi về chất lượng công cụ; ca chọn bằng quy tắc commit trước khi có kết quả; gói nêu cả chi phí +63%. |
| Sao P1 nói giảm token mà số đo tăng? | Số đo là token sinh và sửa trong lượt BG-09. P1 nói về truy lỗi nhanh hơn ở bước review sau đó, việc nhóm chưa đo. Báo cáo ghi đây là kỳ vọng của P1, đặt cạnh số đo. |
| So với Req2Test-Bench thì sao? | Cùng hỏng ở khâu nối nhưng khác cơ chế: ở Req2Test-Bench agent gọi sai API có thật; ở DevBench đặc tả viết từ PRD khi chưa thấy code nên đòi thành phần không có. Hai số đếm khác đơn vị, chỉ so hướng. |
