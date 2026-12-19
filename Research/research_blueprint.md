# Research Blueprint — 7 hướng nghiên cứu tiếp

Người soạn: Nguyễn Thị Thu Hiền (WS2) · Ngày: 19/12/2026  
Trạng thái: bản trình Hoàng duyệt (hạn CN 20/12/2026) · Phạm vi: đề xuất cho giai đoạn sau, không thực hiện trong đợt nộp R3/bản cuối 20–23/12/2026.

## Bối cảnh và cách đọc

Bảy hướng dưới đây giữ nguyên thứ tự và nội dung cốt lõi của mục 8.4 (`work/WS1-hoang/bao_cao/ch8.md`). Mỗi hướng ghi câu hỏi, lý do, thiết kế tối thiểu, đầu ra kỳ vọng và điều kiện cần có. Đây là **blueprint để Hoàng duyệt và từng thành viên tự đăng ký có tiếp tục hay không**, không phải kết quả nghiên cứu mới và không chạy thêm thí nghiệm trong đợt nộp hiện tại.

Các kết quả hiện có bị giới hạn chủ yếu bởi: một model (`gpt-6.1-sol`), hai dự án mã nguồn mở, một đến hai lượt mỗi nhánh; lượt xác nhận chạy cổng 2 và cổng 4 cùng nhau nên chưa tách được hiệu ứng từng cổng hay từ ngân sách; cân bằng token chưa có đối chứng cùng ngân sách; UTQ-01 mới đo trên 50 ca ngoài mẫu; và hiện chưa có thử nghiệm trên module thật của bộ phận. Bảy hướng dưới đây lần lượt bổ sung các giới hạn đó.

## 1. Kiểm độ tổng quát với model khác

**Câu hỏi.** Lợi ích của việc thấy và chạy test (RQ2), của chỉ dẫn “kịch bản là chuẩn” (C3) và của bộ kiểm chứng (RQ4) có còn giữ khi dùng một model khác không?

**Thiết kế tối thiểu.** Chạy lại một phần E1, thí nghiệm chỉ dẫn “kịch bản là chuẩn” và lượt xác nhận với **một model khác**, theo giao thức ghi trước. Giữ cùng tập instance/seed, cùng đơn vị phân tích và cùng quy tắc báo cáo; ghi rõ cấu hình, ngày, tài khoản và hạn mức. Không gộp dữ liệu hai model vào một kiểm định nếu chưa ghi trước; mỗi model báo riêng độ lớn hiệu ứng và khoảng tin cậy.

**Đầu ra.** Báo cáo mức độ giữ được của từng hiệu ứng qua model mới, kèm giới hạn về cỡ mẫu và hạn mức. Chỉ thực hiện khi Hoàng duyệt model, phạm vi và ngân sách chạy.

## 2. Tách phần của từng cổng và của ngân sách

**Câu hỏi.** Hiệu ứng của bộ kiểm chứng đến từ cổng 2, cổng 4, cả hai cổng, hay từ việc được phép thử thêm k quá trình cùng ngân sách token?

**Thiết kế tối thiểu.** Ghi giao thức trước với các nhánh: chỉ cổng 2, chỉ cổng 4, đủ hai cổng, và sinh k lần cùng ngân sách token (cùng một thiết kế đối chứng). Cùng instance held-out, cùng tiêu chí chấm ngoài mẫu; một chỉ số chính và một phép kiểm định ghi trước; phân tích theo cụm feature và báo cáo token/thời gian thực tế, không chỉ số lần gọi.

**Đầu ra.** Ước lượng đóng góp của từng cổng và của số lần thử; đánh đổi chi phí/lợi ích để quyết định có đáng giữ cổng nào trong quy trình thực tế.

## 3. Nhãn nghiệp vụ cho cảnh báo cổng 4

**Câu hỏi.** Cảnh báo của cổng 4 (còn mutant sống) đúng hay sai theo hợp đồng nghiệp vụ? Benchmark công khai không đo được tỷ lệ cảnh báo sai ở mức này.

**Thiết kế tối thiểu.** Người hiểu kịch bản/người nghiệp vụ gán nhãn từng cảnh báo là đúng hay sai theo hợp đồng, với tiêu chí viết trước và thứ tự duyệt ghi rõ. Nếu có hai người, ghi riêng từng nhãn trước khi đối chiếu và báo cáo bất đồng; giữ ca cảnh báo thật và ca mẫu dương tính giả để người đọc kiểm lại.

**Đầu ra.** Tỷ lệ cảnh báo sai theo hợp đồng kèm ví dụ và quy trình duyệt; nêu rõ đây là đánh giá thủ công trên mẫu, không thay thế đo tự động. Cần thoả thuận về dữ liệu/NDA nếu dùng tài liệu của bộ phận.

## 4. Lưu test theo phiên bản cho cổng 3

**Câu hỏi.** Giữa hai phiên bản mã nguồn, assertion có bị chỉnh theo code để test tiếp tục đạt không? Cổng 3/người review có phát hiện được thay đổi đó không?

**Thiết kế tối thiểu.** Lưu ảnh chụp (snapshot) test qua từng phiên bản/commit; so sánh assertion và các trường liên quan giữa hai phiên bản; đánh dấu thay đổi có khả năng làm yếu phép kiểm tra rồi đưa cho người review. Phân loại thay đổi hợp lệ (cập nhật kỳ vọng theo yêu cầu) và thay đổi đáng ngờ; ghi lại lý do của người review.

**Đầu ra.** Quy trình/công cụ lưu snapshot, danh sách thay đổi assertion cần review, tỷ lệ phát hiện và tỷ lệ báo nhầm trên dữ liệu lịch sử hiện có. Không cần sinh lại test mới nếu chỉ chạy trên snapshot đã lưu.

## 5. Giảm chi phí token

**Câu hỏi.** Có thể dùng lại fixture và bộ test đã lưu để agent chỉ sửa hoặc thêm phần cần thay vì sinh lại toàn bộ, mà khả năng bắt lỗi không giảm?

**Thiết kế tối thiểu.** Lấy số token của lượt xác nhận làm mốc so sánh. Thử chính sách tái dùng fixture/test đã có (chỉ sửa phần thay đổi) trên cùng bộ instance, ghi rõ phần nào được tái dùng, phần nào sinh mới; đo token, thời gian và kết quả bắt lỗi. Chốt trước ngưỡng “không giảm khả năng bắt lỗi” và giới hạn chấp nhận về chi phí.

**Đầu ra.** Mức giảm token/thời gian so với mốc lượt xác nhận, kèm kiểm tra khả năng bắt lỗi và các trường hợp tái dùng gây hại (nếu có); đề xuất chính sách dùng lại an toàn.

## 6. Đo khả năng bắt của luật UTQ-01 trên dữ liệu mới

**Câu hỏi.** Luật UTQ-01 bắt được bao nhiêu ca UT không kiểm được trên dữ liệu mới, và báo nhầm bao nhiêu?

**Thiết kế tối thiểu.** Lần đo đầu trên 50 ca ngoài mẫu (17/12) không có ca nào không kiểm được, nên chưa trả lời được câu hỏi (mục 6.1.6). Lần sau chọn trước mẫu có những feature mà ca UT kiểm lệch đối tượng (ví dụ các feature dạng `*_paths`), gán nhãn **trước khi chạy luật**, giữ seed và tiêu chí chọn mẫu trong giao thức; báo cáo cả tỷ lệ bắt được lẫn tỷ lệ báo nhầm và khoảng tin cậy.

**Đầu ra.** Ước lượng khả năng bắt và báo nhầm trên dữ liệu mới; khuyến nghị giữ UTQ-01 ở chế độ gợi ý hay đủ căn cứ chuyển sang chặn. Không thay đổi luật sau khi đã xem nhãn.

## 7. Thử trên module thật của bộ phận

**Câu hỏi.** Trên một module thật của bộ phận, CLI ở chế độ cảnh báo có giúp giảm thời gian review hoặc phát hiện vấn đề mà không gây quá nhiều cảnh báo sai không?

**Thiết kế tối thiểu.** Chỉ thực hiện khi có thoả thuận rõ về dữ liệu và biên bản với bộ phận. Chạy CLI với adapter của bộ phận trong môi trường cô lập, ở chế độ cảnh báo (không chặn), trên module được chọn trước; đo thời gian review, số cảnh báo đúng/sai, chi phí và các sự cố vận hành. Có tiêu chí dừng và phương án không ảnh hưởng quy trình hiện tại; không ghi “đã áp dụng” khi chưa có biên bản/đồng ý.

**Đầu ra.** Báo cáo thử nghiệm tại bộ phận (một hoặc vài module), giới hạn dữ liệu và khuyến nghị có nên mở rộng hoặc chuyển sang chế độ chặn. Lượt xác nhận hiện tại chỉ dùng benchmark công khai nên đây là bước khác về bản chất.

## Đăng ký tiếp tục (cập nhật 19/12/2026)

Theo bảng đăng ký chi tiết ở `Research/README.md`, phản hồi ban đầu:

- **Có đăng ký tiếp tục:** Lê Hoàng Duy (WS7), Đinh Thuỳ Anh (WS3); cả hai chưa chọn hướng cụ thể trong 1–7.
- **Không đăng ký tiếp tục:** Nguyễn Thị Thu Hiền (WS2), Ngô Văn Tấn Lưu (WS5), Trần Tuấn Việt (WS6).
- **Chưa điền:** Đỗ Việt Hoàng (WS1), Đoàn Chính Hào (WS4) — để trống trong `Research/README.md` cho từng người tự điền.

## Điều kiện chung để triển khai

Mọi hướng chỉ bắt đầu sau khi Hoàng duyệt phạm vi, người phụ trách và hạn mức; nếu có thí nghiệm thì phải ghi giao thức trước khi sinh/chấm và giữ phân biệt giữa kết quả *theo giao thức*, *mô tả* và *sau khi xem số*. Các hướng không dùng chung một lần chạy model; từng thành viên tự đăng ký ở `Research/README.md` để tránh trùng việc và trùng hạn mức.
