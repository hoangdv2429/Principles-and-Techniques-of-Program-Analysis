# Kế hoạch xin ý kiến P2 và thử cổng 1

*Viết 23/12/2026, trước khi gửi P2. Người làm: Đỗ Việt Hoàng (Claude Code soạn). Chỉ Hoàng liên hệ P2.*

## 1. Phiếu

- **Cùng gói, cùng câu hỏi với P1** (`work/WS4-hao/pilot/`). Chỉ khác: bỏ dòng đầu phiếu nói về P1, bỏ địa chỉ liên kết tới repo vì P2 không mở được, và gửi bằng tệp thay vì qua repo.
- **Không cho P2 biết điểm hay câu trả lời của P1** trước khi nhận phiếu.
- **Cách báo cáo:** chép nguyên câu trả lời, để riêng từng người, **không lấy trung bình hai người**. Điểm thấp hay ý chê cũng ghi. Vẫn gọi là "ý kiến ban đầu của hai người trong bộ phận", không phải khảo sát.
- **Giới hạn phải ghi kèm:** P2 tập trung vào kiểm thử giao diện, không phải người phát triển công cụ; Hoàng vừa là người hỏi vừa là người làm bộ kiểm chứng; nhóm đã biết phiếu P1 trước khi quyết định hỏi P2.
- **Hạn:** 12:00 ngày 24/12. Sau mốc đó thì không đưa vào bản nộp.

## 2. Thử cổng 1 trên đặc tả UT nội bộ (tuỳ chọn)

Chỉ làm khi P2 có công cụ bản có luật UTQ-01 và bộ phận đồng ý cho dùng số đếm. **Không có tài liệu, tên màn hình hay nội dung nào rời bộ phận; chỉ nhận các số trong phiếu.**

- **Mẫu:** một tài liệu đặc tả UT, chọn trước khi chạy luật; lấy 30 ca đầu theo mã ca, ít hơn 30 thì lấy hết.
- **Thứ tự:** P2 đọc và đánh dấu từng ca trước, chạy luật sau.
- **Báo cáo:** số ca, số cảnh báo, số cảnh báo đúng, số ca có vấn đề mà luật bỏ sót, số phút. Loại bằng chứng *mô tả*, một người đọc, một tài liệu. Số xấu cũng báo.
- **Không chạy được** (đặc tả không có kịch bản `Then` để đối chiếu, chưa có bản công cụ phù hợp, chưa được phép) thì ghi đúng lý do và để vào hướng tiếp theo.
