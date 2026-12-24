# Chương 6 (RQ4) · Phần A+ và đặc tả UT

Người viết: Đinh Thuỳ Anh · Ngày: 12/12/2026, cập nhật 20/12 (thêm đo lại 109 ca, #166) · Trạng thái: đã rà soát. *AI soạn nháp; Thuỳ Anh đọc và duyệt.*

Phần này trả lời nửa đầu của RQ4: đặc tả UT của công cụ BA tạo sinh, **trước** bộ kiểm chứng, có làm test bắt lỗi tốt hơn không. Phần sau trình bày bộ kiểm chứng (mục 6.2), DevBench (mục 6.3) và đánh giá tại bộ phận (mục 6.4).

Mọi số trong phần này đều chạy lại được bằng script; nguồn số liệu và cách tái lập: xem phần RQ4 (đặc tả UT) trong phụ lục dữ liệu và mã nguồn.

## 6.1.1. Câu hỏi

Công cụ BA tạo sinh đang được bộ phận phát triển có một bước viết đặc tả UT: từ yêu cầu, công cụ sinh chuỗi tài liệu BRD → SRS → thiết kế cơ bản → thiết kế chi tiết, rồi viết các ca kiểm thử đơn vị (mỗi ca có precondition, input, steps, expected). Phần này hỏi hai điều:

1. Đặc tả UT **thêm được gì** so với kịch bản Gherkin gốc mà agent vốn đã có?
2. Khi đưa đặc tả UT cho agent (nhánh A+), test sinh ra có **bắt lỗi tốt hơn** nhánh A không?

**Trên thang kết quả** (đặc tả → sinh → biên dịch → nối → thực thi → oracle → Pass → KC), phần này xét hai đầu: **đặc tả** (đặc tả UT thêm được gì so với kịch bản) và **bắt được lỗi** (KC của A+ so với A). Các khâu ở giữa của A+ (14 lượt trượt đã phân loại khi chốt số, đều ở khâu nối) đã trình bày ở mục 5.1.3; 11 lượt trượt của lượt 2 được phân loại sau đó (23/12), cũng đều là gọi sai API, và chưa gộp vào số.

## 6.1.2. Phương pháp

**Dữ liệu.** 415 ca UT do công cụ BA tạo sinh viết cho 18 feature: 86 ca ở lô pilot (3 feature) và 329 ca ở lô mẫu vừa (15 feature) của hai dự án python-docx và algorand-sdk.

**Mã hoá.** Mỗi ca được gán một trong 5 nhãn, so với kịch bản gốc:

*Bảng 6.1. Năm nhãn mã hoá ca UT*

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

## 6.1.3. Kết quả: đặc tả UT thêm được gì

*Bảng 6.2. Nhãn của 415 ca UT theo lô*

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

## 6.1.4. Kết quả: nhãn tin được tới đâu

*Bảng 6.3. Đồng thuận mã hoá trên 51 ca, trước thống nhất*

| Phần | Người mã hoá lại | Số ca | Trùng | Cohen's kappa | KTC 95% |
|---|---|---:|---:|---:|---|
| Pilot | Hiền | 10 | 9 | 0,80 | [0,40; 1,00] |
| Mẫu vừa | Hoàng | 41 | 33 | 0,58 | [0,33; 0,80] |
| **Gộp** | | **51** | **42** | **0,63** | **[0,42; 0,83]** |

Đồng thuận ở mức **vừa phải** (κ = 0,63, đo trước khi bàn các ca lệch). Có 9 ca lệch, trong đó 7 ca cùng một kiểu: Thuỳ Anh gán `lap_examples`, người mã hoá lại gán `khong_kiem_duoc`. Đó là những ca có kỳ vọng nói lại kết quả của Examples bằng lời vòng vo (ví dụ "nhánh tắt trả về trạng thái tắt"). Sau khi đo, Thuỳ Anh bổ sung một luật cho codebook: kỳ vọng nói lại kết quả Examples vẫn kiểm được, vì giá trị cụ thể lấy từ dòng Examples tương ứng. Hiền xét lại cả luật lẫn 9 ca và đồng ý giữ nhãn ở 9/9 ca (08/12); sau thống nhất không còn ca lệch. Kappa sau thống nhất không dùng làm số đo độ tin cậy, vì hai bên đã bàn với nhau.

## 6.1.5. Kết quả: A+ so với A

*Bảng 6.4. Pass và KillComplete của A và A+ trên 45 instance mẫu vừa*

| Chỉ số (45 instance) | A lượt 1 | A lượt 2 | A+ lượt 1 | A+ lượt 2 |
|---|---:|---:|---:|---:|
| Pass@1 | 37 (82,2%) | 36 (80,0%) | 37 (82,2%) | 34 (75,6%) |
| KillComplete@1 | 20 (44,4%) | 22 (48,9%) | 23 (51,1%) | 19 (42,2%) |

Trung bình hai lượt, A và A+ đều diệt đủ mutant ở 21/45 instance (46,7%); Pass trung bình là 81,1% (A) và 78,9% (A+). A+ hơn A 3 instance ở lượt 1 và kém A 3 instance ở lượt 2. Để so với mức dao động, nhóm dùng cùng một đại lượng là số instance có kết quả KillComplete khác nhau giữa hai lượt chạy: trung bình mỗi cặp lượt, A và A+ khác nhau ở 5,5 instance (bốn cặp: 5, 3, 7, 7), còn hai lượt cùng nhánh khác nhau ở 6 instance (A: 2, A+: 10). Vậy trên 45 instance này **chưa phát hiện khác biệt giữa A+ và A vượt mức dao động giữa các lượt**; điều này không có nghĩa là đặc tả UT không giúp gì hay làm kém đi. Mẫu 45 instance cũng nhỏ: trong trường hợp thuận lợi nhất, phép so cặp (McNemar chính xác, hai phía) cần tối thiểu 6 instance lệch cùng một chiều để đạt p < 0,05, tức 13,3 điểm phần trăm; nếu có instance lệch ngược chiều thì cần nhiều hơn. Khác biệt nhỏ hơn mức đó khó phát hiện. Lô pilot 13 instance chỉ dùng để thử luồng chạy, không dùng cho kết luận này.

Nối nhãn ca UT với kết quả từng instance (tính lại độc lập bằng script thứ hai, số khớp):

*Bảng 6.5. KillComplete theo nhóm instance, nối nhãn ca UT với kết quả (quan sát sau khi xem số)*

| Nhóm instance (45, mẫu vừa) | Số instance | KC A | KC A+ |
|---|---:|---:|---:|
| Có ít nhất một ca biên | 4 | 50% | 50% |
| Mọi ca UT đều không kiểm được | 7 | 71% | 43% |
| Mọi ca UT chỉ lặp Examples | 34 | 41% | 47% |
| Tất cả | 45 | 47% | 47% |

Chỉ 4 instance được đưa ca biên, và A+ bằng A ở cả 4, nên dữ liệu không đủ để thấy tác dụng của ca biên. Ở 7 instance mà mọi ca UT đều không kiểm được (6 instance `v2algodclient_paths` của algorand-sdk, 1 instance `hdr-header-footer` của python-docx), KillComplete của A+ thấp hơn A; nhưng nhóm nhỏ, cách chia nhóm chốt sau khi xem bảng, và 2 trong 7 instance nằm trong số bị chặn hạn mức ở A+ lượt 2, nên đây chỉ là gợi ý cần kiểm thêm, không phải kết luận.

## 6.1.6. Luật gợi ý UTQ-01 trong công cụ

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

## 6.1.7. Trả lời

Trong phạm vi hai dự án, đặc tả UT của công cụ BA tạo sinh **chủ yếu lặp lại kịch bản** (71,3% số ca) và **một phần tư không kiểm được** (25,8%); phần thêm mới chỉ có 11 ca biên (2,7%) và không có ca lỗi nào. Khi đưa đặc tả này cho agent, **chưa phát hiện khác biệt giữa A+ và A vượt mức dao động giữa các lượt**: KillComplete trung bình của cả hai là 46,7%. Để đặc tả UT có ích cho việc sinh test, công cụ cần (1) viết ca biên và ca lỗi mà kịch bản chưa có, thay vì diễn đạt lại Examples; (2) kiểm đúng đối tượng của kịch bản; (3) có bước kiểm tra ca UT trước khi dùng, ví dụ chính bộ kiểm chứng ở phần sau của chương.

## 6.1.8. Giới hạn

- Nhãn do AI đề xuất và một người duyệt; 391/415 ca được duyệt theo nhóm chứ không duyệt từng ca như quy tắc 8 yêu cầu (chỉ 24 ca đầu, 24 ca quan trọng và 9 ca lệch được đọc từng ca). Độ tin cậy ở mức vừa phải (κ = 0,63). Người mã hoá lại phần mẫu vừa đã góp ý codebook ngày 23/11, nên không hoàn toàn độc lập với người viết codebook. Luật về kỳ vọng nói lại Examples được thêm sau khi thấy các ca lệch.
- Chỉ hai dự án mã nguồn mở và kịch bản Gherkin; tài liệu RF, DD và mã của bộ phận thuộc NDA nên không dùng được. Đây là đánh giá công cụ của bộ phận trên benchmark công khai, không phải triển khai tại doanh nghiệp.
- A và A+ chạy khác máy, tài khoản, ngày; 6/45 instance của A+ lượt 2 bị chặn hạn mức rồi sinh lại. So sánh A với A+ là mô tả, không có phép kiểm định đăng ký trước; cách so với mức dao động cũng chọn sau khi xem số.
- Phép nối nhãn với kết quả là quan sát sau khi xem số, số nhóm nhỏ.
- Luật UTQ-01 được chọn sau khi xem nhãn. Phép đo ngoài mẫu (50 ca) không có ca không kiểm được nào. Phép đo lại trên 109 ca sinh lại (bắt 108/109) chỉ thuộc hai feature đã dùng khi chọn luật, nên khả năng bắt của luật trên feature khác vẫn chưa đo được.
