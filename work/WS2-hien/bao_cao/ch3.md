# Chương 3. Câu hỏi nghiên cứu, triết lý và đóng góp

Người viết phần 3.2: Nguyễn Thị Thu Hiền · Ngày: 11/12/2026; cập nhật 13/12/2026 · Trạng thái: nháp; 3.1 và 3.3 do Duy viết, để trống có ghi chú.

## 3.1. Bốn câu hỏi nghiên cứu

(Duy viết — chèn bộ RQ1–RQ4 đã chốt ngày 07/12/2026, bảng câu hỏi và chỉ số. Xem `BAN_GIAO.md` BG-01, `README.md`, `PLAN.md` mục 5.)

## 3.2. Triết lý và phương pháp luận

Phần đánh giá (RQ1–RQ3) đi theo hậu thực chứng: đo được nhưng có sai số. Phần thiết kế (RQ4) đi theo Design Science Research. Cả hai buộc mọi kết luận phải nêu điều gì sẽ làm nó sai.

### 3.2.1. Hậu thực chứng: đo được, nhưng có sai số

Không có phép đo nào cho ra "giá trị thật" của chất lượng test: mỗi lượt sinh là một lần lấy mẫu từ model, nhãn benchmark là một cách nhìn. Bốn thực hành đã có: đối chứng cặp trên cùng instance (E1 180 cặp, McNemar chính xác — `results/E1/RESULTS.md`; E2 so với E2ctrl; y1-mo-rong so E2p với E2o); đổi một biến (y1-mo-rong chỉ đổi hai câu prompt — `work/WS1-hoang/y1-mo-rong/giao_thuc.md`; E1 đổi "thấy code" nhưng A và B không tách hoàn toàn khỏi phản hồi — `work/WS6-viet/xac_nhan/giao_thuc.md` mục 1); lặp để đo dao động (E1r2, Aplus2r2 — `work/WS7-duy/stability.md`, `work/WS7-duy/aplus_vs_noise.md`); viết "chưa phát hiện được" thay cho "không có tác dụng" (KillComplete của E1 hai lượt: lượt 1 tăng 4,4 điểm, KTC [−1,1; +10,9], p = 0,096; lượt 2 tăng 5,0 điểm, KTC [+1,0; +9,6], p = 0,064; gộp hai lượt +4,7 điểm, KTC [+0,6; +9,0] — `results/E1rep/RESULTS.md` — là phân tích phụ sau khi xem số).

Sai số không chỉ đến từ ngẫu nhiên. Nhãn benchmark ghi 100% lượt trượt là `assertion_failure`, nhưng đọc từng ca cho thấy 72/73 hỏng ở khâu nối hoặc gọi API (`work/WS2-hien/fail_causes.md`). Kết luận vì vậy phải gắn với cách đo và người đo.

### 3.2.2. Bác bỏ được

Theo Popper \cite{popper1959logic}, một giả thuyết chỉ có nội dung khoa học nếu nêu được quan sát nào sẽ bác bỏ nó. Với "đặc tả UT giúp test bắt lỗi", điều kiện viết trước là: nếu khác biệt KillComplete giữa A+ và A không vượt mức hai lượt A tự khác nhau thì kết luận là "chưa phát hiện được", không phải "A+ không giúp gì" (`work/WS7-duy/aplus_vs_noise.md`; điều kiện đã ghi trong `work/WS7-duy/TASK.md` Việc 3, commit 20/11/2026, trước khi có kết quả Aplus2). BG-08 viết trước: chỉ khi p < 0,05 và hiệu > 0 mới nói "có bằng chứng cải thiện" (`work/WS6-viet/xac_nhan/giao_thuc.md` mục 6). Điều kiện viết sau khi đã thấy số chỉ là thăm dò (`work/WS1-hoang/quan_sat/README.md`).

### 3.2.3. Đăng ký trước và khoá phân tích

Cần phân biệt hai cơ chế. **Đăng ký trước khi sinh**: y1-mo-rong có `work/WS1-hoang/y1-mo-rong/giao_thuc.md` commit ngày 28/11/2026, trước khi sinh; quy tắc quyết định sau pilot cũng viết trước. BG-08 tính mốc đăng ký là commit được merge vào `main` trước phiên model đầu tiên, không phải ngày soạn (`work/WS6-viet/xac_nhan/giao_thuc.md`). **Khoá giao thức phân tích trước khi mở kết quả**: E2 sinh test ngày 21/11 và 22/11, còn `work/WS2-hien/e2-protocol.md` commit tối 22/11; giao thức phân tích được chốt khi kết quả còn khoá, chưa ai mở cho tới khi nhãn được chốt (`AGENTS.md` quy tắc 7) — đây không phải đăng ký trước khi sinh. Cả hai đều để tách phân tích xác nhận khỏi phân tích thăm dò; đăng ký trước không làm dữ liệu độc lập hơn, nó chỉ chặn việc đổi phép phân tích sau khi thấy số.

### 3.2.4. Bộ kiểm chứng bốn cổng theo Design Science Research

Theo Hevner và cộng sự \cite{hevner2004design} và Peffers và cộng sự \cite{peffers2007design}, một artifact được đánh giá bằng cách trình diễn trên bài toán thật rồi đo. Vấn đề: 72/73 lượt trượt hỏng ở khâu nối hoặc gọi API; đây là nút chặn đầu tiên, còn phép kiểm ở bước trượt của các ca đó chưa được thực hiện (BG-05). Mục tiêu: giảm lỗi nối, tăng KillComplete, đo được chi phí. Thiết kế: bốn cổng — lọc đặc tả (1), luật tĩnh và sandbox (2), ràng buộc oracle ở prompt (3), chấm mẫu mutation k = 10 (4); cổng 2 và 4 có bản đóng băng trong `work/WS6-viet/xac_nhan/gates.py`. Trình diễn trên dữ liệu cũ: `work/WS1-hoang/quan_sat/` cho biết trần lợi ích; cổng 1 trên 7 instance được chọn sau khi thấy A+ kém ở đó nên là ước lượng lạc quan. Sẽ đánh giá trên dữ liệu mới: BG-09 trên 40 instance đăng ký trước (sinh 16/12, phân tích 20/12, với điều kiện BG-08 đã gộp và được duyệt trước phiên model đầu tiên), trong đó 2 instance `v2algodclient_responses.feature:55` và `:95` không có đặc tả UT vì công cụ BA chạm trần 20 lượt gọi, nên còn 38 cặp; và BG-10 với người phát triển công cụ ở bộ phận (1 người, dự kiến 23/12). Kết quả âm vẫn là kết quả: nếu cổng không cải thiện KillComplete ngoài mẫu thì artifact bị bác bỏ ở dạng hiện tại.

### 3.2.5. Tam giác hoá

Số định lượng được giải thích bằng đọc từng ca và mã hoá đặc tả UT; dữ liệu định tính giải thích số, không thay số. Số: E1, A+, E2, y1-mo-rong. Đọc ca: 73 ca trượt (`work/WS2-hien/fail_causes.md`). Mã hoá: 415 ca UT theo bộ 5 nhãn của codebook (dữ liệu dùng 4 nhãn, không có `ca_loi` — `work/WS3-thuyanh/ut_codes.csv`), đo lại trên 51 ca với κ = 0,63 (mức "vừa phải"); trước khi thống nhất có 9 ca lệch, sau khi thống nhất 0 ca lệch (BG-16; `work/WS3-thuyanh/agreement.md`). Ví dụ: nhãn benchmark nói 100% là `assertion_failure`, nhưng đọc 73 ca mới thấy 72/73 là lỗi nối — con số là số đếm, lý do là kết quả đọc ca. Ngược lại, 6 ca ranh giới vẫn nằm trong tổng 73. Tam giác hoá không xoá thiên lệch chọn mẫu: mẫu A+ (Aplus2) được chọn trước theo feature (seed 20261120, `results/Aplus2/README.md`), không phải sau khi thấy A+ kém; chỉ 7 instance của cổng 1 được chọn sau khi xem số (`work/WS1-hoang/quan_sat/cong1.md`), nên thiên lệch nằm ở ước lượng cổng 1, không ở so sánh A+ với A.

### 3.2.6. Kết

Ba nguyên tắc — số có khoảng tin cậy, giả thuyết có điều kiện bác bỏ, xác nhận tách khỏi thăm dò — ràng buộc lẫn nhau. Phạm vi hẹp (hai dự án, một model, một đến hai lượt) là lý do các kết luận được viết ở dạng "chưa phát hiện được", không phải chân lý chung.

## 3.3. Đóng góp C1–C4

(Duy viết — chèn bảng C1–C4 đã chốt 07/12, kèm loại bằng chứng lấy từ `EXPERIMENTS.md`. Xem `BAN_GIAO.md` BG-04 và `work/WS7-duy/dong_gop.md`.)
