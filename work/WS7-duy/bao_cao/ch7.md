# Chương 7. Thảo luận và các mối đe doạ tính hợp lệ

Người viết: Lê Hoàng Duy · Ngày: 14/12/2026; 23/12/2026 sửa 7.1 và 7.2 theo góp ý lần 3 của thầy (số ca tới phép kiểm, phạm vi của 98/105); cùng ngày, theo mục 4 của góp ý: chi phí token và p nhỏ nhất cạnh số RQ4 ở 7.1, gọi phiếu của bộ phận là ý kiến ban đầu ở 7.3 và 7.4 (AI soạn, chờ Duy đọc lại) · Trạng thái: **nháp, Duy đã duyệt 14/12** (AI soạn từ tài liệu trong repo). Đánh số mục là tạm.

> **Ghi chú khi ghép (xoá khi ghép):** số ở 7.1 lấy từ `dong_gop.md` (sinh bởi `dong_gop_so.py`) và `bg09/kiem_chung.txt`. Số của người khác không chép lại: chỉ trỏ sang chương hoặc file chứa số đó (quy tắc 10, rà soát 14/12).

## 7.1. Các kết quả nói gì khi đặt cạnh nhau

**Test hỏng chủ yếu ở khâu nối, không ở oracle (RQ1).** Nhãn của benchmark ghi cả 73/73 lượt trượt là `assertion_failure`. Đọc từng ca thì 72/73 hỏng ở khâu gọi API hoặc framework; chỉ 1 ca sai giá trị kỳ vọng (phạm vi E1 hai lượt và A+, *mô tả*). Phần lớn các ca đó chưa tới phép kiểm: 54/72 ca dừng trước khi phép so của bước trượt được chạy; 18 ca đã tới phép kiểm nhưng vẫn hỏng do lỗi nối hoặc gọi trước (mục 5.1.4). Dữ liệu vì vậy không cho biết oracle mạnh hay yếu; nó chỉ cho thấy lỗi nối che mất phần kiểm.

**Thấy code và chạy được test làm test đạt nhiều hơn (RQ2, C1).** Cho agent thấy code và chạy được test làm Pass tăng rõ ở cả hai lượt E1 (158 → 173 và 159 → 171 trên 180, McNemar p < 0,001), còn KC tăng ít hơn: từng lượt chưa đạt p < 0,05 (p = 0,096 và 0,064). Khi gộp hai lượt, KC tăng 4,7 điểm, KTC 95% [+0,6; +9,0]; đây là phân tích phụ, không định trước. Nhánh thấy code nhưng không được chạy test gợi ý việc chạy test giải thích một phần mức tăng, chưa tách được hai yếu tố: cùng thấy code nhưng không chạy được test thì Pass bằng mức che code (1 lượt, chỉ python-docx, sơ bộ).

**Chỉ dẫn "kịch bản là chuẩn" tăng bắt lỗi, kèm cái giá (RQ2, C3).** Trên code có lỗi cài, E2p bắt lỗi ở 280/320 cặp so với 245/320 của E2o (+10,9 điểm, KTC [+5,4; +16,6], *theo giao thức*). Cái giá là trượt trên code đúng tăng từ 20/320 lên 25/320. Chép lỗi bằng 0 ở cả hai nhánh, nhưng nhãn chép lỗi do AI đề xuất và chỉ một người duyệt.

**Pass chưa đủ để tin test bắt lỗi (RQ3).** Trong các test E1 đã đạt, khoảng một nửa đạt KC (P(KC | pass) 54–58% ở E1, mục 5.3). Khoảng cách Pass–KC là lý do nhóm thêm cổng 4.

**Với đặc tả UT, chưa phát hiện khác biệt vượt mức dao động; quy trình kiểm và sửa sau sinh thì cải thiện KC_ngoài (RQ4, C4).** Trên 45 instance, chưa phát hiện A+ khác A nhiều hơn mức hai lượt cùng nhánh tự khác nhau (*sau khi xem số*). Với cỡ mẫu này, trong trường hợp thuận lợi nhất cũng cần chênh khoảng 13 điểm mới đạt p < 0,05, nên đây không phải bằng chứng đặc tả UT không giúp. Ở lượt xác nhận trên 38 cặp chưa dùng, quy trình cổng 2 + cổng 4 + sửa có giới hạn nâng KC_ngoài từ 15/38 lên 24/38 (+9/38). Không cặp nào kém đi. p = 0,0156 (hoán dấu theo cụm, chính xác), KTC 95% [+11,1; +36,8] điểm (*theo giao thức*, đã được hai thành viên tính độc lập và đối chiếu khớp); chỉ bảy cụm có chênh khác 0, và 0,0156 là giá trị nhỏ nhất phép hoán dấu cho được với số cụm đó. Hiệu này là của **cả gói** cổng 2, cổng 4 và bước sửa, không tách được phần của từng cổng, và tốn thêm khoảng 63% token sinh và sửa quan sát được (mục 6.2; nhóm không tính lại độc lập phần chi phí bằng script thứ hai).

Đọc chung: phần lớn thất bại nằm ở khâu nối, và trong dữ liệu này khoảng cách Pass–KC thu hẹp khi có vòng phản hồi chạy test trên code thật và trên mutant. Lượt xác nhận so hai nhánh **đều dùng A+**, nên nó chỉ cho biết quy trình cổng 2 và cổng 4 kèm sửa cải thiện KC_ngoài so với A+ sinh một lần; nhóm không có phép so trực tiếp giữa "kiểm và sửa sau sinh" với "đặc tả chi tiết hơn". Vì vậy đề xuất bộ kiểm chứng dựa trên kết quả lượt xác nhận, không dựa trên một phép so với việc sửa đặc tả.

## 7.2. Bài học: nhóm tự sửa kết luận RQ1 của lần báo cáo 1

Ở báo cáo tiến độ lần 1, nhóm đọc nhãn `outcome` của benchmark và kết luận test của agent "khó ở oracle", vì mọi lượt trượt đều mang nhãn `assertion_failure`. Ở lần 2, đọc từng ca thì thấy gần như mọi lượt trượt hỏng ở chỗ nối test vào framework hoặc API. Trên một tập rộng hơn 73 ca chính thức, gồm 1085 lượt chạy python-docx của mọi thí nghiệm, 105 lượt trượt nằm ở bốn nhóm thí nghiệm: E1 hai lượt; A+ (thử nghiệm sơ bộ và hai lượt trên 45 instance); thí nghiệm nhánh không chạy test, gộp với lượt thử đầu của chỉ dẫn "kịch bản là chuẩn"; thí nghiệm chỉ dẫn "kịch bản là chuẩn". Trong đó 98/105 lượt trượt là một kiểu lỗi nối `context.table` của behave (*sau khi xem số*, chỉ đếm). Kết luận RQ1 được đính chính công khai thành "hỏng ở khâu nối", với con số chính thức 72/73 lượt trượt.

Bài học có ba ý:

1. **Nhãn của benchmark là một cách nhìn, không phải sự thật.** `assertion_failure` chỉ nói chỗ test dừng, không nói vì sao. Một benchmark tốt về chấm điểm vẫn có thể cho nhãn sai về nguyên nhân.
2. **Số đếm cần được đọc ca.** Đếm nhãn cho ra con số nhưng không cho ra lý do. Nhóm vì vậy ghép số với đọc từng ca (tam giác hoá, mục 3.2), và mọi nhãn do AI đề xuất đều có người duyệt.
3. **Kết luận sai được sửa công khai, không xoá.** Tài liệu lần 1 giữ nguyên, kết luận mới ghi nguồn và người duyệt. Cùng cách làm này áp dụng cho các đính chính khác (ví dụ đính chính số ca bị chặn hạn mức ở A+ lượt 2 là 6/45 instance thay vì 4 như ghi nhận sơ bộ ban đầu).

## 7.3. Ý nghĩa cho bộ phận

Kết quả là đánh giá công cụ BA tạo sinh đang được bộ phận phát triển trên benchmark công khai, không phải kết quả triển khai tại doanh nghiệp. Với giới hạn đó, kết quả gợi ý ba điều:

- Khâu kiểm và sửa sau sinh (cổng 2: kiểm tĩnh và chạy thử trên code đúng; cổng 4: chấm mutation có chọn lọc) cải thiện KC_ngoài so với A+ sinh một lần (lượt xác nhận, *theo giao thức*). Nhóm không so khâu này với việc làm đặc tả UT chi tiết hơn, nên không xếp hạng hai hướng.
- Pass không đủ làm tiêu chí nghiệm thu test do agent sinh. Cần ít nhất một phép đo khả năng bắt lỗi, như mutation trên mẫu nhỏ.
- Bộ kiểm chứng tốn thêm token và thời gian chấm. Bộ phận cần cân chi phí này với giá trị của lỗi bắt thêm. Phiếu của bộ phận chỉ là ý kiến ban đầu của một người, cũng là người phát triển công cụ, không đại diện cho cả bộ phận.

## 7.4. Các mối đe doạ tính hợp lệ

### Hợp lệ cấu trúc (construct)

- **KC phụ thuộc test của lập trình viên.** KC chỉ tính mutant mà test gốc diệt được, nên test bắt được lỗi mà test gốc bỏ sót thì không được tính thêm.
- **Mutant không phải lỗi thật.** Mutant do công cụ sinh tự động; tỷ lệ diệt mutant không đồng nghĩa với tỷ lệ bắt lỗi thật.
- **Báo động giả và chép lỗi là đại lượng gián tiếp.** "Trượt trên code đúng" được dùng như báo động giả. Nhãn chép lỗi và nhãn nguyên nhân trượt do AI đề xuất; ở thí nghiệm chỉ dẫn "kịch bản là chuẩn" chỉ một người duyệt.
- **Mã hoá ca UT:** đồng thuận giữa người mã hoá chỉ ở mức vừa phải trước khi thống nhất, và phần mẫu vừa thấp hơn phần pilot (số và KTC ở mục 6.1.4, chương 6).

### Hợp lệ nội tại (internal)

- **A và A+ khác máy, tài khoản và ngày chạy.** Một phần chênh lệch có thể đến từ môi trường. A+ lượt 2 có 6/45 instance bị chặn hạn mức rồi sinh lại.
- **Phân tích sau khi xem số.** Các phép so A+ với mức dao động, quan sát cổng 1, cổng 2, cổng 4 và sửa `context.table` trên dữ liệu cũ đều chọn sau khi thấy kết quả. Chúng chỉ là trần lợi ích hoặc gợi ý, không phải hiệu quả. Cổng 1 là ước lượng lạc quan vì 7 instance được chọn sau khi thấy A+ kém ở đó.
- **Lượt xác nhận (cổng 2 và cổng 4):**
  - **Chênh lệch ngân sách sinh và thiếu đối chứng cùng ngân sách.** Nhánh gates có tối đa hai phiên sửa bổ sung và tiêu thụ tổng token quan sát cao hơn khoảng 63% so với control (còn một phiên lỗi thiếu ghi nhận token; chi tiết ở mục 6.2). Thí nghiệm không có nhánh đối chứng cùng ngân sách định trước (ví dụ control sinh hai lần rồi chọn bản đạt), nên chưa tách được phần lợi ích thuần tuý của việc tăng số lần thử/ngân sách khỏi lợi ích của phản hồi cổng. Một phân tích bổ sung *sau khi xem số* (không kiểm định) so sánh bộ cổng với phương án sinh một lần hai lượt độc lập (gồm `control` và lượt sinh đầu của `gates`) rồi chọn bản tốt nhất: kể cả khi biết hết mutant, hai lần sinh vẫn chỉ đạt KC_ngoài 15/38 (tốn 11,4 triệu token quan sát) so với 24/38 của `gates` (9,0 triệu token); tuy nhiên phép so này là hậu nghiệm, chỉ xét hai lượt sinh và không thay thế đối chứng cùng ngân sách viết trước.
  - **Kênh lộ hành vi mã nguồn qua cổng 2 và cổng 4.** Không chỉ phiên sửa theo cổng 4 được xem diff của mutant trong mẫu S_i, mà cổng 2 cũng chạy test trên mã nguồn đúng trong sandbox và trả lỗi về cho agent. Do đó cổng 2 là một kênh lộ hành vi mã nguồn (gần với cơ chế chạy test ở nhánh B của E1), không chỉ riêng diff mutant. Chỉ số chính chỉ tính mutant ngoài S_i, nhưng cả hai kênh lộ thông tin này vẫn là mối đe doạ đối với tính hợp lệ nội tại.
  - Hiệu đo được là của cả quy trình cổng 2 + cổng 4 + sửa + phản hồi, không tách được cho từng cổng. Lượt xác nhận chỉ chạy cặp cổng 2 và 4 chủ yếu do giới hạn hạn mức tài khoản và lịch nộp (lý do ghi lại sau khi chạy, không có trong giao thức viết trước); cổng 3 đã được khảo sát dạng prompt ở thí nghiệm chỉ dẫn "kịch bản là chuẩn" (mục 5.2), còn cổng 1 được đo riêng bằng luật gợi ý UTQ-01 (mục 6.1.6).
  - Hai instance bị loại đối xứng vì công cụ BA không xong trong trần lượt gọi. Quyết định này có trước phân tích cuối.
  - Mẫu chưa dùng theo instance, không theo feature hay repo: source và feature của các instance này có thể đã xuất hiện trong thí nghiệm cũ.
- **E2 so với nhánh đối chứng** khác máy, tài khoản và ngày sinh. Thí nghiệm chỉ dẫn "kịch bản là chuẩn" sửa điểm này: hai nhánh của mỗi lô sinh trên cùng máy, xen nhau theo thời gian (riêng đợt hai chia máy theo trọn lô).

### Hợp lệ ngoại tại (external)

- **Chỉ một model.** Các kết luận C1 và C3 mới được kiểm trên một model (gpt-6.1-sol, qua Codex 0.161.0). Một lượt thử trên mô hình khác là hướng phát triển, chưa chạy trước khi nộp.
- **Hai project của Req2Test-Bench** (một Python, một Java SDK) và 2 repo DevBench. Không suy rộng sang ngôn ngữ, framework hay loại hệ thống khác.
- **Đầu vào là Gherkin.** Yêu cầu thật ở bộ phận là tài liệu văn xuôi (RF, DD) thuộc NDA, không dùng được. DevBench với PRD chỉ là bước đầu theo hướng này.
- **Tầng bộ phận và vai trò kép của người đánh giá.** Phần đánh giá tại bộ phận chỉ có một người đánh giá trên kết quả benchmark công khai; nhóm không làm thí nghiệm trên dự án của công ty vì thoả thuận bảo mật. Ngoài cỡ mẫu nhỏ, nguồn thông tin tầng bộ phận đến từ các cá nhân có lợi ích gắn trực tiếp với công cụ và đề tài: P1 vừa là người phát triển chính của công cụ BA tạo sinh vừa là người đánh giá duy nhất ở đợt đánh giá của bộ phận; trong nhóm nghiên cứu, cùng một thành viên vừa phỏng vấn, vừa cung cấp trả lời bổ sung cho các câu hỏi hiện trạng, vừa xây dựng luật gợi ý UTQ-01. Vì vậy, kết quả phiếu ở tầng bộ phận chỉ là ý kiến ban đầu, không phải xác nhận độc lập về hiệu quả triển khai tại doanh nghiệp.

### Hợp lệ kết luận (conclusion)

- **Cỡ mẫu nhỏ.** E1 có 180 instance và KC tăng ít, nên từng lượt chưa đủ lực. A+ có 45 instance. Lượt xác nhận có 38 cặp trong 13 cụm feature, trong đó chỉ 7 cụm có chênh lệch khác 0, nên p chính xác nhỏ nhất đạt được là 2/128.
- **Phép gộp hai lượt E1** là phân tích phụ, không định trước; không dùng nó để nói "KC tăng có ý nghĩa".
- **Model không tất định.** Một lượt sinh là một mẫu. Nhóm đo mức dao động bằng lượt lặp (mục 4.6), nhưng chỉ có hai lượt cho mỗi nhánh.
- **Seed và thứ tự tính.** KTC bootstrap phụ thuộc chi tiết cài đặt ở chữ số thập phân thứ ba; hai script độc lập cho lượt xác nhận lệch 0,0017 ở cận trên do thứ tự duyệt cụm, không đổi kết luận.

## Phần dùng AI

Claude Code (Opus 5.5) soạn nháp chương này trên máy Duy từ tài liệu kết quả của nhóm; trợ lý AI hỗ trợ thay mã nội bộ và tách đường dẫn tệp sang `phu_luc_nguon_ws7.md` ngày 17/12. Duy duyệt từng câu và chịu trách nhiệm bản cuối.
