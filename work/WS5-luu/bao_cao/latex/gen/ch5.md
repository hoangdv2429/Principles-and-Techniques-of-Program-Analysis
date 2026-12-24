# Kết quả

## Kết quả RQ1



Câu hỏi RQ1 đặt ra là: khi tác tử chuyển yêu cầu thành test chạy được, test trượt ở khâu nào trên thang sinh → biên dịch → nối → thực thi → oracle và với tỷ lệ bao nhiêu? Dữ liệu được phân tích gồm E1 hai lượt, A+ (pilot và mẫu vừa) và DevBench (dẫn chiếu ở chương 6).

Các số liệu và khoảng tin cậy trong mục này được tính bằng script của nhóm (phụ lục nguồn dữ liệu), đọc từ dữ liệu E1 hai lượt và bảng phân loại 73 trường hợp; không gọi mô hình và không chấm lại.

### Thang đo và cách xác định khâu hỏng

Đề tài xác định năm khâu theo bước trượt đầu tiên:

1. **Sinh:** tác tử không sinh được test (không có tệp, hết phiên, lỗi định dạng đầu ra).
2. **Biên dịch:** test không biên dịch được (cú pháp, kiểu).
3. **Nối:** test biên dịch được nhưng gọi sai API/framework/SDK — sai tên hoặc chữ ký, dùng thuộc tính dành riêng, thiếu thiết lập, sai thứ tự tác động phụ.
4. **Thực thi:** test chạy được nhưng lỗi do môi trường, fixture, timeout hoặc hạ tầng.
5. **Oracle:** test chạy đến bước kiểm tra nhưng kỳ vọng sai — hiểu sai yêu cầu, sai hằng số/định dạng, hoặc chép hành vi của mã nguồn.

Quy tắc phân loại chỉ xét bước trượt đầu tiên; khi một trường hợp vừa lỗi nối vừa có kỳ vọng sai thì lỗi nối được ưu tiên vì là nguyên nhân trực tiếp. Định nghĩa đầy đủ và ví dụ được trình bày trong phụ lục nguồn dữ liệu.

### Kết quả E1: Pass@1 và phân bố theo khâu

E1 gồm 180 cặp instance với hai nhánh A (che mã nguồn) và B (thấy mã nguồn), mỗi nhánh được chạy hai lượt.

Table: Kết quả Pass@1 của E1 theo lượt và nhánh.

| Lượt | Nhánh | Pass@1 | KTC 95% (chính xác) |
|---|---|---:|---|
| 1 | A | 158/180 = 87,8% | [82,1; 92,2] |
| 1 | B | 173/180 = 96,1% | [92,2; 98,4] |
| 2 | A | 159/180 = 88,3% | [82,7; 92,6] |
| 2 | B | 171/180 = 95,0% | [90,7; 97,7] |

Toàn bộ 59 lượt trượt của E1 đều được nhãn benchmark ghi là `assertion_failure`: nhánh A lượt 1 có 22, nhánh B lượt 1 có 7, nhánh A lượt 2 có 21 và nhánh B lượt 2 có 9. Tuy nhiên, khi đọc từng trường hợp theo thang khâu, kết quả khác biệt: **chỉ có 1 trường hợp ở khâu oracle** (hằng số datetime thiếu `tzinfo`), còn lại đều trượt ở khâu nối hoặc gọi API. Không có trường hợp nào trượt ở khâu sinh, biên dịch hay thực thi.

Ba nhóm lỗi nối chiếm phần lớn số lượt trượt:

- **Dùng `context.table` — thuộc tính dành riêng của behave (59/73 trường hợp toàn phạm vi, trong đó E1 có 50).** Test gán `context.table = ...` để lưu bảng giữa các bước; behave đặt lại thuộc tính này theo từng bước nên bước sau nhận giá trị `None`, sau đó test gọi `.cell`, `.rows`, `.style`, `.add_row`… và trượt.
- **Gọi `getRequestUrl()` trước `execute()` (6/73 trường hợp toàn phạm vi, trong đó E1 có 2).** SDK ghép đường dẫn hai lần; cách đúng là chỉ gọi `execute()` rồi đọc đường dẫn tại mock server hoặc sử dụng `TestingUtils.verifyPathUrls`.
- **Gọi setter boolean với giá trị `false` (4/73 trường hợp toàn phạm vi, trong đó E1 có 3).** Kỳ vọng được lấy đúng từ Examples nhưng test dùng setter thay vì bỏ tham số khỏi lời gọi.

**Loại bằng chứng:** Pass@1 và khoảng tin cậy của E1 là *theo giao thức* (E1 được thiết kế trước); phân bố theo khâu hỏng là *mô tả* (đọc từng trường hợp; Hiền phân loại, Thuỳ Anh rà soát độc lập 73/73).

### Nhánh A+


Nhánh A+ giữ nguyên đề bài của nhánh A (giấu code) và thêm đúng một thông tin: đặc tả UT do công cụ BA tạo sinh viết từ kịch bản. Có hai lô: pilot 13 instance (3 feature, 1 lượt) và mẫu vừa 45 instance (15 feature; python-docx 24, algorand-sdk 21). Nhánh A và B lấy đúng các instance này từ E1 và lượt 2 của E1.

Table: Kết quả Pass@1 và KillComplete@1 của A+ và các nhánh đối chứng.

| Lô | Nhánh | Pass@1 | KillComplete@1 |
|---|---|---:|---:|
| Mẫu vừa (45) | A lượt 1 / lượt 2 | 37/45 = 82,2% / 36/45 = 80,0% | 20/45 = 44,4% / 22/45 = 48,9% |
| Mẫu vừa (45) | **A+** | **37/45 = 82,2%** | **23/45 = 51,1%** |
| Mẫu vừa (45) | B lượt 1 / lượt 2 | 42/45 = 93,3% / 42/45 = 93,3% | 21/45 = 46,7% / 25/45 = 55,6% |
| Pilot (13) | A lượt 1 / lượt 2 | 7/13 = 53,8% / 8/13 = 61,5% | 3/13 = 23,1% / 5/13 = 38,5% |
| Pilot (13) | **A+** | **7/13 = 53,8%** | **3/13 = 23,1%** |

Pass của A+ bằng A trên cả hai lô (mẫu vừa: 1 instance A+ đạt mà A lượt 1 trượt, 1 instance ngược lại) và vẫn thấp hơn B khoảng 11 điểm. So sánh KillComplete giữa A và A+ để ở chương 6.

A+ có **14 lượt trượt đã phân loại khi chốt số** (pilot 6, mẫu vừa lượt 1: 8), cả 14 đều hỏng ở **khâu nối/gọi API**, không ca nào ở khâu oracle. 11 lượt trượt của mẫu vừa lượt 2 được phân loại sau (23/12; AI đề xuất, Thuỳ Anh duyệt): cả 11 cũng là gọi sai API; nhóm chưa gộp vào số trên. Đó là đúng ba nhóm lỗi đã gặp ở E1 (với 14 lượt trên):

- **Dùng `context.table` của behave (9 ca, python-docx).** Ví dụ ở một ca python-docx: test gán bảng vào `context.table`, behave đặt lại biến này về `None` ở bước sau, nên phép so `table == context.table` trượt dù bảng đã được thêm đúng.
- **Gọi `getRequestUrl()` trước `execute()` (4 ca, algorand-sdk).** SDK ghép path hai lần.
- **Setter boolean với `false` vẫn thêm tham số (1 ca, algorand-sdk).**

**Trên thang kết quả** (đặc tả → sinh → biên dịch → nối → thực thi → oracle → Pass → KC), cả 14 lượt A+ trượt đã phân loại đều dừng ở khâu **nối**; không lượt nào dừng ở sinh, biên dịch, thực thi hay oracle.

**Vì sao đặc tả UT chi tiết hơn mà test vẫn hỏng ở khâu nối.** Đặc tả UT mô tả *hành vi cần kiểm* (đầu vào, kỳ vọng) chứ không nói *cách gọi framework*: trong 415 ca UT không ca nào nhắc tới `context` của behave hay `getRequestUrl()` (tìm từ khoá trên `input`, `expected`, `steps`, `precondition`); chữ "execute" chỉ xuất hiện như động từ chung ở bước ("Execute ... processing"), không nói thứ tự gọi API của SDK. Kết quả mã hoá 415 ca UT (chương 6) cho thấy 296/415 ca (71,3%) chỉ lặp lại Examples của kịch bản, tức không thêm thông tin mà agent chưa có. Ở hai feature `*_paths` của algorand-sdk, đặc tả UT còn kiểm lệch đối tượng (kịch bản kiểm đường dẫn URL, ca UT kiểm nội dung trả về), nên không giúp agent kiểm đường dẫn đúng cách; hai lượt trượt ở mẫu vừa nằm đúng ở hai feature loại này.

**Đọc kết quả.** Thêm đặc tả UT không đổi được nút chặn của RQ1: với A+ cũng như A và B, lỗi đầu tiên là nối test vào framework/API (14/14 lượt trượt đã phân loại). Điều giúp được ở khâu này là cho agent thấy code hoặc cho chạy thử test (nhánh B, cổng 2), không phải mô tả hành vi chi tiết hơn.

**Nguồn số.** Script tính lại của nhóm (phụ lục nguồn dữ liệu) khớp bản rà soát A+; khâu hỏng lấy từ bảng phân loại 73 trường hợp (Hiền phân loại, Thuỳ Anh rà soát, đồng ý 73/73). Loại bằng chứng: Pass và khâu hỏng là *mô tả*; A+ chạy khác máy, tài khoản, ngày so với A.

### Trả lời RQ1

Khi gộp E1 hai lượt và A+ (pilot và mẫu vừa), **72/73 lượt trượt hỏng ở khâu nối hoặc gọi API, chiếm 98,6% (khoảng tin cậy 95% chính xác [92,6; 99,97])**. Phạm vi gồm E1 hai lượt (59 trường hợp) và A+ pilot + mẫu vừa (14 trường hợp); người phân loại là Hiền, người rà soát độc lập là Thuỳ Anh, đồng ý 73/73. Trên thang 5 khâu (đơn vị: trường hợp trượt), phân bố là: sinh 0 — biên dịch 0 — nối 72 — thực thi 0 — oracle 1. Khoảng tin cậy trên coi 73 lượt là độc lập. Nhiều lượt thuộc cùng một instance và khoảng này chưa hiệu chỉnh sự phụ thuộc đó, nên chỉ đọc như mô tả.

Table: Phân bố khâu hỏng khi gộp E1 hai lượt và A+.

| Phạm vi | Số lượt trượt | Khâu nối/gọi API | Khâu oracle | Tỷ lệ nối |
|---|---:|---:|---:|---:|
| Gộp E1 (2 lượt) + A+ (pilot + mẫu vừa) | 73 | 72 | 1 | 98,6% |

**Loại bằng chứng:** *mô tả* — tổng hợp từ E1 hai lượt và A+ (A+ được chạy trên máy, tài khoản và ngày khác; xem 5.1.3).

DevBench là một nghiên cứu tình huống riêng ở chương 6 và không được gộp vào con số 72/73. Trên 52 ca UT của hai dự án (idcenter 20 ca, java_heap 32 ca), cả 52 ca đều biên dịch được; 12 ca dừng ở khâu nối vì đặc tả UT tham chiếu đến thành phần mã nguồn không tồn tại (đều thuộc java_heap); 40 ca thực thi, trong đó 38 ca đạt oracle và 2 ca trượt ở oracle do mâu thuẫn trong PRD (idcenter). Như vậy, trong 14 ca không đạt, 12 ca dừng ở khâu nối và 2 ca ở khâu oracle — cùng hướng với 72/73 nhưng chỉ mang tính **mô tả** và không được gộp; số liệu và cách đếm được trình bày tại mục 6.3.3.

**Diễn giải kết quả.** Điểm nghẽn đầu tiên là khâu nối test vào framework/API: 72/73 trường hợp trượt dừng ở khâu này. Ở 72 trường hợp đó, nguyên nhân trực tiếp được phân loại là lỗi gọi API/framework. Xét bước trượt đầu tiên, 54/72 trường hợp dừng trước khi phép so của bước đó được chạy (23 trường hợp trượt ngay ở bước Given/When; 31 trường hợp tới bước Then nhưng lỗi khi đọc `context.table` bằng `None`, trong đó 6 trường hợp đã qua một bước Then trước đó); 18/72 trường hợp vẫn tới phép kiểm và trượt ở assertion (6 ca `context.table`, 6 ca gọi `getRequestUrl()` trước `execute()`, 4 ca gọi setter boolean với giá trị `false` và 2 ca so sánh chuỗi URL thô), nên không thể khẳng định rằng phép kiểm tra chưa được thực hiện trong mọi trường hợp. Dữ liệu **không cho phép kết luận oracle mạnh hay yếu**: phần lớn lỗi nối che khuất phần kiểm tra, trong khi các trường hợp tiến tới bước kiểm tra đều trượt vì kỳ vọng gắn với cách gọi API/framework sai. Nhãn benchmark ghi 100% là `assertion_failure`; nếu chỉ dựa vào nhãn sẽ kết luận sai rằng lỗi nằm ở oracle, còn việc đọc từng trường hợp cho thấy 72/73 là lỗi nối. Đây cũng là cơ sở cho C2 và cho thiết kế cổng 2 (luật tĩnh và sandbox).

**Giới hạn.** Nghiên cứu chỉ gồm hai dự án (python-docx, algorand-sdk), một mô hình (gpt-6.1-sol qua Codex) và một đến hai lượt mỗi nhánh; nhãn do AI đề xuất, Hiền duyệt và Thuỳ Anh rà soát độc lập; con số 72/73 chỉ sử dụng A+ mẫu vừa lượt 1, còn lượt lặp thứ hai của A+ nằm ngoài phạm vi. Kết luận chỉ nói về cách viết test trong phạm vi này và không được khái quát cho mọi công cụ sinh test.

### Đối chiếu với bài Req2Test-Bench gốc


Nhánh A của nhóm cùng cấu hình với bài gốc (agent Codex, model Sol, view giấu code) nhưng cho KillComplete 47,8% (E1 lượt 1), cao hơn con số 31,3% bài gốc báo cho Codex/Sol. Hai số này không so trực tiếp được: số của bài là trung bình không trọng số trên 8 dự án, còn nhóm chỉ dùng 2 dự án.

Table: Pass@1 và KillComplete@1 của nhánh A so với bài Req2Test-Bench gốc (Codex/Sol)

| | Pass@1 | KillComplete@1 |
|---|---:|---:|
| Bài gốc, Codex/Sol, trung bình 8 dự án | 73,5% | 31,3% |
| Bài gốc, Codex/Sol, gộp đúng 2 dự án của nhóm (theo cỡ mẫu của nhóm) | 85,1% | 52,9% |
| Nhóm, nhánh A, lượt 1 (180 instance) | 87,8% | 47,8% |
| Nhóm, nhánh A, lượt 2 (180 instance) | 88,3% | 50,0% |

Theo từng dự án, KillComplete của bài gốc là 56,1% ở python-docx và 45,9% ở Algorand SDK, đứng thứ 1 và thứ 3 trong 8 dự án. Hai dự án nhóm dùng nằm trong nhóm dễ nhất, và trên đúng hai dự án đó cấu hình của nhóm **không cao hơn** bài gốc. Khi trích 47,8%, cần ghi kèm "trên 2 dự án python-docx và algorand-sdk". Cấu hình pass cao nhất của bài gốc (Codex với DeepSeek-V4.1-Flash: Pass 82,8%, KillComplete 33,8%) không phải cấu hình nhóm dùng.

**Nguồn số.** Số theo dự án của bài gốc đọc từ toạ độ cột trong Hình 3 (hình vector, trang 13), đã kiểm bằng trung bình 8 dự án in trong bài và đo lại trên ảnh của hình (chênh không quá 0,3 điểm). Script và tệp kết quả: xem phần RQ4 (đặc tả UT) trong phụ lục dữ liệu và mã nguồn. Khác phiên bản: bài dùng Codex CLI 0.157.1 với GPT-6 Sol, nhóm dùng Codex 0.161.0 với gpt-6.1-sol. Loại bằng chứng: *mô tả*.

## RQ2 – Ảnh hưởng của mã nguồn và chỉ dẫn ưu tiên kịch bản

### Phương pháp

Thí nghiệm E1 so sánh A (che phần hiện thực cần kiểm) và B (thấy toàn bộ mã nguồn) trên cùng 180 instance của hai project, lặp hai lượt với cùng cấu hình model. Pass@1 đo khả năng chạy đạt trên code đúng; KillComplete@1 (KC) yêu cầu thêm việc diệt toàn bộ mutant tham chiếu. Phép *theo giao thức* cho E1 từng lượt là McNemar chính xác hai phía, ghép cặp từng lượt cho cả Pass và KC; khoảng tin cậy 95% dùng bootstrap cụm theo tệp feature, phân tầng theo dự án (10.000 lần, seed 20261118), theo mục 4.5. Chỉ phép gộp hai lượt là phân tích bổ sung sau khi xem số; không coi các lượt sinh là các mẫu độc lập. Thí nghiệm E2 so sánh không gian làm việc có cài đột biến với đối chứng mã đúng; cả hai chấm trên code đúng. Mẫu E2 gồm 30 instance mà B đã đạt và diệt mutant chọn ở cả hai lượt E1. Thí nghiệm chỉ dẫn “kịch bản là chuẩn” so sánh E2o (prompt cũ) với E2p (ưu tiên kịch bản làm chuẩn), ghép cặp cùng mutant và cùng điều kiện vận hành trong từng đợt. Chỉ số chính M1 (*theo giao thức*) là đạt trên code đúng và diệt đúng lỗi cài; M2 (chép lỗi) và trượt trên code đúng là chỉ số mô tả.

### Kết quả E1

Table: Kết quả Pass@1 và KillComplete@1 của E1 theo từng lượt

| Chỉ số | Lượt | A | B | McNemar p |
|---|---|---:|---:|---:|
| Pass | 1 | 158/180 | 173/180 | <0,001 |
| Pass | 2 | 159/180 | 171/180 | <0,001 |
| KC | 1 | 86/180 | 94/180 | 0,096 |
| KC | 2 | 90/180 | 99/180 | 0,064 |

```{=latex}
\begin{figure}[htbp]
\centering
\includegraphics[width=\textwidth]{gen/rq2-e1.pdf}
\caption[So sánh Pass và KillComplete giữa hai nhánh A/B ở từng lượt E1]{So sánh Pass và KillComplete giữa hai nhánh A/B ở từng lượt E1. Mỗi lượt có 180 cặp; không gộp hai lượt thành mẫu độc lập. KC từng lượt chưa đạt ngưỡng kiểm định đã định.}
\end{figure}
```

Gộp hai lượt (phân tích hậu nghiệm), Pass tăng từ 88,1% lên 95,6% (+7,5 điểm %, KTC 95% [+3,5; +12,3]); KC tăng từ 48,9% lên 53,6% (+4,7 điểm %, KTC [+0,6; +9,0]). Pass tăng rõ ở cả hai lượt; KC tăng ít hơn, từng lượt chưa đạt ngưỡng p<0,05. Trên thang sinh → biên dịch → nối → thực thi → oracle, bằng chứng nổi bật ở khâu nối/thực thi, không đủ để quy lợi ích riêng cho oracle. Nhánh thấy mã nhưng không được chạy test (gọi tắt là nhánh không chạy thử) được bổ sung theo giao thức, sơ bộ trên 45 instance python-docx (nhánh không chạy thử có một lượt; A và B lấy trung bình hai lượt E1 trên cùng 45 instance; do hạn mức, 13/45 instance của nhánh không chạy thử được sinh ở đợt sau với cùng trình điều khiển, mô hình và cấu hình): Pass của A, nhánh không chạy thử và B lần lượt 84,4/84,4/94,4%; KC 46,7/40,0/55,6%. Nhánh không chạy thử không có phiên chạy test thành công; kết quả gợi ý vai trò của khả năng chạy thử, không tách được mọi cơ chế trên toàn benchmark.

### Kết quả E2

Table: Kết quả E2 trên workspace có lỗi và đối chứng

| Chỉ số | Workspace có lỗi | Đối chứng | p |
|---|---:|---:|---:|
| Chép lỗi | 0/30 | 0/30 | 1 |
| Diệt lỗi cài | 26/30 | 30/30 | 0,125 |
| KC (mô tả) | 15/30 | 20/30 | — |

Cả hai lượt đều pass 30/30, nên không có ca đủ điều kiện xét nhãn chép lỗi; không phát hiện khác biệt, không kết luận tỷ lệ chép lỗi bằng 0 trong tổng thể (KTC chính xác của 0/30: [0;11,6]%). Mẫu chọn lọc, khác máy, tài khoản và ngày chạy; 16/30 mutant thuộc ReturnValue. Không xác minh được agent đã đọc đúng đoạn mutant. Bốn ca mất khả năng diệt lỗi dù vẫn pass, cho thấy pass không đủ đánh giá oracle.

### Kết quả mở rộng: ưu tiên kịch bản

Table: Kết quả nghiên cứu mở rộng với chỉ dẫn ưu tiên kịch bản

| Chỉ số | E2o | E2p |
|---|---:|---:|
| M1 | 245/320 | 280/320 |
| Trượt trên code đúng | 20/320 | 25/320 |
| M2 chép lỗi | 0/320 | 0/320 |

M1 tăng 10,9 điểm % (KTC 95% [+5,4; +16,6], p=0,0007, hoán dấu hai phía theo cụm feature). Đơn vị là cặp đợt–instance, không phải 320 instance khác nhau; có 173 instance. M2 mô tả từ nhãn AI đề xuất trên gói ẩn nhánh, Hoàng duyệt; không kiểm định M2. Báo động giả theo quy ước trượt trên code đúng tăng từ 20 lên 25; không đồng nhất mọi ca trượt với sai oracle. 

### Trả lời RQ2

Cho thấy code đi kèm lợi ích rõ ở khả năng chạy test, nhưng lợi ích KC nhỏ hơn và không đủ tách ảnh hưởng riêng của oracle. Với code có lỗi, E2 chưa phát hiện khác biệt về chép lỗi hoặc diệt lỗi ở mẫu nhỏ; nghiên cứu mở rộng cho thấy chỉ dẫn ưu tiên kịch bản tăng M1, đồng thời cần theo dõi test trượt trên code đúng. Không suy rộng sang model khác hay lỗi thực tế chưa đo.

Nguồn số liệu và cách tái lập các bảng, phép tính: xem phần RQ2 trong phụ lục dữ liệu và mã nguồn.

## Kết quả RQ3




**RQ3:** trong các test đã đạt, Pass và độ phủ dự báo KC tới đâu; mutant sống vì test không chạy tới hay chạy tới mà không kiểm?

Trên thang kết quả, RQ3 là đoạn **đạt (Pass) → bắt được lỗi (KC)**. Trong tập test đã đạt, Pass là hằng số, nên câu hỏi thực chất là: biết test đã đạt thì còn bao nhiêu khả năng nó chưa bắt lỗi, và độ phủ có báo trước được điều đó không.

### Phương pháp

- **Dữ liệu:** E1 hai lượt (180 instance, nhánh A và B) và A+ hai lượt (45 instance). Chỉ xét instance có `passed = true`.
- **P(KC | pass):** số instance đạt KC chia số instance đạt.
- **AUC:** xác suất một instance KC có độ phủ (`coverage_j`) hoặc API F1 (`api_f1`) cao hơn một instance không KC; hai giá trị bằng nhau tính 0,5; 0,5 là không dự báo được. Không tính AUC của `recall`, vì KC xảy ra đúng khi recall bằng 1, nên AUC luôn bằng 1.
- **Mutant sống theo vùng:** với test đạt mà chưa KC, xét mutant sống có nằm trên dòng test chạy qua hay không.
- **Loại bằng chứng:** phần E1 và A+ là *mô tả* (không có phép kiểm định định trước cho RQ3); phần mutant sống theo vùng và cổng 4 trên dữ liệu cũ là *sau khi xem số*; riêng kết quả lượt xác nhận ở mục 5.3.5 là *theo giao thức*.

### Pass chưa đủ: khoảng một nửa test đạt chưa bắt hết lỗi

Table: P(KC | pass) và AUC, gộp hai project.

| Tập | n pass | P(KC \| pass) | AUC coverage J | AUC API F1 |
|---|---|---|---|---|
| E1 lượt 1 / A | 158 | 86/158 (54,4%) | 0,87 | 0,85 |
| E1 lượt 1 / B | 173 | 94/173 (54,3%) | 0,88 | 0,84 |
| E1 lượt 2 / A | 159 | 90/159 (56,6%) | 0,87 | 0,86 |
| E1 lượt 2 / B | 171 | 99/171 (57,9%) | 0,91 | 0,87 |
| A+ lượt 1 | 37 | 23/37 (62,2%) | 0,81 | 0,79 |
| A+ lượt 2 | 34 | 19/34 (55,9%) | 0,83 | 0,75 |

- Ở E1, chỉ 54–58% test đã đạt diệt hết mutant mà test của lập trình viên diệt được. Mức này gần như không đổi giữa hai nhánh và hai lượt. Nhánh thấy code và chạy được test có nhiều test đạt hơn (RQ2), nhưng tỷ lệ KC trong các test đã đạt gần như không đổi.
- Theo project, algorand-sdk thấp hơn python-docx ở lượt 1 (A 47,2% so với 58,1%); ở lượt 2 hai project gần nhau hơn (A 54,7% so với 57,5%). Đường dẫn tới bảng đầy đủ theo từng project nằm ở phụ lục nguồn dữ liệu.
- Khoảng của A+ là 55,9–62,2% trên mẫu nhỏ 45 instance, nên không đọc được chênh lệch so với E1.
- Số liệu lượt 1 được tính độc lập và đối chiếu khớp với kết quả lưu trữ của E1.

### Độ phủ dự báo KC khá tốt, nhưng cần test tham chiếu

AUC của độ phủ là 0,87–0,91 ở E1, và 0,81–0,83 ở A+. AUC của API F1 thấp hơn một chút (0,75–0,87). Nghĩa là trong các test đã đạt, test chạy qua càng giống phần code mà test của lập trình viên chạy qua thì càng có khả năng KC.

Hạn chế khi áp dụng: `coverage_j` là độ giống (Jaccard) giữa dòng mà test sinh ra chạy qua và dòng mà test tham chiếu chạy qua. Khi dùng thật, bộ phận thường không có test tham chiếu, nên chỉ số này không dùng trực tiếp làm cổng được. Đây là lý do cổng 4 dùng mutation trên mẫu nhỏ thay cho độ phủ.

### Mutant sống chủ yếu vì test không chạy tới

Với test đạt mà chưa KC ở E1 (*sau khi xem số*):

Table: Phân loại mutant sống theo vùng trên các test đạt mà chưa KC ở E1 (sau khi xem số).

| Nhóm | Không chạy qua dòng chứa mutant | Đã chạy qua dòng chứa mutant nhưng chưa diệt được |
|---|---|---|
| python-docx | 3394/3636 (93,3%) | 242 (6,7%) |
| algorand-sdk | 887 (68%) | 422 (32%) |

- Ở python-docx, gần như mọi mutant sống nằm ở code mà test không chạy qua. Một kiểu điển hình: test tự dựng tài liệu tối giản thay vì mở tài liệu mẫu, nên không đi qua các nhánh đọc định dạng.
- Ở algorand-sdk, gần một phần ba mutant sống nằm trên dòng test đã chạy qua nhưng chưa bị diệt, chủ yếu là thay giá trị trả về và đảo điều kiện.
- Vì vậy, với hai project này, test hỏng ở khâu bắt lỗi chủ yếu do **thiếu dữ liệu đầu vào và đường đi**, không chủ yếu do **thiếu assertion**. Phép đo chỉ cho biết dòng chứa mutant có được chạy qua hay không; nó không tách được thiếu assertion với trường hợp thay đổi chưa lan tới kết quả mà test quan sát. Kết luận này dựa trên phân tích ca làm sau khi xem số, nên chỉ là gợi ý.

### Cổng 4 trên dữ liệu chưa dùng (lượt xác nhận)

Cổng 4 chạy một mẫu 10 mutant cho mỗi test đã đạt và cảnh báo nếu còn mutant sống. Trên dữ liệu cũ, mẫu k = 10 cảnh báo khoảng 50% lượt không KC, với chi phí khoảng 8% số mutant phải chạy (*sau khi xem số*).

Ở lượt xác nhận (*theo giao thức*), trên 38 cặp chưa dùng:

- P(KC_ngoài | pass): control 15/33, gates 24/38.
- Gates nâng KC_ngoài 15/38 → 24/38 (+9/38, p = 0,0156, KTC 95% [+11,1; +36,8] điểm). Không cặp nào kém đi. Chỉ bảy cụm feature có chênh khác 0, và 0,0156 là giá trị nhỏ nhất phép hoán dấu cho được với số cụm đó.
- Đây là hiệu của cả gói cổng 2, cổng 4 và sửa có giới hạn, tốn thêm khoảng 63% token; không tách riêng cổng 4 (chương 6, mục 6.2).

### Trả lời RQ3

Pass không đủ để tin test bắt lỗi: trong các test đã đạt, chỉ khoảng 54–58% (E1) diệt hết mutant của test tham chiếu (*mô tả*). Độ phủ so với test tham chiếu dự báo KC khá tốt (AUC 0,87–0,91), nhưng cần test tham chiếu nên không dùng trực tiếp làm cổng. Mutant sống chủ yếu vì test không chạy tới code: 93,3% ở python-docx, 68% ở algorand-sdk (*sau khi xem số*). Một cổng chấm mutation trên mẫu nhỏ, kèm phiên sửa, đã nâng KC ngoài mẫu trên dữ liệu chưa dùng (lượt xác nhận, *theo giao thức*).
