## Chương 6 – Lượt xác nhận bộ kiểm chứng

### Phương pháp

Từ phân tích thăm dò trên dữ liệu cũ, nhóm xác định và cố định giao thức của lượt xác nhận trước khi sinh test mới. Thử nghiệm xác nhận chỉ khảo sát can thiệp qua cổng 2 và cổng 4 (G2/G4), không đánh giá toàn bộ bốn cổng. Mẫu ban đầu gồm 40 đơn vị kiểm thử (instance), 20 đơn vị mỗi dự án, chọn bằng hàm băm sau khi loại các ID đã sử dụng. Đây là mẫu chưa dùng theo ID instance (held-out), không phải tập tệp feature hay dự án hoàn toàn mới. Hai nhánh cùng sử dụng đặc tả UT mới từ công cụ BA tạo sinh: nhánh đối chứng (control) sinh test một lần; nhánh qua cổng (gates) sinh độc lập rồi kiểm tĩnh và chạy test trên mã đúng trong môi trường cô lập (sandbox, G2), sau đó kiểm bằng một mẫu đột biến (G4). Mỗi cổng cho tối đa một lần sửa test; sau sửa, test được kiểm lại qua G2. G4 dùng cùng mẫu 10 đột biến đã cố định, không đưa đột biến ngoài mẫu vào thông tin phản hồi. Bản test cuối (candidate) được giữ kể cả khi còn cảnh báo. Cả hai nhánh sử dụng mô hình gpt-6.1-sol, Codex 0.161.0, mức suy luận high khi sinh/sửa test và medium cho công cụ BA.

Chỉ số chính KC_ngoài yêu cầu test chạy đạt trên mã đúng và diệt tất cả đột biến trong tập đột biến hiệu dụng (effective pool) trừ mẫu dùng làm phản hồi. Test trượt được tính KC_ngoài bằng 0; kết quả chưa xác định do lỗi hạ tầng không được tự quy thành 0. Nhóm dùng kiểm định hoán dấu hai phía theo cụm tệp feature và khoảng tin cậy (KTC) 95% bootstrap cụm phân tầng theo dự án, 10.000 lần. Hai instance thuộc một feature mà công cụ BA chạm trần số lượt gọi bị loại đối xứng theo quyết định đã duyệt; mẫu phân tích cuối gồm 38 cặp thuộc 13 cụm feature, trong đó 7 cụm có tổng chênh lệch KC_ngoài khác 0. Hai lượt gọi lỗi trong quá trình khôi phục (call recovery) ở feature khác được cách ly, vẫn tính chi phí thực tế phát sinh; ngoại lệ ngân sách đã được duyệt.

Giao thức của lượt xác nhận cố định phạm vi G2/G4 và một chỉ số chính, một phép kiểm định; nhóm chọn giữ hai nhánh vì hạn mức một tài khoản và lịch nộp, do thêm nhánh để tách cổng cần thêm lượt gọi hoặc giảm số cặp mỗi nhánh (lý do này được Hoàng xác nhận ngày 15/12, ghi bổ sung sau khi viết giao thức). Cổng 1 ở công cụ BA tạo sinh được khảo sát riêng bằng UTQ-01 (mục 6.1.6); hai nhánh của lượt xác nhận dùng chung đặc tả UT. Cổng 3 nhắm tới khả năng mã có lỗi, còn lượt xác nhận sinh và chạy test trên mã đúng; dạng chỉ dẫn lấy kịch bản làm chuẩn đã được khảo sát riêng trong thí nghiệm chỉ dẫn “kịch bản là chuẩn” (mục 5.2, C3), nhưng lượt xác nhận không triển khai phép kiểm ngữ nghĩa độc lập của cổng 3. Vì vậy kết luận chỉ áp dụng cho quy trình G2/G4.

### Kết quả – cải thiện quan sát được

*Bảng 6.6. Kết quả lượt xác nhận trên hai nhánh control và gates*

| Chỉ số | Control | Gates |
|---|---:|---:|
| Pass | 33/38 | 38/38 |
| KC toàn tập đột biến (mô tả) | 15/38 | 24/38 |
| KC_ngoài (chính) | 15/38 | 24/38 |
| Recall ngoài mẫu trên test chạy đạt | 82,35% (n=33) | 97,05% (n=38) |

Hiệu KC_ngoài là +23,68 điểm phần trăm (9 cặp cải thiện, 29 giữ nguyên, không suy giảm), p=0,015625, KTC 95% [+11,11; +36,84]. Mức tăng này là của cả gói G2, G4 và bước sửa, đổi lại tốn thêm khoảng 63% token sinh/sửa quan sát được (phần chi phí); không tách được phần của từng thành phần. Chỉ 7 cụm có tổng chênh khác 0 và cả 7 cụm đều chênh cùng chiều, nên p=0,015625 (= 2/128) là giá trị nhỏ nhất phép hoán dấu chính xác hai phía cho được với 7 cụm. Phép tính độc lập của thành viên phụ trách kiểm chứng khớp số chính; cận trên KTC là 36,67 khi duyệt cụm theo thứ tự khác và tái lập 36,84 khi dùng cùng thứ tự với phép tính ban đầu. Nhóm giữ KTC theo phép tính ban đầu; kết luận không đổi. KC_ngoài tăng ở cả python-docx (7/20 → 12/20) và algorand-sdk (8/18 → 12/18), chỉ mô tả theo dự án. Pass tăng từ 33/38 lên 38/38; recall ngoài mẫu (tỷ lệ diệt đột biến ngoài mẫu) trung bình trên các test chạy đạt tăng từ 82,35% (n=33) lên 97,05% (n=38), với hai tập test chạy đạt khác nhau. Kết quả phù hợp với khả năng lợi ích của quy trình không chỉ giới hạn ở mẫu đột biến dùng làm phản hồi; tuy nhiên, thông tin phản hồi cũng làm lộ một phần mã hoặc hành vi mã (xem giới hạn).

Trên thang sinh → nối → thực thi → oracle, G2 phát hiện 6 test trượt trên mã đúng và kích hoạt sửa; kiểm tĩnh ban đầu chỉ cảnh báo 2/38 test, cả hai thuộc 6 test trượt trong sandbox. G4 hướng tới thiếu kiểm tra hành vi: cảnh báo giảm từ 15/38 trước sửa xuống 2/38 trên bản test cuối, trên cùng mẫu đột biến. Đây là kết quả mô tả, không phải phép kiểm độc lập về hiệu lực cảnh báo. Tỷ lệ dương tính giả theo benchmark (FPR) trên bản test cuối là 0/24 ở nhánh qua cổng, một hệ quả của định nghĩa tập đột biến. Trong phân tích ban đầu của lượt xác nhận, FPR benchmark trước sửa G4 chưa tính được (NA). Đối chiếu hậu nghiệm, mô tả trên dữ liệu đã lưu của lượt xác nhận và đối chiếu hai lượt sinh cho FPR trước sửa G4 là 0/19 (không mâu thuẫn outcome giữa mẫu G4 và full pool trên các candidate đối chiếu); đây vẫn là hệ quả của định nghĩa benchmark, không chứng minh hiệu lực nghiệp vụ. FDR theo hợp đồng nghiệp vụ vẫn NA do thiếu nhãn.

Phân tích hậu nghiệm theo đường sửa dùng biên bản chấm (receipt) trước và sau sửa của máy chính, đối chiếu KC_ngoài cuối của từng cặp. Trong 38 cặp, 6 chỉ qua sửa G2 (4 cải thiện), 15 chỉ qua sửa G4 (5 cải thiện), không có cặp qua sửa cả hai và 17 không qua sửa (0 cải thiện). Theo dự án, python-docx có 5 cặp cải thiện, đều thuộc đường chỉ sửa G4; algorand-sdk có 4 cặp cải thiện, đều thuộc đường chỉ sửa G2. Đây là phân tích mô tả sau khi xem số, không có phép kiểm định mới và không tách được hiệu quả nhân quả của từng cổng. Các nhóm đường sửa được hình thành theo kết quả kiểm tra ban đầu, không được phân bổ ngẫu nhiên.

Phân tích mô tả hậu nghiệm trên 21 candidate thay đổi giữa bản đầu và bản cuối (nhãn do AI đề xuất, Việt duyệt qua trao đổi) ghi nhận 11 ca sửa API, 13 ca sửa fixture, 12 ca thêm assertion và 7 ca thay đổi kỳ vọng hoặc cách kiểm có nguy cơ ảnh hưởng ngữ nghĩa; các nhãn có thể chồng lấn, chỉ 2 ca mang duy nhất nhãn API. Trong 7 ca cần xem xét, 3 được đánh giá phù hợp (một ca còn điều kiện về ID fixture), 3 chưa đủ bằng chứng và 1 lệch yêu cầu: bỏ kiểm request thực thi để chỉ kiểm URL được dựng. Ca lệch vẫn có KC_ngoài cuối cao hơn control; quan sát này minh họa giới hạn của KC trong việc bảo đảm ngữ nghĩa yêu cầu, không chứng minh tác động riêng của cổng 2 hay hiệu lực của cổng 3.

*Kiểm tích hợp ngoại tuyến, mô tả.* Ngày 16/12/2026, người phát triển công cụ ở bộ phận (không thuộc nhóm nghiên cứu) chạy lại CLI v0.3 bằng Python 3.15.3 trên 38 instance của lượt xác nhận: cảnh báo G2 tĩnh ban đầu 2/38 và G4 trước bước sửa G4 (sau sửa G2 nếu có) 15/38, khớp tham chiếu theo từng ID, không có ca sai khác hay không kết luận được. Lượt chạy chỉ kiểm tĩnh và nhập biên bản chấm đã lưu, không thực thi test, chấm đột biến hay gọi model. Kết quả là bằng chứng người ngoài nhóm đã chạy thử ngoại tuyến, không phải bằng chứng hiệu quả hay triển khai thật tại bộ phận; chưa có thông tin về commit checkout, thời gian chạy hoặc nhận xét của người đánh giá về hai báo cáo mẫu.

**Kiến trúc công cụ kiểm chứng V1.0.** Để người rà soát có thể kiểm tra một bộ test mới, nhóm đóng gói phần kiểm tra của G2 và G4 thành công cụ dòng lệnh độc lập. Sơ đồ dưới đây mô tả phiên bản bàn giao. Lượt chạy ngoại tuyến vừa nêu dùng lõi v0.3. Trong V1.0, bộ nối Behave bổ sung khả năng chạy trực tiếp bộ test Python đáng tin cậy trên máy người dùng. Công cụ không tự sửa test và không cung cấp môi trường cách ly như trong thí nghiệm.

```{=latex}
\begin{figure}[htbp]
\centering
\IfFileExists{gen/architecture-vi.pdf}{%
\includegraphics[width=0.87\linewidth,height=0.72\textheight,keepaspectratio]{gen/architecture-vi.pdf}%
}{%
\includegraphics[width=0.87\linewidth,height=0.72\textheight,keepaspectratio]{../../../WS6-viet/bao_cao/figures/architecture-vi.pdf}%
}
\caption{Luồng kiểm chứng của công cụ V1.0. Đường nét đứt biểu diễn cách nhập kết quả đã lưu để rà soát ngoại tuyến.}
\end{figure}
```

Công cụ tạo bản sao cố định của mã nguồn, bộ test và danh sách đột biến. Lõi dòng lệnh kiểm tra tĩnh và chọn mẫu. Bộ nối Behave dùng hai bản sao riêng cho bước nhận diện kịch bản và bước thực thi. Nếu test trượt trên mã gốc hoặc chưa xác định được kết quả, công cụ dừng trước khi thử đột biến. Khi test đạt, công cụ chạy lại cùng các kịch bản trên từng bản mã đã cài đột biến. Nếu có kết quả chưa xác định, G4 chưa thể kết luận. Khi có đủ kết quả, G4 cảnh báo nếu tỷ lệ đột biến còn sống vượt ngưỡng cấu hình.

Ở chế độ ngoại tuyến, công cụ đối chiếu thông tin đầu vào, mẫu và chính sách với biên bản được nhập. Cả hai cách đều xuất báo cáo cho người rà soát và bản tóm tắt cho chương trình xử lý. Người rà soát vẫn cần kiểm tra chất lượng đặc tả ở G1 và căn cứ của các kết quả mong đợi ở G3.

### Chi phí và giới hạn

Tổng số token sinh/sửa quan sát được là 5.539.572 ở nhánh đối chứng và 9.026.788 ở nhánh qua cổng (cao hơn khoảng 63%); còn một phiên mô hình ở nhánh qua cổng thiếu số token. Chi phí BA dùng chung là 4.170.233 token quan sát được, không tính hai lần; hai dòng lỗi ghi 0 token không chứng minh các lượt gọi đó không tiêu token. Thời gian chấm toàn tập lần lượt là 3.664,65 s và 4.754,50 s; nhánh qua cổng có thêm 6.814,42 s chạy cổng theo biên bản chấm. Đây là tổng thời lượng các lượt chạy, không phải thời gian thực tế từ đầu đến cuối thí nghiệm.

Một đối chiếu mô tả sau khi xem số của Hoàng lấy hai lượt sinh độc lập có sẵn (control và lượt đầu của gates trước sửa, cùng task A+ và đặc tả UT). Chọn theo Pass trên mã đúng (nếu cả hai cùng đạt hoặc cùng trượt thì giữ control) cho KC_ngoài 15/38; kể cả chọn theo KC_ngoài tốt nhất trong hai bản, một cận trên sử dụng thông tin đột biến, vẫn là 15/38 so với 24/38 của gates cuối. Hai lượt sinh tiêu 11.431.513 token quan sát được so với 9.026.788 của gates; còn thiếu số token của một phiên gates như đã nêu. Kết quả này gợi ý thêm một lần sinh đơn thuần không giải thích được mức cải thiện trên mẫu đang xét, nhưng không phải đối chứng cùng ngân sách được thiết kế trước, không đánh giá ba lần sinh trở lên và không tách được tác dụng từng cổng.

### Trả lời phần RQ4 về bộ kiểm chứng

Có bằng chứng cải thiện KC_ngoài với quy trình G2/G4 kèm sửa và phản hồi trên mẫu xác nhận; Pass và recall quan sát cũng cải thiện, đổi lại số token sinh/sửa quan sát cao hơn khoảng 63% và có thêm chi phí chạy cổng. Hai nhánh đều có đặc tả UT; do không có nhánh qua cổng nhưng thiếu UT nên chưa tách được giá trị riêng của đặc tả. G2 không trực tiếp cung cấp toàn bộ mã nguồn như nhánh B của E1, nhưng việc chạy test trên mã đúng trong sandbox và trả nhật ký lỗi cho agent là một kênh lộ thông tin về hành vi mã. Điều này phù hợp với C1 về vai trò của khả năng chạy thử test, bên cạnh kênh lộ một phần mã qua bản sai khác đột biến (diff) của G4. Phân bố đường sửa nêu trên không chứng minh cơ chế riêng của từng cổng. Nhánh đối chứng chỉ sinh một lần còn nhánh qua cổng có tối đa hai lượt sửa và tiêu nhiều token hơn; giao thức của lượt xác nhận không có đối chứng cùng ngân sách để tách tác dụng của số lần thử khỏi thông tin phản hồi. Kết quả giới hạn ở một mô hình và hai dự án, chưa chứng minh hiệu quả trên module doanh nghiệp. Khả năng áp dụng mới có ý kiến ban đầu của một người phát triển công cụ ở bộ phận (mục 6.4).

Nguồn số liệu, biên bản đối chiếu, các phép tính và nhật ký chạy thử ngoại tuyến: xem phần lượt xác nhận trong phụ lục dữ liệu và mã nguồn.
