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

## Phần dùng AI

Claude Code kiểm từng góp ý với dữ liệu trong repo, viết script, sửa slide, lời nói và file này. Hoàng duyệt.
