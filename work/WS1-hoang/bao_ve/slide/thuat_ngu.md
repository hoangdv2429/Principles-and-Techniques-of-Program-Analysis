# Thuật ngữ cho slide phụ lục

Dòng có dấu `¹` chép từ phụ lục thuật ngữ của slide lần 1, `²` từ lần 2 (có thể rút gọn); dòng còn lại viết mới cho buổi bảo vệ. `ghep_slide.py` đọc hai bảng dưới đây, bỏ dấu `¹` `²`.

## Kiểm thử và chỉ số

| Thuật ngữ | Nghĩa |
|---|---|
| Oracle (bộ tiên tri)¹ | Cơ chế quyết định kết quả của test là đúng hay sai, ví dụ giá trị mong đợi trong assertion. Oracle sai thì test “đạt” cả khi code sai. |
| Mutant¹ | Bản sao của code bị cấy đúng một lỗi nhỏ, ví dụ đổi > thành >=, đổi + thành −, bỏ một lệnh gọi. Benchmark tạo sẵn các mutant. |
| Diệt mutant (kill)¹ | Test chạy trên mutant và báo lỗi (fail). Không báo lỗi thì mutant “sống sót”. |
| Pass¹ | Test chạy đạt trên code đúng. |
| KillComplete (KC)¹ | Chỉ số chính: test chạy đạt VÀ diệt hết các mutant mà test của lập trình viên diệt được (recall = 1). |
| KC_ngoài | KC sau khi bỏ 10 mutant đã cho agent thấy ở cổng 4. |
| Mutant tham chiếu | Mutant mà test của lập trình viên diệt được. Mutant mà test đó bỏ sót thì không tính vào KC. |
| n | Số instance hoặc số cặp làm mẫu số; test trượt vẫn nằm trong n. |
| Thang kết quả² | Các khâu từ đặc tả tới test bắt được lỗi: đặc tả, sinh, biên dịch, nối, thực thi, assertion, đạt, bắt lỗi. |
| Lỗi nối (binding)² | Test không gắn đúng vào code hay framework (tên biến dành riêng, URL, kiểu tham số), dù kỳ vọng có thể đúng. |
| AUC¹ | Xác suất một instance đạt KC có độ phủ cao hơn một instance không đạt. 0,5 là không dự báo được, 1 là tách hoàn toàn. |
| Cohen's κ² | Mức hai người trùng nhau vượt mức trùng ngẫu nhiên; 0 là ngẫu nhiên, 1 là trùng hoàn toàn. |

## Nhánh, thí nghiệm và thống kê

| Thuật ngữ | Nghĩa |
|---|---|
| Instance¹ | Một bài của benchmark: một Scenario Gherkin, các hàm cần kiểm và một view của dự án. |
| A, B, A+, B-norun | Nguồn thông tin của agent. A: kịch bản và chữ ký hàm, thân hàm cần kiểm bị che nên test không chạy thử được. B: thấy code và chạy được test. A+: A thêm đặc tả UT của công cụ BA. B-norun: thấy code nhưng không chạy được test. |
| E1, E2 | E1: A so với B, 180 instance, hai lượt. E2: sinh test trên code có cài một lỗi, so với đối chứng code đúng. |
| Prompt ưu tiên kịch bản | Chỉ dẫn “kịch bản là chuẩn, code có thể sai”, 320 cặp. M1: bắt được lỗi cài. M2: chép lỗi của code vào oracle. |
| Cổng 1–4 (G1–G4)² | Bộ kiểm chứng: (1) đặc tả, (2) nối, (3) assertion khi code có thể sai, (4) đạt → bắt lỗi. |
| Lượt xác nhận: control, gates | Đo chung cổng 2, cổng 4 và bước sửa trên instance chưa dùng. Cùng đặc tả UT; control sinh một lần. |
| P1 | Người đánh giá ở bộ phận, người phát triển chính công cụ BA. |
| Theo giao thức · mô tả · sau khi xem số | Loại bằng chứng: phép thử viết trước khi sinh hoặc khoá trước khi mở kết quả; chỉ đếm; phân tích chọn sau khi đã thấy số. |
| McNemar¹ | Kiểm định cho dữ liệu cặp có/không trên cùng instance; chỉ các cặp lệch nhau mang thông tin. |
| Holm | Hiệu chỉnh p khi làm nhiều phép kiểm, để giảm khả năng có một kết quả “đạt ngưỡng” do may rủi. |
| Hoán dấu, bootstrap theo cụm¹ | Tính p và khoảng tin cậy theo cả file feature, vì các scenario cùng file thường giống nhau. |
