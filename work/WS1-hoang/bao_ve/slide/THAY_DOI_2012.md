# Sửa slide theo góp ý của người xem phản biện (20/12/2026)

Góp ý dựa trên bản PDF 42 slide (PR #130, commit 3602d96). Bản mới có 49 slide: vẫn 30 slide trình bày, thêm 7 slide phụ lục. Không chạy thí nghiệm mới, không gọi model, không chấm lại. Số mới đều tính từ dữ liệu đã lưu, bằng `thong_ke_them.py`.

Trạng thái: Hoàng duyệt và cho gộp ngày 20/12/2026. Bản trong `Presentation/Bao_ve/` là bản này, bỏ ghi chú người nói (ghi chú có phần trả lời câu hỏi, chỉ dùng nội bộ).

## Từng góp ý

| # | Kiểm với bằng chứng | Đã sửa | Còn hở |
|---|---|---|---|
| 1. A/B không tách được "thấy code" | **Đúng.** Hai nhánh khác nhau ở view; nhánh A không phiên nào chạy test thành công (python-docx 0/246; algorand-sdk 5/114 phiên thử chạy, cả năm báo lỗi ở thân hàm bị che). Có một ô trung gian sơ bộ là B-norun: 45 instance, một dự án, một lượt | Slide 8 có ma trận 2×2, ghi ô "che code mà chạy được" là chưa đo. Slide 5, 14, 16, 18, 25, 27 gọi đúng là "thấy code và chạy được test". Slide 44: số của ba ô đã có và thiết kế 2×2 đề xuất | Chưa biết yếu tố nào có tác dụng. Ô thứ tư cần runner kín, chưa dựng |
| 2. 38 cặp đo chung cổng và sửa | **Đúng.** Giao thức chỉ có hai nhánh; đường sửa do kết quả kiểm quyết định, không ngẫu nhiên | Slide 5, 7, 8, 11, 16, 22, 25, 29 ghi "đo chung cổng 2, cổng 4 và bước sửa". Slide 45: đường sửa (chỉ mô tả) và năm nhánh đề xuất cùng trần token | Chưa có tác dụng riêng của từng cổng. Phép so với sinh hai lần (15/38) chọn sau khi xem số, chưa thay được đối chứng cùng ngân sách |
| 3. KC là thước đo đại diện | **Đúng.** KC chỉ tính mutant mà test của lập trình viên diệt được | Slide 10: công thức, mẫu số, số loại trừ và giới hạn của KC. Slide 19: biểu đồ chồng đủ n = 180. Slide 43: mẫu số và loại trừ của hai thí nghiệm, những gì KC bỏ qua | Chưa đo trên lỗi thật hay dự án mới |
| 4. Hai dự án, một model, người gán nhãn là người làm | **Đúng.** Thuỳ Anh rà 73/73 nhãn RQ1 nhưng có thấy nhãn của Hiền, nên không gọi là "độc lập" | Slide 7, 17, 25, 29 ghi phạm vi. Slide 46: ai gán từng loại nhãn, kiểm lại ra sao, thiếu gì | Chưa có model thứ hai, chưa có mã hoá mù bởi người ngoài nhóm |
| 5. Thống kê và chi phí | **Đúng là slide cũ thiếu.** +63% là cận dưới: chỉ nhánh có cổng thiếu log token của một phiên | Slide 18, 22 có KTC và p cạnh biểu đồ. Slide 41: đơn vị, cụm, phép chính, KTC, p, hiệu chỉnh Holm. Slide 42: chi phí tách theo khâu, phần nào thiếu | Không khôi phục được log token của phiên lỗi. E1 lượt 1 cũng thiếu số token ở algorand-sdk (48/57 và 55/57) |
| Trình bày | Hình slide 4, 11 chữ quá nhỏ; slide 16 là bảng dày chữ | Slide 4, 11: hình dàn lại hai hàng, chữ khoảng 12–14 pt, đủ chữ của bản gốc (script tự so). Slide 16 thành hình quy trình với bốn kết quả lớn; bảng cũ ở slide 47. KC và n ghi trên slide 5, 16, 18, 19, 21, 22, 25 | Slide 20, 23, 24 chép nguyên chữ của Thuỳ Anh và Hào nên không sửa |

## Phép tính thêm, làm sau khi xem số

Chỉ để kiểm độ nhạy; báo đủ, kể cả số không thuận. Kết luận không đổi:

| Phép | Định trước | Holm (sáu phép) | Hoán dấu theo cụm |
|---|---|---|---|
| E1 Pass, lượt 1 và 2 | p < 0,001 cả hai | < 0,001 và 0,002 | 0,002 và 0,008 |
| E1 KC, lượt 1 và 2 | 0,096 và 0,064 | 0,127 cả hai | 0,233 và 0,047 |
| Kịch bản là chuẩn | 0,0007 | 0,003 | (là phép chính) |
| Lượt xác nhận | 0,0156 | 0,047 | (là phép chính) |

Kế hoạch viết trước (`PLAN.md` mục 5) ghi cả McNemar và KTC theo cụm. Ở KC lượt 2 hai phép lệch nhau: KTC [+1,0; +9,6] không chứa 0, McNemar p = 0,064. Con số 0,047 là của phép hoán dấu thêm sau khi xem số; cũng phép đó cho lượt 1 là 0,233, nên không dùng làm bằng chứng "đạt ngưỡng".

Slide nay viết mạnh hơn bản trước, theo đúng bằng chứng (Hoàng yêu cầu 20/12): "Pass tăng rõ, KC có dấu hiệu tăng", nêu cả hai lượt cùng tăng, KTC từng lượt và số gộp +4,7 điểm [+0,6; +9,0] có ghi là tính sau khi xem số.

## Người trình bày cần đọc lại

Lời nói của năm slide trước chép nguyên từ bài của từng bạn, nay soạn lại trong `loi_noi.md` và có dòng `[Soạn lại từ …]`: 8 và 19 (Duy), 17 (Hiền), 18 và 22 (Việt). Nội dung slide 4, 7 (Lưu), 10 (Duy), 11 (Hào), 21 (Thuỳ Anh), 27 (Hiền) cũng đổi một phần.

## Chỗ khác trong repo còn viết mạnh hơn slide

Chưa sửa vì ngoài phạm vi yêu cầu, hoặc là bài của người khác:

- `work/WS1-hoang/bao_cao/ch8.md` mục 8.1 và 8.2: "lợi ích nằm ở việc chạy test", "Cho agent chạy test. Đây là phần lợi ích rõ nhất".
- `work/WS1-hoang/arxiv/conclusion.md` dòng 6 (bản ghép: `paper.md` dòng 338): "The benefit of seeing code appears to come from executing tests". Câu sau có ghi "preliminary one-project ablation", nhưng câu đầu vẫn quy tác dụng cho một yếu tố.
- `work/WS7-duy/dong_gop.md` (C1) và `work/WS7-duy/bao_cao/ch3_1_3_3.md` dòng 32: "Lợi ích của việc cho agent thấy code đến chủ yếu qua việc được chạy test".
- `work/WS7-duy/bao_cao/ch3_1_3_3.md` dòng 16 ("cả thang, đổi một biến") và `work/WS7-duy/bao_ve/slides.md` slide 2 ("mỗi thí nghiệm đổi một biến").
- `work/WS2-hien/bao_ve/slides.md` slide 3: "rà soát độc lập". (Slide 2, chép nguyên ở slide 37, đã đổi "đổi một biến" thành "mỗi lần đổi một điều kiện (có thể gồm nhiều yếu tố)".)
- `work/WS4-hao/bao_ve/slides.md` slide 4, chép nguyên ở slide 24: "cao hơn khoảng 63%", nên là "ít nhất khoảng 63%".

## Soát lại từng câu hỏi nghiên cứu (tối 20/12/2026)

So slide 6 với 17–22 và 25: mỗi câu hỏi có được trả lời đúng bằng chứng không. Hoàng góp ý năm điểm rồi duyệt câu chữ. Không chạy thí nghiệm mới, không gọi model, không chấm lại. Số mới duy nhất (55 và 15) đếm từ kết quả đã lưu bằng `../../ne-loi/dem_ne_loi.py`.

Trạng thái: ở nhánh `ws1-hoang-slide-soat-rq`, chờ Hoàng xem, chưa gộp. Bản trong `Presentation/Bao_ve/` của nhánh này đã dựng lại theo.

| Slide | Đã đổi | Căn cứ |
|---|---|---|
| 6 | RQ2, RQ3, RQ4 tách thành các ý a, b, c để slide sau trả lời được từng ý | |
| 17 | Tiêu đề ghi "đã phân loại"; nêu 11 lượt trượt của A+ lượt 2 nằm ngoài 73; bỏ câu "đặc tả UT không giúp khâu này" | `work/WS3-thuyanh/bao_ve/data.json` |
| 18 | "Chưa tách được yếu tố nào" đổi thành "Lợi ích gắn với việc chạy được test (sơ bộ)". Thẻ ba thêm nhóm test đạt mà bỏ sót lỗi: 55 → 15/320 | `../../y-kien-1-2/ket_qua.md`, `../../ne-loi/` |
| 19 | Giải thích AUC; tách "không chạy tới" và "chạy tới mà không kiểm"; ghi đơn vị là lượt mutant sống | `work/WS7-duy/bao_cao/ch5_3.md` |
| 21 | "46,7% = 46,7%" ghi rõ chưa đủ để kết luận tương đương; so 5,5 với 6,0 instance; mẫu 45 chọn phân tầng | `work/WS7-duy/aplus_vs_noise.md`, `results/Aplus2/README.md` |
| 22 | Thêm "sinh hai lần, không phản hồi: vẫn 15/38"; còn 14/38 chưa đạt, cổng 4 không cảnh báo 12; 1/9 test tốt hơn bị lệch kịch bản. "≥ 63%" đổi thành "ít nhất khoảng 63%" (số ghi được là 62,95%) | `../../bg09-best2/README.md`, `work/WS6-viet/xac_nhan/ket_qua.md`, `work/WS6-viet/test_diff/README.md` |
| 25, 27 | Theo các slide trên; câu rút ra viết lại | |

**Người trình bày cần đọc lại:** Duy (6, 19), Hiền (17, 27), Việt (18, 22), Thuỳ Anh (21), Hoàng (25). Lời nói slide 21 vẫn là bài của Thuỳ Anh.

**Còn hở**

- Nhánh "thấy code, không chạy được test" mới có 45 instance của một dự án, một lượt; ô "che code mà chạy được" chưa đo.
- 55 là số test đạt mà sót lỗi, không phải số ca agent cố ý né. Chữ "né lỗi" dựa trên chú thích của agent trong một số test; 19 nhãn trong `../../ne-loi/binh_luan.csv` do AI đề xuất, **Hoàng chưa duyệt**, nên slide không ghi số 19 hay tỷ lệ của nhóm này.
- Phép so "sinh hai lần" làm sau khi xem số và chỉ thử hai lần sinh.
- 11 lượt trượt của A+ lượt 2 chưa phân loại (đã phân loại ngày 23/12, slide 15 ghi lại).
- Bài báo và báo cáo chưa có số 55 → 15.

## Nối tiếp từ M2 (tối 20/12/2026)

Hoàng duyệt cách xếp này tối 20/12: bài bảo vệ đi tiếp từ báo cáo tiến độ 2 (M2, 25/11) thay vì trình bày lại từ đầu. Không chạy thí nghiệm mới, không gọi model, không chấm lại.

**Số slide ở các mục trên là của bản 49 slide.** Bản này có 52 slide: 29 slide trình bày, 4 tài liệu tham khảo, 19 phụ lục.

| Slide mới | Đã đổi | Căn cứ |
|---|---|---|
| 4 | Thêm "Từ M2 đến nay": kết luận nào đổi, phần nào mới, phần nào giữ nguyên | bài M2 slide 4, 10–14, 24, 27; `data.json`; `../../ne-loi/ket_qua.json` |
| 7 | RQ4 ghi "đã cập nhật theo góp ý của thầy" | `REVIEW_RESPONSE.md` dòng "Chốt 4 RQ" |
| 12 | Gộp ba slide lý thuyết (khái niệm Chương 9, ba bài gốc, từ bài gốc đến thiết kế) | ba slide cũ giữ nguyên ở phụ lục 48, 49, 50 |
| 16 | KC lượt 2 ghi "gần ngưỡng 0,05, bằng chứng chưa đủ mạnh" | `data.json` |
| 18 | Thêm một ca cụ thể: hai test cùng đạt, một test sót 6/99 mutant ở cả hai lượt | `ca_sot_loi.py`, `ca_sot_loi.json` |
| 25 | So với M2 thay cho lần 1 | bài M2 slide 24 |
| 47 | Quy trình thực nghiệm chuyển từ slide 9 xuống phụ lục | |

Lời nói của slide 5, 6, 7, 8 rút ngắn vì nội dung đã trình bày ở hai lần trước. Tổng thời lượng vẫn khoảng 20 phút.

**Ngưỡng của KC.** p = 0,096 và 0,064. Slide viết "có dấu hiệu tăng", "gần ngưỡng, bằng chứng chưa đủ mạnh", không viết "có ý nghĩa". Lý do: nhóm dùng ngưỡng 0,05 ở mọi phép kiểm, và đổi sang 0,10 sau khi đã thấy số là chọn ngưỡng theo kết quả. Nếu thầy hỏi về ngưỡng 0,10 cho nghiên cứu thăm dò: câu trả lời soạn sẵn ở ghi chú slide 16.

**Câu M2 đã nói lại.** M2 viết KC "tăng có ý nghĩa" theo số gộp hai lượt; phép gộp làm sau khi xem số nên nay không dùng để kết luận. Số không đổi, chỉ đổi cách đọc.

**"Né lỗi" ở slide 16.** Thẻ ba nay có mốc so: cùng 320 lỗi, test đạt mà sót lỗi là 7 khi agent thấy code đúng, 55 khi code có lỗi, 15 khi nhắc "kịch bản là chuẩn". Trong cùng instance và cùng prompt, lỗi đang cài bị sót 55/294, lỗi không cài 10/294. Vì vậy slide gọi hành vi này là "né lỗi", bỏ chữ "hay", và không nói agent cố ý (Hoàng duyệt tối 20/12). Mục "Còn hở" ở trên viết trước khi có mốc so này. Số: `../../ne-loi/ket_qua.json`.

**Người trình bày cần đọc lại:** Hoàng (4, 6, 25), Duy (7, 18; slide quy trình không còn trình bày), Hiền (12), Việt (16), người nói slide 5 và 8.

**Còn hở:** ca ở slide 18 là ca minh hoạ, chọn sau khi xem số; ở ca này nhánh B kém nhánh A, ngược chiều với kết quả chung của RQ2 (ghi chú slide 18 có câu trả lời). README của Thuỳ Anh còn ghi số slide cũ (20, 21, 39), nay là 19, 20, 38.

## Ghép bốn slide mới của Thuỳ Anh (tối 20/12/2026)

Thuỳ Anh làm lại phần RQ4a theo câu hỏi và thứ tự của chương 6 (PR #171). Hoàng duyệt cách ghép: hai slide đầu vào bài chính, hai slide sau vào phụ lục để giữ khoảng 20 phút. Không chạy thí nghiệm mới, không gọi model, không chấm lại.

**Bài nay có 53 slide** (thêm slide 38). Mọi slide phụ lục từ 38 trở đi ở các mục trên tăng thêm một.

| Slide | Đã đổi | Căn cứ |
|---|---|---|
| 19 | Lưới 415 ô đổi thành ba thanh 296, 107 và 11 ca; nguyên chữ của Thuỳ Anh | slide 1 của Thuỳ Anh |
| 20 | Bỏ "46,7% = 46,7%", cặp số 5,5 và 6,0 và biểu đồ. Nay là hai ô A và A+, chênh lệch từ −3 đến +3 instance đặt cạnh 2 và 10 instance đổi khi chạy lại. Giữ câu mẫu 45 chọn phân tầng | slide 2 của Thuỳ Anh, chương 6 mục 6.1.5, `results/Aplus2/README.md` |
| 38 (mới) | Luật gợi ý UTQ-01, nguyên chữ. Thêm một câu ở chân: 153 cảnh báo là của bản luật trong công cụ, bản nhóm viết lại báo 131 | slide 3 và `data.json` của Thuỳ Anh, mục `utq01_415` |
| 39 | Trả lời RQ4a và ba việc, nguyên chữ | slide 4 của Thuỳ Anh |

**Người trình bày cần đọc lại:** Thuỳ Anh (20: lời nói rút gọn từ slide 2 và 4). Lời nói slide 19 chép nguyên.

## Bản Hoàng soát và sửa tay (tối 20/12/2026)

Hoàng sửa thẳng trên file pptx 52 slide (nhánh `ws1-hoang-sua-slide`, commit `cebac79`). Các chỗ sửa được đưa vào `ghep_slide.py` để lần ghép sau không mất. Số không đổi.

| Slide | Hoàng sửa |
|---|---|
| 4 | Bỏ "bằng chứng chưa đủ mạnh" và "(sơ bộ)" trong bảng; "Giữ nguyên" thành "Không thay đổi" |
| 5, 6, 15, 17, 18 | Đổi câu ở thanh nhấn hoặc tiêu đề. Slide 18 bỏ dòng chú thích ở chân; nội dung đó còn trong ghi chú |
| 7 | Viết lại câu hỏi RQ1, RQ2a, RQ3 |
| 9 | Ô chưa đo ghi lý do: có thể lộ code qua phản hồi |
| 16 | Bỏ câu nói ô "che code mà chạy được" chưa đo (slide 9 vẫn ghi) |
| 20 | Câu "Ý nghĩa cho bộ phận"; bỏ chú thích ở chân, chuyển sang ghi chú |
| 21 | Tách dòng ghi phần token còn thiếu |
| 24 | RQ1 thêm "Cổng 1 kiểm tra checklist UT"; bỏ câu 11 lượt chưa phân loại (slide 15 vẫn ghi); đổi câu cuối phần Rút ra |
| 25 | Ẩn khi trình chiếu |
| 28 | "Kế hoạch phát triển"; viết lại việc 1, 2, 3 |

Slide 20 của Hoàng sửa trên bố cục cũ; ở đây câu chữ đó được đặt vào bố cục mới của Thuỳ Anh. Khi chép có sửa lỗi gõ ("bổ xung", "bao nhiều"). Lời nói slide 5, 7, 20, 28 sửa theo; ghi chú slide 7 thêm câu trả lời về tỷ lệ oracle sai, đếm từ `work/WS2-hien/fail_causes.csv`.

## Chỉnh sau khi gộp (đêm 20/12/2026)

Hoàng duyệt hai chỗ:

- **Slide 24, RQ1:** "Cổng 1 kiểm tra checklist UT" thành "Cổng 2 kiểm khâu nối, cổng 1 kiểm đặc tả UT", vì 72/73 lượt trượt hỏng ở khâu nối (slide 11: cổng 2 kiểm khâu này).
- **Token:** slide 14, 21, 24, 42, 47 và lời nói ghi thống nhất "khoảng 63%", bỏ "ít nhất". Số tính được là 62,95%, chưa gồm một phiên thiếu log của nhánh có cổng; slide 21 và 42 vẫn ghi điều này.

- **Slide 7:** chân slide ghi "Câu hỏi ghi bản rút gọn, nguyên văn ở báo cáo và README". Câu chữ RQ chính thức là bản trong báo cáo, mục 3.1 (chốt 07/12), README và bài báo theo bản đó.

## Sửa theo góp ý lần 3 của thầy (23/12/2026)

Hào làm thay nhóm theo góp ý lần 3, dựa trên gói nộp 22/12 (mục 2 dòng 3, mục 3 dòng "Slide 4", mục 4, mục 5). Chỉ sửa câu chữ và cách xếp trong slide; không có số thí nghiệm mới, không gọi model, không chấm lại. Vẫn 53 slide, **số thứ tự không đổi**.

| Slide | Đã đổi | Căn cứ |
|---|---|---|
| 4 | Tách dòng "Bộ kiểm chứng" thành hai: công cụ V1.0 (dòng lệnh, kiểm test cho dự án Python/Behave, không tự sửa test) và số đo 15 → 24/38 của hệ thống script thí nghiệm có bước agent sửa test | `USAGE.md`, `Code/README.md`, `work/WS6-viet/bao_cao/ch6_bg09.md` |
| 11 | Thanh nhấn phân biệt ba thứ: công cụ V1.0, hệ thống script cho số đo RQ4, cổng 1 trong công cụ BA | như trên |
| 4, 6, 14, 21, 24, 26, 47 | Cạnh con số 15 → 24 ghi "của cả gói cổng 2, cổng 4 và bước sửa; tốn thêm khoảng 63% token" (14 và 47: tên gói ở cột bên trái) | `data.json` |
| 21, 41 | Chú thích p = 0,0156 là giá trị nhỏ nhất phép hoán dấu có thể cho khi chỉ có 7 cụm khác 0 (2/2⁷) | `work/WS6-viet/xac_nhan/ket_qua.md` (p = 2/128) |
| 23, 25, 27 | Nêu thực trạng trước ("cổng 1 đang thử ở dạng gợi ý", chỉ cổng 1 có mã, PR chưa gộp), rồi mới dẫn biên bản "đã hoặc đang áp dụng" | `Confirmation/README.md` |
| 2, 23, 25, 27, 28, 46 | Phiếu 5, 5, 4, 5 gọi là "ý kiến ban đầu" của một người, cũng là người phát triển công cụ | `work/WS4-hao/bao_cao/ch6_bg10.md` |
| 27, 35, 38 | Luật UTQ-01 nêu cả hai chiều: bắt 102/107 trên mẫu gốc, 51/153 cảnh báo là báo nhầm, feature khác chưa đo. Slide 38 bỏ "0 báo nhầm" ở phép đo 109 ca vì cả 109 ca đều không kiểm được | `work/WS3-thuyanh/bao_ve/data.json` |
| 24 | Thành trang tóm tắt bốn RQ: bốn dòng, mỗi RQ một số chính và một giới hạn. Bỏ khỏi bảng số 245 → 280 và 55 → 15 (vẫn ở slide 16), kết quả A+ (vẫn ở slide 20); lời nói nhắc cả hai | `data.json`, `work/WS7-duy/bao_cao/ch5_3.md` |

Slide 23, 35, 38 chép nguyên bài của Hào và Thuỳ Anh, nên câu sửa nằm ở `THAY_CAU` trong `ghep_slide.py`, chờ chủ file sửa bài gốc.

**Slide tài liệu tham khảo:** chia 11 mục mỗi trang (trước là 12), vì có thêm ba bài thì bảng tràn; vẫn 4 trang. Dựng xong báo cáo phải chạy `tai_lieu.py` trước khi ghép slide.

**Người trình bày cần đọc lại lời nói:** Hoàng (4, 6, 24, 27, 28), Hào (11, 23), Thuỳ Anh (20), Việt (21), Hiền (26). Tổng thời lượng khoảng 21 phút.

## Đối chiếu lại với bài M2 (tối 24/12/2026)

Hoàng hỏi phần "Từ M2 đến nay" đã khớp với bài M2 chưa. Đối chiếu với toàn bộ `Presentation/Report_2/bao-cao-tien-do-2-1TT-25-11.pptx` thì slide 19 của bài M2 là ảnh, nên hai ô ở cột "Ở M2" trước đây ghi thiếu. Không có số thí nghiệm mới.

| Slide | Đã đổi | Căn cứ |
|---|---|---|
| 1 | Tên đề tài về như hai lần báo cáo trước (Hoàng chọn). Báo cáo giữ tên riêng; biên bản ghi cả hai tên | bài M1, M2 slide 1 |
| 4, thấy code hay chạy test | M2: thử riêng mới có 32/45 ca, chưa kết luận (trước ghi "mới quan sát từ log"). Nay: đủ 45 ca, vẫn sơ bộ | bài M2 slide 19; `../../y-kien-1-2/bao_cao_dem.md` |
| 4, code có lỗi | M2 đã thử nhắc "kịch bản là chuẩn" trên 30 ca, bắt lỗi 26 → 28 (p = 0,625) | bài M2 slide 19; `../../y-kien-1-2/ket_qua.md` |
| 4, RQ1, RQ4 | Ghi rõ 73 gồm 59 lượt của E1 và 14 của A+; câu hỏi về đặc tả UT ở M2 tên là E1+ | bài M2 slide 5, 10 |
| 4, lời nói | Sửa câu "khác mẫu": 30 instance của M2 đều nằm trong 173 instance mở rộng, lỗi cài rút lại. Thêm câu trả lời về phép gộp và về p = 0,625 | `../../y1-mo-rong/giao_thuc.md`, `sample.tsv`; `PLAN.md` bản 18/11 |
| 15, lời nói | 11 lượt của A+ lượt 2 đã phân loại ngày 23/12 (trước còn ghi "chưa phân loại"); nêu ca ranh giới `atomic_transaction_composer:175` | `work/WS4-hao/gop_y_lan3/A/README.md` |

## Soát trước khi nộp (tối 24/12/2026)

| Slide | Đã đổi | Căn cứ |
|---|---|---|
| 23 | Quy tắc chọn hai ca gửi P1 chốt 12/12, trước báo cáo tổng hợp nhưng sau khi đã có kết quả thô của 20/38 cặp; bỏ câu "ghi trước khi có kết quả" ở slide và lời nói | commit `af07bac8`, `8bfcb8e`; `work/WS4-hao/pilot/README.md` |
| 10, 14, 21, 26, 44, 48, 53; lời nói 49 | "10 mutant đã cho agent thấy" thành "10 mutant đã dùng để kiểm ở cổng 4": agent chỉ được báo những mutant còn sống, ở 15/38 instance có cảnh báo | `work/WS6-viet/xac_nhan/giao_thuc.md`, `ket_qua.md` |

## Góp ý trước khi nộp (24/12/2026, lần 2)

| Slide | Đã đổi | Căn cứ |
|---|---|---|
| Tất cả | Người nói: mỗi phần một hoặc hai người, đổi một lần; số lần chuyển người giảm từ 19 xuống 8. Tên ở chân slide, slide 2 và dòng [Tiếp theo] theo người nói mới; câu hỏi của slide do người soạn trả lời, ghi chú có đánh dấu | Hoàng, 24/12; README mục người nói |
| 4 | Từ 9 hàng còn 6 hàng, chữ từ 12,5 lên 16 pt. Phép thử "thấy code hay chạy test" chuyển sang lời nói, DevBench xem slide 22 | góp ý về mật độ chữ |
| 16 | Rút chữ ba thẻ; khoảng tin cậy của từng lượt chuyển sang phụ lục 42 và phần hỏi đáp | như trên |
| 21 | Rút chữ; bỏ dấu `**` in thừa; số cặp từng dự án xem phụ lục | như trên |
| 20 | So cùng một đại lượng: 5,5 instance (khác nhánh) với 6 instance (cùng nhánh). Câu về McNemar ghi "thuận lợi nhất cũng cần 6 instance lệch cùng chiều", vì 8 – 1 vẫn cho p = 0,039 | `work/WS7-duy/aplus_vs_noise.md`, Bảng 3 |
| 17, 18 | "Chạy tới mà không kiểm" thành "đã chạy qua nhưng chưa diệt được": script chỉ xem dòng chứa mutant có được chạy qua hay không | `work/WS1-hoang/phan-tich-ca/` |

## Phần dùng AI

Claude Code kiểm từng góp ý với dữ liệu trong repo, viết script, sửa slide, lời nói và file này. Hoàng duyệt.
