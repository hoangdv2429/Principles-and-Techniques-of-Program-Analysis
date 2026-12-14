# Câu hỏi nghiên cứu, triết lý và đóng góp

## Bốn câu hỏi nghiên cứu

Bốn RQ đặt trên **thang kết quả** của một test do agent sinh: đặc tả → sinh → biên dịch → nối (binding) → thực thi → assertion → đạt (Pass) → bắt được lỗi (KC). "Khâu" trong RQ1 là khâu của thang này, không phải khâu của quy trình tài liệu ở bộ phận.

| RQ | Câu hỏi | Đoạn trên thang | Chỉ số | Dữ liệu |
|---|---|---|---|---|
| RQ1 | Khi agent chuyển yêu cầu thành test chạy được, test hỏng ở khâu nào trên thang sinh → biên dịch → nối → thực thi → oracle, với tỷ lệ bao nhiêu? | sinh → đạt | tỷ lệ theo khâu, Pass@1 | E1, A+, DevBench |
| RQ2 | Thấy code (đúng hoặc có lỗi) và chỉ dẫn "kịch bản là chuẩn" thay đổi Pass, KC, tỷ lệ bắt lỗi cài và tỷ lệ chép lỗi ra sao? | cả thang, đổi một biến | Pass, KC, M1, chép lỗi, báo động giả | E1 2 lượt, E2, y1-mo-rong |
| RQ3 | Trong các test đã đạt, Pass và độ phủ dự báo KC tới đâu; mutant sống vì test không chạy tới hay chạy tới mà không kiểm? | đạt → bắt lỗi | P(KC \| pass), AUC, mutant sống theo vùng | E1, A+, cổng 4, BG-09 |
| RQ4 | Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao? | đặc tả → bắt lỗi, cộng tầng bộ phận | KC của A, A+, A+ sau cổng; token, thời gian; Likert | Aplus2, Aplus2r2, BG-09, BG-10 |

RQ1–RQ3 là câu hỏi đánh giá trên benchmark công khai. RQ4 là câu hỏi triển khai: nó nối kết quả benchmark với công cụ của bộ phận và với ý kiến của người phát triển công cụ. Bộ RQ này chốt ngày 07/12/2026 và thay bộ RQ ngày 17/11. RQ4 cũ (lan truyền thay đổi yêu cầu, E3) đã bỏ (`PLAN.md` mục 5).

Mỗi RQ được trả lời theo khung **phương pháp → kết quả → trả lời** ở chương 5 và 6. Mỗi kết quả ghi loại bằng chứng (chương 4, mục 4.5).

## Triết lý và phương pháp luận

Phần đánh giá (RQ1–RQ3) đi theo hậu thực chứng: đo được nhưng có sai số. Phần thiết kế (RQ4) đi theo Design Science Research. Cả hai buộc mọi kết luận phải nêu điều gì sẽ làm nó sai.

### Hậu thực chứng: đo được, nhưng có sai số

Không có phép đo nào cho ra "giá trị thật" của chất lượng test: mỗi lượt sinh là một lần lấy mẫu từ model, nhãn benchmark là một cách nhìn. Bốn thực hành đã có: đối chứng cặp trên cùng instance (E1 180 cặp, McNemar chính xác — `results/E1/RESULTS.md`; E2 so với E2ctrl; y1-mo-rong so E2p với E2o); đổi một biến (y1-mo-rong chỉ đổi hai câu prompt — `work/WS1-hoang/y1-mo-rong/giao_thuc.md`; E1 đổi "thấy code" nhưng A và B không tách hoàn toàn khỏi phản hồi — `work/WS6-viet/xac_nhan/giao_thuc.md` mục 1); lặp để đo dao động (E1r2, Aplus2r2 — `work/WS7-duy/stability.md`, `work/WS7-duy/aplus_vs_noise.md`); viết "chưa phát hiện được" thay cho "không có tác dụng" (KillComplete của E1 hai lượt: lượt 1 tăng 4,4 điểm, KTC [−1,1; +10,9], p = 0,096; lượt 2 tăng 5,0 điểm, KTC [+1,0; +9,6], p = 0,064; gộp hai lượt +4,7 điểm, KTC [+0,6; +9,0] — `results/E1rep/RESULTS.md` — là phân tích phụ sau khi xem số).

Sai số không chỉ đến từ ngẫu nhiên. Nhãn benchmark ghi 100% lượt trượt là `assertion_failure`, nhưng đọc từng ca cho thấy 72/73 hỏng ở khâu nối hoặc gọi API (`work/WS2-hien/fail_causes.md`). Kết luận vì vậy phải gắn với cách đo và người đo.

### Bác bỏ được

Theo Popper \cite{popper1959logic}, một giả thuyết chỉ có nội dung khoa học nếu nêu được quan sát nào sẽ bác bỏ nó. Với "đặc tả UT giúp test bắt lỗi", điều kiện viết trước là: nếu khác biệt KillComplete giữa A+ và A không vượt mức hai lượt A tự khác nhau thì kết luận là "chưa phát hiện được", không phải "A+ không giúp gì" (`work/WS7-duy/aplus_vs_noise.md`; điều kiện đã ghi trong `work/WS7-duy/TASK.md` Việc 3, commit 20/11/2026, trước khi có kết quả Aplus2). BG-08 viết trước: chỉ khi p < 0,05 và hiệu > 0 mới nói "có bằng chứng cải thiện" (`work/WS6-viet/xac_nhan/giao_thuc.md` mục 6). Điều kiện viết sau khi đã thấy số chỉ là thăm dò (`work/WS1-hoang/quan_sat/README.md`).

### Đăng ký trước và khoá phân tích

Cần phân biệt hai cơ chế. **Đăng ký trước khi sinh**: y1-mo-rong có `work/WS1-hoang/y1-mo-rong/giao_thuc.md` commit ngày 28/11/2026, trước khi sinh; quy tắc quyết định sau pilot cũng viết trước. BG-08 tính mốc đăng ký là commit được merge vào `main` trước phiên model đầu tiên, không phải ngày soạn (`work/WS6-viet/xac_nhan/giao_thuc.md`). **Khoá giao thức phân tích trước khi mở kết quả**: E2 sinh test ngày 21/11 và 22/11, còn `work/WS2-hien/e2-protocol.md` commit tối 22/11; giao thức phân tích được chốt khi kết quả còn khoá, chưa ai mở cho tới khi nhãn được chốt (`AGENTS.md` quy tắc 7) — đây không phải đăng ký trước khi sinh. Cả hai đều để tách phân tích xác nhận khỏi phân tích thăm dò; đăng ký trước không làm dữ liệu độc lập hơn, nó chỉ chặn việc đổi phép phân tích sau khi thấy số.

### Bộ kiểm chứng bốn cổng theo Design Science Research

Theo Hevner và cộng sự \cite{hevner2004design} và Peffers và cộng sự \cite{peffers2007design}, một artifact được đánh giá bằng cách trình diễn trên bài toán thật rồi đo. Vấn đề: 72/73 lượt trượt hỏng ở khâu nối hoặc gọi API; đây là nút chặn đầu tiên, còn phép kiểm ở bước trượt của các ca đó chưa được thực hiện (BG-05). Mục tiêu: giảm lỗi nối, tăng KillComplete, đo được chi phí. Thiết kế: bốn cổng — lọc đặc tả (1), luật tĩnh và sandbox (2), ràng buộc oracle ở prompt (3), chấm mẫu mutation k = 10 (4); cổng 2 và 4 có bản đóng băng trong `work/WS6-viet/xac_nhan/gates.py`. Trình diễn trên dữ liệu cũ: `work/WS1-hoang/quan_sat/` cho biết trần lợi ích; cổng 1 trên 7 instance được chọn sau khi thấy A+ kém ở đó nên là ước lượng lạc quan. Sẽ đánh giá trên dữ liệu mới: BG-09 trên 40 instance đăng ký trước (sinh 16/12, phân tích 20/12, với điều kiện BG-08 đã gộp và được duyệt trước phiên model đầu tiên), trong đó 2 instance `v2algodclient_responses.feature:55` và `:95` không có đặc tả UT vì công cụ BA chạm trần 20 lượt gọi, nên còn 38 cặp; và BG-10 với người phát triển công cụ ở bộ phận (1 người, dự kiến 23/12). Kết quả âm vẫn là kết quả: nếu cổng không cải thiện KillComplete ngoài mẫu thì artifact bị bác bỏ ở dạng hiện tại.

### Tam giác hoá

Số định lượng được giải thích bằng đọc từng ca và mã hoá đặc tả UT; dữ liệu định tính giải thích số, không thay số. Số: E1, A+, E2, y1-mo-rong. Đọc ca: 73 ca trượt (`work/WS2-hien/fail_causes.md`). Mã hoá: 415 ca UT theo bộ 5 nhãn của codebook (dữ liệu dùng 4 nhãn, không có `ca_loi` — `work/WS3-thuyanh/ut_codes.csv`), đo lại trên 51 ca với κ = 0,63 (mức "vừa phải"); trước khi thống nhất có 9 ca lệch, sau khi thống nhất 0 ca lệch (BG-16; `work/WS3-thuyanh/agreement.md`). Ví dụ: nhãn benchmark nói 100% là `assertion_failure`, nhưng đọc 73 ca mới thấy 72/73 là lỗi nối — con số là số đếm, lý do là kết quả đọc ca. Ngược lại, 6 ca ranh giới vẫn nằm trong tổng 73. Tam giác hoá không xoá thiên lệch chọn mẫu: mẫu A+ (Aplus2) được chọn trước theo feature (seed 20261120, `results/Aplus2/README.md`), không phải sau khi thấy A+ kém; chỉ 7 instance của cổng 1 được chọn sau khi xem số (`work/WS1-hoang/quan_sat/cong1.md`), nên thiên lệch nằm ở ước lượng cổng 1, không ở so sánh A+ với A.

### Kết

Ba nguyên tắc — số có khoảng tin cậy, giả thuyết có điều kiện bác bỏ, xác nhận tách khỏi thăm dò — ràng buộc lẫn nhau. Phạm vi hẹp (hai dự án, một model, một đến hai lượt) là lý do các kết luận được viết ở dạng "chưa phát hiện được", không phải chân lý chung.

## Đóng góp

Bốn đóng góp do Hoàng chốt ngày 07/12. Mỗi đóng góp gắn với RQ và ghi loại bằng chứng của số chính. Bảng số đầy đủ ở `work/WS7-duy/dong_gop.md`.

| | Đóng góp | RQ | Bằng chứng chính | Loại bằng chứng |
|---|---|---|---|---|
| C1 | Lợi ích của việc cho agent thấy code đến chủ yếu qua việc được chạy test: test nối đúng framework và API. Thấy code mà không chạy test thì Pass bằng mức che code | RQ1, RQ2 | Pass tăng ở cả hai lượt E1 (158 → 173 và 159 → 171 trên 180, p < 0,001); KC từng lượt chưa đạt p < 0,05 (0,096 và 0,064), gộp hai lượt +4,7 điểm [+0,6; +9,0]; B-norun: Pass về mức A | *theo giao thức* (từng lượt); gộp *sau khi xem số*; B-norun sơ bộ, 1 lượt |
| C2 | Nhãn của benchmark che khâu thất bại thật; một luật tĩnh có trần lợi ích | RQ1, RQ3 | 73/73 lượt trượt mang nhãn `assertion_failure`, 72/73 thật ra hỏng ở khâu gọi API hoặc framework (E1 hai lượt và A+); luật tĩnh `context.table` là trần lợi ích | nhãn: *mô tả*; luật tĩnh: *sau khi xem số* |
| C3 | Trên code có lỗi cài, chỉ dẫn "kịch bản là chuẩn" tăng tỷ lệ bắt lỗi mà không tăng chép lỗi | RQ2 | M1 245/320 → 280/320 (+10,9 điểm, [+5,4; +16,6]); trượt trên code đúng 20/320 → 25/320; chép lỗi 0 và 0 (một người duyệt) | M1: *theo giao thức*; báo động giả, chép lỗi: *mô tả* |
| C4 | Đánh giá đặc tả UT của công cụ BA tạo sinh bằng KillComplete và mức dao động giữa lượt, kèm bộ kiểm chứng 4 cổng | RQ4 | A+ so với A trên 45 instance: chưa phát hiện khác biệt vượt mức dao động; BG-09 trên 38 cặp chưa dùng: KC_ngoài 15/38 → 24/38 (+9/38, p = 0,0156) | A+: *sau khi xem số*; BG-09: *theo giao thức* |

Ba lưu ý khi đọc bảng:

- C1 không nói "KC tăng có ý nghĩa". Từng lượt riêng chưa đạt ngưỡng, và phép gộp là phân tích phụ.
- C3 luôn đi kèm cái giá báo động giả, và nhãn chép lỗi chỉ có một người duyệt.
- C4 không nói đặc tả UT "không giúp" hay "làm kém đi". Hiệu ở BG-09 là của cả quy trình cổng + sửa + phản hồi, không riêng của đặc tả hay của một cổng. Kết luận C1, C3 mới kiểm trên một model (gpt-6.1-sol); xem 7.4.
