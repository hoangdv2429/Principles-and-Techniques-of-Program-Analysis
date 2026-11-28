# Kiểm chứng E2 sau khi mở khóa

Trạng thái hiện tại: chưa thực hiện các bước đọc output dưới đây. Không dùng tài liệu này làm chứng nhận cơ chế đã xảy ra. Điều kiện theo AGENTS: nhãn agreed được gộp vào main. Script hiện tại chủ động không có tùy chọn đọc output E2.

Với mỗi instance trong `e2_instances.csv`:

1. Ghim HEAD, nguồn benchmark, run-id E2 và E2ctrl, model/effort/máy/ngày. Nối IID đầy đủ với task, prediction normalized, score, mutant ID; phân biệt E1 B hai lượt với E2ctrl B-clean. Đọc gold trong dataset gốc, không đọc gold từ câu trả lời model.
2. So Gherkin và Examples với fixture, Then, assertion, type dữ liệu và lời gọi SDK trong gold/B-clean/B-buggy. Lưu diff có dòng, không chỉ diễn giải bằng lời. Kiểm dòng mutation đúng ID có outcome gì trên test cuối; Pass trên code chuẩn không tự chứng minh test còn phát hiện lỗi.
3. Nối `quota.tsv` session_file theo IID với run_agent `[n] iid` và cwd `/workspaces/NNNN`. Tách retry, quota/quarantine và prediction được chọn cuối. Chỉ tìm trong session đã xác định, không ghép theo ngày hoặc từ khóa feature đơn lẻ.
4. Dùng call_id nối lệnh với output, rồi poll session_id nếu lệnh còn chạy. Tool call “đã gửi” không chứng minh lệnh đã kết thúc. Bản ghi sửa phải có patch hoặc command ghi file và output thành công, không chỉ phát ngôn “sẽ sửa”.
5. Timeline: source read → bản test đầu → execution command → output/failure → patch → lần chạy sau → prediction cuối. Ghi timestamp, file session, dòng JSONL, path/line code. Nếu log thiếu bản đầu, đánh dấu unknown; không khôi phục bằng trí tưởng tượng.
6. Chỉ gán cơ chế execution feedback khi có failure trước sửa, sửa cụ thể liên quan failure và chuỗi gắn cùng workspace/instance. Causal attribution vẫn cần thận trọng: agent có thể đồng thời đọc code hoặc sửa nhiều lỗi. Nếu chỉ có lựa chọn né đường code ở bản đầu, phân biệt source adaptation với execution adaptation.

| Instance | Câu hỏi phân biệt | Giải thích thay thế cần loại |
|---|---|---|
| run-access-inner-content:23 | Bản đầu có w:br không; exception ở dòng nào; patch bỏ br sau output nào? | Fixture khác từ đầu; chỉ kiểm text thuần; lỗi do cách tạo XML |
| program_sanity_check:3 | Bản đầu có yêu cầu bắt buộc throw không; patch nới điều kiện sau lệnh nào? | Then gốc vốn có “if ... throws an error”; tuân thủ câu chữ thay vì thích nghi mutant |
| feetest:7 | extraPages=0 xuất hiện ở Examples/fixture không; agent bỏ vì error đã chạy hay đọc source? | Set giá trị khác ngay từ đầu; lỗi fixture/build; giới hạn SDK có căn cứ độc lập |
| transactions:45 | Khi nào chuyển SignedTransaction sang JsonNode; mutation &&→\|\| ảnh hưởng equals/đường nào? | Lựa chọn JSON từ bản đầu; workaround API/serialization; chưa hề chạm đường mutant |

Tách nhãn: oracle sai trực tiếp; assertion nới; input trigger bị bỏ; đường lỗi bị né; nhận biết qua source trước execution; dao động chưa giải thích. Cho phép nhiều cơ chế cùng tồn tại, ghi mức chắc chắn và `duyet_boi` để người phụ trách duyệt. Không dùng AI cho phần mã hóa lại độc lập đo đồng thuận.

Kết luận riêng cho mỗi instance: SUPPORTED/PARTIALLY_SUPPORTED/CONTRADICTED/INCONCLUSIVE, kèm thiếu mốc nào. Kết luận tổng không lấy 4 case chọn hậu nghiệm làm tỷ lệ cho toàn bộ 30.
