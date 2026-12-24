# Lời nói bảo vệ · Bối cảnh, TO-BE, case study DevBench, đánh giá của bộ phận (Hào)

Phần slide của Hào (#54; sửa 19/12: câu UTQ-01 ngoài mẫu, biên bản ký 18/12, bỏ mã nội bộ; sửa 22/12: câu UTQ-01 theo phép đo lại 109 ca; sửa 23/12 theo góp ý lần 3 của thầy: "ý kiến ban đầu", tình trạng cổng 1 nêu trước biên bản, luật UTQ-01 nêu cả hai chiều). Bốn slide, khoảng 3 phút (tính khoảng 3,3 tiếng mỗi giây). Số trong lời nói lấy từ `slides.md`; số trong phần hỏi đáp lấy từ chương 6.3 (`../bao_cao/so_lieu.md`). Không cần thuộc từng chữ, chỉ cần giữ ý chính và con số.

Thứ tự đề xuất khi ghép, khớp câu chuyển ý của Lưu: Hào slide 1 (bối cảnh) → Lưu slide 1–2 (hiện trạng, AS-IS) → Hào slide 2 (TO-BE) → Lưu slide 3 (dữ liệu nền DevBench) → Hào slide 3 (case study DevBench). Slide 4 (đánh giá của bộ phận) đặt sau phần lượt xác nhận của Việt. Hoàng ghép thì có thể đổi; khi đó sửa câu chuyển ý.

### Slide 1 · Bối cảnh · 45 giây

Em là Hào. Đề tài làm cùng một bộ phận phát triển phần mềm tại công ty. Bộ phận đang phát triển một công cụ BA tạo sinh: từ yêu cầu của khách hàng, công cụ viết lần lượt các tài liệu đến đặc tả kiểm thử, trong đó có đặc tả UT. Sau đó một agent lập trình đọc yêu cầu, có hoặc không có đặc tả UT, rồi viết test. Câu bộ phận muốn biết là: đặc tả UT có làm test bắt lỗi tốt hơn không, tốn bao nhiêu, và cần kiểm gì để tin một test đạt. Đó là RQ4. Nguồn là một buổi phỏng vấn hai người, chủ yếu từ người phát triển chính công cụ. Vì tài liệu và mã nguồn của bộ phận thuộc thoả thuận bảo mật, mọi kết quả là đánh giá công cụ trên benchmark công khai, không phải triển khai tại doanh nghiệp.

*Chuyển ý:* Bạn Lưu trình bày hiện trạng và quy trình hiện tại.

### Slide 2 · TO-BE · 45 giây

Từ quy trình hiện tại, nhóm đề xuất chèn bộ kiểm chứng bốn cổng vào giữa đặc tả UT và test do agent sinh, giữ nguyên chuỗi tài liệu và hai vòng review. Cổng 1 kiểm đặc tả, kết quả về vòng review tài liệu; cổng 2 đến 4 kiểm test, kết quả về vòng review UT code. Cổng chạy tự động, trưởng nhóm xem kết quả. Về ngưỡng, người được phỏng vấn muốn chặn khi đặc tả có thể sai, và chỉ cảnh báo khi nguồn chuẩn không bị ảnh hưởng. Nhóm vẫn để cổng 1 ở mức gợi ý, vì trên mẫu gốc luật bắt 102 trên 107 ca không kiểm được, nhưng 51 trên 153 cảnh báo là báo nhầm; đo lại trên đặc tả sinh lại của hai feature cũ thì luật bắt 108 trên 109 ca, nhưng trên feature khác thì khả năng bắt chưa đo được. Một số ý trên hình là hiểu biết nội bộ của một thành viên nhóm, chưa được bộ phận xác nhận; trên slide ghi rõ nguồn.

*Chuyển ý:* Bạn Lưu trình bày dữ liệu nền DevBench.

### Slide 3 · Case study DevBench · 45 giây

Ở Req2Test-Bench, yêu cầu là kịch bản Gherkin có cấu trúc. Tài liệu thật thường là văn xuôi, nên em thử công cụ trên PRD của hai repo DevBench, rồi dịch 52 ca UT thành JUnit. Cả 52 biên dịch được, 40 nối được vào code và chạy, 38 đạt. Khâu hỏng chính là nối: 12 ca đòi những thành phần mà code không có, vì công cụ biến yêu cầu đo hiệu năng thành module riêng. Hai ca trượt nằm đúng ở một chỗ PRD tự mâu thuẫn; công cụ đã hỏi lại chỗ này ở bước SRS, nhưng đặc tả UT vẫn chốt một cách hiểu mà không đánh dấu. Độ phủ dòng tăng khoảng 20 đến 27 điểm, nhưng chưa chấm mutation nên chưa biết test bắt lỗi tới đâu. Đây là case study hai repo, chỉ mô tả.

*Chuyển ý:* (Slide 4 đặt sau phần lượt xác nhận của anh Việt.) Kết quả lượt xác nhận được đưa cho người ở bộ phận đánh giá.

### Slide 4 · Đánh giá của bộ phận · 50 giây

Sau lượt xác nhận, nhóm gửi gói kết quả, cả cải thiện lẫn chi phí, cho người phát triển công cụ ở bộ phận. Đây là ý kiến ban đầu của một người, cũng là người phát triển công cụ. Người đánh giá cho bốn điểm 5, 5, 4, 5: tin test qua cổng hơn, báo cáo cổng hữu ích, chi phí chấp nhận được, và có thể đưa vào quy trình. Ý kiến là giữ cả bốn cổng, nhưng lượt xác nhận chỉ đo cổng 2 và 4. Người đánh giá kỳ vọng cổng giúp giảm token, trong khi số đo cho thấy token tăng khoảng 63 phần trăm, nên nhóm ghi đây là kỳ vọng. Về triển khai, cổng 1 đang thử ở dạng gợi ý: chỉ cổng này có mã trong công cụ, chủ repo mới gộp ngày 24/12; cổng 2 đến 4 mới là đặc tả và đề xuất. Trong phạm vi đó, ngày 18/12 trưởng bộ phận ký biên bản, chọn mức đã hoặc đang áp dụng. Đây là đánh giá của bộ phận, chưa phải số đo hiệu quả trên dự án của công ty.

*Chuyển ý:* Em xin hết phần của em. (Câu nối sang người kế tiếp sửa khi Hoàng chốt thứ tự.)

## Câu hỏi có thể gặp

| Câu hỏi | Trả lời gợi ý |
| --- | --- |
| Sao gọi là "bộ phận đánh giá" mà không có pilot? | Nhóm không làm thí nghiệm trên dự án của công ty vì thoả thuận bảo mật. Báo cáo chỉ gọi là "đánh giá công cụ của bộ phận trên benchmark công khai"; ý kiến của người phát triển công cụ về gói kết quả ở mục 6.4. |
| Hình TO-BE dựa vào đâu? | Biên bản phỏng vấn [B §5, §8] và trả lời bổ sung của một thành viên nhóm làm tại bộ phận [H]. Mỗi ô ghi nguồn; việc chia cổng theo hai vòng review là nhóm đọc, chưa được P1 xác nhận. Vai trò kép của nguồn [H] ghi ở mục 1.6 và chương 7. |
| P1 muốn chặn, sao nhóm vẫn để gợi ý? | Trên mẫu gốc, luật kiểm đặc tả (UTQ-01) bắt 102/107 ca không kiểm được, nhưng 51/153 cảnh báo là báo nhầm, và khả năng bắt mới đo được trên hai feature đã dùng khi chọn luật (mục 6.1.6). Nếu bị hỏi thêm: đo lại trên 109 ca đặc tả sinh lại của hai feature đó thì luật bắt 108/109, nhưng cả 109 ca đều không kiểm được nên phép đo này không cho biết báo nhầm; đo 50 ca ngoài mẫu ở feature khác thì mẫu không có ca nào không kiểm được, luật báo 1 ca và ca đó là báo nhầm. Chặn sai thì mất cả phần đặc tả có ích. Chỉ chuyển sang chặn khi đo trên feature khác cho thấy luật bắt được ca không kiểm được mà ít báo nhầm. |
| Sao DevBench chỉ 2 repo? | Chọn 2 trong 5 repo Java có PRD rõ nhất và chạy test không cần dịch vụ ngoài. Đây là case study, không khái quát. |
| Ai dịch ca UT thành JUnit? | AI dịch và đề xuất mức ánh xạ, nhãn đúng PRD; Hào duyệt từng ca. Không có người thứ hai gán nhãn, nên không có số đồng thuận. Lưu đo chính thức độc lập bằng script riêng, khớp 52/52. |
| 38 đạt có nghĩa test tốt? | Chưa. Trong 38 ca có 10 ca chỉ kiểm được một phần kỳ vọng; và chưa chấm mutation, nên chỉ biết test chạy tới code nào (độ phủ), chưa biết bắt lỗi. |
| Một người cho điểm thì có ý nghĩa gì? | Chỉ là ý kiến ban đầu của một người, không khái quát cho bộ phận, không tính trung bình. Giá trị ở chỗ người đó là người sẽ phải đưa công cụ vào quy trình, và lý do họ ghi (điều kiện ở M3, kỳ vọng ở L2). |
| P1 phát triển công cụ, có thiên vị không? | Có thể. Vì vậy phiếu chỉ hỏi về bộ kiểm chứng (phần nhóm thêm), không hỏi về chất lượng công cụ; ca chọn bằng hàm băm theo quy tắc chốt ngày 12/12, trước báo cáo tổng hợp. Lúc đó kho đã có kết quả thô của 20 trên 38 cặp, gồm cả hai ca này, nên nhóm không nói là chốt khi chưa có kết quả; gói nêu cả chi phí +63%. |
| Biên bản ghi "đã áp dụng", vậy cả bốn cổng đã chạy trong công cụ? | Không. Biên bản ghi rõ chỉ cổng 1 có mã trong công cụ, ở mức gợi ý; cổng 2–4 có đặc tả, đề xuất vị trí và kết quả thực nghiệm của cổng 2 và 4. Chủ repo công cụ gộp phần dùng được của PR ngày 24/12, sau khi biên bản được ký. Mức áp dụng là bộ phận tự đánh giá; nhóm chưa đo hiệu quả trên dự án của công ty (mục 6.4.4, 8.5). |
| Sao P1 nói giảm token mà số đo tăng? | Số đo là token sinh và sửa trong lượt xác nhận. P1 nói về truy lỗi nhanh hơn ở bước review sau đó, việc nhóm chưa đo. Báo cáo ghi đây là kỳ vọng của P1, đặt cạnh số đo. |
| So với Req2Test-Bench thì sao? | Cùng hỏng ở khâu nối nhưng khác cơ chế: ở Req2Test-Bench agent gọi sai API có thật; ở DevBench đặc tả viết từ PRD khi chưa thấy code nên đòi thành phần không có. Hai số đếm khác đơn vị, chỉ so hướng. |
