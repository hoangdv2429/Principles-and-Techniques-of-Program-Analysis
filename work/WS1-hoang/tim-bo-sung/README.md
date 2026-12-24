# Tìm tài liệu bổ sung trên OpenAlex (sau góp ý lần 3)

- **Người làm:** Đỗ Việt Hoàng (máy chính) · **Ngày:** 23/12/2026 · **Trạng thái:** AI sàng, **Hoàng duyệt 5 bài ngày 23/12/2026**. Báo cáo và slide trích cả 5; bài báo trích ReqTestAgent và Liang vì giới hạn 12 trang.
- **Đầu vào:** `ke_hoach.md` (commit trước khi chạy), OpenAlex, `Reference/references.bib`.
- **Chạy lại:** `python3 -I -B tim.py <tạm.json>` rồi `python3 -B loc.py <tạm.json> <tạm2.json>`. OpenAlex cập nhật hằng ngày nên số có thể khác; số ngày 23/12 lưu ở `so_dem.json`, `loc_dem.json`.
- **Phần dùng AI:** Claude Code viết kế hoạch, script, đọc tên bài và tóm tắt, đề xuất quyết định. Cột `hoang_duyet` trong `quyet_dinh.csv` ghi quyết định của Hoàng; ô trống là chưa quyết.

## Số đếm

| Bước | Còn lại |
|---|---:|
| 5 truy vấn, thô | 797 |
| Bỏ trùng theo tên bài | 687 |
| Sàng bằng luật (bỏ 16 bài đã trích, 106 bản ghi không phải bài báo, 29 bài ngoài phạm vi) | 536 |
| Sau đọc tên bài | 82 |
| Đưa Hoàng xem | 10 |
| Đề nghị trích | 5 |

Cả ba bài giảng viên nêu (TestSuiteBench, RESTestBench, MutGen) đều được các truy vấn này tìm lại. 7 trong 82 bài không có tóm tắt trên OpenAlex nên chưa kết luận được; danh sách ở `quyet_dinh.csv`.

## Năm bài được trích

Đã đối chiếu tên, tác giả, năm với Crossref hoặc arXiv ngày 23/12. Ngày công bố đầu tiên: ReqTestAgent 19/10/2026; IntentionTest 01/10/2026; Mathews và Nagappan: preprint 18/12/2024, bản tạp chí số tháng 1/2026; Liang và cộng sự 20/08/2026; BrinAI 27/11/2026.

| Bài | Nơi đăng | Vì sao |
|---|---|---|
| **ReqTestAgent** (Shi, Song) | Frontiers in Artificial Intelligence 9, 1960601, 19/10/2026 | **Gần cổng 2 và cổng 4 nhất.** Chạy test trên bản chuẩn, rồi phản hồi theo mutant còn sống, chấm thêm trên mutant ngoài mẫu, có báo thời gian và token. |
| **IntentionTest** (Qi và cộng sự) | PACMSE 3 (ISSTA), 2069–2091, 2026 | Sinh test từ mô tả ý định kiểm; chấm bằng mutation trên 3.680 test của 12 dự án. |
| **When AI-Generated Unit Tests Validate Bugs** (Mathews, Nagappan) | IEEE Software 43(1), 98–104, 2026 | RQ2. Đây là bản đăng của preprint 2412.14137 (cùng tác giả và nội dung, đổi tên bài) mà lần sàng 10/12 loại vì "không có bản đăng". |
| **Auditing and Decomposing Feedback-Driven Evolution** (Liang và cộng sự) | arXiv 2608.19626, preprint | RQ4, **bằng chứng ngược chiều**: cùng ngân sách ứng viên thì sinh lại độc lập hơn cách tiến hoá theo mutation 6,01–18,83 điểm. |
| **BrinAI** (Júnior, Costa, Montandon) | arXiv 2611.38338, preprint | Cùng bài toán viết step definition từ kịch bản BDD. *Không đạt C2 theo chữ* vì không chấm bằng mutant; đề nghị trích ngoài tiêu chí. |

Năm bài còn lại trong 10 bài: Self-Repair Trap (ASE 2026), Konstantinou và cộng sự 2026 (arXiv 2607.05139), Repair or Regenerate (Research Square), Sakura (PACMSE), và Req2Test (SAC 2026). Req2Test **trùng tên gần hết với Req2Test-Bench** nhưng là công cụ khác của nhóm khác, nên biết trước khi bảo vệ.

## Điều đã sửa trong bài của nhóm

1. **Câu khoảng trống RQ4 quá rộng.** Chương 2 mục 2.5 viết "chưa có nghiên cứu nào đo chi phí của một chuỗi cổng kiểm chứng"; bài tiếng Anh viết "none … measures verification-gate cost". ReqTestAgent có báo thời gian gọi model và token cho bước chạy thử cộng phản hồi mutant. Cần thu hẹp cả hai chỗ.
2. **Không được nói mutant ngoài mẫu là điểm mới.** ReqTestAgent cũng để riêng mutant ngoài mẫu.
3. **Phần còn khác, theo toàn văn bài đó:** họ dùng 25 bài Python mức hàm (100 biến thể yêu cầu); nhóm dùng kịch bản BDD trên hai kho mã thật, mutant là loại mà test của lập trình viên diệt được, kiểm định theo giao thức viết trước ngay trên phần ngoài mẫu, có đặc tả UT ở giữa và có ý kiến người phát triển công cụ. Ở bài đó, cả quy trình chỉ hơn cách "chạy thử rồi sửa" 0,023 điểm (KTC 95% [−0,004; 0,056]), nên phần lớn lợi ích đến từ bước chạy trên mã đúng.

## Câu đã đề xuất (bản cuối xem chương 2)

*Chương 2, mục 2.2:* Mathews và Nagappan đưa mã có lỗi do người viết vào các công cụ sinh unit test và cho thấy test sinh ra có thể không phát hiện lỗi, thậm chí xác nhận lỗi đó là đúng.

*Chương 2, mục 2.3:* BrinAI dùng nhiều tác tử để viết step definition cho kịch bản BDD bằng Java, Ruby và Node.js; hệ này chạy được 77/171 kịch bản (45,0%) so với 22/171 (12,9%) của cách gọi model một lần, nhưng không chấm bằng mutant. IntentionTest sinh test từ mô tả ý định kiểm và mã cần kiểm, rồi so mutation score với test gốc trên 3.680 test của 12 dự án.

*Chương 2, mục 2.5:* Công trình gần bộ kiểm chứng của đề tài nhất là ReqTestAgent: test sinh từ yêu cầu mơ hồ được chạy trên bản chuẩn, sửa, rồi bổ sung theo mutant còn sống. Trên 100 biến thể yêu cầu của 25 bài mức hàm, bước chạy và sửa đưa tỷ lệ đạt trên bản chuẩn từ 32–49% lên 100%, còn cả quy trình chỉ hơn cách chạy rồi sửa 0,023 điểm mutation (KTC 95% [−0,004; 0,056]) với 4,59 lần thời gian gọi model. Liang và cộng sự cho thấy trên bài lập trình thi đấu, với cùng ngân sách ứng viên, sinh lại độc lập hơn cách tiến hoá theo mutation 6,01–18,83 điểm. Vì vậy mức tăng ở lượt xác nhận của đề tài chỉ được quy cho cả quy trình, và thiếu đối chứng cùng ngân sách là hạn chế quan trọng.

*Khoảng trống RQ4 (thay câu cũ):* …, chưa có nghiên cứu nào chạy đặc tả UT thành test rồi đánh giá bằng khả năng diệt đúng tập mutant mà test gốc diệt được, hoặc đo cả lợi ích lẫn chi phí của các cổng kiểm chứng trên test BDD ở mức kho mã cùng với ý kiến của người phát triển công cụ.

*Cách tìm (mục 2.1 và ghi chú cuối chương):* Ngày 23/12/2026, sau góp ý lần 3, nhóm tìm bổ sung trên OpenAlex với năm truy vấn chốt trước: 797 kết quả thô, 687 bản ghi duy nhất, 82 bài đọc tóm tắt, thêm 5 bài. Một người sàng cùng AI; OpenAlex không thay được Scopus, IEEE Xplore và ACM Digital Library.

## Mức đã đọc

- ReqTestAgent: phương pháp, kết quả, giới hạn trong toàn văn (PDF của nhà xuất bản).
- BrinAI: tóm tắt, cách đo, kết luận. Liang và cộng sự: tóm tắt, mở đầu, thiết kế.
- IntentionTest, Mathews và Nagappan: chỉ tóm tắt. Câu viết về hai bài này không đi quá tóm tắt.
- "Sinh từ mã và chấm bằng mutant" có nhiều bài khác (GEM, AdverTest, LLMutantKiller…); không đưa vào vì trùng hướng với MuTAP, MutGen, ACH đã trích.
