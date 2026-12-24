# Chương 8. Kết luận

> **Ghi chú khi ghép (xoá khi ghép):** bản 16/12/2026, có đủ BG-09 và BG-10; 22/12/2026 cập nhật câu UTQ-01 ở mục 8.4 theo phép đo lại 109 ca (#166). Mọi số trong chương này do `ch8_so.py` sinh (bảng ở `ch8_so.md`). Script đọc thêm `work/WS1-hoang/bg09-best2/` và `work/WS1-hoang/bg10/phieu_p1.md` (đã có trên `main`).

Đề tài hỏi một câu thực tế: agent LLM chuyển yêu cầu và đặc tả UT thành test chạy được thì test đó có bắt được lỗi không, và công ty cần gì để tin nó. Mỗi câu trả lời dưới đây ghi loại bằng chứng: *theo giao thức* (phép phân tích ghi trước khi có số), *mô tả*, hay *sau khi xem số*.

## 8.1. Trả lời bốn câu hỏi nghiên cứu

### RQ1. Test hỏng ở khâu nào?

**Hỏng chủ yếu ở khâu nối với API và framework, không ở oracle.** Trong 73 lượt trượt (E1 hai lượt cả hai nhánh: 59; A+ pilot và mẫu vừa: 14), nhãn của benchmark ghi cả 73 là `assertion_failure`. Đọc từng lượt thì 72/73 hỏng vì gọi sai API hoặc framework; chỉ 1 lượt sai giá trị kỳ vọng.

- Loại bằng chứng: *mô tả*. Nhãn nguyên nhân do AI đề xuất, Hiền duyệt từng nhãn, Thuỳ Anh rà soát lại.
- Hàm ý: nhãn `outcome` của benchmark che khâu thất bại thật. Kết luận ban đầu của nhóm ("khó ở oracle") đã phải sửa vì dựa vào nhãn này (chương 7).

### RQ2. Thấy code và chỉ dẫn "kịch bản là chuẩn" thay đổi gì?

**Khi agent thấy code và chạy được test, số test đạt tăng rõ. KillComplete cũng tăng ở cả hai lượt, nhưng mức tăng nhỏ hơn và chưa chắc chắn. Nhóm chưa tách được phần do thấy code và phần do chạy được test.**

- E1, 180 instance: Pass tăng ở cả hai lượt, 158/180 → 173/180 và 159/180 → 171/180 (không instance nào chỉ A đạt; McNemar p < 0,001 cả hai lượt; *theo giao thức*). Gộp hai lượt, Pass 88,1% → 95,6%, +7,5 điểm, KTC 95% [+3,5; +12,3].
- KC tăng ít hơn: 86/180 → 94/180 (p = 0,096) và 90/180 → 99/180 (p = 0,064); **từng lượt riêng chưa đạt p < 0,05**. Gộp hai lượt, KC tăng +4,7 điểm, KTC 95% [+0,6; +9,0]; phép gộp là phân tích phụ, *sau khi xem số*.
- Một phép thử sơ bộ gợi ý vai trò của việc chạy test (nhánh thấy code nhưng không được chạy test, python-docx, 1 lượt, sơ bộ, *theo giao thức*): thấy code mà không chạy được test thì Pass bằng mức che code (84,4% so với 84,4%); chạy được test thì Pass cao hơn +10,0 điểm [3,3; 17,8] và KC cao hơn +15,6 điểm [6,7; 25,6]. Nhánh che code mà chạy được test chưa đo, nên chưa kết luận được yếu tố nào tạo ra phần tăng.
- Trên code có lỗi cài (320 cặp, *theo giao thức*): chỉ dẫn "kịch bản là chuẩn" tăng tỷ lệ bắt lỗi cài từ 245/320 (76,6%) lên 280/320 (87,5%), +10,9 điểm, KTC 95% [+5,4; +16,6], p = 0,0007. **Cái giá:** test trượt trên code đúng tăng từ 20/320 lên 25/320 (*mô tả*). Không thấy chép lỗi vào assert ở cả hai nhánh (0/320 và 0/320); nhãn chép lỗi do AI đề xuất và chỉ một người duyệt.

### RQ3. Pass và độ phủ dự báo KillComplete tới đâu?

**Pass chưa đủ: chỉ khoảng một nửa test đã đạt diệt hết mutant. Trong các test đã đạt, độ phủ dự báo KC khá tốt.**

- E1, gộp hai nhánh: P(KC | pass) = 54,4% (lượt 1, 331 test đạt) và 57,3% (lượt 2, 330 test đạt).
- AUC của coverage J khi dự báo KC trong các test đã đạt: 0,87 và 0,89.
- Loại bằng chứng: *mô tả*. Phân tích mutant sống theo vùng (chạy tới mà không kiểm, hay không chạy tới) ở chương 5.3.

### RQ4. Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng

**Đặc tả UT một mình chưa cho thấy test bắt lỗi tốt hơn mức dao động giữa hai lượt chạy. Thêm bộ kiểm chứng (cổng 2 và cổng 4, mỗi cổng cho agent sửa một lần) thì test bắt lỗi tốt hơn rõ trên lượt xác nhận có giao thức ghi trước, đổi lại tốn thêm token. Ý kiến ban đầu của một người phát triển công cụ ở bộ phận là tích cực, với điều kiện có dự án sẵn sàng.**

- **A so với A+** trên 45 instance mẫu vừa (*mô tả*): Pass 37/45 so với 37/45 (lượt 1) và 36/45 so với 34/45 (lượt 2); KC 20/45 so với 23/45 và 22/45 so với 19/45. Coverage trung bình (độ giống với phần code mà test tham chiếu chạy qua, lượt trượt tính 0): 0,71 so với 0,73 và 0,72 so với 0,64. Cả KC lẫn coverage đổi chiều giữa hai lượt, nên **chưa thấy đặc tả UT làm Pass, coverage hay KC tăng rõ rệt**. Phân tích của Duy (*sau khi xem số*) không phát hiện được A+ khác A nhiều hơn mức hai lượt cùng nhánh khác nhau. A+ chạy khác máy, tài khoản và ngày so với A, và một số instance bị chặn hạn mức rồi sinh lại, nên không viết "đặc tả UT không giúp gì".
- **Bộ kiểm chứng trên dữ liệu cũ:** cổng 1, cổng 2 và bản sửa `context.table` chỉ là **trần lợi ích sau khi xem số**, vì luật được viết sau khi thấy lỗi (chương 6). Không dùng làm bằng chứng hiệu quả.
- **Lượt xác nhận** (38 cặp chưa dùng, hai nhánh đều có đặc tả UT, *theo giao thức*). KC_ngoài tăng từ 15/38 lên 24/38 (+23,7 điểm); mức tăng này là của cả gói cổng 2, cổng 4 và bước sửa, tốn thêm khoảng 63% token (dòng "Cái giá" dưới đây). Có 9 cặp tốt hơn, 0 cặp kém đi, 29 không đổi; p = 0,0156 (hoán dấu theo cụm feature, chính xác), KTC 95% [+11,1; +36,8]. Chỉ 7/13 cụm có chênh khác 0, và 0,0156 là giá trị nhỏ nhất phép hoán dấu cho được với số cụm đó. Pass tăng từ 33/38 lên 38/38. Số của Việt; Duy tính lại độc lập, số chính khớp (mục 6.2).
- **Cái giá** (*mô tả*): token sinh và sửa quan sát được của nhánh có cổng cao hơn khoảng 63% (một phiên thiếu số token), cộng thời gian chạy cổng trên máy chấm.
- **Trên mẫu này, sinh thêm một lần không bù được phần tăng** (*sau khi xem số*, mô tả). Lấy lượt sinh đầu của nhánh có cổng làm lần sinh thứ hai. Chọn bản đạt thì KC_ngoài vẫn là 15/38; kể cả chọn bản tốt nhất khi đã biết hết mutant cũng chỉ 15/38. Cả 9 cặp cải thiện đều là instance mà cả hai lần sinh đều không đạt KC_ngoài. Hai lần sinh tốn 11,4 triệu token, nhiều hơn bộ kiểm chứng (9,0 triệu). Phép so này mới xét hai lần sinh.
  - Cách hiểu của nhóm: sinh lại nhiều lần mà không biết sai ở đâu thì khó làm test tốt hơn; agent cần một phản hồi cụ thể, ở đây là kết quả của các cổng. Đây là cách giải thích hợp với số liệu, chưa được kiểm riêng.
- **Hiệu đo được là của cả quy trình.** Cổng 2 trả lỗi khi chạy test trên code đúng, cổng 4 trả diff của mutant sống; cả hai đều cho agent thêm thông tin về code. Vì vậy không tách được phần của từng cổng. Kết quả này cùng chiều với RQ2: ở cả hai thí nghiệm, nhánh mà agent nhận được phản hồi khi chạy test cho kết quả cao hơn.
- **Ý kiến ban đầu của người phát triển công cụ ở bộ phận** (*mô tả*). Một người phát triển công cụ ở bộ phận, cũng là người chấm phiếu duy nhất, xem số tổng hợp và 2 ca tiêu biểu, chọn bằng hàm băm theo quy tắc chốt trước báo cáo kết quả tổng hợp (lúc đó kho đã có kết quả thô của 20 trong 38 cặp, xem mục 6.4), rồi trả lời phiếu Likert 5 mức. Tin test qua cổng hơn test sinh một lần: 5. Báo cáo cổng hữu ích cho người review: 5. Chi phí thêm chấp nhận được: 4. Có thể đưa vào quy trình của bộ phận: 5. Ở câu hỏi mở, người đánh giá muốn giữ cả bốn cổng; muốn chặn và có người duyệt khi thay đổi đụng tới đặc tả hay nguồn chuẩn; và cho rằng để dùng thật cần một dự án sẵn sàng dùng quy trình AI (mục 6.4).
  - Lượt xác nhận chỉ đo cổng 2 và cổng 4, nên ý "giữ cả bốn cổng" chưa có số đo cho cổng 1 và cổng 3.
  - Người đánh giá kỳ vọng báo cáo cổng giúp truy lỗi nhanh hơn và gián tiếp giảm token. Số đo ở lượt xác nhận cho thấy token tăng, nên đây là kỳ vọng chưa được đo.
  - Cơ sở của kỳ vọng này là cách dùng về sau: giữ lại fixture và lưu ảnh chụp (snapshot) bộ test sau mỗi lần sinh. Lần sinh sau so với bản trước để tìm nhanh chỉ số tăng hay giảm do đâu; agent giữ phần test tốt và chỉ sửa hoặc thêm phần cần, không sinh lại toàn bộ, nhờ đó có thể bớt token. Lượt xác nhận chưa thử cách dùng này (mục 8.4).
  - Đây là ý kiến ban đầu của một người, cũng là người phát triển công cụ, trên benchmark công khai; không phải triển khai tại doanh nghiệp.

## 8.2. Điều công ty có thể dùng ngay

- **Cho agent thấy code và chạy được test.** Pass tăng rõ khi có cả hai (RQ2). Trong phép thử sơ bộ trên một dự án, thấy code mà không chạy được test thì Pass không hơn che code.
- **Không dừng ở Pass.** Khoảng một nửa test đạt vẫn để mutant sống (RQ3). Cần thêm một bước kiểm khả năng bắt lỗi.
- **Đọc lại khâu thất bại, không tin nhãn tự động.** Nhãn `assertion_failure` che lỗi nối (RQ1).
- **Thử bộ kiểm chứng ở chế độ cảnh báo trước.** Gói tối thiểu (CLI v0.3) gom kết quả cổng 2 và cổng 4 thành một báo cáo Markdown cho người review. Chạy lại ngoại tuyến trên dữ liệu của lượt xác nhận ra đúng số cảnh báo (kiểm tích hợp, *mô tả*); chưa chạy với adapter thật của bộ phận. Theo ý kiến người đánh giá, chỉ chặn khi thay đổi đụng tới đặc tả hay nguồn chuẩn, còn lại cảnh báo. Cổng 1 (luật UTQ-01) chỉ gợi ý cho người review: trên mẫu dùng để chọn luật, luật bắt gần hết ca không kiểm được nhưng khoảng một phần ba cảnh báo là báo nhầm; trên 50 ca ngoài mẫu chưa có ca nào để đo khả năng bắt; phép đo lại trên đặc tả sinh lại chỉ thuộc hai feature đã dùng khi chọn luật (mục 6.1.6, mục 8.4).

## 8.3. Giới hạn chính

- Chỉ hai dự án mã nguồn mở (python-docx, algorand-sdk) của một benchmark và một model; đặc tả và mã của công ty thuộc thoả thuận bảo mật (NDA) nên nhóm không làm thí nghiệm trên dự án của công ty.
- KC tăng ở RQ2 chưa đạt ngưỡng ở từng lượt; số gộp là phân tích phụ.
- Nhãn nguyên nhân và nhãn chép lỗi do AI đề xuất, người duyệt; nhãn chép lỗi chỉ một người duyệt.
- Lượt xác nhận đo hiệu của cả quy trình cổng, sửa và phản hồi, không tách được từng cổng. Giao thức không có đối chứng cùng ngân sách; phép so với hai lần sinh là sau khi xem số. Cảnh báo cổng 4 chưa có nhãn nghiệp vụ, nên chưa biết tỷ lệ cảnh báo sai theo hợp đồng kịch bản.
- Phiếu đánh giá tại bộ phận do một người chấm, cũng là người phát triển công cụ, nên chỉ là ý kiến ban đầu.
- Chi phí token của bộ kiểm chứng chưa được tối ưu. Khi trao đổi thêm với Hoàng ngày 17/12/2026, người thứ hai của bộ phận trong buổi phỏng vấn (P2) cho rằng chi phí token chưa phải điều đáng lo nhất lúc này, nên tập trung vào chất lượng của quy trình và của sản phẩm trước (biên bản phỏng vấn, mục 9). Hoàng đồng ý với thứ tự này; các cách giảm chi phí để lại mục 8.4.

Chi tiết threats to validity ở chương 7.

## 8.4. Hướng phát triển

- **Kiểm độ tổng quát với model khác.** Mọi kết quả chỉ dùng một model (gpt-6.1-sol). Bước tiếp theo là chạy lại một phần E1, thí nghiệm chỉ dẫn "kịch bản là chuẩn" và lượt xác nhận với một model khác, theo giao thức ghi trước, để xem lợi ích của việc chạy test, của chỉ dẫn đó và của bộ kiểm chứng có giữ không (nhóm quyết để lại sau ngày nộp).
- **Tách phần của từng cổng và của ngân sách.** Một lượt ghi giao thức trước với các nhánh chỉ cổng 2, chỉ cổng 4, đủ hai cổng, và sinh k lần cùng ngân sách token, để biết lợi ích đến từ cổng nào và từ số lần thử bao nhiêu.
- **Nhãn nghiệp vụ cho cảnh báo cổng 4.** Người hiểu kịch bản gán nhãn cảnh báo đúng hay sai theo hợp đồng, để đo tỷ lệ cảnh báo sai mà benchmark không đo được.
- **Lưu test theo phiên bản cho cổng 3.** Giữ ảnh chụp (snapshot) test qua từng phiên bản để phát hiện assertion bị chỉnh theo code giữa hai phiên bản, rồi đưa cho người review.
- **Giảm chi phí token.** Dùng lại fixture và bộ test đã lưu, để agent chỉ sửa hoặc thêm phần cần thay vì sinh lại toàn bộ. Lấy số token của lượt xác nhận làm mốc so sánh, và kiểm rằng khả năng bắt lỗi không giảm.
- **Đo khả năng bắt của luật UTQ-01 trên feature khác.** Đo lại trên 109 ca đặc tả sinh lại của đúng hai feature đã dùng khi chọn luật (20/12), luật bắt 108/109 ca. Trên feature khác thì chưa đo được: 50 ca ngoài mẫu (17/12) không có ca nào không kiểm được (mục 6.1.6). Lần sau cần mẫu có những feature mà ca UT kiểm lệch đối tượng, với nhãn gán trước khi chạy luật.
- **Thử trên một module của công ty** khi có thoả thuận về dữ liệu: chạy CLI với adapter của bộ phận trong môi trường cô lập, ở chế độ cảnh báo, rồi đo thời gian review và số cảnh báo đúng. Lượt xác nhận hiện tại chỉ dùng benchmark công khai.

## 8.5. Đóng góp đã chuyển cho bộ phận và biên bản ghi nhận

Đề tài làm trên công cụ BA tạo sinh đang được bộ phận phát triển. Vì tài liệu và mã của bộ phận thuộc NDA, mọi lượt chạy dùng repo mã nguồn mở. Nhóm đã chuyển cho bộ phận ba thứ:

- **Luật gợi ý UTQ-01 (cổng 1) và đề xuất đặt cổng 2–4 vào vòng sinh test của công cụ.** UTQ-01 đã có mã trong công cụ; cổng 2–4 mới có bản đặc tả và vị trí đề xuất. Nhóm gửi cả hai trong một PR; chủ repo công cụ gộp phần dùng được ngày 24/12/2026 (mục 8.5). UTQ-01 chỉ gợi ý, không chặn (mục 6.1.6).
- **Công cụ dòng lệnh của bộ kiểm chứng (CLI v0.3).** Công cụ gom kết quả cổng 2 và cổng 4 thành báo cáo Markdown. Một người phát triển công cụ của bộ phận đã tự chạy lại bản ngoại tuyến trên dữ liệu của lượt xác nhận và ra đúng số cảnh báo: 2/38 ở cổng 2, 15/38 ở cổng 4.
- **Ý kiến ban đầu của người phát triển công cụ ở bộ phận:** L1–L4 = 5, 5, 4, 5, do một người chấm (mục 6.4).

**Biên bản ghi nhận.** Ngày 18/12/2026, trưởng bộ phận ký biên bản xác nhận bốn điều. Một, công cụ là sản phẩm đang được bộ phận phát triển và bộ phận đồng ý cho nhóm thử nghiệm cho mục đích nghiên cứu. Hai, nhóm chỉ dùng repo mã nguồn mở công khai, không dùng tài liệu hay mã của bộ phận và khách hàng. Ba, bộ phận đã xem các kết quả chính của nhóm, trong đó có kết quả lượt xác nhận cổng 2 và cổng 4 (mục 6.2). Bốn, bộ phận đồng ý góp ý và đánh giá kết quả lượt xác nhận bộ kiểm chứng.

Về khả năng áp dụng, bộ phận chọn mức cao nhất trong bốn mức của biên bản, "đã hoặc đang áp dụng vào quy trình", tính từ ngày 15/12/2026, khi kết quả của bộ kiểm chứng được ghi vào repo công cụ. Biên bản ghi rõ phạm vi của mức này: cổng 1 đã có mã trong công cụ, ở mức gợi ý cho người review; cổng 2, 3 và 4 mới có đặc tả và đề xuất vị trí trong quy trình, kèm kết quả thực nghiệm của cổng 2 và cổng 4. Các thay đổi này nằm trong một PR của repo công cụ. Lúc ký biên bản, PR chưa được gộp; ngày 24/12/2026, chủ repo gộp phần dùng được của PR vào nhánh chính.

Bộ phận đồng ý để nhóm công bố số liệu tổng hợp trong báo cáo và bản arXiv, với điều kiện chỉ gọi là "công ty" và "bộ phận", không nêu tên công ty, công cụ, dự án hay khách hàng. Bản gốc có tên đơn vị và chữ ký, nên được nộp riêng cho giảng viên, không đưa vào repo công bố hay bản arXiv.

Biên bản xác nhận quá trình làm, phạm vi, và mức áp dụng do bộ phận tự đánh giá. Nó không phải số đo hiệu quả trên dự án của công ty: thời gian review và số cảnh báo đúng trên một module của công ty vẫn là hướng phát triển (mục 8.4).
