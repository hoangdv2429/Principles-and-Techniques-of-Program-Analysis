## Chương 6 – Lượt xác nhận bộ kiểm chứng (BG-09)

### Phương pháp

Từ quan sát hậu nghiệm trên dữ liệu cũ, nhóm đóng băng giao thức BG-08 trước khi sinh test mới. Thử nghiệm xác nhận chỉ can thiệp G2/G4, không đánh giá toàn bộ bốn cổng. Mẫu gồm 40 instance (20 mỗi project) chọn bằng hash sau loại ID đã dùng; held-out theo instance, không theo feature/repo. Hai nhánh cùng đặc tả UT mới từ công cụ BA tạo sinh: control sinh một lần; gates sinh độc lập rồi kiểm tĩnh, sandbox trên code đúng (G2), và kiểm mẫu mutation (G4). Mỗi cổng cho tối đa một lần sửa, kiểm lại G2 sau sửa; G4 dùng cùng mẫu 10 mutant đã khóa, không đưa mutant ngoài mẫu vào feedback. Candidate cuối được giữ kể cả còn cảnh báo. Cùng model gpt-6.1-sol, Codex 0.161.0, high cho sinh/sửa, medium cho BA.

Chỉ số chính KC_ngoài đòi hỏi pass và diệt hết mutant trong effective pool trừ mẫu feedback; lỗi test tính 0, outcome hạ tầng chưa xác định không được tự tính 0. Kiểm định hoán dấu hai phía theo cụm feature; KTC 95% bootstrap cụm phân tầng theo project, 10.000 lần. Hai instance thuộc feature BA chạm trần bị loại đối xứng theo quyết định đã duyệt; mẫu cuối 38 cặp thuộc 13 cụm feature (7 cụm có tổng chênh lệch KC_ngoài khác 0). Hai call recovery lỗi ở feature khác bị cách ly, vẫn tính chi phí vật lý; ngoại lệ ngân sách hợp lệ đã được duyệt. 

### Kết quả – cải thiện quan sát được

*Bảng 6.6. Kết quả lượt xác nhận BG-09 trên hai nhánh control và gates*

| Chỉ số | Control | Gates |
|---|---:|---:|
| Pass | 33/38 | 38/38 |
| KC toàn pool (mô tả) | 15/38 | 24/38 |
| KC_ngoài (chính) | 15/38 | 24/38 |
| Recall ngoài mẫu trên test pass | 82,35% (n=33) | 97,05% (n=38) |

Hiệu KC_ngoài +23,68 điểm % (9 cải thiện, 29 giữ nguyên, không suy giảm), p=0,015625, KTC 95% [+11,11; +36,84]. Duy kiểm chứng độc lập, khớp số chính; cận trên bootstrap 36,67 khi duyệt cụm theo thứ tự khác, tái lập 36,84 khi sắp tên như Việt. Giữ số Việt, không đổi kết luận. KC_ngoài tăng ở cả python-docx (7/20 → 12/20) và algorand-sdk (8/18 → 12/18), chỉ mô tả theo project. Cùng với Pass tăng từ 33/38 lên 38/38 và recall ngoài mẫu trên các test pass tăng từ 82,35% (n=33) lên 97,05% (n=38), kết quả phù hợp với việc lợi ích của quy trình không giới hạn ở mẫu mutant được dùng làm feedback; feedback làm lộ một phần mã nên chưa tách được hai khả năng (xem giới hạn).

Trên thang sinh → nối → thực thi → oracle, G2 phát hiện 6 test trượt trên code đúng và kích hoạt sửa; luật tĩnh chỉ cảnh báo 2/6 ca trượt (không quy cả 6 ca thành lỗi nối/thực thi); G4 hướng tới thiếu kiểm tra hành vi (cảnh báo G4 giảm từ 15/38 trước sửa xuống 2/38 ở candidate cuối, cùng mẫu mutant). Đây không phải phép phân rã nhân quả hiệu ứng. Cảnh báo tĩnh ban đầu 2/38, cả hai nằm trong 6 lỗi runtime. FPR benchmark trên candidate cuối 0/24 ở gates là hệ quả định nghĩa pool; FPR trước sửa và FDR hợp đồng chưa đủ dữ liệu/nhãn, giữ NA. Không quảng bá độ đúng nghiệp vụ.

### Chi phí và giới hạn

Chi phí model quan sát control 5.539.572 token, gates 9.026.788 (+63% xấp xỉ), còn một session gates thiếu token; BA dùng chung 4.170.233 token quan sát, không tính hai lần, hai dòng lỗi ghi 0 chưa chứng minh không tiêu token. Thời gian full evaluation 3.664,65 s và 4.754,50 s; thêm 6.814,42 s chạy cổng theo receipt. Đây không phải wall-clock toàn lượt.

### Trả lời phần RQ4 về bộ kiểm chứng

Có bằng chứng cải thiện KC_ngoài với quy trình G2/G4 + sửa + feedback trên mẫu xác nhận, đồng thời Pass và recall quan sát cải thiện; đánh đổi là token sinh/sửa quan sát cao hơn khoảng 63% và thêm thời gian chạy cổng. Không quy hiệu quả riêng cho G2 hoặc G4. Cả hai nhánh đều có đặc tả UT; thiếu nhánh không UT nhưng có cổng nên không tách được giá trị riêng của đặc tả. G2 chạy test trên code đúng trong sandbox và phản hồi lỗi, cho agent thông tin hành vi thực thi (liên hệ C1); G4 cung cấp diff mutant làm lộ một phần code. Do control chỉ sinh một lần còn gates có tối đa hai lượt sửa và dùng nhiều token hơn, không có đối chứng cùng ngân sách để tách tác dụng của số lần thử khỏi feedback. Chưa chứng minh hiệu quả trên module doanh nghiệp, chỉ một model và hai project. BG-10 đánh giá khả năng áp dụng riêng, không suy diễn kết quả phiếu trước khi có.

Nguồn: ../xac_nhan/giao_thuc.md, ../xac_nhan/ket_qua.md; biên bản đối chiếu WS7. Tái lập: ../xac_nhan/analyze_final.py. Bản nháp WS6, chờ rà soát BG-12.
