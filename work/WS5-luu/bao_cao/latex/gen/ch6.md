# Đặc tả UT và bộ kiểm chứng bốn cổng (RQ4)

## A+ và đặc tả UT



Phần này trả lời nửa đầu của RQ4: đặc tả UT của công cụ BA tạo sinh, **trước** bộ kiểm chứng, có làm test bắt lỗi tốt hơn không. Phần sau bộ kiểm chứng (BG-09) do Việt viết; phần DevBench và đánh giá tại bộ phận do Hào viết.

Số trong phần này chạy lại được bằng `bao_cao/so_lieu_chuong.py` (ra `so_lieu_chuong.md`), `tach_theo_nhan.py` (`ut_theo_nhan.md`), `agreement.py` (`agreement.md`) và `ut_vs_aplus.py` (`ut_vs_aplus.md`), đều trong `work/WS3-thuyanh/`.

### Câu hỏi

Công cụ BA tạo sinh đang được bộ phận phát triển có một bước viết đặc tả UT: từ yêu cầu, công cụ sinh chuỗi tài liệu BRD → SRS → thiết kế cơ bản → thiết kế chi tiết, rồi viết các ca kiểm thử đơn vị (mỗi ca có precondition, input, steps, expected). Phần này hỏi hai điều:

1. Đặc tả UT **thêm được gì** so với kịch bản Gherkin gốc mà agent vốn đã có?
2. Khi đưa đặc tả UT cho agent (nhánh A+), test sinh ra có **bắt lỗi tốt hơn** nhánh A không?

**Trên thang kết quả** (đặc tả → sinh → biên dịch → nối → thực thi → oracle → Pass → KC), phần này xét hai đầu: **đặc tả** (đặc tả UT thêm được gì so với kịch bản) và **bắt được lỗi** (KC của A+ so với A). Các khâu ở giữa của A+ (14 lượt trượt, đều ở khâu nối) đã trình bày ở mục 5.1.3.

### Phương pháp

**Dữ liệu.** 415 ca UT do công cụ BA tạo sinh viết cho 18 feature: 86 ca ở lô pilot (3 feature) và 329 ca ở lô mẫu vừa (15 feature) của hai dự án python-docx và algorand-sdk.

**Mã hoá.** Mỗi ca được gán một trong 5 nhãn, so với kịch bản gốc (`codebook.md`):

| Nhãn | Nghĩa |
|---|---|
| `lap_examples` | Chỉ lặp lại một dòng Examples hoặc kịch bản đã có |
| `ca_bien` | Thêm giá trị hoặc trạng thái hợp lệ mới làm chương trình chạy khác (rỗng, mép, tổ hợp mới) |
| `ca_loi` | Thêm đầu vào không hợp lệ và kỳ vọng một lỗi mà kịch bản chưa có |
| `mau_thuan` | Kỳ vọng trái với kịch bản: cài đặt đúng theo kịch bản sẽ trượt ca này |
| `khong_kiem_duoc` | Không viết được assert cụ thể về đúng đối tượng kịch bản kiểm |

Khi một ca hợp nhiều nhãn, chọn theo thứ tự `khong_kiem_duoc` > `mau_thuan` > `ca_loi` > `ca_bien` > `lap_examples`: ca không kiểm được thì phần "thêm" cũng vô ích, ca trái yêu cầu thì có hại. AI đề xuất nhãn cho cả 415 ca; Thuỳ Anh đặt bộ nhãn, các luật ranh giới và duyệt từng ca (415/415).

**Độ tin cậy của nhãn.** Chọn trước một mẫu 51 ca (`sample.py`, seed 20261118, phân tầng theo feature): 10 ca pilot do Hiền mã hoá lại, 41 ca mẫu vừa do anh Hoàng mã hoá lại; làm tay, không dùng AI, không xem nhãn của Thuỳ Anh. Đo Cohen's kappa, KTC 95% bằng bootstrap theo ca.

**So A với A+.** A+ giữ nguyên đề bài của nhánh A (giấu code) và thêm đúng một thông tin là các ca UT của scenario đó. Trên 45 instance mẫu vừa (python-docx 24, algorand-sdk 21), A và A+ mỗi nhánh có 2 lượt; A lấy từ E1 và E1r2, A+ là `Aplus2` và `Aplus2r2`. Lấy mức dao động giữa hai lượt cùng nhánh làm thước đo: khác biệt A+ so với A không vượt mức này thì coi là chưa phát hiện được tác dụng. A và A+ chạy khác máy, khác tài khoản và khác ngày; ở A+ lượt 2 có **6/45 instance bị chặn hạn mức rồi sinh lại** (BG-18, cả 6 thuộc algorand-sdk).

### Kết quả: đặc tả UT thêm được gì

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

| Phần | Người mã hoá lại | Số ca | Trùng | Cohen's kappa | KTC 95% |
|---|---|---:|---:|---:|---|
| Pilot | Hiền | 10 | 9 | 0,80 | [0,40; 1,00] |
| Mẫu vừa | anh Hoàng | 41 | 33 | 0,58 | [0,33; 0,80] |
| **Gộp** | | **51** | **42** | **0,63** | **[0,42; 0,83]** |

Đồng thuận ở mức **vừa phải** (κ = 0,63, đo trước khi bàn các ca lệch). Có 9 ca lệch, trong đó 7 ca cùng một kiểu: Thuỳ Anh gán `lap_examples`, người mã hoá lại gán `khong_kiem_duoc`. Đó là những ca có kỳ vọng nói lại kết quả của Examples bằng lời vòng vo (ví dụ "nhánh tắt trả về trạng thái tắt"). Sau khi đo, Thuỳ Anh bổ sung một luật cho codebook: kỳ vọng nói lại kết quả Examples vẫn kiểm được, vì giá trị cụ thể lấy từ dòng Examples tương ứng. Hiền xét lại cả luật lẫn 9 ca và đồng ý giữ nhãn ở 9/9 ca (BG-16, 08/12); sau thống nhất không còn ca lệch. Kappa sau thống nhất không dùng làm số đo độ tin cậy, vì hai bên đã bàn với nhau.

### Kết quả: A+ có bắt lỗi tốt hơn A không

| Chỉ số (45 instance) | A lượt 1 | A lượt 2 | A+ lượt 1 | A+ lượt 2 |
|---|---:|---:|---:|---:|
| Pass@1 | 37 (82,2%) | 36 (80,0%) | 37 (82,2%) | 34 (75,6%) |
| KillComplete@1 | 20 (44,4%) | 22 (48,9%) | 23 (51,1%) | 19 (42,2%) |

Trung bình hai lượt, A và A+ đều diệt đủ mutant ở 21/45 instance (46,7%). Khác biệt giữa A+ và A ở từng cặp lượt (từ −3 đến +3 instance) nằm trong mức dao động giữa hai lượt cùng nhánh: chạy lại A làm 2 instance đổi kết quả KillComplete, chạy lại A+ làm 10 instance đổi kết quả. Trên lô pilot (13 instance), KillComplete của A+ là 3/13, bằng A lượt 1 (3/13) và thấp hơn A lượt 2 (5/13).

Nối nhãn ca UT với kết quả từng instance (`ut_vs_aplus.md`; bản làm thay của anh Hoàng tính bằng script riêng, số khớp):

| Nhóm instance (45, mẫu vừa) | Số instance | KC A | KC A+ |
|---|---:|---:|---:|
| Có ít nhất một ca biên | 4 | 50% | 50% |
| Mọi ca UT đều không kiểm được | 7 | 71% | 43% |
| Mọi ca UT chỉ lặp Examples | 34 | 41% | 47% |
| Tất cả | 45 | 47% | 47% |

Chỉ 4 instance được đưa ca biên, và A+ bằng A ở cả 4, nên dữ liệu không đủ để thấy tác dụng của ca biên. Ở 7 instance mà mọi ca UT đều kiểm lệch đối tượng (algorand-sdk, `*_paths`), KillComplete của A+ thấp hơn A; nhưng nhóm nhỏ, cách chia nhóm chốt sau khi xem bảng, và 2 trong 7 instance nằm trong số bị chặn hạn mức ở A+ lượt 2, nên đây chỉ là gợi ý cần kiểm thêm, không phải kết luận.

### Trả lời

Trong phạm vi hai dự án, đặc tả UT của công cụ BA tạo sinh **chủ yếu lặp lại kịch bản** (71,3% số ca) và **một phần tư không kiểm được** (25,8%); phần thêm mới chỉ có 11 ca biên (2,7%) và không có ca lỗi nào. Đưa đặc tả này cho agent **chưa làm test bắt lỗi tốt hơn**: KillComplete trung bình của A+ bằng A (46,7%), và khác biệt nằm trong mức dao động giữa hai lượt. Để đặc tả UT có ích cho việc sinh test, công cụ cần (1) viết ca biên và ca lỗi mà kịch bản chưa có, thay vì diễn đạt lại Examples; (2) kiểm đúng đối tượng của kịch bản; (3) có bước kiểm tra ca UT trước khi dùng, ví dụ chính bộ kiểm chứng ở phần sau của chương.

### Giới hạn

- Nhãn do AI đề xuất và một người duyệt; độ tin cậy ở mức vừa phải (κ = 0,63). Người mã hoá lại phần mẫu vừa đã góp ý codebook ngày 23/11, nên không hoàn toàn độc lập với người viết codebook. Luật về kỳ vọng nói lại Examples được thêm sau khi thấy các ca lệch.
- Chỉ hai dự án mã nguồn mở và kịch bản Gherkin; tài liệu RF, DD và mã của bộ phận thuộc NDA nên không dùng được. Đây là đánh giá công cụ của bộ phận trên benchmark công khai, không phải triển khai tại doanh nghiệp.
- A và A+ chạy khác máy, tài khoản, ngày; 6/45 instance của A+ lượt 2 bị chặn hạn mức rồi sinh lại. So sánh A với A+ là mô tả, không có phép kiểm định đăng ký trước.
- Phép nối nhãn với kết quả (`ut_vs_aplus.md`) là quan sát sau khi xem số, số nhóm nhỏ.

## Lượt xác nhận bộ kiểm chứng (BG-09)

### Phương pháp

Từ quan sát hậu nghiệm trên dữ liệu cũ, nhóm đóng băng giao thức BG-08 trước khi sinh test mới. Thử nghiệm xác nhận chỉ can thiệp G2/G4, không đánh giá toàn bộ bốn cổng. Mẫu gồm 40 instance (20 mỗi project) chọn bằng hash sau loại ID đã dùng; held-out theo instance, không theo feature/repo. Hai nhánh cùng đặc tả UT mới từ công cụ BA tạo sinh: control sinh một lần; gates sinh độc lập rồi kiểm tĩnh, sandbox trên code đúng (G2), và kiểm mẫu mutation (G4). Mỗi cổng cho tối đa một lần sửa, kiểm lại G2 sau sửa; G4 dùng cùng mẫu 10 mutant đã khóa, không đưa mutant ngoài mẫu vào feedback. Candidate cuối được giữ kể cả còn cảnh báo. Cùng model gpt-6.1-sol, Codex 0.161.0, high cho sinh/sửa, medium cho BA.

Chỉ số chính KC_ngoài đòi hỏi pass và diệt hết mutant trong effective pool trừ mẫu feedback; lỗi test tính 0, outcome hạ tầng chưa xác định không được tự tính 0. Kiểm định hoán dấu hai phía theo cụm feature; KTC 95% bootstrap cụm phân tầng theo project, 10.000 lần. Hai instance thuộc feature BA chạm trần bị loại đối xứng theo quyết định đã duyệt; mẫu cuối 38 cặp. Hai call recovery lỗi ở feature khác bị cách ly, vẫn tính chi phí vật lý; ngoại lệ ngân sách hợp lệ đã được duyệt. 

### Kết quả – cải thiện quan sát được

| Chỉ số | Control | Gates |
|---|---:|---:|
| Pass | 33/38 | 38/38 |
| KC toàn pool (mô tả) | 15/38 | 24/38 |
| KC_ngoài (chính) | 15/38 | 24/38 |
| Recall ngoài mẫu trên test pass | 82,35% (n=33) | 97,05% (n=38) |

Hiệu KC_ngoài +23,68 điểm % (9 cải thiện, 29 giữ nguyên, không suy giảm), p=0,015625, KTC 95% [+11,11; +36,84]. Duy kiểm chứng độc lập, khớp số chính; cận trên bootstrap 36,67 khi duyệt cụm theo thứ tự khác, tái lập 36,84 khi sắp tên như Việt. Giữ số Việt, không đổi kết luận. KC_ngoài tăng ở cả python-docx (7/20 → 12/20) và algorand-sdk (8/18 → 12/18), chỉ mô tả theo project. Cùng với Pass tăng từ 33/38 lên 38/38 và recall ngoài mẫu trên các test pass tăng từ 82,35% (n=33) lên 97,05% (n=38), kết quả phù hợp với việc lợi ích của quy trình không giới hạn ở mẫu mutant được dùng làm feedback; feedback làm lộ một phần mã nên chưa tách được hai khả năng (xem giới hạn).

Trên thang sinh → nối → thực thi → oracle, G2 xử lý lỗi nối/thực thi (6 test trượt ban đầu); G4 hướng tới thiếu kiểm tra hành vi (cảnh báo G4 giảm từ 15/38 trước sửa xuống 2/38 ở candidate cuối, cùng mẫu mutant). Đây không phải phép phân rã nhân quả hiệu ứng. Cảnh báo tĩnh ban đầu 2/38, cả hai nằm trong 6 lỗi runtime. FPR benchmark trên candidate cuối 0/24 ở gates là hệ quả định nghĩa pool; FPR trước sửa và FDR hợp đồng chưa đủ dữ liệu/nhãn, giữ NA. Không quảng bá độ đúng nghiệp vụ.

### Chi phí và giới hạn

Chi phí model quan sát control 5.539.572 token, gates 9.026.788 (+63% xấp xỉ), còn một session gates thiếu token; BA dùng chung 4.170.233 token quan sát, không tính hai lần, hai dòng lỗi ghi 0 chưa chứng minh không tiêu token. Thời gian full evaluation 3.664,65 s và 4.754,50 s; thêm 6.814,42 s chạy cổng theo receipt. Đây không phải wall-clock toàn lượt.

### Trả lời phần RQ4 về bộ kiểm chứng

Có bằng chứng cải thiện KC_ngoài với quy trình G2/G4 + sửa + feedback trên mẫu xác nhận, đồng thời Pass và recall quan sát cải thiện; đánh đổi là token sinh/sửa quan sát cao hơn khoảng 63% và thêm thời gian chạy cổng. Không quy hiệu quả riêng cho G2 hoặc G4; diff mutation làm lộ một phần code cho gates. Chưa chứng minh hiệu quả trên module doanh nghiệp, chỉ một model và hai project. BG-10 đánh giá khả năng áp dụng riêng, không suy diễn kết quả phiếu trước khi có.

Nguồn: ../xac_nhan/giao_thuc.md, ../xac_nhan/ket_qua.md; biên bản đối chiếu WS7. Tái lập: ../xac_nhan/analyze_final.py. Bản nháp WS6, chờ rà soát BG-12.

## Đặc tả UT trên tài liệu yêu cầu dạng PRD (DevBench)



*Đặt ở chương 6, phần 6.D (Duy chốt 14/12, #47). Loại bằng chứng: **mô tả** (`EXPERIMENTS.md`); riêng gợi ý luật ở mục 6.D.4 là **sau khi xem số**. Mọi con số lấy từ [`so_lieu.md`](so_lieu.md), sinh bởi [`so_lieu.py`](so_lieu.py).*

### Mục đích

Ở Req2Test-Bench, yêu cầu đầu vào là kịch bản Gherkin, đã có cấu trúc Given/When/Then. Tài liệu yêu cầu thường gặp hơn là văn xuôi: mục tiêu, mô tả chức năng, tiêu chí nghiệm thu, đôi khi mơ hồ hoặc tự mâu thuẫn. Phần này đánh giá công cụ BA tạo sinh đang được bộ phận phát triển trên benchmark công khai DevBench, với đầu vào là PRD (product requirements document), và hỏi:

- Ca UT trong đặc tả do công cụ sinh, khi chuyển thành JUnit, chạy được và đạt tới đâu, và hỏng ở khâu nào?
- Đặc tả UT có bám đúng PRD không, nhất là ở chỗ PRD mơ hồ hoặc mâu thuẫn?

Đây là đánh giá công cụ của bộ phận trên benchmark công khai, không phải triển khai tại doanh nghiệp.

### Phương pháp

**Chọn repo.** DevBench (repo DevEval, commit `bb593c1f`) có 5 repo Java, mỗi repo có `docs/PRD.md`. Cả 5 repo build và chạy được test gốc trong Docker JDK 14.0.2 (bảng dữ liệu nền của Lưu, `work/WS5-luu/build_baseline.csv`). Hào chấm độ rõ PRD theo thang 1–3, với chỉ số quyết định là C3(ii): tỷ lệ yêu cầu suy ra được kỳ vọng (oracle) từ PRD cộng ngữ nghĩa chuẩn của khái niệm PRD gọi tên (`prd_review.md`). Thang và điểm do AI đề xuất, Hào duyệt ngày 22/11/2026.

Table: Độ rõ PRD và quyết định chọn repo.

| Repo | C3(ii) có oracle | Điểm độ rõ | Phụ thuộc khi chạy test | Quyết định |
|---|---|---|---|---|
| java_heap | 8/10 (80%) | 2 | không | chọn |
| idcenter | 7/9 (78%) | 2 | không | chọn |
| Actor_relationship_game | 5/8 (63%) | 2 | API TMDB thật, khoá API, Internet | loại |
| redis-cache | 2/7 (29%) | 1 | Redis server | loại |
| image-similarity | 1/6 (17%) | 1 | ảnh mẫu, có thể cần Internet | loại |

Hai repo được chọn đứng đầu C3(ii) và chạy test không cần dịch vụ ngoài. Chúng khác kiểu nhau: idcenter là bộ sinh ID kèm lệnh dòng lệnh, PRD có tiêu chí nghiệm thu kiểm được; java_heap là hai cấu trúc heap, PRD chỉ gọi tên thao tác, mọi kỳ vọng phải dựa vào ngữ nghĩa chuẩn của heap.

**Đầu vào cho công cụ.** Mỗi repo một file đầu vào: một dòng giới thiệu sản phẩm, rồi chép nguyên văn `docs/PRD.md` (`work/WS4-hao/intake/`). Không sửa chỗ mơ hồ hay mâu thuẫn; phát hiện chúng là việc của công cụ.

**Lượt chạy công cụ.** Việt chạy một lượt cho mỗi repo ngày 22/11/2026, model gpt-6.1-sol, mức suy luận medium, 4 giai đoạn (BRD, SRS, thiết kế cơ bản, thiết kế chi tiết kèm đặc tả kiểm thử). Kết quả ở `results/DevBench/`. Công cụ sinh 20 ca UT cho idcenter và 32 ca cho java_heap. Lượt chạy tốn 322.168 token trong 11,7 phút (idcenter) và 306.144 token trong 14,3 phút (java_heap). Trong lượt chạy không ai trả lời câu hỏi của công cụ: log bước SRS ghi `exchanges`, `reasked`, `escalations` đều bằng 0.

**Chuyển ca UT thành JUnit.** Mỗi ca UT thành đúng một phương thức JUnit 5 mang `test_id`. Quy tắc viết trước khi có đặc tả (`TASK.md` Việc 4): không sửa giá trị kỳ vọng cho khớp code; test trượt là kết quả, không phải lỗi cần sửa; chỉ sửa lỗi dịch thuần tuý và ghi lại. Mỗi ca được gán một mức ánh xạ:

- `du`: dịch thẳng;
- `dien_giai`: phải hiểu thêm một chỗ của đặc tả, cách hiểu ghi kèm;
- `mot_phan`: chỉ kiểm được phần quan sát được của kỳ vọng;
- `khong_anh_xa`: code không có thành phần mà ca đòi; phương thức vẫn có nhưng đánh `@Disabled` kèm lý do.

AI (Claude Code) dịch 52 ca và đề xuất mức ánh xạ; Hào kiểm nghĩa từng JUnit so với ca UT gốc (26/11/2026). Như vậy phần này đo **đặc tả UT**, không đo một agent sinh test: bước dịch do người kiểm, không tự động.

**Đặc tả có đúng PRD không.** Mỗi ca được gán nhãn `dac_ta_dung_prd`, xét riêng với chuyện test có khớp code: `co` (kỳ vọng lần được về PRD, trực tiếp hoặc qua ngữ nghĩa chuẩn, và không trái PRD), `khong` (đặc tả thêm hành vi PRD không có cơ sở), `khong_ro` (PRD mơ hồ hoặc mâu thuẫn đúng ở chỗ ca kiểm). AI đề xuất nhãn, Hào duyệt từng nhãn (26/11/2026).

**Đo.** Mỗi repo chạy hai lượt trên bản sạch của DevEval: *trước* (chỉ test gốc) và *sau* (test gốc cộng JUnit mới), Gradle và JaCoCo trong Docker JDK 14.0.2, dùng script của Lưu. Số chính thức do Lưu đo (`work/WS5-luu/junit_hao/`); bản đối chiếu của Hào (`run.sh`) khớp 52/52 ca và khớp độ phủ cả 4 lượt. Ca `khong_anh_xa` được tính là không biên dịch, không chạy, không đạt (quy ước; thực tế cả 52 phương thức đều biên dịch được).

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

**Trên thang kết quả** (sinh → biên dịch → nối → thực thi → oracle), hai đoạn có ca rơi là **nối** và **oracle**: 52 ca được sinh và cả 52 phương thức biên dịch được; 12 ca dừng ở khâu nối, vì đặc tả gắn với thành phần code không có; 40 ca thực thi; 2 ca trượt ở khâu oracle; 38 ca đạt (95,0% số ca chạy). Cột "Biên dịch" ở đây là số thực tế (lượt *sau* của Lưu có thêm đúng 20 và 32 test); Bảng 6.D.2 và `rq1_devbench.csv` theo quy ước TASK.md tính 12 ca `khong_anh_xa` là không biên dịch, nên ghi 40.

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

**So với Req2Test-Bench.** Ở Req2Test-Bench, 72/73 lượt trượt hỏng ở khâu gọi API hoặc framework (E1 hai lượt và A+; Hiền phân loại, Thuỳ Anh rà soát và đồng ý 73/73). Trên DevBench, 12/14 ca không đạt cũng dừng ở khâu nối. Cùng khâu nhưng khác cơ chế: ở Req2Test-Bench, agent gọi sai một API có thật; ở DevBench, đặc tả UT viết từ PRD khi chưa thấy code, và đòi thành phần mà bản cài đặt không có. Hai số đếm trên đơn vị khác nhau (lượt trượt của agent, ca UT do người dịch), nên chỉ so được hướng, không so được tỷ lệ.

Điều này gợi ý một luật cho cổng 1 (đặc tả) của bộ kiểm chứng: ca UT kiểm một yêu cầu còn câu hỏi mở thì đánh dấu "cần xác nhận" thay vì để `active`. Làm theo truy vết hiện có của công cụ thì luật quá rộng: nó bắt được cả 2 ca trượt, nhưng đánh dấu cả 20/20 ca idcenter (và 14/32 ca java_heap), vì mỗi ca truy về nhiều yêu cầu và gần như yêu cầu nào của idcenter cũng chạm một câu hỏi mở. Muốn dùng được, luật phải so nội dung câu hỏi với đúng đại lượng ca kiểm (ở đây là số ID sinh ra), không chỉ so mã yêu cầu. Đây là gợi ý *sau khi xem số*, trên 2 repo, chưa kiểm trên dữ liệu mới.

### Giới hạn

- **Quy mô.** 2 repo nhỏ, mỗi repo một lượt công cụ: không đo được mức dao động giữa lượt, không khái quát cho PRD khác. Đây là case study.
- **Bước dịch do AI làm, một người kiểm.** Mức ánh xạ và nhãn `dac_ta_dung_prd` do AI đề xuất, Hào duyệt; không có người thứ hai gán nhãn độc lập, nên không có số đồng thuận. Người dịch khác có thể xếp một số ca `mot_phan` thành `khong_anh_xa` hoặc ngược lại.
- **Quy ước đếm.** Trong `rq1_devbench.csv` và Bảng 6.D.2, ca `khong_anh_xa` được tính là không biên dịch, dù thực tế biên dịch được; Bảng 6.D.3 dùng số thực tế và xếp 12 ca này vào khâu nối. Lượt *sau* của java_heap phải ghi đủ "tổng 34, bỏ qua 12, 22 chạy và đạt" (`DECISIONS.md`, 01/12/2026).
- **Chưa có mutation.** Chỉ có độ phủ JaCoCo; không so được với KillComplete ở Req2Test-Bench.
- **Kỳ vọng phụ thuộc quy ước.** Với java_heap TC-UT-0002 và 0005, lớp `Node` là private nên cây được dựng bằng chuỗi `insert`; kỳ vọng `[7, 4, 2, 9, 5]` ban đầu được dò theo `merge()` của chính code. Khi đối chiếu (26/11/2026), dò bằng thuật toán leftist heap chuẩn cũng ra cùng cây, nên kỳ vọng suy ra được mà không cần code, nhưng vẫn phụ thuộc quy ước không đổi nhánh khi npl bằng nhau (`junit/java_heap/ghi_chu.csv`).
- **Phụ thuộc thời gian.** ID của idcenter phụ thuộc đồng hồ; bản dịch đầu của TC-UT-0003, 0004 tạo instance mới ngay, nên kết quả phụ thuộc thời điểm chạy. Ngày 25/11/2026 hai ca được sửa để chờ sang mili giây kế tiếp trước khi tạo instance mới, vì một lần khởi động lại thật không xong trong cùng mili giây; kỳ vọng không đổi, và hai ca chuyển từ trượt sang đạt. Số trong chương là sau khi sửa (`junit/idcenter/ghi_chu.csv`).
- **Đo không mù.** Lưu đã đọc README của Hào trước khi đo; số của Lưu do script riêng đọc thẳng JUnit XML và báo cáo JaCoCo.
- **Benchmark công khai.** DevEval công khai, nên model có thể đã thấy các repo này khi huấn luyện. Công cụ chỉ nhận PRD, không nhận code, nên ảnh hưởng nếu có là lên cách hiểu PRD.

## Đánh giá của người phát triển công cụ tại bộ phận (BG-10)

\textit{[Chưa có: \texttt{work/WS4-hao/bao\_cao/ch6\_bg10.md}]}
