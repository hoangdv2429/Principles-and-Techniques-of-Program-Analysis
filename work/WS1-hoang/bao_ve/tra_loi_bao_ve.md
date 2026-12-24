# Hỏi–đáp: các câu hỏi của đánh giá lần 2 và hai câu nhóm tự thêm

Người làm: Đỗ Việt Hoàng · 15/12/2026, cập nhật 16/12/2026 theo `main` `d9d6dcc`; 22/12/2026 thêm phép đo lại 109 ca ở câu 6. AI máy chính (Claude Code) soạn nháp từ repo; Hoàng duyệt. Mỗi câu gồm trả lời, căn cứ và giới hạn. Mọi số trích từ script đã có trên `main`; chỗ còn chờ số ghi trong ngoặc vuông.

---

## Câu 1. Gates được sửa tối đa hai lần và tốn hơn khoảng 63% token. Nếu control sinh hai lần rồi chọn bản đạt thì sao?

**Trả lời.** Nhóm đã đo đúng câu này, không gọi thêm model. BG-09 sẵn có hai lần sinh một lần độc lập cho mỗi instance: bản của control, và lượt sinh đầu của nhánh gates trước mọi phiên sửa. Máy chính chấm full pool lượt sinh đầu đó.
- **Sinh hai lần, chọn bản đạt:** KC_ngoài 15/38. Kể cả chọn bản tốt nhất khi biết hết mutant, vẫn chỉ 15/38. Bộ cổng đạt 24/38.
- Cả 9 cặp bộ cổng tốt hơn đều là instance mà **cả hai lần sinh đều không đạt KC_ngoài**.
- Hai lần sinh tốn 11,4 triệu token, **nhiều hơn** bộ cổng (9,0 triệu).

Vậy trên mẫu này, chỉ sinh thêm một lần không bù được phần tăng. Đây là quan sát sau khi xem số, chưa chứng minh phần tăng đến từ feedback.

**Căn cứ.** PR #102, `work/WS1-hoang/bg09-best2/` (kế hoạch commit trước khi chấm `10a5e75`; `tinh.py` dựng lại đúng 15/38 và 24/38 trước khi tính).

**Giới hạn.** Sau khi xem số, không kiểm định, chỉ so với hai lần sinh (chưa so ba lần trở lên). Cổng 2 và cổng 4 đều trả thông tin về code đúng cho agent, nên đây là hiệu ứng của cả quy trình có feedback, không phải của riêng việc "kiểm".

## Câu 2. Cổng 2 chạy test trên code đúng trong sandbox. Khác gì cho agent thấy code (nhánh B)?

**Trả lời.** Phần chạy sandbox của cổng 2 đúng là cho agent biết hành vi thật của code qua log lỗi. Điều này phù hợp với gợi ý từ B-norun rằng việc chạy được test có vai trò. Nhưng A so với B đổi cả hai yếu tố cùng lúc, B-norun chỉ là thử sơ bộ, và lượt xác nhận đo chung hai cổng với bước sửa, nên nhóm chưa tách được phần của việc chạy test. Mục 7.4.2 đã ghi cổng 2 là một kênh lộ hành vi của code. Cái bộ kiểm chứng thêm ngoài C1 là:
1. Cổng 2 kiểm cả 38 test, và chỉ 6 test phải **sửa**. Agent không được mở code để đọc.
2. Cổng 4 chỉ ra **mutant còn sống**, điều mà chỉ chạy thử test không cho biết: 15 lượt sửa. Trong 9 cặp cải thiện, 5 cặp chỉ qua sửa cổng 4 và 4 cặp chỉ qua sửa cổng 2 (mô tả).
3. Bộ cổng cho ra **báo cáo cho người review**, nhánh B thì không.

**Căn cứ.** `ket_qua.md` mục 1 (6 lượt sửa G2, 15 lượt sửa G4) và mục 3; `giao_thuc.md` mục 4 (sửa G2 nhận runtime log); C1 trong `work/WS7-duy/dong_gop.md`.

**Đường sửa (mô tả, Việt đếm từ receipt).** 6 cặp chỉ qua sửa G2 (4 cải thiện), 15 cặp chỉ qua sửa G4 (5 cải thiện), không cặp nào qua cả hai. So diff 21 bản có thay đổi (#114): sửa API 11, sửa fixture 13, thêm assertion 12; 7 ca đổi kỳ vọng hoặc cách kiểm, trong đó 1 ca lệch yêu cầu (bỏ kiểm request thực thi, chỉ kiểm URL được dựng) mà KC vẫn cao hơn control.

**Căn cứ thêm.** `work/WS6-viet/bao_cao/ch6_bg09.md` (đường sửa); `work/WS6-viet/test_diff/summary.json` (#114).

**Giới hạn.** Đường sửa là mô tả hậu nghiệm, không tách được nhân quả của từng cổng. Không nói "cổng 4 tạo ra lợi ích" như một kết luận nhân quả. Ca lệch yêu cầu cho thấy KC cao chưa bảo đảm giữ đúng ngữ nghĩa của yêu cầu (mục 6.2).

## Câu 3. BG-09 không có nhánh "không đặc tả UT, có cổng". Dựa vào đâu nói đặc tả UT có ích?

**Trả lời.** Nhóm không nói đặc tả UT tự nó có ích. A so với A+ (45 instance): chưa phát hiện khác biệt vượt mức dao động giữa các lượt. Mã hoá 415 ca UT cho thấy 71,3% lặp Examples, 25,8% không kiểm được, 0 ca lỗi mới. Điều BG-09 cho biết là: **khi agent được cho đặc tả UT, thêm bộ kiểm chứng thì KC_ngoài tăng.** Đó là đúng bối cảnh của bộ phận, nơi đặc tả UT luôn có sẵn từ công cụ. Muốn biết đặc tả đóng góp gì vào hiệu quả của cổng thì cần nhánh thứ ba, nhóm đưa vào hướng phát triển.

**Căn cứ.** `work/WS3-thuyanh/bao_cao/ch6.md` (6.x.3, 6.x.5); `work/WS7-duy/aplus_vs_noise.md`; ch7 7.1 (đã sửa ở #99).

## Câu 4. Luật tĩnh cổng 2 viết cho `context.table` và `getRequestUrl`. Áp vào dự án Java của bộ phận, luật nào còn dùng được?

**Trả lời.** Hai luật tĩnh đó gắn với framework và API của hai project, nên **không dùng lại nguyên được**. Trong BG-09 chúng cũng chỉ bắt 2/6 lượt trượt khi chạy thật. Phần mang sang được là **cơ chế**: chạy test trên code đúng trong sandbox (chính bước chạy này phát hiện cả 6 lượt trượt; luật tĩnh chỉ là lọc sớm), và mỗi framework có một danh sách bẫy đã biết (với Java/Cucumber là DataTable, binding step). Danh sách bẫy phải lấy từ log trượt của chính bộ phận. Gói tối thiểu (Việt) để luật tĩnh bật/tắt theo framework.

**Căn cứ.** `ket_qua.md` mục 3 (tĩnh 2/6, runtime là tham chiếu); `work/WS6-viet/xac_nhan/bg09/request_g2.py`.

## Câu 5. Ở bộ phận không có test tham chiếu. Cổng 4 dùng pool mutant nào, ngưỡng cảnh báo là gì?

**Trả lời.** Trên benchmark, pool là các mutant mà test của lập trình viên diệt được, nên loại được mutant tương đương. Ở bộ phận không có lọc đó: pool sẽ là toàn bộ mutant do công cụ mutation sinh (PIT cho Java), và sẽ có mutant tương đương. Vì vậy cổng 4 ở bộ phận chỉ nên **cảnh báo, không chặn**. Mẫu cố định k mutant; mutant sống thì người review xem có phải tương đương không, và ghi lại để lọc dần. Ngưỡng số chưa có: P1 chỉ nêu nguyên tắc (câu 1 ngày 14/12, nhắc lại ở M2 của phiếu BG-10 ngày 16/12). Theo nguyên tắc đó, việc gì làm thay đổi đặc tả hay nguồn chuẩn thì chặn và cần người duyệt; còn lại chỉ cảnh báo. Cổng 4 không sửa đặc tả nên chỉ cảnh báo. Bảng TO-BE ghi ngưỡng là đề xuất của nhóm, chờ bộ phận chốt. Số chi phí BG-09 (khoảng 6.800 giây chạy cổng cho 38 instance) có thể làm mốc ban đầu.

**Căn cứ.** Định nghĩa KC (chương 4); `work/WS4-hao/khao_sat/to_be.md` (ngưỡng chặn); `work/WS1-hoang/phong_van/bien_ban_phong_van.md` mục 8 câu 1 và `work/WS1-hoang/bg10/phieu_p1.md` M2 (#113); `ket_qua.md` mục 4 (chi phí máy chính).

**Giới hạn.** Chưa thử cổng 4 trên dự án không có test tham chiếu.

## Câu 6. UTQ-01 báo nhầm 51/153. Người review còn đọc cảnh báo không? Đã đo trên dữ liệu chưa dùng chưa?

**Trả lời.** Độ chính xác khoảng 2/3 (102/153), bắt 102/107 ca không kiểm được. Luật được chọn **sau khi xem nhãn**, nên đây là trần, không phải số xác nhận. Cả 102 ca bắt được đều nằm ở hai feature `*_paths` của algorand-sdk, cùng một kiểu lệch đối tượng; năm ca còn lại luật bỏ sót. Vì thế UTQ-01 chỉ ở mức **gợi ý**: không chặn, không gửi ngược cho người viết UT.
Đã đo hai lần trên dữ liệu chưa dùng, lần nào cũng commit nhãn trước rồi mới chạy luật:

- **50 ca của 7 feature khác (17/12):** mẫu không có ca nào không kiểm được, nên **chưa biết** luật bắt được bao nhiêu trên feature khác. Luật báo 1/50 ca, và ca đó là báo nhầm.
- **109 ca đặc tả sinh lại của đúng hai feature `*_paths` (20/12):** luật bắt 108/109. Cả 109 ca đều không kiểm được, nên phép đo này không cho biết tỷ lệ báo nhầm, và không nói gì về feature khác.

Cả hai phép đo dùng bản viết lại của luật, không phải mã của công cụ.

**Căn cứ.** `work/WS3-thuyanh/utq01/utq01_doi_chieu.md`; `work/WS3-thuyanh/utq01/ngoai_mau/ket_qua.md` (#138); `work/WS3-thuyanh/utq01/paths_109/ket_qua.md` (#166); `work/WS1-hoang/cong1-cong-cu/README.md`; spec 45 mục 6 (PR #84 trên repo công cụ, chủ repo gộp phần dùng được ngày 24/12).

## Câu 7. Ai trong nhóm chạy lại BG-09 được mà không cần máy chính của Hoàng?

**Trả lời.** Chia ba bước:
- **Phân tích:** ai cũng chạy lại được từ receipt đã commit, bằng `analyze_final.py`, Python thư viện chuẩn. Duy đã kiểm chứng độc lập và ra khớp (`work/WS7-duy/bg09/doi_chieu.md`).
- **Sinh test:** chạy trên máy Việt, theo pipeline trong `work/WS6-viet/xac_nhan/`.
- **Chấm mutation:** hiện chỉ máy chính có môi trường chấm (Docker rootless, bwrap). Cách dựng có trong `HANDOFF.md` và `tools/setup-root.sh`, máy chính chạy theo `work/WS1-hoang/bg09-may-chinh/run_requests.sh`. Thành viên khác chưa dựng lại môi trường này (quy tắc 5 của nhóm), nên đây là điểm phụ thuộc một máy.

- **Bộ kiểm chứng (CLI v0.3) ngoại tuyến:** ai có Python 3.10 trở lên và bản clone đầy đủ đều chạy lại được phần cảnh báo cổng 2 và cổng 4 trên dữ liệu BG-09, khoảng 5 giây. Việt, máy chính và **một người phát triển công cụ của bộ phận (P1)** đã chạy, cả ba ra đúng 2/38 và 15/38 (`work/WS6-viet/gates_offline/`).
- **Mọi bảng số:** `make_tables.sh` dựng lại 26/26 bảng không gọi model (Duy chạy 16/12).

Chấm mutation vẫn phụ thuộc một máy; dựng môi trường chấm trên máy khác nằm trong hướng phát triển.

## Câu 8. Phần nào của báo cáo do AI soạn nháp, ai đã đọc và sửa từng phần?

**Trả lời.** Mỗi sản phẩm có README ghi người làm, ngày, và phần dùng AI (quy tắc 11), kèm người duyệt. Mục CRediT và khai báo AI trong báo cáo (BG-15, Duy gom) liệt kê theo từng chương. Ba quy tắc giữ phần AI trong khuôn:
- nhãn do AI đề xuất thì người phụ trách duyệt, và chỗ chưa duyệt đúng cách được ghi là giới hạn (ví dụ 391/415 ca duyệt theo nhóm);
- phần mã hoá lại để đo đồng thuận làm tay, không AI;
- mọi số trong báo cáo có script trong thư mục người làm; các số chính có tới 03/12 đã được tính lại khớp ở lần đánh giá ngày đó; lượt xác nhận được Duy kiểm độc lập sau.

**Hiện trạng.** Phụ lục A (CRediT và khai báo AI) đã ghép vào PDF (#112). Phần của Hoàng ở `work/WS1-hoang/credit_hoang.md` (#120): RQ1–RQ4 và C1–C4 Hoàng tự viết, không dùng AI; ý tưởng thí nghiệm của Hoàng, AI cụ thể hoá thành giao thức, Hoàng duyệt. Khi #120 gộp và Lưu dựng lại PDF thì đủ 7/7 người.

## Câu 9 (nhóm tự thêm). Vì sao BG-09 chỉ chạy cổng 2 và 4, không chạy cổng 1 và 3?

**Trả lời.** Lý do chính là hạn mức và lịch. BG-09 chỉ có hạn mức của một tài khoản và phải xong trước hạn nộp 19/12. Giao thức BG-08 yêu cầu một chỉ số chính và một phép kiểm định, nên nhóm giữ hai nhánh: không cổng, và có cổng 2 + 4. Muốn tách từng cổng thì phải thêm nhánh, tốn gấp mấy lần hạn mức, và mỗi nhánh có ít cặp hơn. Hai cổng còn lại đã có hoặc sẽ có cách đo riêng:
- **Cổng 3** nhắm vào trường hợp code có thể sai (agent bẻ assertion theo code lỗi). BG-09 sinh test trên code đúng và đo bằng mutant không đưa cho agent, nên cổng 3 không có gì để bắt. Dạng prompt của cổng 3 ("kịch bản là chuẩn, code có thể sai") đã đo theo giao thức ở y1-mo-rong: M1 245 → 280/320 (+10,9 điểm), đổi lại báo động giả 20 → 25/320 (C3). Phần "cờ test bị chỉnh theo code" chưa có cài đặt.
- **Cổng 1** lọc đặc tả UT, nằm ở công cụ BA chứ không ở vòng sinh test. Nếu thêm vào nhánh gates thì hai nhánh khác cả đầu vào lẫn phản hồi. Trên dữ liệu cũ, cổng 1 chỉ đưa A+ về mức A (7/45 instance, trần lợi ích). Với 38 cặp, số ca cổng 1 kích hoạt quá ít để đo KC. Phép thử đúng cho cổng 1 là luật UTQ-01 có báo đúng đặc tả kém không: đã đo ngày 17/12 trên 50 ca của 7 feature chưa dùng (AI đề xuất nhãn, Thuỳ Anh duyệt và commit nhãn trước khi chạy luật). Mẫu không có ca nào không kiểm được, luật báo nhầm 1/50, nên vẫn chưa biết luật bắt được bao nhiêu.

**Nguồn:** `work/WS6-viet/xac_nhan/giao_thuc.md` ("Không có cổng 1 trong can thiệp"); `BAN_GIAO.md` BG-08; `work/WS1-hoang/y1-mo-rong/giao_thuc.md`; `work/WS1-hoang/quan_sat/README.md` (cổng 1); mục 6.1.6.

**Giới hạn:**
- Lý do hạn mức và lịch không ghi trong giao thức BG-08 lúc viết; Hoàng xác nhận ngày 15/12.
- Kết luận BG-09 là về cặp cổng 2 + 4. Không nói được gì về cả bốn cổng chạy cùng nhau.

## Câu 10 (nhóm tự thêm). Hướng TT: đóng góp thực tế tại công ty là gì, có xác nhận không?

**Trả lời.** Nhóm không làm thí nghiệm trên dự án của công ty, vì tài liệu và mã thuộc NDA. Những gì nhóm đã chuyển cho bộ phận:
- **Luật UTQ-01 (cổng 1) và đề xuất đặt cổng 2–4 vào vòng sinh test của công cụ**, viết thành spec và mã luật, gửi PR cho repo công cụ. Chủ repo gộp phần dùng được ngày 24/12.
- **CLI v0.3 của bộ kiểm chứng.** Người phát triển công cụ của bộ phận đã tự chạy lại và ra đúng số cảnh báo của lượt xác nhận.
- **Đánh giá của người dùng bộ phận (BG-10):** L1–L4 = 5, 5, 4, 5; ý kiến M2 thành nguyên tắc "chặn khi đụng đặc tả hoặc nguồn chuẩn, còn lại cảnh báo" trong mục 8.2.
- **Biên bản ghi nhận** do trưởng bộ phận ký (18/12/2026): xác nhận công cụ là sản phẩm của bộ phận, phạm vi thử nghiệm, bộ phận đã xem kết quả chính, bộ phận đồng ý góp ý và đánh giá lượt xác nhận, và chọn mức áp dụng cao nhất: "đã hoặc đang áp dụng vào quy trình", tính từ 15/12/2026. Nếu bị hỏi "áp dụng cái gì": cổng 1 đã có mã trong công cụ, ở mức gợi ý; cổng 2–4 mới có đặc tả và đề xuất vị trí, kèm kết quả cổng 2 và 4. Không nói cả bốn cổng đã chạy trong công cụ.

**Căn cứ.** Chương 8 mục 8.5 (#119); `work/WS1-hoang/cong1-cong-cu/README.md`; `work/WS1-hoang/bg10/phieu_p1.md`, `thu_p1.md`; bản gốc biên bản (nộp kèm cho thầy, không ở repo).

**Giới hạn.** Chưa có số đo hiệu quả trên dự án của công ty (thời gian review, cảnh báo đúng). Biên bản tính mức áp dụng từ 15/12, còn chủ repo công cụ tới 24/12 mới gộp PR. Đánh giá BG-10 chỉ có một người, cũng là người phát triển công cụ. Bước tiếp theo là chạy CLI ở chế độ cảnh báo trên một module của công ty khi có thoả thuận dữ liệu (mục 8.4).
