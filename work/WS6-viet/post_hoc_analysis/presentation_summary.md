# Nội dung trình bày tiến độ — cần Việt review

Đây là phân tích thăm dò hậu thực nghiệm bằng artefact có sẵn. Không chạy lại sinh test hay mutation.

- **E1+: có bằng chứng mất thông tin.** Ở hai feature kiểm request path, BRD bỏ URL/query/Examples; SRS chuyển expected result sang nội dung trả về. UT tiếp tục abstraction này. Bằng chứng không chỉ là thiếu edge case, mà là đổi đối tượng nghiệm thu.
- **Cần sửa suy đoán về test cuối.** Các prediction đã khảo sát vẫn kiểm URL/path: pilot 7/7 và mẫu vừa 6/6. UT lệch đã được đưa vào task, nhưng chưa có cơ sở nói nó làm executable test chuyển sang chỉ kiểm response hoặc gây giảm KillComplete.
- **E1: chưa xác định được cơ chế feedback.** Hai nhánh có thể gọi runtime; source bị che làm việc kiểm hành vi bị chặn ở stub. Không có session E1 khớp manifest trên máy này, nên chưa đếm được chuỗi chạy → thất bại → sửa → pass.
- **Phát hiện cần lưu ý khi báo cáo lỗi:** outcome “assertion_failure” có thể bao gồm exception framework. Cần đọc traceback trước khi gọi đó là oracle sai.
- **E2: chưa thể kiểm chứng theo quy định nhóm.** File nhãn agreed chưa có trên main cục bộ. Đã xác định bốn IID/mutant từ đầu vào, chưa đọc output đang khóa và chưa xác nhận các số đếm nêu trong đề bài.

Có thể trả lời giảng viên: “Chúng em tìm thấy sai lệch tài liệu ngay ở bước trừu tượng hóa yêu cầu. Tuy nhiên test cuối vẫn giữ kiểm request path, nên chưa thể quy kết sai lệch đặc tả gây ra kết quả mutation. Với A/B, quyền xem source và mức hữu ích của feedback chưa được tách; cần thiết kế kiểm soát bổ sung và log session trước khi kết luận cơ chế.”

Số liệu mô tả có thể dùng (không phải kiểm định tương đương): E1 A/B pass 158/180 và 173/180; E1r2 159/180 và 171/180. KC trong tập pass lần lượt 86/158, 94/173, 90/159, 99/171. Nguồn: analyze.py → e1_scores.json; summarize.py → summary_tables.json. Tập pass giữa nhánh khác nhau, không diễn giải tỷ lệ KC có điều kiện như hiệu ứng nhân quả.

Cần bổ sung: session E1/E1r2 từ máy chính, mapping workspace cho entry quota thiếu IID; E2 cần hoàn tất điều kiện mở khóa và sau đó đối chiếu log/prediction/gold/mutation đúng ID. Không cần file đăng nhập.
