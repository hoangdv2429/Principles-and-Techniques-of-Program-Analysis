# Chương 8. Kết luận

> **Nháp 13/12/2026.** RQ1–RQ3 và phần A+ của RQ4 dùng số đã có trên `main`. Phần lượt xác nhận bộ kiểm chứng (BG-09) và đánh giá của người dùng bộ phận (BG-10) để trống, điền sau khi `work/WS6-viet/xac_nhan/ket_qua.md` có số chính và biên bản đối chiếu của Duy. Mọi số trong chương này do `ch8_so.py` sinh (bảng ở `ch8_so.md`).

Đề tài hỏi một câu thực tế: agent LLM chuyển yêu cầu và đặc tả UT thành test chạy được thì test đó có bắt được lỗi không, và công ty cần gì để tin nó. Mỗi câu trả lời dưới đây ghi loại bằng chứng: *theo giao thức* (phép phân tích ghi trước khi có số), *mô tả*, hay *sau khi xem số*.

## 8.1. Trả lời bốn câu hỏi nghiên cứu

### RQ1. Test hỏng ở khâu nào?

**Hỏng chủ yếu ở khâu nối với API và framework, không ở oracle.** Trong 73 lượt trượt (E1 hai lượt cả hai nhánh: 59; A+ pilot và mẫu vừa: 14), nhãn của benchmark ghi cả 73 là `assertion_failure`. Đọc từng lượt thì 72/73 hỏng vì gọi sai API hoặc framework; chỉ 1 lượt sai giá trị kỳ vọng.

- Loại bằng chứng: *mô tả*. Nhãn nguyên nhân do AI đề xuất, Hiền duyệt từng nhãn, Thuỳ Anh rà soát lại (BG-05).
- Hàm ý: nhãn `outcome` của benchmark che khâu thất bại thật. Kết luận ban đầu của nhóm ("khó ở oracle") đã phải sửa vì dựa vào nhãn này (chương 7).

### RQ2. Thấy code và chỉ dẫn "kịch bản là chuẩn" thay đổi gì?

**Thấy code làm test chạy được nhiều hơn; lợi ích đến từ việc agent được chạy test. Mức tăng KillComplete nhỏ hơn và chưa chắc chắn.**

- E1, 180 instance: Pass tăng ở cả hai lượt, 158/180 → 173/180 và 159/180 → 171/180 (không instance nào chỉ A đạt; McNemar p < 0,001 cả hai lượt; *theo giao thức*). Gộp hai lượt, Pass 88,1% → 95,6%, +7,5 điểm, KTC 95% [+3,5; +12,3].
- KC tăng ít hơn: 86/180 → 94/180 (p = 0,096) và 90/180 → 99/180 (p = 0,064); **từng lượt riêng chưa đạt p < 0,05**. Gộp hai lượt, KC tăng +4,7 điểm, KTC 95% [+0,6; +9,0]; phép gộp là phân tích phụ, *sau khi xem số*.
- Phần lợi ích nằm ở việc chạy test (B-norun, python-docx, 1 lượt, sơ bộ, *theo giao thức*): thấy code mà không chạy được test thì Pass bằng mức che code (84,4% so với 84,4%); chạy được test thì Pass cao hơn +10,0 điểm [3,3; 17,8] và KC cao hơn +15,6 điểm [6,7; 25,6].
- Trên code có lỗi cài (320 cặp, *theo giao thức*): chỉ dẫn "kịch bản là chuẩn" tăng tỷ lệ bắt lỗi cài từ 245/320 (76,6%) lên 280/320 (87,5%), +10,9 điểm, KTC 95% [+5,4; +16,6], p = 0,0007. **Cái giá:** test trượt trên code đúng tăng từ 20/320 lên 25/320 (*mô tả*). Không thấy chép lỗi vào assert ở cả hai nhánh (0/320 và 0/320); nhãn chép lỗi do AI đề xuất và chỉ một người duyệt.

### RQ3. Pass và độ phủ dự báo KillComplete tới đâu?

**Pass chưa đủ: chỉ khoảng một nửa test đã đạt diệt hết mutant. Trong các test đã đạt, độ phủ dự báo KC khá tốt.**

- E1, gộp hai nhánh: P(KC | pass) = 54,4% (lượt 1, 331 test đạt) và 57,3% (lượt 2, 330 test đạt).
- AUC của coverage J khi dự báo KC trong các test đã đạt: 0,87 và 0,89.
- Loại bằng chứng: *mô tả*. Phân tích mutant sống theo vùng (chạy tới mà không kiểm, hay không chạy tới) ở chương 5.3.

### RQ4. Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng

**Đặc tả UT một mình chưa cho thấy test bắt lỗi tốt hơn mức dao động giữa hai lượt chạy. Bộ kiểm chứng có trần lợi ích lớn trên dữ liệu cũ; hiệu quả thật trên dữ liệu chưa dùng chờ lượt xác nhận BG-09.**

- A so với A+ trên 45 instance mẫu vừa (*mô tả*): Pass 37/45 so với 37/45 (lượt 1) và 36/45 so với 34/45 (lượt 2); KC 20/45 so với 23/45 và 22/45 so với 19/45. Hai lượt đổi chiều nhau. Phân tích của Duy (`work/WS7-duy/aplus_vs_noise.md`, *sau khi xem số*) không phát hiện được A+ khác A nhiều hơn mức hai lượt cùng nhánh khác nhau. Hai lượt A+ chạy khác máy, tài khoản và ngày, và một số instance bị chặn hạn mức rồi sinh lại (BG-18), nên không viết "đặc tả UT không giúp gì".
- Bộ kiểm chứng trên dữ liệu cũ: cổng 1, cổng 2 và bản sửa `context.table` chỉ là **trần lợi ích sau khi xem số**, vì luật được viết sau khi thấy lỗi (chương 6). Không dùng làm bằng chứng hiệu quả.
- **[Chờ BG-09]** Chỉ số chính ghi trước khi sinh: hiệu KC ngoài mẫu `gates − control` trên 38 cặp (34 nếu `v2indexerclient_paths` không qua QA), kèm KTC, báo động giả của cổng 4 và chi phí. Điền từ `ket_qua.md` của Việt sau khi Duy đối chiếu.
- **[Chờ BG-10]** Đánh giá của người phát triển công cụ ở bộ phận trên gói kết quả BG-09 (Likert 5 mức và 3 câu hỏi mở). Bộ phận đã ký biên bản xác nhận; phần đánh giá chỉ có 1 người, không khái quát cho cả bộ phận.

## 8.2. Điều công ty có thể dùng ngay

- **Cho agent chạy test.** Đây là phần lợi ích rõ nhất (RQ2). Thấy code mà không chạy được test thì không hơn che code.
- **Không dừng ở Pass.** Khoảng một nửa test đạt vẫn để mutant sống (RQ3); cần một bước kiểm khả năng bắt lỗi, như cổng 4 trên mẫu mutant.
- **Đọc lại khâu thất bại, không tin nhãn tự động.** Nhãn `assertion_failure` che lỗi nối (RQ1).
- Bộ kiểm chứng có được đưa vào quy trình hay không: trả lời sau BG-09 và BG-10.

## 8.3. Giới hạn chính

- Chỉ hai dự án mã nguồn mở (python-docx, algorand-sdk) của một benchmark; đặc tả và mã thật của bộ phận thuộc NDA nên không chạy trên module thật.
- KC tăng ở RQ2 chưa đạt ngưỡng ở từng lượt; số gộp là phân tích phụ.
- Nhãn nguyên nhân và nhãn chép lỗi do AI đề xuất, người duyệt; nhãn chép lỗi chỉ một người duyệt.
- Đánh giá tại bộ phận (BG-10) chỉ có một người.

Chi tiết threats to validity ở chương 7.

## 8.4. Hướng phát triển

- **Kiểm độ tổng quát với model khác.** Mọi kết quả chỉ dùng một model (gpt-6.1-sol). Bước tiếp theo là chạy lại một phần E1 và y1-mo-rong với một model khác, theo giao thức ghi trước, để xem lợi ích của việc chạy test (RQ2, E1) và chỉ dẫn "kịch bản là chuẩn" (RQ2, y1-mo-rong) có giữ không (BG-22, nhóm quyết để lại sau ngày nộp).
- **Thử trên module thật của bộ phận** khi có thoả thuận về dữ liệu; lượt xác nhận hiện tại chỉ dùng benchmark công khai.
