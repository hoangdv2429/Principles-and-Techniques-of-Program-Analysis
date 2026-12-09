# Lời nói M2 · Hoàng (mở đầu, E1, kết luận)

Bản nháp do AI máy chính soạn, Hoàng sửa theo cách nói của mình. Số trong lời nói phải khớp `gen/data.tex`. Chạy lại `make_data.py` mà số đổi thì sửa lại ở đây.

> **Ghi chú 09/12/2026 (Duy điều phối, theo ý Hoàng):** tài liệu M2 giữ nguyên bản đã trình bày. "RQ4" trong file này là **RQ4 cũ** (truy vết ảnh hưởng của thay đổi yêu cầu trong chuỗi tài liệu, E3), đã bỏ. RQ4 hiện hành (chốt 07/12/2026) lấy kết quả E1+: so sánh test sinh ra khi có đặc tả UT (A+) và khi không có (A), trước và sau bộ kiểm chứng, kèm chi phí và đánh giá của 2 người phụ trách công cụ ở bộ phận. Xem `BAN_GIAO.md` BG-01.

## Mở đầu (khoảng 3 phút)

**Slide 1, trang tên (10 giây).** Nhóm M3 báo cáo tiến độ M2 của đề tài 1TT: đánh giá triển khai thực tế việc sinh test bằng LLM từ yêu cầu.

**Slide 2, câu hỏi (40 giây).** Bộ phận phát triển của công ty dùng một công cụ BA tạo sinh. Từ yêu cầu, công cụ viết BRD, SRS, thiết kế và cả đặc tả kiểm thử. Công ty muốn biết một điều: đặc tả unit test mà công cụ viết có giúp test bắt lỗi tốt hơn không. Nhóm tách thành bốn câu hỏi nghiên cứu. Hôm nay chủ yếu báo cáo RQ2 và câu hỏi của công ty. RQ1 trên DevBench đang làm. RQ4 thu nhỏ hoặc cắt.

**Slide 3, thiết kế (60 giây).** Nhóm chỉ đổi một thứ: LLM hiểu yêu cầu từ đâu.
- Nhánh A chỉ thấy kịch bản Gherkin, code bị giấu. Đây là cách chuẩn của benchmark.
- Nhánh B thấy cả code.
- Nhánh A+ như A, thêm đặc tả UT do công cụ BA tạo sinh viết.

Có bốn phần việc:
- E1 so A với B.
- E1+ so A với A+.
- E2 cài sẵn một lỗi vào code mà B nhìn thấy, để xem test có chép theo lỗi không.
- DevBench là case study, chuyển đặc tả UT thành JUnit.

Chỉ số chính là KillComplete: test phải chạy đạt và diệt hết các mutant mà test của lập trình viên diệt được. Mọi phép so đều theo cặp, trên cùng instance.

**Slide 4, E1 (60 giây).** Gộp hai lượt trên 180 instance:
- Pass@1: B hơn A 7,5 điểm phần trăm.
- KillComplete@1: B hơn A 4,7 điểm. Khoảng tin cậy của KillComplete chỉ vừa tránh được 0.
- Ở algorand-sdk riêng, khoảng tin cậy của KillComplete chứa 0.
- Trong các test đã chạy đạt, tỷ lệ đạt KillComplete của A và B gần như nhau, khoảng 56%.

Vậy thấy code giúp test đạt nhiều hơn. Phần tăng KillComplete chủ yếu đến từ việc đạt thêm, chưa thấy test mạnh hơn. Duy sẽ nói hai lượt dao động bao nhiêu.

## Kết luận (khoảng 2 phút)

**Slide 5, kết luận (75 giây).** Ba kết quả:
- **E1:** thấy code giúp, nhưng mức chênh nhỏ.
- **E1+:** trên 45 instance, không phát hiện được A+ khác A vượt mức hai lượt A tự khác nhau. Như Duy đã nói, không thể suy ra là A+ không giúp gì.
- **E2:** cả hai lượt đều 0/30 chép lỗi. Lý do là không có test nào trượt trên code đúng. Số diệt lỗi đã cài là 26 so với 30, chưa đủ để kết luận với n = 30.

Câu hỏi của công ty vì thế chưa trả lời được. Với 45 instance, chỉ phát hiện được khác biệt từ khoảng 13 điểm phần trăm trở lên.

**Slide 6, giới hạn và việc tiếp (45 giây).** Giới hạn:
- Một benchmark, hai project: python-docx viết bằng Python, algorand-sdk viết bằng Java. Một model, hai lượt mỗi nhánh.
- A+ chạy trên máy và tài khoản khác với A.
- Mutant của E2 phần lớn là kiểu dễ nhận ra.

Từ nay đến khi bảo vệ:
- đo đồng thuận mã hoá đặc tả UT;
- phân loại nguyên nhân lượt trượt;
- chạy JUnit cho DevBench;
- viết báo cáo.
