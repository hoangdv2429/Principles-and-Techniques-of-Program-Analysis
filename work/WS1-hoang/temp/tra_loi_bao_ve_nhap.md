# Nháp trả lời 8 câu hỏi bảo vệ (đánh giá lần 2 của thầy)

Soạn cho Hoàng, 15/12/2026. AI máy chính (Claude Code) soạn nháp từ repo trên `main` (`07afe1a`). Hoàng đọc và sửa trước khi dùng. Mỗi câu gồm: trả lời ngắn (khoảng 30 giây), căn cứ, chỗ còn yếu. Số nào chưa có script thì ghi **[cần kiểm]**, không dùng khi chưa kiểm.

---

## Câu 1. Gates được sửa tối đa hai lần và tốn hơn khoảng 63% token. Nếu control sinh hai lần rồi chọn bản đạt thì sao?

**Trả lời ngắn.** Đúng là BG-09 không có đối chứng cùng ngân sách, và nhóm ghi đây là giới hạn: kết quả là hiệu ứng của **cả quy trình** (cổng, sửa, feedback mutant), không phải của riêng cổng. Có ba điểm cho thấy lợi ích không chỉ đến từ việc thử thêm lần:
1. Ở python-docx, control đã pass 20/20 (5 lượt control trượt đều ở algorand-sdk). Vậy quy tắc "sinh hai lần, chọn bản đạt" không đổi gì ở python-docx, trong khi KC_ngoài ở đó tăng 7/20 → 12/20.
2. Lượt sinh đầu của nhánh gates đã là một mẫu độc lập thứ hai, cùng task A+. Trên 10 mutant mẫu, nó có cảnh báo cổng 4 ở 15/38 instance; control có 14/33 test pass cảnh báo, cộng 5 test trượt. Hai lần sinh một lần có mức tương đương nhau. Phần tăng xuất hiện **sau bước sửa có feedback**, không phải ở lần sinh thêm.
3. Chọn bản tốt nhất theo KC thì cần biết mutant, tức chính là feedback của cổng 4. Không có cách chọn "bản tốt hơn" nào miễn phí.

**Căn cứ.** `work/WS6-viet/xac_nhan/ket_qua.md` mục 2 (Pass theo project, 5 control trượt ở Algorand) và mục 3 (G4 trước sửa 15/38; control 14/33); `giao_thuc.md` mục 3 (tối đa 3 phiên/instance).

**Chỗ còn yếu.** Điểm 2 là so trên 10 mutant mẫu, mô tả, sau khi xem số. Muốn trả lời bằng số đầy đủ thì phải chấm full pool cho lượt sinh đầu của gates (máy chính chấm, không gọi model), rồi tính "tốt nhất trong 2" sau khi xem số. Đây là phân tích mới, Hoàng quyết, Việt hoặc Duy làm. Chưa làm thì nói thẳng là chưa đo.

## Câu 2. Cổng 2 chạy test trên code đúng trong sandbox. Khác gì cho agent thấy code (nhánh B)?

**Trả lời ngắn.** Phần chạy sandbox của cổng 2 đúng là cho agent biết hành vi thật của code qua log lỗi. Nó trùng ý với C1: lợi ích đến từ việc được chạy test, chứ không từ việc đọc code. Nhóm coi đây là xác nhận C1 trong bối cảnh khác, và sẽ ghi rõ cổng 2 là kênh lộ hành vi (7.4.2). Cái bộ kiểm chứng thêm ngoài C1 là:
1. Cổng 2 chỉ chạy **khi cần**: 6/38 lượt sửa, không mở code cho agent đọc.
2. Phần tăng KC chủ yếu nằm ở **cổng 4**: 15 lượt sửa theo mutant sống. KC_ngoài đo trên mutant ngoài mẫu feedback, và python-docx tăng dù control đã pass hết.
3. Bộ cổng cho ra **báo cáo cho người review**, nhánh B thì không.

**Căn cứ.** `ket_qua.md` mục 1 (6 lượt sửa G2, 15 lượt sửa G4) và mục 3; `giao_thuc.md` mục 4 (sửa G2 nhận runtime log); C1 trong `work/WS7-duy/dong_gop.md`.

**Chỗ còn yếu.** Chưa tách được phần nào trong 9 cặp cải thiện đến từ sửa G2, phần nào từ sửa G4 **[cần kiểm: Việt đếm từ receipt, mô tả]**. Không nói "cổng 4 tạo ra lợi ích" như một kết luận nhân quả.

## Câu 3. BG-09 không có nhánh "không đặc tả UT, có cổng". Dựa vào đâu nói đặc tả UT có ích?

**Trả lời ngắn.** Nhóm không nói đặc tả UT tự nó có ích. A so với A+ (45 instance): chưa phát hiện khác biệt vượt mức dao động giữa các lượt. Mã hoá 415 ca UT cho thấy 71,3% lặp Examples, 25,8% không kiểm được, 0 ca lỗi mới. Điều BG-09 cho biết là: **khi agent được cho đặc tả UT, thêm bộ kiểm chứng thì KC_ngoài tăng.** Đó là đúng bối cảnh của bộ phận, nơi đặc tả UT luôn có sẵn từ công cụ. Muốn biết đặc tả đóng góp gì vào hiệu quả của cổng thì cần nhánh thứ ba, nhóm đưa vào hướng phát triển.

**Căn cứ.** `work/WS3-thuyanh/bao_cao/ch6.md` (6.x.3, 6.x.5); `work/WS7-duy/aplus_vs_noise.md`; ch7 7.1 (đã sửa ở #99).

## Câu 4. Luật tĩnh cổng 2 viết cho `context.table` và `getRequestUrl`. Áp vào dự án Java của bộ phận, luật nào còn dùng được?

**Trả lời ngắn.** Hai luật tĩnh đó gắn với framework và API của hai project, nên **không dùng lại nguyên được**. Trong BG-09 chúng cũng chỉ bắt 2/6 lượt trượt khi chạy thật. Phần mang sang được là **cơ chế**: chạy test trên code đúng trong sandbox (chính bước chạy này phát hiện cả 6 lượt trượt; luật tĩnh chỉ là lọc sớm), và mỗi framework có một danh sách bẫy đã biết (với Java/Cucumber là DataTable, binding step). Danh sách bẫy phải lấy từ log trượt của chính bộ phận. Gói tối thiểu (Việt) để luật tĩnh bật/tắt theo framework.

**Căn cứ.** `ket_qua.md` mục 3 (tĩnh 2/6, runtime là tham chiếu); `work/WS6-viet/xac_nhan/bg09/request_g2.py`.

## Câu 5. Ở bộ phận không có test tham chiếu. Cổng 4 dùng pool mutant nào, ngưỡng cảnh báo là gì?

**Trả lời ngắn.** Trên benchmark, pool là các mutant mà test của lập trình viên diệt được, nên loại được mutant tương đương. Ở bộ phận không có lọc đó: pool sẽ là toàn bộ mutant do công cụ mutation sinh (PIT cho Java), và sẽ có mutant tương đương. Vì vậy cổng 4 ở bộ phận chỉ nên **cảnh báo, không chặn**. Mẫu cố định k mutant; mutant sống thì người review xem có phải tương đương không, và ghi lại để lọc dần. Ngưỡng chưa có: P1 chưa nêu, và bảng TO-BE ghi là đề xuất của nhóm chờ bộ phận chốt. Số chi phí BG-09 (khoảng 6.800 giây chạy cổng cho 38 instance) có thể làm mốc ban đầu.

**Căn cứ.** Định nghĩa KC (chương 4); `work/WS4-hao/khao_sat/to_be.md` (ngưỡng chặn); `ket_qua.md` mục 4 (chi phí máy chính).

**Chỗ còn yếu.** Chưa thử cổng 4 trên dự án không có test tham chiếu. Phải nói thẳng như vậy.

## Câu 6. UTQ-01 báo nhầm 51/153. Người review còn đọc cảnh báo không? Đã đo trên dữ liệu chưa dùng chưa?

**Trả lời ngắn.** Độ chính xác khoảng 2/3 (102/153), bắt 102/107 ca không kiểm được. Luật được chọn **sau khi xem nhãn**, nên đây là trần, không phải số xác nhận. Chính vì thế UTQ-01 chỉ ở mức **gợi ý**: không chặn, không gửi ngược cho người viết UT (spec 45 mục 6). Chưa đo trên dữ liệu chưa dùng. Cách đo không tốn hạn mức là gán nhãn đặc tả UT mới của 13 feature BG-09 (người gán chưa xem kết quả UTQ-01), rồi chạy luật **[nếu kịp trước 19/12 thì thay câu này bằng số]**.

**Căn cứ.** `work/WS1-hoang/cong1-cong-cu/README.md`; spec 45 (PR #84 trên repo công cụ, nháp).

## Câu 7. Ai trong nhóm chạy lại BG-09 được mà không cần máy chính của Hoàng?

**Trả lời ngắn.** Chia ba bước:
- **Phân tích:** ai cũng chạy lại được từ receipt đã commit, bằng `analyze_final.py`, Python thư viện chuẩn. Duy đã kiểm chứng độc lập, thầy cũng đã chạy lại ra đúng số.
- **Sinh test:** chạy trên máy Việt, theo pipeline trong `work/WS6-viet/xac_nhan/`.
- **Chấm mutation:** hiện chỉ máy chính có môi trường chấm (Docker rootless, bwrap). Cách dựng có trong `HANDOFF.md` và `tools/setup-root.sh`, máy chính chạy theo `work/WS1-hoang/bg09-may-chinh/run_requests.sh`. Thành viên khác chưa dựng lại môi trường này (quy tắc 5 của nhóm), nên đây là điểm phụ thuộc một máy.

Nói thẳng là điểm yếu về tái lập, và việc dựng môi trường chấm trên máy khác nằm trong hướng phát triển.

## Câu 8. Phần nào của báo cáo do AI soạn nháp, ai đã đọc và sửa từng phần?

**Trả lời ngắn.** Mỗi sản phẩm có README ghi người làm, ngày, và phần dùng AI (quy tắc 11), kèm người duyệt. Mục CRediT và khai báo AI trong báo cáo (BG-15, Duy gom) liệt kê theo từng chương. Ba quy tắc giữ phần AI trong khuôn:
- nhãn do AI đề xuất thì người phụ trách duyệt, và chỗ chưa duyệt đúng cách được ghi là giới hạn (ví dụ 391/415 ca duyệt theo nhóm);
- phần mã hoá lại để đo đồng thuận làm tay, không AI;
- mọi số trong báo cáo có script trong thư mục người làm, và đã được thầy chạy lại.

**Chỗ còn yếu.** Mục CRediT/AI chưa có trong PDF 14/12; phải có trước khi nộp.
