## Chương 6 – Lượt xác nhận bộ kiểm chứng (BG-09)

### Phương pháp

Từ phân tích thăm dò trên dữ liệu cũ, nhóm xác định và cố định giao thức BG-08 trước khi sinh test mới. Thử nghiệm xác nhận chỉ khảo sát can thiệp qua cổng 2 và cổng 4 (G2/G4), không đánh giá toàn bộ bốn cổng. Mẫu ban đầu gồm 40 đơn vị kiểm thử (instance), 20 đơn vị mỗi dự án, chọn bằng hàm băm sau khi loại các ID đã sử dụng. Đây là mẫu chưa dùng theo ID instance (held-out), không phải tập tệp feature hay dự án hoàn toàn mới. Hai nhánh cùng sử dụng đặc tả UT mới từ công cụ BA tạo sinh: nhánh đối chứng (control) sinh test một lần; nhánh qua cổng (gates) sinh độc lập rồi kiểm tĩnh và chạy test trên mã đúng trong môi trường cô lập (sandbox, G2), sau đó kiểm bằng một mẫu đột biến (G4). Mỗi cổng cho tối đa một lần sửa test; sau sửa, test được kiểm lại qua G2. G4 dùng cùng mẫu 10 đột biến đã cố định, không đưa đột biến ngoài mẫu vào thông tin phản hồi. Bản test cuối (candidate) được giữ kể cả khi còn cảnh báo. Cả hai nhánh sử dụng mô hình gpt-6.1-sol, Codex 0.161.0, mức suy luận high khi sinh/sửa test và medium cho công cụ BA.

Chỉ số chính KC_ngoài yêu cầu test chạy đạt trên mã đúng và diệt tất cả đột biến trong tập đột biến hiệu dụng (effective pool) trừ mẫu dùng làm phản hồi. Test trượt được tính KC_ngoài bằng 0; kết quả chưa xác định do lỗi hạ tầng không được tự quy thành 0. Nhóm dùng kiểm định hoán dấu hai phía theo cụm tệp feature và khoảng tin cậy (KTC) 95% bootstrap cụm phân tầng theo dự án, 10.000 lần. Hai instance thuộc một feature mà công cụ BA chạm trần số lượt gọi bị loại đối xứng theo quyết định đã duyệt; mẫu phân tích cuối gồm 38 cặp thuộc 13 cụm feature, trong đó 7 cụm có tổng chênh lệch KC_ngoài khác 0. Hai lượt gọi lỗi trong quá trình khôi phục (call recovery) ở feature khác được cách ly, vẫn tính chi phí thực tế phát sinh; ngoại lệ ngân sách đã được duyệt.

Phạm vi G2/G4 được cố định trong BG-08 để khảo sát hai cơ chế phản hồi có thể vận hành và đo trên benchmark: khả năng nối/thực thi trên mã đúng và khả năng phát hiện thiếu kiểm tra hành vi qua mẫu đột biến. Cổng 1 không thuộc can thiệp (đặc tả UT được dùng chung); cổng 3 không được triển khai như một phép kiểm ngữ nghĩa độc lập trong lượt xác nhận này. Vì vậy không diễn giải kết quả thành hiệu quả của toàn bộ bốn cổng.

### Kết quả – cải thiện quan sát được

*Bảng 6.6. Kết quả lượt xác nhận BG-09 trên hai nhánh control và gates*

| Chỉ số | Control | Gates |
|---|---:|---:|
| Pass | 33/38 | 38/38 |
| KC toàn tập đột biến (mô tả) | 15/38 | 24/38 |
| KC_ngoài (chính) | 15/38 | 24/38 |
| Recall ngoài mẫu trên test chạy đạt | 82,35% (n=33) | 97,05% (n=38) |

Hiệu KC_ngoài là +23,68 điểm phần trăm (9 cặp cải thiện, 29 giữ nguyên, không suy giảm), p=0,015625, KTC 95% [+11,11; +36,84]. Phép tính độc lập của WS7 khớp số chính; cận trên KTC là 36,67 khi duyệt cụm theo thứ tự khác và tái lập 36,84 khi dùng cùng thứ tự với WS6. Nhóm giữ KTC theo phép tính WS6; kết luận không đổi. KC_ngoài tăng ở cả python-docx (7/20 → 12/20) và algorand-sdk (8/18 → 12/18), chỉ mô tả theo dự án. Pass tăng từ 33/38 lên 38/38; recall ngoài mẫu (tỷ lệ diệt đột biến ngoài mẫu) trung bình trên các test chạy đạt tăng từ 82,35% (n=33) lên 97,05% (n=38), với hai tập test chạy đạt khác nhau. Kết quả phù hợp với khả năng lợi ích của quy trình không chỉ giới hạn ở mẫu đột biến dùng làm phản hồi; tuy nhiên, thông tin phản hồi cũng làm lộ một phần mã hoặc hành vi mã (xem giới hạn).

Trên thang sinh → nối → thực thi → oracle, G2 phát hiện 6 test trượt trên mã đúng và kích hoạt sửa; kiểm tĩnh ban đầu chỉ cảnh báo 2/38 test, cả hai thuộc 6 test trượt trong sandbox. G4 hướng tới thiếu kiểm tra hành vi: cảnh báo giảm từ 15/38 trước sửa xuống 2/38 trên bản test cuối, trên cùng mẫu đột biến. Đây là kết quả mô tả, không phải phép kiểm độc lập về hiệu lực cảnh báo. Tỷ lệ dương tính giả theo benchmark (FPR) trên bản test cuối là 0/24 ở nhánh qua cổng, một hệ quả của định nghĩa tập đột biến. FPR trước sửa và tỷ lệ cảnh báo sai theo hợp đồng nghiệp vụ (FDR) chưa đủ dữ liệu hoặc nhãn, nên không xác định (NA).

Phân tích hậu nghiệm theo đường sửa dùng biên bản chấm (receipt) trước và sau sửa của máy chính, đối chiếu KC_ngoài cuối của từng cặp. Trong 38 cặp, 6 chỉ qua sửa G2 (4 cải thiện), 15 chỉ qua sửa G4 (5 cải thiện), không có cặp qua sửa cả hai và 17 không qua sửa (0 cải thiện). Theo dự án, python-docx có 5 cặp cải thiện, đều thuộc đường chỉ sửa G4; algorand-sdk có 4 cặp cải thiện, đều thuộc đường chỉ sửa G2. Đây là phân tích mô tả sau khi xem số, không có phép kiểm định mới và không tách được hiệu quả nhân quả của từng cổng. Các nhóm đường sửa được hình thành theo kết quả kiểm tra ban đầu, không được phân bổ ngẫu nhiên.

Phân tích mô tả hậu nghiệm trên 21 candidate thay đổi giữa bản đầu và bản cuối (nhãn do AI đề xuất, Việt duyệt qua trao đổi) ghi nhận 11 ca sửa API, 13 ca sửa fixture, 12 ca thêm assertion và 7 ca thay đổi kỳ vọng hoặc cách kiểm có nguy cơ ảnh hưởng ngữ nghĩa; các nhãn có thể chồng lấn, chỉ 2 ca mang duy nhất nhãn API. Trong 7 ca cần xem xét, 3 được đánh giá phù hợp (một ca còn điều kiện về ID fixture), 3 chưa đủ bằng chứng và 1 lệch yêu cầu: bỏ kiểm request thực thi để chỉ kiểm URL được dựng. Ca lệch vẫn có KC_ngoài cuối cao hơn control; quan sát này minh họa giới hạn của KC trong việc bảo đảm ngữ nghĩa yêu cầu, không chứng minh tác động riêng của cổng 2 hay hiệu lực của cổng 3.

### Chi phí và giới hạn

Tổng số token sinh/sửa quan sát được là 5.539.572 ở nhánh đối chứng và 9.026.788 ở nhánh qua cổng (cao hơn khoảng 63%); còn một phiên mô hình ở nhánh qua cổng thiếu số token. Chi phí BA dùng chung là 4.170.233 token quan sát được, không tính hai lần; hai dòng lỗi ghi 0 token không chứng minh các lượt gọi đó không tiêu token. Thời gian chấm toàn tập lần lượt là 3.664,65 s và 4.754,50 s; nhánh qua cổng có thêm 6.814,42 s chạy cổng theo biên bản chấm. Đây là tổng thời lượng các lượt chạy, không phải thời gian thực tế từ đầu đến cuối thí nghiệm.

### Trả lời phần RQ4 về bộ kiểm chứng

Có bằng chứng cải thiện KC_ngoài với quy trình G2/G4 kèm sửa và phản hồi trên mẫu xác nhận; Pass và recall quan sát cũng cải thiện, đổi lại số token sinh/sửa quan sát cao hơn khoảng 63% và có thêm chi phí chạy cổng. Hai nhánh đều có đặc tả UT; do không có nhánh qua cổng nhưng thiếu UT nên chưa tách được giá trị riêng của đặc tả. G2 không trực tiếp cung cấp toàn bộ mã nguồn như nhánh B của E1, nhưng việc chạy test trên mã đúng trong sandbox và trả nhật ký lỗi cho agent là một kênh lộ thông tin về hành vi mã. Điều này phù hợp với C1 về vai trò của khả năng chạy thử test, bên cạnh kênh lộ một phần mã qua bản sai khác đột biến (diff) của G4. Phân bố đường sửa nêu trên không chứng minh cơ chế riêng của từng cổng. Nhánh đối chứng chỉ sinh một lần còn nhánh qua cổng có tối đa hai lượt sửa và tiêu nhiều token hơn; giao thức BG-09 không có đối chứng cùng ngân sách để tách tác dụng của số lần thử khỏi thông tin phản hồi. Kết quả giới hạn ở một mô hình và hai dự án, chưa chứng minh hiệu quả trên module doanh nghiệp. BG-10 đánh giá khả năng áp dụng riêng, không suy diễn kết quả phiếu trước khi có.

Nguồn: ../xac_nhan/giao_thuc.md, ../xac_nhan/ket_qua.md; biên bản đối chiếu WS7. Tái lập: ../xac_nhan/analyze_final.py và ../xac_nhan/repair_paths.py (phân tích mô tả bổ sung); ../test_diff/summary.json và ../test_diff/analyze_diff.py (phân loại diff hậu nghiệm).
