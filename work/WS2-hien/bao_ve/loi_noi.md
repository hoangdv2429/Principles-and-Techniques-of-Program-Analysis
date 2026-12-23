# Lời nói bảo vệ · phần Nguyễn Thị Thu Hiền (BG-19)

Người làm: Nguyễn Thị Thu Hiền · Ngày: 15/12/2026 · Ba slide, khoảng 1 phút 45 giây (đọc chậm khoảng 3,3 âm tiết/giây). Mỗi slide một đoạn; phần trong dấu `>` là lời nói. Số lấy từ `make_data.py` → `data.json`.

## Slide 1 · Từ 1.046 kết quả đến bốn khoảng trống (~35 giây)

> Em là Hiền. Em trình bày phần công trình liên quan, triết lý phương pháp luận và kết quả RQ1.
>
> Ở chương 2, nhóm tìm tài liệu bằng sáu chuỗi truy vấn trên arXiv: được 1.046 kết quả thô, gộp và bỏ trùng còn 527 bản ghi. Sàng theo tiêu chí viết trước rồi kiểm bản đăng, nhóm giữ lại 2 bài bổ sung; cộng 7 bài bắt buộc và 3 bài chọn theo khoảng trống là 12 bài. Nhóm chỉ chạy được arXiv và Crossref, không có quyền truy cập Scopus, IEEE hay ACM.
>
> Bốn mảng nghiên cứu dẫn tới bốn khoảng trống, tương ứng RQ1 đến RQ4. Riêng RQ1: ngoài một benchmark chấm kill-completeness, test sinh từ yêu cầu chủ yếu được chấm bằng cú pháp, độ giống tài liệu hoặc cảm nhận; chưa ai phân tầng khâu hỏng trên thang sinh, biên dịch, nối, thực thi, oracle.

*Chuyển ý:* Để trả lời câu hỏi đó mà không đọc quá xa số liệu, nhóm đặt ba nguyên tắc phương pháp luận.

## Slide 2 · Ba nguyên tắc phương pháp luận (~35 giây)

> Nguyên tắc thứ nhất là hậu thực chứng: mọi phép đo đều có sai số, nên nhóm đối chứng cặp trên cùng instance, mỗi lần đổi một điều kiện, có thể gồm nhiều yếu tố như ở E1, và lặp lại để đo mức dao động. Khi từng lượt chưa đạt ngưỡng, nhóm viết "chưa phát hiện được", không viết "không có tác dụng".
>
> Nguyên tắc thứ hai là giả thuyết phải bác bỏ được. Giao thức BG-09 ghi trước điều kiện p nhỏ hơn 0,05 và hiệu dương. Ngược lại, phép so A+ với mức dao động được định nghĩa sau khi xem số, nên chỉ là phân tích thăm dò, không phải điều kiện viết trước.
>
> Nguyên tắc thứ ba là phân biệt đăng ký trước khi sinh với khoá giao thức phân tích trước khi mở kết quả. E2 khoá giao thức khi kết quả còn ẩn; BG-09 có giao thức commit trước khi sinh test.
>
> Hai ví dụ cho thấy vì sao phải làm vậy: nhãn benchmark ghi cả 73 lượt trượt là lỗi assertion, nhưng đọc từng ca thì 72 lượt hỏng ở khâu nối; và khi mã hoá lại 51 ca UT, hệ số đồng thuận κ là 0,632, mức vừa phải.

*Chuyển ý:* Đó chính là cách nhóm đọc kết quả RQ1.

## Slide 3 · RQ1: 72/73 lượt trượt hỏng ở khâu nối (~35 giây)

> Gộp E1 hai lượt, 59 ca trượt, với A+ pilot và mẫu vừa, 14 ca trượt, có 73 ca. Trong đó 72 ca hỏng ở khâu nối hoặc gọi API, chiếm 98,6%, khoảng tin cậy 95% là 92,6 đến 99,97%; chỉ một ca ở khâu oracle, do hằng số datetime thiếu múi giờ.
>
> Đọc từng ca mới thấy 72 lỗi nối gồm 59 ca dùng `context.table` của behave, 6 ca gọi `getRequestUrl` trước `execute`, 4 ca gọi setter boolean với giá trị false, 2 ca so chuỗi URL thô và 1 ca sai kiểu tham số. Có những ca vẫn chạy tới bước kiểm rồi trượt ở assert, nhưng nguyên nhân trực tiếp vẫn là cách gọi framework, không phải oracle hiểu sai yêu cầu.
>
> A+ thêm đặc tả UT mà vẫn 14 trên 14 ca trượt ở nối: đặc tả nói cần kiểm gì, không nói cách gọi framework; trong 415 ca UT không ca nào nhắc `context` của behave hay `getRequestUrl`.
>
> DevBench là case study riêng ở chương 6, không gộp vào con số 72/73. Giới hạn: hai dự án, một model, một đến hai lượt; nhãn do AI đề xuất, em duyệt, và Thuỳ Anh rà soát độc lập, đồng ý 73 trên 73 ca.

*Chuyển ý:* Phần tiếp theo là phần đặc tả UT và bộ kiểm chứng ở chương 6.

## Câu hỏi có thể gặp

| Câu hỏi | Trả lời gợi ý |
|---|---|
| Vì sao 72/73 mà không phải 73/73? | Ca duy nhất ở oracle là `doc-coreprops.feature:7` (E1 lượt 2), kỳ vọng datetime thiếu `tzinfo`; 72 ca còn lại trượt ngay ở cách nối/gọi API/framework. |
| Có ca nào chạy tới assert mà vẫn tính là lỗi nối? | Có, 18 trong 72 ca: 6 ca `context.table`, 6 ca gọi `getRequestUrl()` trước `execute()`, 4 ca gọi setter với giá trị `false` và 2 ca so chuỗi URL thô; nhưng `context.table` bị behave đặt lại thành `None`, còn thứ tự tham số do setter quyết định — nguyên nhân trực tiếp vẫn là gọi framework/API. |
| A+ thêm đặc tả UT sao vẫn trượt? | Cả 14 ca trượt của A+ đều dừng ở nối; đặc tả UT nói hành vi cần kiểm, không nói cách gọi behave hay SDK; 415 ca UT không nhắc `context` hay `getRequestUrl`. |
| Vì sao không gộp DevBench vào 72/73? | Đơn vị khác: 73 là lượt trượt của agent trên kịch bản; DevBench là 52 ca UT do công cụ viết từ PRD, AI dịch sang JUnit và Hào kiểm, là case study riêng ở chương 6, chỉ mô tả và không gộp. |
| Phép so A+ có phải kết quả xác nhận không? | Không. Phép so A+ với mức dao động định nghĩa sau khi xem số nên là thăm dò; kết quả xác nhận là BG-09 với giao thức viết trước. |
| Vì sao κ chỉ 0,63 mà vẫn dùng nhãn? | Đồng thuận "vừa phải" đo trước khi thống nhất; 51 ca chấm lại tay, 42 ca trùng, 9 ca lệch đã được xem lại và thống nhất; các ca lệch ghi trong `agreement.md`. |
| Tìm tài liệu có đủ bốn cơ sở dữ liệu không? | Không. Nhóm chỉ chạy được arXiv và Crossref, không có tài khoản Scopus/IEEE/ACM; giới hạn này ghi ở cuối chương 2 và cần chạy lại trước bản cuối. |
| Vì sao 1.046 thô còn 527 rồi 12? | Sáu truy vấn arXiv trùng nhau nhiều, gộp và bỏ trùng theo mã arXiv còn 527; sàng tiêu đề còn 222, sàng tóm tắt còn 149, kiểm bản đăng 20 ứng viên còn 10, chọn 2; cộng 7 bài bắt buộc và 3 bài chọn theo khoảng trống là 12. |
