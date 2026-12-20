# Slide 1 – Chương 2: Từ 1.046 kết quả đến bốn khoảng trống

- Tìm và chọn tài liệu: sáu chuỗi truy vấn arXiv → **1.046** kết quả thô → **527** bản ghi sau khi bỏ trùng → sàng tiêu đề, tóm tắt, kiểm bản đăng → **2** bài bổ sung; cộng 7 bài bắt buộc và 3 bài chọn theo khoảng trống = **12** bài (chỉ chạy được arXiv + Crossref).
- Bốn mảng: bộ sinh test được thấy gì · sinh test và đặc tả từ yêu cầu · đo chất lượng test · đặc tả UT và triển khai trong công nghiệp. Mỗi mảng kết thúc bằng một khoảng trống → RQ1–RQ4.
- Khoảng trống RQ1: ngoài một benchmark chấm kill-completeness, test sinh từ yêu cầu chủ yếu được chấm bằng cú pháp, độ giống tài liệu hoặc cảm nhận; chưa phân tầng khâu hỏng trên thang sinh → biên dịch → nối → thực thi → oracle.
- Bảng 2.2 so với các công trình gần nhất: đề tài giữ kịch bản làm chuẩn, tách khâu hỏng, đo oracle chép lỗi, lượng hoá chi phí bộ kiểm chứng; đánh giá tại bộ phận (BG-10) đã có phiếu của một người phát triển công cụ (về ngày 16/12).

Nguồn: `work/WS2-hien/bao_cao/ch2.md`; số do `make_data.py` sinh (đọc `bg06_tim_kiem.md`).

# Slide 2 – Chương 3.2: Ba nguyên tắc phương pháp luận

- **Hậu thực chứng:** đo được nhưng có sai số; đối chứng cặp, mỗi lần đổi một điều kiện (có thể gồm nhiều yếu tố), lặp lại để đo dao động; viết "chưa phát hiện được" thay cho "không có tác dụng".
- **Bác bỏ được:** lượt xác nhận có điều kiện viết trước (p < 0,05 và hiệu > 0); phép so A+ với mức dao động định nghĩa sau khi xem số nên chỉ là phân tích thăm dò, không phải điều kiện viết trước.
- **Đăng ký trước và khoá phân tích:** thí nghiệm chỉ dẫn và lượt xác nhận commit giao thức trước khi sinh; E2 khoá giao thức trước khi mở kết quả — cả hai để tách xác nhận khỏi thăm dò.
- Ví dụ: nhãn benchmark ghi cả **73/73** là `assertion_failure`, đọc từng ca thì **72/73** là lỗi nối; mã hoá lại **51** ca UT cho κ = **0,632** (mức vừa phải).

Nguồn: `work/WS2-hien/bao_cao/ch3.md`, `triet_ly.md`; số do `make_data.py` sinh (từ `fail_causes.csv`, `agreement.md`).

# Slide 3 – Chương 5.1: RQ1 – 72/73 lượt trượt hỏng ở khâu nối

- Gộp E1 hai lượt (**59** ca trượt) và A+ pilot + mẫu vừa (**14** ca): **73** ca trượt, **72** hỏng ở khâu nối/gọi API = **98,6%** (KTC 95% chính xác **[92,6; 99,97]**), chỉ **1** ca ở oracle.
- Nhãn benchmark ghi cả 73 ca là `assertion_failure`; đọc từng ca thấy 72 lỗi nối nằm ở: **59** `context.table`, **6** `getRequestUrl()` trước `execute()`, **4** setter boolean false, **2** so chuỗi URL thô, **1** sai kiểu tham số ABI.
- A+ cũng **14/14** lượt trượt đã phân loại dừng ở nối (11 lượt trượt của lượt 2 chưa phân loại): đặc tả UT nói cần kiểm gì, không nói cách gọi framework; trong **415** ca UT không ca nào nhắc `context` của behave hay `getRequestUrl()`.
- DevBench là case study riêng ở chương 6 (mô tả, không gộp vào 72/73): phần lớn ca không đạt cũng dừng ở khâu nối.
- Giới hạn: hai dự án, một model, một–hai lượt mỗi nhánh; nhãn do AI đề xuất, Hiền duyệt, Thuỳ Anh rà soát độc lập và đồng ý 73/73.

Nguồn: `work/WS2-hien/bao_cao/ch5_1.md`, `fail_causes.csv`, `work/WS3-thuyanh/ut_codes.csv`; số do `make_data.py` sinh.
