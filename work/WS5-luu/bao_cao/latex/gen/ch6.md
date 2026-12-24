# Đặc tả UT và bộ kiểm chứng bốn cổng (RQ4)

## A+ và đặc tả UT



Phần này trả lời nửa đầu của RQ4: đặc tả UT của công cụ BA tạo sinh, **trước** bộ kiểm chứng, có làm test bắt lỗi tốt hơn không. Phần sau trình bày bộ kiểm chứng (mục 6.2), DevBench (mục 6.3) và đánh giá tại bộ phận (mục 6.4).

Mọi số trong phần này đều chạy lại được bằng script; nguồn số liệu và cách tái lập: xem phần RQ4 (đặc tả UT) trong phụ lục dữ liệu và mã nguồn.

### Câu hỏi

Công cụ BA tạo sinh đang được bộ phận phát triển có một bước viết đặc tả UT: từ yêu cầu, công cụ sinh chuỗi tài liệu BRD → SRS → thiết kế cơ bản → thiết kế chi tiết, rồi viết các ca kiểm thử đơn vị (mỗi ca có precondition, input, steps, expected). Phần này hỏi hai điều:

1. Đặc tả UT **thêm được gì** so với kịch bản Gherkin gốc mà agent vốn đã có?
2. Khi đưa đặc tả UT cho agent (nhánh A+), test sinh ra có **bắt lỗi tốt hơn** nhánh A không?

**Trên thang kết quả** (đặc tả → sinh → biên dịch → nối → thực thi → oracle → Pass → KC), phần này xét hai đầu: **đặc tả** (đặc tả UT thêm được gì so với kịch bản) và **bắt được lỗi** (KC của A+ so với A). Các khâu ở giữa của A+ (14 lượt trượt đã phân loại khi chốt số, đều ở khâu nối) đã trình bày ở mục 5.1.3; 11 lượt trượt của lượt 2 được phân loại sau đó (23/12), cũng đều là gọi sai API, và chưa gộp vào số.

### Phương pháp

**Dữ liệu.** 415 ca UT do công cụ BA tạo sinh viết cho 18 feature: 86 ca ở lô pilot (3 feature) và 329 ca ở lô mẫu vừa (15 feature) của hai dự án python-docx và algorand-sdk.

**Mã hoá.** Mỗi ca được gán một trong 5 nhãn, so với kịch bản gốc:

Table: Năm nhãn mã hoá ca UT

| Nhãn | Nghĩa |
|---|---|
| `lap_examples` | Chỉ lặp lại một dòng Examples hoặc kịch bản đã có |
| `ca_bien` | Thêm giá trị hoặc trạng thái hợp lệ mới làm chương trình chạy khác (rỗng, mép, tổ hợp mới) |
| `ca_loi` | Thêm đầu vào không hợp lệ và kỳ vọng một lỗi mà kịch bản chưa có |
| `mau_thuan` | Kỳ vọng trái với kịch bản: cài đặt đúng theo kịch bản sẽ trượt ca này |
| `khong_kiem_duoc` | Không viết được assert cụ thể về đúng đối tượng kịch bản kiểm |

Khi một ca hợp nhiều nhãn, chọn theo thứ tự `khong_kiem_duoc` > `mau_thuan` > `ca_loi` > `ca_bien` > `lap_examples`: ca không kiểm được thì phần "thêm" cũng vô ích, ca trái yêu cầu thì có hại. AI đề xuất nhãn cho cả 415 ca. Thuỳ Anh đặt bộ nhãn và các luật ranh giới, rồi duyệt: 24 ca đầu (feature `tbl-cell-access`) duyệt từng ca (22/11); 391 ca còn lại duyệt theo nhóm, sau khi đọc lý do chung và độ chắc chắn AI ghi cho từng nhóm (362 ca ngày 24/11, 29 ca ranh giới ngày 25/11). Sau đó Thuỳ Anh đọc lại từng ca 24 ca quan trọng (07/12, đồng ý 24/24) và xét lại 9 ca lệch cùng Hiền.

**Độ tin cậy của nhãn.** Chọn trước một mẫu 51 ca (seed 20261118, phân tầng theo feature): 10 ca pilot do Hiền mã hoá lại, 41 ca mẫu vừa do Hoàng mã hoá lại; làm tay, không dùng AI, không xem nhãn của Thuỳ Anh. Đo Cohen's kappa, KTC 95% bằng bootstrap theo ca.

**So A với A+.** A+ giữ nguyên đề bài của nhánh A (giấu code) và thêm đúng một thông tin là các ca UT của scenario đó. Trên 45 instance mẫu vừa (python-docx 24, algorand-sdk 21), A và A+ mỗi nhánh có 2 lượt; A lấy từ hai lượt của thí nghiệm E1, A+ là hai lượt chạy riêng cho nhánh này. Lấy mức dao động giữa hai lượt cùng nhánh làm thước đo: khác biệt A+ so với A không vượt mức này thì coi là chưa phát hiện được tác dụng. Cách so này được chọn sau khi đã có số (ghi trong nhật ký thí nghiệm của nhóm); chỉ phần chọn 45 instance là định trước. A và A+ chạy khác máy, khác tài khoản và khác ngày; ở A+ lượt 2 có **6/45 instance bị chặn hạn mức rồi sinh lại** (cả 6 thuộc algorand-sdk).

### Kết quả: đặc tả UT thêm được gì

Table: Nhãn của 415 ca UT theo lô

| Nhãn | Pilot (86) | Mẫu vừa (329) | Tổng (415) |
|---|---:|---:|---:|
| `lap_examples` | 48 | 248 | 296 (71,3%) |
| `khong_kiem_duoc` | 38 | 69 | 107 (25,8%) |
| `ca_bien` | 0 | 11 | 11 (2,7%) |
| `mau_thuan` | 0 | 1 | 1 (0,2%) |
| `ca_loi` | 0 | 0 | 0 |

**Phần lớn chỉ lặp lại.** 296/415 ca (71,3%) không thêm đầu vào hay kỳ vọng nào ngoài Examples của kịch bản, chỉ diễn đạt lại theo cách của tài liệu thiết kế.

**Một phần tư không kiểm được.** Trong 107 ca `khong_kiem_duoc`, 102 ca là **kiểm lệch đối tượng**, tập trung ở hai feature `*_paths` của algorand-sdk (`v2indexerclient_paths` 38 ca, `v2algodclient_paths` 64 ca): kịch bản kiểm đường dẫn URL mà SDK dựng ra, còn ca UT lại kiểm nội dung trả về (ví dụ "the returned balances correspond to A"), nên test viết theo ca UT không kiểm được điều kịch bản cần. 5 ca còn lại có kỳ vọng không cụ thể, hoặc kiểm điều mà chính kịch bản ghi là test không dò được.

**Phần thêm mới rất ít.** Chỉ 11 ca biên, ở 2 feature: `cmt-mutations` (5 ca, ví dụ thêm bình luận vào danh sách đã có bình luận, trong khi kịch bản chỉ thử danh sách rỗng) và `sct-section` (6 ca, tài liệu có hai section với header, footer riêng). Không có ca lỗi mới nào: mọi ca kiểm lỗi đều kiểm lỗi đã có trong kịch bản.

**Có một ca trái yêu cầu.** `doc-settings` TC-UT-0002: theo kịch bản, đối tượng Settings không có thiết lập header chẵn lẻ thì trả về `False` (dòng 29 của kịch bản), còn ca UT kỳ vọng Settings trống "không bật cũng không tắt". Cài đặt đúng theo kịch bản sẽ trượt ca này.

### Kết quả: nhãn tin được tới đâu

Table: Đồng thuận mã hoá trên 51 ca, trước thống nhất

| Phần | Người mã hoá lại | Số ca | Trùng | Cohen's kappa | KTC 95% |
|---|---|---:|---:|---:|---|
| Pilot | Hiền | 10 | 9 | 0,80 | [0,40; 1,00] |
| Mẫu vừa | Hoàng | 41 | 33 | 0,58 | [0,33; 0,80] |
| **Gộp** | | **51** | **42** | **0,63** | **[0,42; 0,83]** |

Đồng thuận ở mức **vừa phải** (κ = 0,63, đo trước khi bàn các ca lệch). Có 9 ca lệch, trong đó 7 ca cùng một kiểu: Thuỳ Anh gán `lap_examples`, người mã hoá lại gán `khong_kiem_duoc`. Đó là những ca có kỳ vọng nói lại kết quả của Examples bằng lời vòng vo (ví dụ "nhánh tắt trả về trạng thái tắt"). Sau khi đo, Thuỳ Anh bổ sung một luật cho codebook: kỳ vọng nói lại kết quả Examples vẫn kiểm được, vì giá trị cụ thể lấy từ dòng Examples tương ứng. Hiền xét lại cả luật lẫn 9 ca và đồng ý giữ nhãn ở 9/9 ca (08/12); sau thống nhất không còn ca lệch. Kappa sau thống nhất không dùng làm số đo độ tin cậy, vì hai bên đã bàn với nhau.

### Kết quả: A+ so với A

Table: Pass và KillComplete của A và A+ trên 45 instance mẫu vừa

| Chỉ số (45 instance) | A lượt 1 | A lượt 2 | A+ lượt 1 | A+ lượt 2 |
|---|---:|---:|---:|---:|
| Pass@1 | 37 (82,2%) | 36 (80,0%) | 37 (82,2%) | 34 (75,6%) |
| KillComplete@1 | 20 (44,4%) | 22 (48,9%) | 23 (51,1%) | 19 (42,2%) |

Trung bình hai lượt, A và A+ đều diệt đủ mutant ở 21/45 instance (46,7%); Pass trung bình là 81,1% (A) và 78,9% (A+). A+ hơn A 3 instance ở lượt 1 và kém A 3 instance ở lượt 2. Để so với mức dao động, nhóm dùng cùng một đại lượng là số instance có kết quả KillComplete khác nhau giữa hai lượt chạy: trung bình mỗi cặp lượt, A và A+ khác nhau ở 5,5 instance (bốn cặp: 5, 3, 7, 7), còn hai lượt cùng nhánh khác nhau ở 6 instance (A: 2, A+: 10). Vậy trên 45 instance này **chưa phát hiện khác biệt giữa A+ và A vượt mức dao động giữa các lượt**; điều này không có nghĩa là đặc tả UT không giúp gì hay làm kém đi. Mẫu 45 instance cũng nhỏ: trong trường hợp thuận lợi nhất, phép so cặp (McNemar chính xác, hai phía) cần tối thiểu 6 instance lệch cùng một chiều để đạt p < 0,05, tức 13,3 điểm phần trăm; nếu có instance lệch ngược chiều thì cần nhiều hơn. Khác biệt nhỏ hơn mức đó khó phát hiện. Lô pilot 13 instance chỉ dùng để thử luồng chạy, không dùng cho kết luận này.

Nối nhãn ca UT với kết quả từng instance (tính lại độc lập bằng script thứ hai, số khớp):

Table: KillComplete theo nhóm instance, nối nhãn ca UT với kết quả (quan sát sau khi xem số)

| Nhóm instance (45, mẫu vừa) | Số instance | KC A | KC A+ |
|---|---:|---:|---:|
| Có ít nhất một ca biên | 4 | 50% | 50% |
| Mọi ca UT đều không kiểm được | 7 | 71% | 43% |
| Mọi ca UT chỉ lặp Examples | 34 | 41% | 47% |
| Tất cả | 45 | 47% | 47% |

Chỉ 4 instance được đưa ca biên, và A+ bằng A ở cả 4, nên dữ liệu không đủ để thấy tác dụng của ca biên. Ở 7 instance mà mọi ca UT đều không kiểm được (6 instance `v2algodclient_paths` của algorand-sdk, 1 instance `hdr-header-footer` của python-docx), KillComplete của A+ thấp hơn A; nhưng nhóm nhỏ, cách chia nhóm chốt sau khi xem bảng, và 2 trong 7 instance nằm trong số bị chặn hạn mức ở A+ lượt 2, nên đây chỉ là gợi ý cần kiểm thêm, không phải kết luận.

### Luật gợi ý UTQ-01 trong công cụ

**Luật.** Từ nhãn ở trên, nhóm viết một luật gợi ý cho báo cáo chất lượng đặc tả trên nhánh của công cụ BA tạo sinh, gọi là UTQ-01, và gửi PR để bộ phận xem xét. Luật đánh dấu ca UT còn hiệu lực mà phần kỳ vọng và các bước không có từ nội dung nào chung với bất kỳ bước `Then` nào của kịch bản (đã bỏ giá trị trong ngoặc kép và `<placeholder>`). Lý do: ca kiểm đúng đối tượng của kịch bản thường nhắc lại ít nhất một từ của bước kiểm tra. Luật chỉ gợi ý cho người review, không chặn ca nào.

**Kết quả trên 415 ca đã gán nhãn.** Các số trong mục này đo trên bản luật ngày 15/12/2026, trước khi luật được gộp vào công cụ ngày 24/12. Luật báo 153 ca. 102 ca trong số đó có nhãn `khong_kiem_duoc`, tức bắt được 102/107 ca không kiểm được (95,3%). Độ chính xác là 102/153 (66,7%): 51 ca bị báo còn lại (33,3%) có nhãn khác, nằm ở 4 feature: `v2algodclient_responses` 22, `hdr-header-footer` 12, `txt-parfmt-props` 9, `doc-settings` 8. Đây là những ca diễn đạt bằng từ khác với bước `Then`, nên người review phải gạt đi khoảng một phần ba số cảnh báo. Khi viết lại luật theo mô tả, không dùng mã của công cụ, số bắt được vẫn là 102/107, nhưng số báo nhầm chỉ còn 29; 22 ca chênh đều ở `v2algodclient_responses`. Cả 102 ca bắt được đều nằm ở hai feature `v2algodclient_paths` (64) và `v2indexerclient_paths` (38), cùng một kiểu kiểm lệch đối tượng; 5 ca không kiểm được còn lại (`hdr-header-footer` 4, `doc-settings` 1) luật đều bỏ sót. Hai bản cài đặt ra cùng số bắt được chỉ cho thấy chúng khớp nhau trên hai feature này, không cho thấy tỷ lệ bắt giữ được ở chỗ khác; còn số báo nhầm phụ thuộc vào chi tiết cài đặt luật.

**Vì sao chỉ là trần lợi ích.**
- Luật được chọn sau khi xem nhãn và được đo trên chính 415 ca đó, nên 102/107 là độ khớp trên dữ liệu dùng để chọn luật, chưa phải độ chính xác trên đặc tả mới.
- Nhãn dùng để đối chiếu do một người duyệt, phần lớn theo nhóm, với κ = 0,63 (Bảng 6.3).
- Về tác dụng lên test, nhiều nhất luật chỉ giúp bỏ hết ca UT không kiểm được của một instance, tức đưa đề bài về đúng nhánh A. Ở 7 instance mà mọi ca UT đều không kiểm được, KillComplete của A là 71% và của A+ là 43% (Bảng 6.5): bỏ đặc tả thì tối đa lấy lại được mức của A, không vượt A. Nhóm 7 instance này được chia sau khi xem số, và 2 instance trong đó bị chặn hạn mức ở A+ lượt 2, nên phần lấy lại được còn là ước lượng lạc quan.
- Theo bản viết lại, luật báo hết đặc tả ở 7 instance, trùng 6 với nhóm trên. Instance còn lại (`doc-settings.feature:18`) bị báo hết dù có ca kiểm được. Nếu luật chặn chứ không gợi ý, instance này sẽ mất cả phần đặc tả có ích.

**Trạng thái.** Luật đã có trong nhánh chính của công cụ: chủ repo công cụ gộp ngày 24/12/2026 (mục 8.5). Nhóm quyết định giữ luật ở mức gợi ý ngày 15/12.

**Đo ngoài mẫu (17/12, mô tả).** Lấy 50 ca UT từ 7 feature của lượt xác nhận bộ kiểm chứng chưa có trong 415 ca, chọn trước bằng seed cố định; AI đề xuất nhãn, Thuỳ Anh duyệt và commit nhãn trước, rồi mới chạy bản viết lại của luật. Kết quả: 46 ca lặp lại ví dụ, 4 ca biên, không có ca nào không kiểm được. Vì vậy phép đo này **không cho biết luật bắt được bao nhiêu** ca không kiểm được trên dữ liệu mới. Mẫu cũng không có feature `*_paths` nào, vì hai feature này đã nằm trong 415 ca. Luật báo 1/50 ca, và ca đó là báo nhầm (một ca lặp lại ví dụ ở `txt-font-props`). Nếu ca 42 ở ranh giới được xếp là không kiểm được, luật cũng không bắt được ca đó. Phép đo dùng bản viết lại của luật, vốn báo nhầm ít hơn bản của công cụ trên 415 ca, và 6/7 feature là python-docx, nơi ca không kiểm được vốn ít.

**Đo lại trên đặc tả sinh lại của hai feature `*_paths` (20/12, mô tả).** Lượt xác nhận bộ kiểm chứng có đặc tả UT sinh lại cho đúng hai feature mà luật đã bắt trên 415 ca: 109 ca còn hiệu lực (71 + 38), lấy hết, không lấy mẫu. Kế hoạch được Hoàng duyệt trước khi gán nhãn. AI đề xuất nhãn, Thuỳ Anh duyệt từng ca trong một bảng tính và commit nhãn trước, rồi mới chạy bản viết lại của luật, giữ nguyên. Cả 109 ca là `khong_kiem_duoc`: kịch bản chỉ kiểm đường dẫn, ca UT kiểm nội dung trả về, như ca cũ. Luật bắt được **108/109** ca. Vì cả 109 ca đều không kiểm được, phép đo này không cho biết luật báo nhầm bao nhiêu. Ca bị sót (`v2algodclient_paths` `TC-UT-0036`) có nói "request" giữ hash type, trùng chữ "request" của bước `Then` "expect the request to be …", dù không nêu đường dẫn nào. Kết quả chỉ cho thấy luật còn bắt được kiểu lệch này khi công cụ sinh lại đặc tả cho cùng hai feature, mà ca mới vẫn giống ca cũ về câu chữ; nó không nói gì về feature khác.

### Trả lời

Trong phạm vi hai dự án, đặc tả UT của công cụ BA tạo sinh **chủ yếu lặp lại kịch bản** (71,3% số ca) và **một phần tư không kiểm được** (25,8%); phần thêm mới chỉ có 11 ca biên (2,7%) và không có ca lỗi nào. Khi đưa đặc tả này cho agent, **chưa phát hiện khác biệt giữa A+ và A vượt mức dao động giữa các lượt**: KillComplete trung bình của cả hai là 46,7%. Để đặc tả UT có ích cho việc sinh test, công cụ cần (1) viết ca biên và ca lỗi mà kịch bản chưa có, thay vì diễn đạt lại Examples; (2) kiểm đúng đối tượng của kịch bản; (3) có bước kiểm tra ca UT trước khi dùng, ví dụ chính bộ kiểm chứng ở phần sau của chương.

### Giới hạn

- Nhãn do AI đề xuất và một người duyệt; 391/415 ca được duyệt theo nhóm chứ không duyệt từng ca như quy tắc 8 yêu cầu (chỉ 24 ca đầu, 24 ca quan trọng và 9 ca lệch được đọc từng ca). Độ tin cậy ở mức vừa phải (κ = 0,63). Người mã hoá lại phần mẫu vừa đã góp ý codebook ngày 23/11, nên không hoàn toàn độc lập với người viết codebook. Luật về kỳ vọng nói lại Examples được thêm sau khi thấy các ca lệch.
- Chỉ hai dự án mã nguồn mở và kịch bản Gherkin; tài liệu RF, DD và mã của bộ phận thuộc NDA nên không dùng được. Đây là đánh giá công cụ của bộ phận trên benchmark công khai, không phải triển khai tại doanh nghiệp.
- A và A+ chạy khác máy, tài khoản, ngày; 6/45 instance của A+ lượt 2 bị chặn hạn mức rồi sinh lại. So sánh A với A+ là mô tả, không có phép kiểm định đăng ký trước; cách so với mức dao động cũng chọn sau khi xem số.
- Phép nối nhãn với kết quả là quan sát sau khi xem số, số nhóm nhỏ.
- Luật UTQ-01 được chọn sau khi xem nhãn. Phép đo ngoài mẫu (50 ca) không có ca không kiểm được nào. Phép đo lại trên 109 ca sinh lại (bắt 108/109) chỉ thuộc hai feature đã dùng khi chọn luật, nên khả năng bắt của luật trên feature khác vẫn chưa đo được.

## Lượt xác nhận bộ kiểm chứng

### Phương pháp

Từ phân tích thăm dò trên dữ liệu cũ, nhóm xác định và cố định giao thức của lượt xác nhận trước khi sinh test mới. Thử nghiệm xác nhận chỉ khảo sát can thiệp qua cổng 2 và cổng 4 (G2/G4), không đánh giá toàn bộ bốn cổng. Mẫu ban đầu gồm 40 đơn vị kiểm thử (instance), 20 đơn vị mỗi dự án, chọn bằng hàm băm sau khi loại các ID đã sử dụng. Đây là mẫu chưa dùng theo ID instance (held-out), không phải tập tệp feature hay dự án hoàn toàn mới. Hai nhánh cùng sử dụng đặc tả UT mới từ công cụ BA tạo sinh: nhánh đối chứng (control) sinh test một lần; nhánh qua cổng (gates) sinh độc lập rồi kiểm tĩnh và chạy test trên mã đúng trong môi trường cô lập (sandbox, G2), sau đó kiểm bằng một mẫu đột biến (G4). Mỗi cổng cho tối đa một lần sửa test; sau sửa, test được kiểm lại qua G2. G4 dùng cùng mẫu 10 đột biến đã cố định, không đưa đột biến ngoài mẫu vào thông tin phản hồi. Bản test cuối (candidate) được giữ kể cả khi còn cảnh báo. Cả hai nhánh sử dụng mô hình gpt-6.1-sol, Codex 0.161.0, mức suy luận high khi sinh/sửa test và medium cho công cụ BA.

Chỉ số chính KC_ngoài yêu cầu test chạy đạt trên mã đúng và diệt tất cả đột biến trong tập đột biến hiệu dụng (effective pool) trừ mẫu dùng làm phản hồi. Test trượt được tính KC_ngoài bằng 0; kết quả chưa xác định do lỗi hạ tầng không được tự quy thành 0. Nhóm dùng kiểm định hoán dấu hai phía theo cụm tệp feature và khoảng tin cậy (KTC) 95% bootstrap cụm phân tầng theo dự án, 10.000 lần. Hai instance thuộc một feature mà công cụ BA chạm trần số lượt gọi bị loại đối xứng theo quyết định đã duyệt; mẫu phân tích cuối gồm 38 cặp thuộc 13 cụm feature, trong đó 7 cụm có tổng chênh lệch KC_ngoài khác 0. Hai lượt gọi lỗi trong quá trình khôi phục (call recovery) ở feature khác được cách ly, vẫn tính chi phí thực tế phát sinh; ngoại lệ ngân sách đã được duyệt.

Giao thức của lượt xác nhận cố định phạm vi G2/G4 và một chỉ số chính, một phép kiểm định; nhóm chọn giữ hai nhánh vì hạn mức một tài khoản và lịch nộp, do thêm nhánh để tách cổng cần thêm lượt gọi hoặc giảm số cặp mỗi nhánh (lý do này được Hoàng xác nhận ngày 15/12, ghi bổ sung sau khi viết giao thức). Cổng 1 ở công cụ BA tạo sinh được khảo sát riêng bằng UTQ-01 (mục 6.1.6); hai nhánh của lượt xác nhận dùng chung đặc tả UT. Cổng 3 nhắm tới khả năng mã có lỗi, còn lượt xác nhận sinh và chạy test trên mã đúng; dạng chỉ dẫn lấy kịch bản làm chuẩn đã được khảo sát riêng trong thí nghiệm chỉ dẫn “kịch bản là chuẩn” (mục 5.2, C3), nhưng lượt xác nhận không triển khai phép kiểm ngữ nghĩa độc lập của cổng 3. Vì vậy kết luận chỉ áp dụng cho quy trình G2/G4.

### Kết quả – cải thiện quan sát được

Table: Kết quả lượt xác nhận trên hai nhánh control và gates

| Chỉ số | Control | Gates |
|---|---:|---:|
| Pass | 33/38 | 38/38 |
| KC toàn tập đột biến (mô tả) | 15/38 | 24/38 |
| KC_ngoài (chính) | 15/38 | 24/38 |
| Recall ngoài mẫu trên test chạy đạt | 82,35% (n=33) | 97,05% (n=38) |

```{=latex}
\begin{figure}[htbp]
\centering
\includegraphics[width=\textwidth]{gen/bg09.pdf}
\caption[Tỷ lệ Pass và KillComplete ngoài mẫu phản hồi ở lượt xác nhận]{Tỷ lệ Pass và KillComplete ngoài mẫu phản hồi ở lượt xác nhận. Hai nhánh ghép cặp 38 instance; KC ngoài mẫu là chỉ số chính; Pass chỉ mô tả. Hình trình bày tỷ lệ biên, không thể hiện trực tiếp chuyển đổi của từng cặp.}
\end{figure}
```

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

## Đặc tả UT trên tài liệu yêu cầu dạng PRD (DevBench)



### Mục đích

Ở Req2Test-Bench, yêu cầu đầu vào là kịch bản Gherkin, đã có cấu trúc ba bước Given, When, Then. Tài liệu yêu cầu thường gặp hơn là văn xuôi: mục tiêu, mô tả chức năng, tiêu chí nghiệm thu, đôi khi mơ hồ hoặc tự mâu thuẫn. Phần này đánh giá công cụ BA tạo sinh đang được bộ phận phát triển trên benchmark công khai DevBench, với đầu vào là PRD (product requirements document), và hỏi:

- Ca UT trong đặc tả do công cụ sinh, khi chuyển thành JUnit, chạy được và đạt tới đâu, và hỏng ở khâu nào?
- Đặc tả UT có bám đúng PRD không, nhất là ở chỗ PRD mơ hồ hoặc mâu thuẫn?

Đây là đánh giá công cụ của bộ phận trên benchmark công khai, không phải triển khai tại doanh nghiệp.

### Phương pháp

**Chọn repo.** DevBench (repo DevEval, commit `bb593c1f`) có 5 repo Java, mỗi repo có một tài liệu PRD. Cả 5 repo build và chạy được test gốc trong Docker JDK 14.0.2 (theo bảng dữ liệu nền của Lưu). Hào chấm độ rõ PRD theo thang 1–3, với chỉ số quyết định là C3(ii): tỷ lệ yêu cầu suy ra được kỳ vọng (oracle) từ PRD cộng ngữ nghĩa chuẩn của khái niệm PRD gọi tên. Thang và điểm do AI đề xuất, Hào duyệt ngày 22/11/2026.

Table: Độ rõ PRD và quyết định chọn repo.

| Repo | C3(ii) có oracle | Điểm độ rõ | Phụ thuộc khi chạy test | Quyết định |
|---|---|---|---|---|
| java_heap | 8/10 (80%) | 2 | không | chọn |
| idcenter | 7/9 (78%) | 2 | không | chọn |
| Actor_relationship_game | 5/8 (63%) | 2 | API TMDB thật, khoá API, Internet | loại |
| redis-cache | 2/7 (29%) | 1 | Redis server | loại |
| image-similarity | 1/6 (17%) | 1 | ảnh mẫu, có thể cần Internet | loại |

Hai repo được chọn đứng đầu C3(ii) và chạy test không cần dịch vụ ngoài. Chúng khác kiểu nhau: idcenter là bộ sinh ID kèm lệnh dòng lệnh, PRD có tiêu chí nghiệm thu kiểm được; java_heap là hai cấu trúc heap, PRD chỉ gọi tên thao tác, mọi kỳ vọng phải dựa vào ngữ nghĩa chuẩn của heap.

**Đầu vào cho công cụ.** Mỗi repo một file đầu vào: một dòng giới thiệu sản phẩm, rồi chép nguyên văn PRD. Không sửa chỗ mơ hồ hay mâu thuẫn; phát hiện chúng là việc của công cụ.

**Lượt chạy công cụ.** Việt chạy một lượt cho mỗi repo ngày 22/11/2026, model gpt-6.1-sol, mức suy luận medium, 4 giai đoạn (BRD, SRS, thiết kế cơ bản, thiết kế chi tiết kèm đặc tả kiểm thử). Công cụ sinh 20 ca UT cho idcenter và 32 ca cho java_heap. Lượt chạy tốn 322.168 token trong 11,7 phút (idcenter) và 306.144 token trong 14,3 phút (java_heap). Trong lượt chạy không ai trả lời câu hỏi của công cụ: log bước SRS ghi `exchanges`, `reasked`, `escalations` đều bằng 0.

**Chuyển ca UT thành JUnit.** Mỗi ca UT thành đúng một phương thức JUnit 5 mang `test_id`. Quy tắc viết trước khi có đặc tả: không sửa giá trị kỳ vọng cho khớp code; test trượt là kết quả, không phải lỗi cần sửa; chỉ sửa lỗi dịch thuần tuý và ghi lại. Mỗi ca được gán một mức ánh xạ:

- `du`: dịch thẳng;
- `dien_giai`: phải hiểu thêm một chỗ của đặc tả, cách hiểu ghi kèm;
- `mot_phan`: chỉ kiểm được phần quan sát được của kỳ vọng;
- `khong_anh_xa`: code không có thành phần mà ca đòi; phương thức vẫn có nhưng đánh `@Disabled` kèm lý do.

AI (Claude Code) dịch 52 ca và đề xuất mức ánh xạ; Hào kiểm nghĩa từng JUnit so với ca UT gốc (26/11/2026). Như vậy phần này đo **đặc tả UT**, không đo một agent sinh test: bước dịch do người kiểm, không tự động.

**Đặc tả có đúng PRD không.** Mỗi ca được gán nhãn `dac_ta_dung_prd`, xét riêng với chuyện test có khớp code: `co` (kỳ vọng lần được về PRD, trực tiếp hoặc qua ngữ nghĩa chuẩn, và không trái PRD), `khong` (đặc tả thêm hành vi PRD không có cơ sở), `khong_ro` (PRD mơ hồ hoặc mâu thuẫn đúng ở chỗ ca kiểm). AI đề xuất nhãn, Hào duyệt từng nhãn (26/11/2026).

**Đo.** Mỗi repo chạy hai lượt trên bản sạch của DevEval: *trước* (chỉ test gốc) và *sau* (test gốc cộng JUnit mới), Gradle và JaCoCo trong Docker JDK 14.0.2, dùng chung một script đo. Bản đo chính thức và bản đo đối chiếu của một người khác khớp 52/52 ca và khớp độ phủ cả 4 lượt. Ca `khong_anh_xa` được tính là không biên dịch, không chạy, không đạt (quy ước; thực tế cả 52 phương thức đều biên dịch được).

**Loại bằng chứng:** *mô tả*. Cách đo viết trước khi có đặc tả, nhưng không có giả thuyết hay phép kiểm định viết trước; một lượt công cụ cho mỗi repo.

### Kết quả

Table: Ca UT thành JUnit: chạy, đạt và độ phủ.

| Repo | Ca UT | Chạy | Đạt | Trượt | Không ánh xạ | Độ phủ dòng trước → sau | Độ phủ nhánh trước → sau |
|---|---|---|---|---|---|---|---|
| idcenter | 20 | 20 | 18 | 2 | 0 | 54,2% → 74,0% (+19,8 điểm) | 48,0% → 64,0% (+16,0 điểm) |
| java_heap | 32 | 20 | 20 | 0 | 12 | 45,3% → 72,3% (+27,0 điểm) | 42,2% → 66,7% (+24,5 điểm) |
| Cả hai | 52 | 40 (76,9%) | 38 (73,1%) | 2 | 12 | | |

Lượt *sau* của java_heap, theo cách đếm của JUnit: tổng 34 test, 22 chạy và đạt, bỏ qua 12 (`@Disabled`).

Table: Số ca còn lại sau mỗi khâu trên thang kết quả.

| Repo | Sinh | Biên dịch | **Nối** | Thực thi | **Đạt oracle** | Không đạt, trong đó dừng ở nối |
|---|---|---|---|---|---|---|
| idcenter | 20 | 20 | 20 | 20 | 18 | 2, trong đó 0 |
| java_heap | 32 | 32 | 20 | 20 | 20 | 12, trong đó 12 |
| Cả hai | 52 | 52 | 40 | 40 | 38 | 14, trong đó 12 |

**Trên thang kết quả** (sinh → biên dịch → nối → thực thi → oracle), hai đoạn có ca rơi là **nối** và **oracle**: 52 ca được sinh và cả 52 phương thức biên dịch được; 12 ca dừng ở khâu nối, vì đặc tả gắn với thành phần code không có; 40 ca thực thi; 2 ca trượt ở khâu oracle; 38 ca đạt (95,0% số ca chạy). Cột "Biên dịch" ở đây là số thực tế (lượt *sau* của Lưu có thêm đúng 20 và 32 test); Bảng 6.8 không có cột biên dịch; số 40 ở đó là số ca chạy, vì theo quy ước đếm viết trước, 12 ca `khong_anh_xa` được tính là không biên dịch, không chạy.

**Kết quả 1. Khâu hỏng chính là nối, không phải oracle.** Cả 12 ca không ánh xạ được đều thuộc java_heap. Đặc tả đòi các thành phần mà code không có: cấu trúc bên trong bước đo hiệu năng (TC-UT-0017, 0018), kho bản ghi thời gian và ràng buộc của bản ghi (0021 đến 0024), module so sánh hiệu năng và công cụ phân tích (0025 đến 0028), module mô tả và so sánh khả năng thao tác (0029, 0030). Code chỉ có hai heap và một lớp đo thời gian trả về bảng tên → thời gian. PRD có đòi đo và so sánh hiệu năng (ví dụ dòng 35: "Implement measurement methods to record the time of insert, delete, and meld operations"), nhưng công cụ biến các mục tiêu đó thành module chức năng có giao diện riêng, trong khi bản cài đặt tham chiếu không làm vậy. Trong 12 ca này, 7 ca vẫn đúng PRD (`co`), 3 ca thêm ràng buộc không có trong PRD (`khong`, TC-UT-0022 đến 0024: kho bản ghi phải loại bản ghi thiếu trường, bản ghi có thao tác "traversal" và bản ghi có cấu trúc "Binary Search Tree"), 2 ca rơi vào chỗ PRD mơ hồ (`khong_ro`).

**Kết quả 2. Hai ca trượt nằm đúng ở mâu thuẫn của PRD mà công cụ đã phát hiện.** TC-UT-0011 và TC-UT-0013 của idcenter kỳ vọng lệnh `idworker` với số lượng N sinh *đúng N ID*. Code sinh 2N (mỗi lượt ghi hai dòng `IdWorker1`, `IdWorker2`), nên test báo `expected: <100> but was: <200>`. PRD tự mâu thuẫn ở chỗ này: dòng 45 nói "generates a specified number of IDs", dòng 72 nói lệnh với 100 phải cho file 200 dòng. Truy vết trong kết quả của công cụ (`verifies` → `refines` → `realizes` → `derives_from`) đưa cả hai ca về đúng yêu cầu REQ-0017, và ở bước SRS công cụ đã nêu đúng mâu thuẫn này thành câu hỏi mở:

> "REQ-0017, REQ-0021, REQ-0022: How does the IdWorker count parameter relate to the specified batch size and output lines, given that a count of 100 must produce a file containing 200 lines and each IdWorker output line must contain a generated ID and its timestamp?"

Câu hỏi không được trả lời trong lượt chạy, nhưng đặc tả UT ở bước sau vẫn chọn một cách hiểu ("exactly N IDs") và để hai ca ở trạng thái `active`, không đánh dấu phụ thuộc câu hỏi mở. Vì PRD không phân xử được, hai ca này được gán `khong_ro`: trượt không chứng minh đặc tả sai, mà cho thấy đặc tả đã chốt một phía của mâu thuẫn.

java_heap cho trường hợp ngược lại. Công cụ cũng hỏi PRD muốn thao tác xoá nào của Leftist Tree (câu hỏi mở số 1, ứng với PRD dòng 61 "Extract minimal and delete"), và lần này đặc tả UT giữ chỗ mở đó: TC-UT-0019, 0020 đo 5 tổ hợp thao tác, bỏ tổ hợp xoá của Leftist Tree; TC-UT-0029 ghi xoá của Leftist Tree là "unresolved", TC-UT-0030 ghi là "remains open". Cùng một công cụ, cùng một lượt chạy, câu hỏi mở lúc được mang xuống đặc tả UT, lúc bị chốt ngầm.

**Kết quả 3. "Đạt" gộp nhiều mức kiểm.** Trong 38 ca đạt, 16 ca dịch thẳng (`du`), 12 ca phải diễn giải (`dien_giai`), 10 ca chỉ kiểm được một phần kỳ vọng (`mot_phan`: 6 ở idcenter, 4 ở java_heap). Ở idcenter, các ca này kiểm lệnh dòng lệnh: test không quan sát được thành phần nào được gọi bên trong, và code không nhận ID cho trước, nên chỉ kiểm được tiền tố và dạng của từng dòng đầu ra. Ca `mot_phan` đạt là bằng chứng yếu hơn ca `du` đạt.

**Kết quả 4. Phần lớn đặc tả bám đúng PRD.** 43/52 ca `co`, 6 ca `khong_ro`, 3 ca `khong`. Mọi ca `du` và `dien_giai` đều `co`; 9 ca không phải `co` nằm hết ở nhóm `mot_phan` (4) và `khong_anh_xa` (5). Nói cách khác, chỗ đặc tả lệch PRD cũng là chỗ khó chuyển thành test.

**Độ phủ.** JUnit từ đặc tả UT tăng độ phủ dòng thêm 19,8 điểm (idcenter) và 27,0 điểm (java_heap), độ phủ nhánh thêm 16,0 và 24,5 điểm. Phần này chưa chấm mutation, nên chưa biết test bắt lỗi tới đâu; độ phủ chỉ cho biết test chạy tới code nào.

### Trả lời

Trên PRD văn xuôi của hai repo DevBench, 40/52 ca UT do công cụ BA tạo sinh thành JUnit chạy được và 38 ca đạt; độ phủ dòng tăng 19,8 và 27,0 điểm. Khâu hỏng chính là **nối**: 12/52 ca đòi thành phần mà bản cài đặt không có, vì công cụ biến mục tiêu đo đạc của PRD thành module chức năng. Hai ca trượt ở khâu oracle đều bắt nguồn từ một mâu thuẫn trong PRD mà công cụ **đã phát hiện và hỏi** ở bước SRS, nhưng đặc tả UT vẫn chốt một cách hiểu mà không đánh dấu.

**So với Req2Test-Bench.** Ở Req2Test-Bench, 72/73 lượt trượt hỏng ở khâu gọi API hoặc framework (E1 hai lượt và A+; Hiền phân loại, Thuỳ Anh rà soát và đồng ý 73/73). Trên DevBench, 12/14 ca không đạt cũng dừng ở khâu nối. Cùng khâu nhưng khác cơ chế: ở Req2Test-Bench, agent gọi sai một API có thật; ở DevBench, đặc tả UT viết từ PRD khi chưa thấy code, và đòi thành phần mà bản cài đặt không có. Hai số đếm trên đơn vị khác nhau (lượt trượt của agent, ca UT do AI dịch, người kiểm), nên chỉ so được hướng, không so được tỷ lệ.

Điều này gợi ý một luật cho cổng 1 (đặc tả) của bộ kiểm chứng: ca UT kiểm một yêu cầu còn câu hỏi mở thì đánh dấu "cần xác nhận" thay vì để `active`. Làm theo truy vết hiện có của công cụ thì luật quá rộng: nó bắt được cả 2 ca trượt, nhưng đánh dấu cả 20/20 ca idcenter (và 14/32 ca java_heap), vì mỗi ca truy về nhiều yêu cầu và gần như yêu cầu nào của idcenter cũng chạm một câu hỏi mở. Muốn dùng được, luật phải so nội dung câu hỏi với đúng đại lượng ca kiểm (ở đây là số ID sinh ra), không chỉ so mã yêu cầu. Đây là gợi ý *sau khi xem số*, trên 2 repo, chưa kiểm trên dữ liệu mới.

### Giới hạn

- **Quy mô.** 2 repo nhỏ, mỗi repo một lượt công cụ: không đo được mức dao động giữa lượt, không khái quát cho PRD khác. Đây là case study.
- **Bước dịch do AI làm, một người kiểm.** Mức ánh xạ và nhãn `dac_ta_dung_prd` do AI đề xuất, Hào duyệt; không có người thứ hai gán nhãn độc lập, nên không có số đồng thuận. Người dịch khác có thể xếp một số ca `mot_phan` thành `khong_anh_xa` hoặc ngược lại.
- **Quy ước đếm.** Trong bảng kết quả từng ca, ca `khong_anh_xa` được tính là không biên dịch, dù thực tế biên dịch được, nên Bảng 6.8 không tính các ca này vào số ca chạy; Bảng 6.9 dùng số thực tế và xếp 12 ca này vào khâu nối. Lượt *sau* của java_heap phải ghi đủ "tổng 34, bỏ qua 12, 22 chạy và đạt" (quyết định ngày 01/12/2026).
- **Chưa có mutation.** Chỉ có độ phủ JaCoCo; không so được với KillComplete ở Req2Test-Bench.
- **Kỳ vọng phụ thuộc quy ước.** Với java_heap TC-UT-0002 và 0005, lớp `Node` là private nên cây được dựng bằng chuỗi `insert`; kỳ vọng `[7, 4, 2, 9, 5]` ban đầu được dò theo `merge()` của chính code. Khi đối chiếu (26/11/2026), dò bằng thuật toán leftist heap chuẩn cũng ra cùng cây, nên kỳ vọng suy ra được mà không cần code, nhưng vẫn phụ thuộc quy ước không đổi nhánh khi npl bằng nhau.
- **Phụ thuộc thời gian.** ID của idcenter phụ thuộc đồng hồ; bản dịch đầu của TC-UT-0003, 0004 tạo instance mới ngay, nên kết quả phụ thuộc thời điểm chạy. Ngày 25/11/2026 hai ca được sửa để chờ sang mili giây kế tiếp trước khi tạo instance mới, vì một lần khởi động lại thật không xong trong cùng mili giây; kỳ vọng không đổi, và hai ca chuyển từ trượt sang đạt. Số trong chương là sau khi sửa.
- **Đo không mù.** Lưu đã đọc README của Hào trước khi đo; số của Lưu do script riêng đọc thẳng JUnit XML và báo cáo JaCoCo.
- **Benchmark công khai.** DevEval công khai, nên model có thể đã thấy các repo này khi huấn luyện. Công cụ chỉ nhận PRD, không nhận code, nên ảnh hưởng nếu có là lên cách hiểu PRD.

## Ý kiến ban đầu của người phát triển công cụ tại bộ phận



### Mục đích và cách làm

Lượt xác nhận (mục 6.2) đo bộ kiểm chứng trên benchmark công khai. Phần này hỏi thêm một câu mà benchmark không trả lời được: người làm việc trong bộ phận đọc kết quả thì thấy bộ kiểm chứng có dùng được không. Đây **không** phải thử nghiệm trên module của công ty, vì tài liệu và mã của bộ phận thuộc thoả thuận bảo mật (mục 1.6).

- **Người đánh giá:** một người phát triển công cụ BA tạo sinh ở bộ phận (P1). Chỉ một người chấm phiếu, cũng là người phát triển công cụ, nên báo cáo gọi kết quả phiếu là **ý kiến ban đầu**, không khái quát cho cả bộ phận.
- **Gói gửi P1:** trang giải thích cổng 2, cổng 4 và KC_ngoài; số tổng hợp của lượt xác nhận, chép nguyên từ báo cáo kết quả, nêu cả cải thiện lẫn giới hạn và chi phí; các ca minh hoạ.
- **Chọn ca theo quy tắc chốt trước báo cáo kết quả tổng hợp:** quy tắc được duyệt và commit ngày 12/12, báo cáo kết quả của lượt xác nhận có ngày 14/12. Lúc chốt quy tắc, kho đã có kết quả thô theo lô của 20 trong 38 cặp (toàn bộ python-docx, từ tối 11/12), gồm cả hai ca được chọn sau đó, nên không thể nói quy tắc được viết khi chưa có kết quả nào. Quy tắc chọn bằng hàm băm, không chọn tay. Quy tắc xếp 38 cặp vào 4 nhóm, mỗi nhóm lấy ca có giá trị băm SHA256 của mã instance nhỏ nhất. Kết quả: N1 (cổng giúp) 9 ca, N2 (sinh một lần đạt, qua cổng không đạt) 0 ca, N3 (cổng báo theo benchmark nhưng sửa chưa được) 2 ca, N4 (cảnh báo giả theo hợp đồng kịch bản) không xác định được vì chưa có nhãn hợp đồng được duyệt. Gói có 2 ca: N1 và N3.
- **Phiếu:** Likert 5 mức cho 4 ý (L1–L4), 3 câu hỏi mở (M1–M3), đồng ý sử dụng ở dạng ẩn danh.
- **Kiểm kỹ thuật:** Việt kiểm và duyệt gói trước khi gửi.

### Gói cho P1 thấy gì

Gói cho P1 thấy kết quả lượt xác nhận (mục 6.2) đúng như câu kết của báo cáo kết quả: "quy trình G2/G4 kèm sửa và feedback cải thiện KC_ngoài theo phép kiểm định viết trước, đồng thời cải thiện Pass và recall quan sát; đánh đổi là tổng token sinh/sửa quan sát cao hơn khoảng 63% (còn một phiên thiếu token) cùng chi phí chạy cổng. Đây là bằng chứng tích cực trên benchmark, chưa phải xác nhận hiệu quả triển khai tại bộ phận." Gói nêu cả cải thiện lẫn giới hạn và chi phí, để P1 không chỉ thấy mặt tốt.

### Kết quả

Ý kiến ban đầu trên benchmark công khai: một người phát triển công cụ ở bộ phận xem 2 ca tiêu biểu chọn bằng hàm băm theo quy tắc chốt trước báo cáo kết quả tổng hợp, và trả lời phiếu Likert 5 mức. Đây là ý kiến ban đầu của một người, cũng là người phát triển công cụ, không khái quát cho cả bộ phận.

P1 trả lời ngày 16/12/2026, trước hạn 10:00 18/12/2026, sau khi xem gói 2 ca (N1, N3). Gói P1 nhận giống hệt bản lưu trong repo (đã so ngày 16/12). Hoàng nhận phiếu qua tin nhắn và chép nguyên vào hồ sơ phiếu; P1 đánh "ok" vào ô được chọn, bảng dưới ghi thành điểm. P1 đồng ý cho nhóm dùng câu trả lời ở dạng ẩn danh. Cùng ngày, P1 tự chạy lại CLI của bộ kiểm chứng ở chế độ ngoại tuyến trên dữ liệu của lượt xác nhận và ra đúng số tham chiếu (mục 6.2, *kiểm tích hợp ngoại tuyến, mô tả*); P1 không gửi nhận xét về báo cáo của CLI.

Table: Ý kiến ban đầu của P1 về bộ kiểm chứng (1 = rất không đồng ý, 5 = rất đồng ý; lý do chép nguyên văn)

| # | Ý kiến | Điểm | Lý do P1 ghi |
|---|---|---|---|
| L1 | Tin test đã qua các cổng hơn test sinh một lần không qua cổng | 5 | "kết quả trên các benchmark public khiến tôi thấy được sự chặt chẽ hơn của các test khi sinh qua các cổng." |
| L2 | Báo cáo của các cổng hữu ích cho người review test | 5 | "Báo cáo giúp tôi thấy được khi sử dụng các cổng có thể truy lỗi nhanh hơn. từ đó gián tiếp giảm số lượng token và chi phí gọi LLM." |
| L3 | Chi phí thêm (thời gian chờ, token) của các cổng là chấp nhận được | 4 | "Tôi thấy chấp nhận được. Đây mới là thực nghiêm có thể tối ưu trong quá trình về sau." |
| L4 | Có thể đưa bộ kiểm chứng vào quy trình của bộ phận | 5 | "Tôi thấy hữu ích" |

**Ý kiến ban đầu.** Cả 4 ý đều ở mức đồng ý trở lên: L1, L2, L4 là 5 (rất đồng ý), L3 là 4 (đồng ý). P1 tin test qua các cổng hơn test sinh một lần, thấy báo cáo của cổng giúp người review truy lỗi nhanh hơn, và cho rằng có thể đưa bộ kiểm chứng vào quy trình của bộ phận.

**Câu hỏi mở** (chép nguyên văn):

- **M1. Giữ, bỏ cổng nào?** "Giữ cả 4 cổng vì mỗi cổng có một tác dụng riêng." Đây là ý kiến của P1. Lượt xác nhận và gói chỉ đo cổng 2 và cổng 4, nên câu này không phải bằng chứng cho cổng 1 và cổng 3.
- **M2. Khi nào chặn, khi nào cảnh báo?** "Khi nào nó gây thay đổi đến spec, source of truth thì cần human in the loop cho các critical decision." Câu này khớp trả lời ngày 14/12 [B §8 câu 1]: khi đụng tới đặc tả hay nguồn chuẩn thì chặn và cần người duyệt. P1 không nêu ngưỡng cho từng cổng. Nhóm vẫn giữ cổng 1 ở mức gợi ý, vì trên mẫu gốc (dùng để chọn luật) luật kiểm đặc tả bắt 102/107 ca không kiểm được nhưng 51/153 cảnh báo là báo nhầm, khoảng một phần ba, và khả năng bắt của luật trên feature khác chưa đo được: phép đo lại trên 109 ca sinh lại bắt 108/109, nhưng các ca này thuộc đúng hai feature đã dùng khi chọn luật; còn 50 ca ngoài mẫu không có ca nào không kiểm được để đo (mục 6.1.6, mục 1.5).
- **M3. Còn thiếu gì để dùng thật?** "Cần có dự án sẵn sàng sử dụng quy trình AI để đưa toàn bộ vào thực tiễn."

**Đặt ý kiến cạnh số đo.**

- **L2 và chi phí.** P1 cho rằng các cổng "gián tiếp giảm số lượng token và chi phí gọi LLM". Đây là kỳ vọng của P1. Số đo trong gói cho thấy ngược lại ở lượt xác nhận: tổng token sinh và sửa quan sát của nhánh có cổng cao hơn nhánh không cổng khoảng 63% (mục 6.2). Chưa có số đo nào cho việc truy lỗi nhanh hơn giảm chi phí ở các bước sau.
- **L3.** P1 chấp nhận chi phí thêm và coi đây là bản thực nghiệm, có thể tối ưu sau. Gói không đo thời gian người review.
- **L4 kèm điều kiện.** L4 là 5, nhưng ở M3 P1 nêu điều kiện: cần có dự án sẵn sàng dùng quy trình AI. Tức là P1 thấy bộ kiểm chứng đưa được vào quy trình, khi bộ phận có dự án như vậy; hiện chưa có.

### Giới hạn

Các giới hạn ghi trước khi gửi gói, cộng các giới hạn của chính phiếu:

- P1 là người phát triển công cụ BA tạo sinh, có thể thiên về công cụ của mình. Bộ kiểm chứng là phần nhóm thêm vào, nên L1–L4 hỏi về bộ kiểm chứng, không hỏi về chất lượng công cụ.
- Một người đánh giá, hai ca minh hoạ, trên benchmark công khai. Nhóm N2 rỗng nên gói không có ca cổng làm hại; nhóm N4 chưa xác định được nên gói chưa cho P1 thấy cái giá của cảnh báo giả theo hợp đồng.
- "Cảnh báo" và "báo đúng" của cổng 4 là theo benchmark (còn mutant sống), chưa phải theo nghiệp vụ.
- P1 đánh giá trên số tổng hợp và 2 ca của benchmark công khai, không chạy bộ kiểm chứng trên dự án của bộ phận. Câu trả lời ngắn, chỉ có một vòng, nhóm không hỏi lại.
- Phiếu đi qua Hoàng (người nhận và chép), cũng là thành viên nhóm; điểm chép từ ô "ok" P1 đánh dấu.
- **Mức triển khai** (bốn mức theo thông báo của học phần). Một, không dùng dữ liệu hay mã của doanh nghiệp (thoả thuận bảo mật). Hai, nhóm không làm thí nghiệm trên dự án của công ty vì thoả thuận bảo mật; P1 chạy lại CLI trên dữ liệu công khai của lượt xác nhận, và hồ sơ không ghi môi trường chạy. Ba, có người dùng thực tế tham gia, ở quy mô một người (P1 đánh giá gói và tự chạy lại CLI). Bốn, ngày 18/12/2026 trưởng bộ phận ký biên bản ghi nhận, chọn mức "đã hoặc đang áp dụng vào quy trình", tính từ 15/12/2026. Phạm vi của mức này ghi rõ trong biên bản: chỉ cổng 1 có mã trong công cụ, ở mức gợi ý cho người review; cổng 2, 3 và 4 mới có đặc tả và đề xuất vị trí trong quy trình, kèm kết quả thực nghiệm của cổng 2 và cổng 4. Các thay đổi nằm trong một PR của repo công cụ; chủ repo gộp phần dùng được ngày 24/12/2026, sau khi biên bản được ký (mục 8.5). Mức áp dụng là bộ phận tự đánh giá; nhóm chưa có số đo hiệu quả trên dự án của công ty, như thời gian review hay số cảnh báo đúng.

### Trả lời cho RQ4

Phần cuối của RQ4 hỏi người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao. Sau khi xem kết quả lượt xác nhận và 2 ca minh hoạ trên benchmark công khai, P1 đồng ý hoặc rất đồng ý với cả 4 ý về bộ kiểm chứng (5, 5, 4, 5), muốn giữ cả 4 cổng, và thấy có thể đưa vào quy trình khi bộ phận có dự án sẵn sàng dùng quy trình AI. Đây là ý kiến ban đầu của một người chấm, cũng là người phát triển công cụ nên có lợi ích gắn với công cụ, trên benchmark công khai, *mô tả*. Biên bản ký ngày 18/12/2026 ghi bộ phận tự đánh giá ở mức "đã hoặc đang áp dụng vào quy trình", nhưng chỉ cổng 1 đã có mã trong công cụ, ở mức gợi ý (mục 6.4.4). Đây chưa phải xác nhận hiệu quả triển khai tại bộ phận.
