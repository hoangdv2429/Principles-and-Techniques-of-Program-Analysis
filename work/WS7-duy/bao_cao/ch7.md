# Chương 7. Thảo luận và các mối đe doạ tính hợp lệ

Người viết: Lê Hoàng Duy · Ngày: 14/12/2026 · Trạng thái: **nháp, Duy đã duyệt 14/12** (AI soạn từ tài liệu trong repo). Đánh số mục là tạm.

> **Ghi chú khi ghép (xoá khi ghép):** số ở 7.1 lấy từ `dong_gop.md` (sinh bởi `dong_gop_so.py`) và `bg09/kiem_chung.txt`. Số của người khác không chép lại: chỉ trỏ sang chương hoặc file chứa số đó (quy tắc 10, rà soát 14/12).

## 7.1. Các kết quả nói gì khi đặt cạnh nhau

**Test hỏng chủ yếu ở khâu nối, không ở oracle (RQ1).** Nhãn của benchmark ghi cả 73/73 lượt trượt là `assertion_failure`. Đọc từng ca thì 72/73 hỏng ở khâu gọi API hoặc framework; chỉ 1 ca sai giá trị kỳ vọng (phạm vi E1 hai lượt và A+, *mô tả*). Ở 72 ca đó, bước trượt là bước gọi API, nên phép kiểm của bước đó chưa được chạy. Dữ liệu vì vậy không cho biết oracle mạnh hay yếu; nó chỉ cho thấy lỗi nối che mất phần kiểm.

**Thấy code giúp chủ yếu qua việc chạy được test (RQ2, C1).** Cho agent thấy code làm Pass tăng rõ ở cả hai lượt E1 (158 → 173 và 159 → 171 trên 180, McNemar p < 0,001), còn KC tăng ít hơn: từng lượt chưa đạt p < 0,05 (p = 0,096 và 0,064). Khi gộp hai lượt, KC tăng 4,7 điểm, KTC 95% [+0,6; +9,0]; đây là phân tích phụ, không định trước. Ô B-norun cho thấy lợi ích đến từ việc chạy được test: cùng thấy code nhưng không chạy được test thì Pass bằng mức che code (1 lượt, chỉ python-docx, sơ bộ).

**Chỉ dẫn "kịch bản là chuẩn" tăng bắt lỗi, kèm cái giá (RQ2, C3).** Trên code có lỗi cài, E2p bắt lỗi ở 280/320 cặp so với 245/320 của E2o (+10,9 điểm, KTC [+5,4; +16,6], *theo giao thức*). Cái giá là trượt trên code đúng tăng từ 20/320 lên 25/320. Chép lỗi bằng 0 ở cả hai nhánh, nhưng nhãn chép lỗi do AI đề xuất và chỉ một người duyệt.

**Pass chưa đủ để tin test bắt lỗi (RQ3).** Trong các test E1 đã đạt, khoảng một nửa đạt KC (P(KC | pass) 54–58% ở E1, `rq3_so.py`, chương 5.3). Khoảng cách Pass–KC là lý do nhóm thêm cổng 4.

**Với đặc tả UT, chưa phát hiện khác biệt vượt mức dao động; quy trình kiểm và sửa sau sinh thì cải thiện KC_ngoài (RQ4, C4).** Trên 45 instance, chưa phát hiện A+ khác A nhiều hơn mức hai lượt cùng nhánh tự khác nhau (*sau khi xem số*). Cỡ mẫu này chỉ phát hiện được khác biệt từ khoảng 13 điểm trở lên (`aplus_vs_noise.md`), nên đây không phải bằng chứng đặc tả UT không giúp. Ở lượt xác nhận BG-09 trên 38 cặp chưa dùng, quy trình cổng 2 + cổng 4 + sửa có giới hạn nâng KC_ngoài từ 15/38 lên 24/38 (+9/38). Không cặp nào kém đi. p = 0,0156 (hoán dấu theo cụm, chính xác), KTC 95% [+11,1; +36,8] điểm (*theo giao thức*; số của Việt, Duy đối chiếu độc lập và khớp). Hiệu này là của **cả quy trình**, không tách được phần của từng cổng. Nó đi kèm chi phí token của nhánh gates cao hơn control (nguồn: `ket_qua.md` mục 4; Duy không kiểm độc lập phần chi phí).

Đọc chung: phần lớn thất bại nằm ở khâu nối, và trong dữ liệu này khoảng cách Pass–KC thu hẹp khi có vòng phản hồi chạy test trên code thật và trên mutant. BG-09 so hai nhánh **đều dùng A+**, nên nó chỉ cho biết quy trình G2/G4 kèm sửa cải thiện KC_ngoài so với A+ sinh một lần; nhóm không có phép so trực tiếp giữa "kiểm và sửa sau sinh" với "đặc tả chi tiết hơn". Vì vậy đề xuất bộ kiểm chứng dựa trên kết quả BG-09, không dựa trên một phép so với việc sửa đặc tả.

## 7.2. Bài học: nhóm tự sửa kết luận RQ1 của lần báo cáo 1

Ở báo cáo tiến độ lần 1, nhóm đọc nhãn `outcome` của benchmark và kết luận test của agent "khó ở oracle", vì mọi lượt trượt đều mang nhãn `assertion_failure`. Ở lần 2, đọc từng ca thì thấy gần như mọi lượt trượt hỏng ở chỗ nối test vào framework hoặc API. Riêng python-docx, 98/105 lượt trượt là một kiểu lỗi nối `context.table` của behave. Kết luận RQ1 được sửa thành "hỏng ở khâu nối" (`work/WS1-hoang/m2/dan_y_m2.md`, mục 4 và 10; con số chính thức 72/73 chốt ở BG-05).

Bài học có ba ý:

1. **Nhãn của benchmark là một cách nhìn, không phải sự thật.** `assertion_failure` chỉ nói chỗ test dừng, không nói vì sao. Một benchmark tốt về chấm điểm vẫn có thể cho nhãn sai về nguyên nhân.
2. **Số đếm cần được đọc ca.** Đếm nhãn cho ra con số nhưng không cho ra lý do. Nhóm vì vậy ghép số với đọc từng ca (tam giác hoá, mục 3.2), và mọi nhãn do AI đề xuất đều có người duyệt.
3. **Kết luận sai được sửa công khai, không xoá.** Tài liệu lần 1 giữ nguyên, kết luận mới ghi nguồn và người duyệt. Cùng cách làm này áp dụng cho các đính chính khác (ví dụ BG-18: 6/45 instance bị chặn hạn mức, không phải 4 như dòng 21/11 của `DECISIONS.md`).

## 7.3. Ý nghĩa cho bộ phận

Kết quả là đánh giá công cụ BA tạo sinh đang được bộ phận phát triển trên benchmark công khai, không phải kết quả triển khai tại doanh nghiệp. Với giới hạn đó, kết quả gợi ý ba điều:

- Khâu kiểm và sửa sau sinh (cổng 2: kiểm tĩnh và chạy thử trên code đúng; cổng 4: chấm mutation có chọn lọc) cải thiện KC_ngoài so với A+ sinh một lần (BG-09, *theo giao thức*). Nhóm không so khâu này với việc làm đặc tả UT chi tiết hơn, nên không xếp hạng hai hướng.
- Pass không đủ làm tiêu chí nghiệm thu test do agent sinh. Cần ít nhất một phép đo khả năng bắt lỗi, như mutation trên mẫu nhỏ.
- Bộ kiểm chứng tốn thêm token và thời gian chấm. Bộ phận cần cân chi phí này với giá trị của lỗi bắt thêm. Đánh giá của người phát triển công cụ (BG-10) là ý kiến của một người, không đại diện cho cả bộ phận.

## 7.4. Các mối đe doạ tính hợp lệ

### Hợp lệ cấu trúc (construct)

- **KC phụ thuộc test của lập trình viên.** KC chỉ tính mutant mà test gốc diệt được, nên test bắt được lỗi mà test gốc bỏ sót thì không được tính thêm.
- **Mutant không phải lỗi thật.** Mutant do công cụ sinh tự động; tỷ lệ diệt mutant không đồng nghĩa với tỷ lệ bắt lỗi thật.
- **Báo động giả và chép lỗi là đại lượng gián tiếp.** "Trượt trên code đúng" được dùng như báo động giả. Nhãn chép lỗi và nhãn nguyên nhân trượt do AI đề xuất; ở y1-mo-rong chỉ một người duyệt.
- **Mã hoá ca UT:** đồng thuận giữa người mã hoá chỉ ở mức vừa phải trước khi thống nhất, và phần mẫu vừa thấp hơn phần pilot (số và KTC ở mục 6.1.4, chương 6).

### Hợp lệ nội tại (internal)

- **A và A+ khác máy, tài khoản và ngày chạy.** Một phần chênh lệch có thể đến từ môi trường. A+ lượt 2 có 6/45 instance bị chặn hạn mức rồi sinh lại.
- **Phân tích sau khi xem số.** Các phép so A+ với mức dao động, quan sát cổng 1, cổng 2, cổng 4 và sửa `context.table` trên dữ liệu cũ đều chọn sau khi thấy kết quả. Chúng chỉ là trần lợi ích hoặc gợi ý, không phải hiệu quả. Cổng 1 là ước lượng lạc quan vì 7 instance được chọn sau khi thấy A+ kém ở đó (`work/WS1-hoang/quan_sat/cong1.md`).
- **BG-09:**
  - **Chênh lệch ngân sách sinh và thiếu đối chứng cùng ngân sách.** Nhánh gates có tối đa hai phiên sửa bổ sung và tiêu thụ tổng token quan sát cao hơn khoảng 63% so với control (còn một phiên lỗi thiếu ghi nhận token; chi tiết ở mục 6.2). Thí nghiệm không có nhánh đối chứng cùng ngân sách định trước (ví dụ control sinh hai lần rồi chọn bản đạt), nên chưa tách được phần lợi ích thuần tuý của việc tăng số lần thử/ngân sách khỏi lợi ích của phản hồi cổng. Một phân tích bổ sung *sau khi xem số* (`work/WS1-hoang/bg09-best2/`, #102, không kiểm định) so sánh bộ cổng với phương án sinh một lần hai lượt độc lập (gồm `control` và lượt sinh đầu của `gates`) rồi chọn bản tốt nhất: kể cả khi biết hết mutant, hai lần sinh vẫn chỉ đạt KC_ngoài 15/38 (tốn 11,4 triệu token quan sát) so với 24/38 của `gates` (9,0 triệu token); tuy nhiên phép so này là hậu nghiệm, chỉ xét hai lượt sinh và không thay thế đối chứng cùng ngân sách viết trước.
  - **Kênh lộ hành vi mã nguồn qua cổng 2 và cổng 4.** Không chỉ phiên sửa theo cổng 4 được xem diff của mutant trong mẫu S_i, mà cổng 2 cũng chạy test trên mã nguồn đúng trong sandbox và trả lỗi về cho agent. Do đó cổng 2 là một kênh lộ hành vi mã nguồn (gần với cơ chế chạy test ở nhánh B của E1), không chỉ riêng diff mutant. Chỉ số chính chỉ tính mutant ngoài S_i, nhưng cả hai kênh lộ thông tin này vẫn là mối đe doạ đối với tính hợp lệ nội tại.
  - Hiệu đo được là của cả quy trình cổng 2 + cổng 4 + sửa + phản hồi, không tách được cho từng cổng. BG-09 chỉ chạy cặp cổng 2 và 4 chủ yếu do giới hạn hạn mức tài khoản và lịch nộp (lý do ghi lại sau khi chạy, không có trong giao thức viết trước); cổng 3 đã được khảo sát dạng prompt ở y1-mo-rong (mục 5.2), còn cổng 1 được đo riêng bằng luật gợi ý UTQ-01 (mục 6.1.6).
  - Hai instance bị loại đối xứng vì công cụ BA không xong trong trần lượt gọi. Quyết định này có trước phân tích cuối.
  - Mẫu chưa dùng theo instance, không theo feature hay repo: source và feature của các instance này có thể đã xuất hiện trong thí nghiệm cũ.
- **E2 so với E2ctrl** khác máy, tài khoản và ngày sinh. y1-mo-rong sửa điểm này: hai nhánh của mỗi lô sinh trên cùng máy, xen nhau theo thời gian (`y1-mo-rong/giao_thuc.md`; đợt `m2` chia máy theo trọn lô, `DECISIONS.md` 30/11).

### Hợp lệ ngoại tại (external)

- **Chỉ một model.** Các kết luận C1 và C3 mới được kiểm trên một model (gpt-6.1-sol, qua Codex 0.161.0). Một lượt với model khác (BG-22) là hướng phát triển, chưa chạy trước khi nộp (Hoàng quyết 13/12).
- **Hai project của Req2Test-Bench** (một Python, một Java SDK) và 2 repo DevBench. Không suy rộng sang ngôn ngữ, framework hay loại hệ thống khác.
- **Đầu vào là Gherkin.** Yêu cầu thật ở bộ phận là tài liệu văn xuôi (RF, DD) thuộc NDA, không dùng được. DevBench với PRD chỉ là bước đầu theo hướng này.
- **Tầng bộ phận và vai trò kép của người đánh giá.** Phần đánh giá tại bộ phận chỉ có một người đánh giá trên kết quả benchmark công khai, không có pilot trên module thật. Ngoài cỡ mẫu nhỏ, nguồn thông tin tầng bộ phận đến từ các cá nhân có lợi ích gắn trực tiếp với công cụ và đề tài: P1 vừa là người phát triển chính của công cụ BA tạo sinh vừa là người đánh giá duy nhất ở BG-10; trong nhóm nghiên cứu, cùng một thành viên (nguồn `[H]`) vừa phỏng vấn, vừa cung cấp trả lời bổ sung cho các câu hỏi hiện trạng, vừa xây dựng luật gợi ý UTQ-01. Vì vậy, kết quả tầng bộ phận chỉ có giá trị như ý kiến chuyên gia tham khảo, không phải xác nhận độc lập về hiệu quả triển khai tại doanh nghiệp.

### Hợp lệ kết luận (conclusion)

- **Cỡ mẫu nhỏ.** E1 có 180 instance và KC tăng ít, nên từng lượt chưa đủ lực. A+ có 45 instance. BG-09 có 38 cặp trong 13 cụm feature, trong đó chỉ 7 cụm có chênh lệch khác 0, nên p chính xác nhỏ nhất đạt được là 2/128.
- **Phép gộp hai lượt E1** là phân tích phụ, không định trước; không dùng nó để nói "KC tăng có ý nghĩa".
- **Model không tất định.** Một lượt sinh là một mẫu. Nhóm đo mức dao động bằng lượt lặp (mục 4.6), nhưng chỉ có hai lượt cho mỗi nhánh.
- **Seed và thứ tự tính.** KTC bootstrap phụ thuộc chi tiết cài đặt ở chữ số thập phân thứ ba; hai script độc lập cho BG-09 lệch 0,0017 ở cận trên do thứ tự duyệt cụm, không đổi kết luận (`work/WS7-duy/bg09/doi_chieu.md`).

## Phần dùng AI

Claude Code (Opus 5.5) soạn nháp chương này trên máy Duy, từ `dong_gop.md`, `EXPERIMENTS.md`, `BAN_GIAO.md` (BG-11, mục 6), `DECISIONS.md`, `ket_qua.md` của BG-09, biên bản đối chiếu và dàn ý M2. Duy cần duyệt từng câu, nhất là 7.2 (câu chữ về kết luận lần 1 phải khớp slide lần 1) và 7.3 (ý nghĩa cho bộ phận: tránh viết quá mức bằng chứng).
