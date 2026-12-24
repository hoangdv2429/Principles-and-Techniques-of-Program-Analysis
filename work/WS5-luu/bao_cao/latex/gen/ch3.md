# Câu hỏi nghiên cứu, triết lý và đóng góp

## Bốn câu hỏi nghiên cứu

Bốn RQ đặt trên **thang kết quả** của một test do agent sinh: đặc tả → sinh → biên dịch → nối (binding) → thực thi → assertion → đạt (Pass) → bắt được lỗi (KC). "Khâu" trong RQ1 là khâu của thang này, không phải khâu của quy trình tài liệu ở bộ phận.

Table: Bốn câu hỏi nghiên cứu (RQ1–RQ4), đoạn trên thang kết quả, chỉ số và dữ liệu.

| RQ | Câu hỏi | Đoạn trên thang | Chỉ số | Dữ liệu |
|---|---|---|---|---|
| RQ1 | Khi agent chuyển yêu cầu thành test chạy được, test hỏng ở khâu nào trên thang sinh → biên dịch → nối → thực thi → oracle, với tỷ lệ bao nhiêu? | sinh → đạt | tỷ lệ theo khâu, Pass@1 | E1, A+, DevBench |
| RQ2 | Thấy code (đúng hoặc có lỗi) và chỉ dẫn "kịch bản là chuẩn" thay đổi Pass, KC, tỷ lệ bắt lỗi cài và tỷ lệ chép lỗi ra sao? | cả thang, đổi một điều kiện | Pass, KC, M1, chép lỗi, báo động giả | E1 2 lượt, E2, thí nghiệm chỉ dẫn "kịch bản là chuẩn" |
| RQ3 | Trong các test đã đạt, Pass và độ phủ dự báo KC tới đâu; mutant sống vì test không chạy tới hay chạy tới mà không kiểm? | đạt → bắt lỗi | P(KC \| pass), AUC, mutant sống theo vùng | E1, A+, cổng 4, lượt xác nhận |
| RQ4 | Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao? | đặc tả → bắt lỗi, cộng tầng bộ phận | KC của A, A+, A+ sau cổng; token, thời gian; Likert | hai lượt A+ trên 45 instance, lượt xác nhận, ý kiến ban đầu của bộ phận (phiếu một người) |

RQ1–RQ3 là câu hỏi đánh giá trên benchmark công khai. RQ4 là câu hỏi triển khai: nó nối kết quả benchmark với công cụ của bộ phận và với ý kiến của người phát triển công cụ. Bộ RQ này chốt ngày 07/12/2026 và thay bộ RQ ngày 17/11; câu hỏi về lan truyền thay đổi yêu cầu trước đó đã được loại khỏi phạm vi nghiên cứu.

Mỗi RQ được trả lời theo khung **phương pháp → kết quả → trả lời** ở chương 5 và 6. Mỗi kết quả ghi loại bằng chứng (chương 4, mục 4.5).

## Triết lý và phương pháp luận

Phần đánh giá (RQ1–RQ3) tuân theo lập trường hậu thực chứng: kết quả đo được nhưng luôn có sai số. Phần thiết kế (RQ4) tuân theo Design Science Research. Ở cả hai phần, mỗi kết luận đều phải chỉ rõ điều kiện nào sẽ bác bỏ nó.

**Liên hệ với học phần IT5440.** Các phép đo của đề tài dựa trên bốn khái niệm ở Chương 9 (kiểm thử) của học phần:

- **Oracle** (mục 9.8 của học phần) quyết định một kết quả là đúng hay sai. Với test sinh từ yêu cầu, giá trị mong đợi phải lấy từ yêu cầu, không lấy từ mã nguồn. RQ1 dựa vào đó để tách lỗi ở khâu oracle khỏi lỗi ở khâu nối; RQ2 xét agent có chép lỗi của mã nguồn vào giá trị mong đợi hay không.
- **Độ bao phủ** (mục 9.3–9.4) đo phần mã được chạy qua, chưa phải phần mã được kiểm. Vì vậy RQ3 không coi độ phủ là bằng chứng test tốt, mà đo xem độ phủ so với test tham chiếu dự báo khả năng bắt lỗi tới đâu.
- **Kiểm thử đột biến** (mục 9.5) cấy lỗi nhỏ vào mã nguồn rồi xem test có phát hiện được không. Đây là nền của KillComplete, dùng ở RQ2, RQ3 và RQ4, và của cổng 4 trong bộ kiểm chứng.
- **Độ đầy đủ** (mục 9.10) hỏi một bộ test tốt tới đâu và đo bằng thước nào. RQ3 đặt Pass và độ phủ cạnh KillComplete trên cùng các test đã đạt để trả lời.

Điểm chung của bốn khái niệm là test chạy đạt và phủ nhiều mã vẫn chưa đủ; phải đo khả năng bắt lỗi. Phần còn lại của mục 3.2 trình bày cách đề tài rút kết luận từ các phép đo này.

### Hậu thực chứng: đo được, nhưng có sai số

Không có phép đo nào cho ra "giá trị thật" của chất lượng test: mỗi lượt sinh là một lần lấy mẫu từ mô hình và nhãn benchmark chỉ phản ánh một cách nhìn. Đề tài áp dụng bốn thực hành. Thứ nhất là đối chứng cặp trên cùng instance (E1 180 cặp, kiểm định McNemar chính xác; E2 so sánh với nhánh đối chứng; thí nghiệm chỉ dẫn “kịch bản là chuẩn” so sánh E2p với E2o). Thứ hai là mỗi thí nghiệm chỉ đổi một điều kiện, có thể gồm nhiều yếu tố (thí nghiệm chỉ dẫn “kịch bản là chuẩn” chỉ thay đổi hai câu trong prompt; E1 thay đổi điều kiện "thấy mã nguồn", gồm cả thấy code lẫn chạy được test, nên A và B không tách hoàn toàn khỏi phản hồi). Thứ ba là lặp lại để đo mức dao động (lượt 2 của E1 và lượt 2 của A+ trên 45 instance). Thứ tư là sử dụng cách diễn đạt "chưa phát hiện được" thay vì "không có tác dụng": đối với KillComplete của E1, lượt 1 tăng 4,4 điểm (KTC [−1,1; +10,9], p = 0,096), lượt 2 tăng 5,0 điểm (KTC [+1,0; +9,6], p = 0,064); khi gộp hai lượt, kết quả tăng 4,7 điểm (KTC [+0,6; +9,0]) nhưng đây là phân tích phụ được thực hiện sau khi xem số liệu.

Sai số không chỉ đến từ yếu tố ngẫu nhiên. Mặc dù nhãn benchmark ghi 100% lượt trượt là `assertion_failure`, việc đọc từng trường hợp cho thấy 72/73 trường hợp hỏng ở khâu nối hoặc gọi API. Do đó, mỗi kết luận phải gắn với phương pháp đo và người đo. Đường dẫn dữ liệu, giao thức và script của các phân tích trong mục này nằm ở phụ lục nguồn dữ liệu.

### Bác bỏ được

Theo Popper \cite{popper1959logic}, một giả thuyết chỉ có nội dung khoa học nếu nêu được quan sát nào sẽ bác bỏ nó. Điều kiện viết trước của giao thức lượt xác nhận quy định chỉ khi p < 0,05 và hiệu dương mới được kết luận "có bằng chứng cải thiện". Đối với giả thuyết "đặc tả UT giúp test phát hiện lỗi tốt hơn", phép so sánh A+ với mức dao động của A được định nghĩa **sau khi xem số liệu**, nên chỉ là phân tích thăm dò, không phải điều kiện viết trước; kết luận "chưa phát hiện được" từ phép so sánh này chỉ có giá trị mô tả. Các điều kiện được xác định sau khi quan sát số liệu cũng chỉ mang tính thăm dò.

### Đăng ký trước và khoá phân tích

Cần phân biệt hai cơ chế. **Đăng ký trước khi sinh:** thí nghiệm chỉ dẫn “kịch bản là chuẩn” có giao thức được commit ngày 28/11/2026, trước khi sinh; quy tắc quyết định sau thí điểm cũng được viết trước. Theo cách tính của giao thức lượt xác nhận, mốc đăng ký là commit được hợp nhất vào nhánh chính trước phiên làm việc đầu tiên với mô hình, không phải ngày soạn thảo. **Khoá giao thức phân tích trước khi mở kết quả:** E2 sinh test ngày 21/11 và 22/11, trong khi giao thức phân tích được commit tối 22/11; giao thức này được chốt khi kết quả vẫn còn khoá và chưa được mở cho tới khi nhãn được chốt. Đây không phải đăng ký trước khi sinh. Cả hai cơ chế đều nhằm tách phân tích xác nhận khỏi phân tích thăm dò; đăng ký trước không làm dữ liệu trở nên độc lập hơn mà chỉ ngăn việc thay đổi phép phân tích sau khi đã xem số liệu.

### Bộ kiểm chứng bốn cổng theo Design Science Research

Theo Hevner và cộng sự \cite{hevner2004design} và Peffers và cộng sự \cite{peffers2007design}, một artifact được đánh giá bằng cách trình diễn trên bài toán thực tế rồi đo lường. Đề tài xuất phát từ vấn đề 72/73 lượt trượt hỏng ở khâu nối hoặc gọi API; đây là điểm nghẽn đầu tiên và nguyên nhân trực tiếp được phân loại là lỗi gọi API/framework. Mục tiêu của đề tài là giảm lỗi nối, tăng KillComplete và đo được chi phí. Thiết kế gồm bốn cổng: lọc đặc tả (1), áp dụng luật tĩnh và sandbox (2), ràng buộc oracle trong prompt (3), chấm mẫu mutation với k = 10 (4); cổng 2 và cổng 4 có bản đóng băng trong gói phân tích của nhóm. Trên dữ liệu cũ, phân tích quan sát cung cấp ước lượng trần lợi ích; do cổng 1 được đánh giá trên 7 instance được chọn sau khi nhận thấy A+ thực hiện kém ở các instance này, kết quả là một ước lượng lạc quan.

Trên dữ liệu mới, lượt xác nhận theo giao thức viết trước đã có kết quả. Mẫu đăng ký gồm 40 instance; hai instance không có đặc tả UT do công cụ BA tạo sinh chạm trần 20 lượt gọi được loại đối xứng, còn lại 38 cặp. Trên 38 cặp này, KC_ngoài (chỉ số chính) tăng từ 15/38 lên 24/38, tương ứng mức tăng +23,68 điểm phần trăm (9 cặp cải thiện, 29 cặp giữ nguyên, không cặp nào suy giảm); mức tăng này là của cả gói cổng 2, cổng 4 và bước sửa, tốn thêm khoảng 63% token. Kiểm định hoán dấu hai phía theo cụm feature cho p = 0,015625 (= 2/128), đúng bằng giá trị nhỏ nhất phép kiểm này cho được khi chỉ có bảy cụm có tổng chênh khác 0; khoảng tin cậy 95% theo bootstrap cụm phân tầng theo dự án là [+11,11; +36,84]. Pass tăng từ 33/38 lên 38/38; recall ngoài mẫu trung bình trên các test pass tăng từ 82,35% (n = 33) lên 97,05% (n = 38). Đánh đổi của thiết kế là tổng số token sinh/sửa quan sát được ở nhánh gates cao hơn nhánh control khoảng 63% (9.026.788 so với 5.539.572; còn một phiên của nhánh gates thiếu số liệu token), cùng thời gian chạy các cổng; dữ liệu hiện tại không tách được hiệu ứng riêng của cổng 2 và cổng 4. Kết quả này là bằng chứng trên benchmark với một mô hình và hai dự án, chưa phải bằng chứng về hiệu quả triển khai tại bộ phận.

Đối với đánh giá của bộ phận, phiếu đánh giá và quy tắc chọn ca cho người phát triển công cụ ở bộ phận (một người) đã được duyệt ngày 12/12, trước báo cáo kết quả tổng hợp của lượt xác nhận (14/12). Lúc duyệt, kho đã có kết quả thô của 20 trong 38 cặp. Gói đánh giá được gửi ngày 16/12; phiếu trả lời đã về ngày 16/12, trước hạn 10:00 ngày 18/12, và được trình bày ở chương 6. Phiếu do một người chấm, cũng là người phát triển công cụ, nên kết quả phiếu chỉ là ý kiến ban đầu. Điều kiện bác bỏ ghi trước là các cổng không cải thiện KC_ngoài; lượt xác nhận không rơi vào điều kiện này.

### Tam giác hoá

Các kết quả định lượng được giải thích bằng việc đọc từng trường hợp và mã hoá đặc tả UT; dữ liệu định tính góp phần giải thích số liệu chứ không thay thế số liệu. Nguồn số gồm E1, A+, E2 và thí nghiệm chỉ dẫn “kịch bản là chuẩn”. Việc đọc từng trường hợp bao gồm 73 trường hợp trượt. Việc mã hoá bao gồm 415 ca UT theo bộ 5 nhãn của codebook (dữ liệu thực tế dùng 4 nhãn, không có nhãn `ca_loi`); mã hoá lại trên 51 ca đạt κ = 0,63 (mức "vừa phải"); trước khi thống nhất có 9 ca lệch, sau khi thống nhất không còn ca lệch nào. Ví dụ, nhãn benchmark ghi 100% là `assertion_failure`, nhưng việc đọc 73 trường hợp cho thấy 72/73 là lỗi nối: con số là kết quả đếm, còn lý do đến từ việc đọc từng trường hợp. Ngược lại, 6 ca ranh giới vẫn nằm trong tổng 73. Tam giác hoá không xoá bỏ thiên lệch chọn mẫu: mẫu A+ 45 instance được chọn trước theo feature (seed 20261120), không phải sau khi nhận thấy A+ thực hiện kém; chỉ 7 instance của cổng 1 được chọn sau khi xem số liệu, nên thiên lệch nằm ở ước lượng cho cổng 1, không nằm ở so sánh A+ với A.

### Kết luận

Ba nguyên tắc — số liệu đi kèm khoảng tin cậy, giả thuyết có điều kiện bác bỏ và tách biệt xác nhận với thăm dò — ràng buộc lẫn nhau. Phạm vi hẹp (hai dự án, một mô hình, một đến hai lượt) là lý do các kết luận được trình bày dưới dạng "chưa phát hiện được" thay vì khẳng định chân lý chung.

## Đóng góp

Bốn đóng góp chính được chốt ngày 07/12. Mỗi đóng góp gắn với RQ và ghi loại bằng chứng của số chính; bảng đối chiếu nguồn số liệu đầy đủ nằm ở phụ lục nguồn dữ liệu.

Table: Bốn đóng góp chính (C1–C4), RQ tương ứng, bằng chứng và loại bằng chứng.

| | Đóng góp | RQ | Bằng chứng chính | Loại bằng chứng |
|---|---|---|---|---|
| C1 | Khi agent thấy code và chạy được test, Pass tăng ở cả hai lượt, chủ yếu nhờ nối đúng framework và API; chưa tách được hai yếu tố. Thử sơ bộ: thấy code mà không chạy test thì Pass bằng mức che code | RQ1, RQ2 | Pass tăng ở cả hai lượt E1 (158 → 173 và 159 → 171 trên 180, p < 0,001); KC từng lượt chưa đạt p < 0,05 (0,096 và 0,064), gộp hai lượt +4,7 điểm [+0,6; +9,0]; nhánh thấy code nhưng không được chạy test: Pass về mức A | *theo giao thức* (từng lượt); gộp *sau khi xem số*; nhánh không chạy test sơ bộ, 1 lượt |
| C2 | Nhãn của benchmark che khâu thất bại thật; một luật tĩnh có trần lợi ích | RQ1, RQ3 | 73/73 lượt trượt mang nhãn `assertion_failure`, 72/73 thật ra hỏng ở khâu gọi API hoặc framework (E1 hai lượt và A+); luật tĩnh `context.table` là trần lợi ích | nhãn: *mô tả*; luật tĩnh: *sau khi xem số* |
| C3 | Trên code có lỗi cài, chỉ dẫn "kịch bản là chuẩn" tăng tỷ lệ bắt lỗi mà không tăng chép lỗi | RQ2 | M1 245/320 → 280/320 (+10,9 điểm, [+5,4; +16,6]); trượt trên code đúng 20/320 → 25/320; chép lỗi 0 và 0 (một người duyệt) | M1: *theo giao thức*; báo động giả, chép lỗi: *mô tả* |
| C4 | Đánh giá đặc tả UT của công cụ BA tạo sinh bằng KillComplete và mức dao động giữa lượt, kèm thiết kế bộ kiểm chứng 4 cổng (trong đó cổng 2 và cổng 4 được kiểm chứng cùng nhau trên các cặp chưa dùng) | RQ4 | A+ so với A trên 45 instance: chưa phát hiện khác biệt vượt mức dao động; lượt xác nhận trên 38 cặp chưa dùng: KC_ngoài 15/38 → 24/38 (+9/38, p = 0,0156, mức nhỏ nhất phép hoán dấu cho được với bảy cụm có chênh); mức tăng là của cả gói cổng 2, cổng 4 và bước sửa, tốn thêm khoảng 63% token | A+: *sau khi xem số*; lượt xác nhận: *theo giao thức* |

Ba lưu ý khi đọc bảng:

- C1 không nói "KC tăng có ý nghĩa". Từng lượt riêng chưa đạt ngưỡng, và phép gộp là phân tích phụ.
- C3 luôn đi kèm cái giá báo động giả, và nhãn chép lỗi chỉ có một người duyệt.
- C4 không nói đặc tả UT "không giúp" hay "làm kém đi". Hiệu ở lượt xác nhận là của cả quy trình cổng + sửa + phản hồi, không riêng của đặc tả hay của một cổng. Kết luận C1, C3 mới kiểm trên một model (gpt-6.1-sol); xem mục 7.4.
