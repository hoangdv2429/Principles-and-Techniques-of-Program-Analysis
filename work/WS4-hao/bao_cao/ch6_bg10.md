# Chương 6 (mục 6.4): ý kiến ban đầu của người phát triển công cụ ở bộ phận trên benchmark công khai

Người viết: Đoàn Chính Hào · Khung 14/12/2026, đánh số mục theo thứ tự ghép và điền mục 6.4.2 ngày 15/12/2026; điền mục 6.4.3 và 6.4.5 từ phiếu của P1 ngày 16/12/2026; 19/12/2026 viết lại mức triển khai theo biên bản ký 18/12, bỏ mã nội bộ và đưa đường dẫn ra phụ lục nguồn (`phu_luc_nguon.md`) theo #54; 20/12/2026 sửa tên nhóm N2 theo soát chéo (#54); 22/12/2026 cập nhật câu UTQ-01 theo phép đo lại 109 ca; 23/12/2026 nêu rõ giới hạn của phép đo 109 ca theo góp ý lần 3 của thầy; 23/12/2026 cũng theo góp ý lần 3 (mục 4): gọi kết quả phiếu là ý kiến ban đầu (một người chấm, cũng là người phát triển công cụ), nêu cả hai chiều của UTQ-01 trên mẫu gốc (AI Claude Code soạn) · Loại bằng chứng: **mô tả**. Không có số tự tính (mục "Nguồn số" cuối tệp). · AI (Claude Code) dựng khung từ `work/WS1-hoang/bg10/quyet_dinh.md` mục 4 và `../pilot/README.md`, soạn 6.4.3 và 6.4.5 từ phiếu theo các điểm Hoàng nêu ở #54 (16/12), soạn bản sửa 19/12; Hào duyệt.

## 6.4.1 Mục đích và cách làm

Lượt xác nhận (mục 6.2) đo bộ kiểm chứng trên benchmark công khai. Phần này hỏi thêm một câu mà benchmark không trả lời được: người làm việc trong bộ phận đọc kết quả thì thấy bộ kiểm chứng có dùng được không. Đây **không** phải thử nghiệm trên module của công ty, vì tài liệu và mã của bộ phận thuộc thoả thuận bảo mật (mục 1.6).

- **Người đánh giá:** một người phát triển công cụ BA tạo sinh ở bộ phận (P1). Chỉ một người chấm phiếu, cũng là người phát triển công cụ, nên báo cáo gọi kết quả phiếu là **ý kiến ban đầu**, không khái quát cho cả bộ phận.
- **Gói gửi P1:** trang giải thích cổng 2, cổng 4 và KC_ngoài; số tổng hợp của lượt xác nhận, chép nguyên từ báo cáo kết quả, nêu cả cải thiện lẫn giới hạn và chi phí; các ca minh hoạ.
- **Chọn ca theo quy tắc chốt trước báo cáo kết quả tổng hợp:** quy tắc được duyệt và commit ngày 12/12, báo cáo kết quả của lượt xác nhận có ngày 14/12. Lúc chốt quy tắc, kho đã có kết quả thô theo lô của 20 trong 38 cặp (toàn bộ python-docx, từ tối 11/12), gồm cả hai ca được chọn sau đó, nên không thể nói quy tắc được viết khi chưa có kết quả nào. Quy tắc chọn bằng hàm băm, không chọn tay. Quy tắc xếp 38 cặp vào 4 nhóm, mỗi nhóm lấy ca có giá trị băm SHA256 của mã instance nhỏ nhất. Kết quả: N1 (cổng giúp) 9 ca, N2 (sinh một lần đạt, qua cổng không đạt) 0 ca, N3 (cổng báo theo benchmark nhưng sửa chưa được) 2 ca, N4 (cảnh báo giả theo hợp đồng kịch bản) không xác định được vì chưa có nhãn hợp đồng được duyệt. Gói có 2 ca: N1 và N3.
- **Phiếu:** Likert 5 mức cho 4 ý (L1–L4), 3 câu hỏi mở (M1–M3), đồng ý sử dụng ở dạng ẩn danh.
- **Kiểm kỹ thuật:** Việt kiểm và duyệt gói trước khi gửi.

## 6.4.2 Gói cho P1 thấy gì

Gói cho P1 thấy kết quả lượt xác nhận (mục 6.2) đúng như câu kết của báo cáo kết quả: "quy trình G2/G4 kèm sửa và feedback cải thiện KC_ngoài theo phép kiểm định viết trước, đồng thời cải thiện Pass và recall quan sát; đánh đổi là tổng token sinh/sửa quan sát cao hơn khoảng 63% (còn một phiên thiếu token) cùng chi phí chạy cổng. Đây là bằng chứng tích cực trên benchmark, chưa phải xác nhận hiệu quả triển khai tại bộ phận." Gói nêu cả cải thiện lẫn giới hạn và chi phí, để P1 không chỉ thấy mặt tốt.

## 6.4.3 Kết quả

Ý kiến ban đầu trên benchmark công khai: một người phát triển công cụ ở bộ phận xem 2 ca tiêu biểu chọn bằng hàm băm theo quy tắc chốt trước báo cáo kết quả tổng hợp, và trả lời phiếu Likert 5 mức. Đây là ý kiến ban đầu của một người, cũng là người phát triển công cụ, không khái quát cho cả bộ phận.

P1 trả lời ngày 16/12/2026, trước hạn 10:00 18/12/2026, sau khi xem gói 2 ca (N1, N3). Gói P1 nhận giống hệt bản lưu trong repo (đã so ngày 16/12). Hoàng nhận phiếu qua tin nhắn và chép nguyên vào hồ sơ phiếu; P1 đánh "ok" vào ô được chọn, bảng dưới ghi thành điểm. P1 đồng ý cho nhóm dùng câu trả lời ở dạng ẩn danh. Cùng ngày, P1 tự chạy lại CLI của bộ kiểm chứng ở chế độ ngoại tuyến trên dữ liệu của lượt xác nhận và ra đúng số tham chiếu (mục 6.2, *kiểm tích hợp ngoại tuyến, mô tả*); P1 không gửi nhận xét về báo cáo của CLI.

*Bảng 6.10. Ý kiến ban đầu của P1 về bộ kiểm chứng (1 = rất không đồng ý, 5 = rất đồng ý; lý do chép nguyên văn)*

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

## 6.4.4 Giới hạn

Các giới hạn ghi trước khi gửi gói, cộng các giới hạn của chính phiếu:

- P1 là người phát triển công cụ BA tạo sinh, có thể thiên về công cụ của mình. Bộ kiểm chứng là phần nhóm thêm vào, nên L1–L4 hỏi về bộ kiểm chứng, không hỏi về chất lượng công cụ.
- Một người đánh giá, hai ca minh hoạ, trên benchmark công khai. Nhóm N2 rỗng nên gói không có ca cổng làm hại; nhóm N4 chưa xác định được nên gói chưa cho P1 thấy cái giá của cảnh báo giả theo hợp đồng.
- "Cảnh báo" và "báo đúng" của cổng 4 là theo benchmark (còn mutant sống), chưa phải theo nghiệp vụ.
- P1 đánh giá trên số tổng hợp và 2 ca của benchmark công khai, không chạy bộ kiểm chứng trên dự án của bộ phận. Câu trả lời ngắn, chỉ có một vòng, nhóm không hỏi lại.
- Phiếu đi qua Hoàng (người nhận và chép), cũng là thành viên nhóm; điểm chép từ ô "ok" P1 đánh dấu.
- **Mức triển khai** (bốn mức theo thông báo của học phần). Một, không dùng dữ liệu hay mã của doanh nghiệp (thoả thuận bảo mật). Hai, nhóm không làm thí nghiệm trên dự án của công ty vì thoả thuận bảo mật; P1 chạy lại CLI trên dữ liệu công khai của lượt xác nhận, và hồ sơ không ghi môi trường chạy. Ba, có người dùng thực tế tham gia, ở quy mô một người (P1 đánh giá gói và tự chạy lại CLI). Bốn, ngày 18/12/2026 trưởng bộ phận ký biên bản ghi nhận, chọn mức "đã hoặc đang áp dụng vào quy trình", tính từ 15/12/2026. Phạm vi của mức này ghi rõ trong biên bản: chỉ cổng 1 có mã trong công cụ, ở mức gợi ý cho người review; cổng 2, 3 và 4 mới có đặc tả và đề xuất vị trí trong quy trình, kèm kết quả thực nghiệm của cổng 2 và cổng 4. Các thay đổi nằm trong một PR của repo công cụ; chủ repo gộp phần dùng được ngày 24/12/2026, sau khi biên bản được ký (mục 8.5). Mức áp dụng là bộ phận tự đánh giá; nhóm chưa có số đo hiệu quả trên dự án của công ty, như thời gian review hay số cảnh báo đúng.

## 6.4.5 Trả lời cho RQ4

Phần cuối của RQ4 hỏi người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao. Sau khi xem kết quả lượt xác nhận và 2 ca minh hoạ trên benchmark công khai, P1 đồng ý hoặc rất đồng ý với cả 4 ý về bộ kiểm chứng (5, 5, 4, 5), muốn giữ cả 4 cổng, và thấy có thể đưa vào quy trình khi bộ phận có dự án sẵn sàng dùng quy trình AI. Đây là ý kiến ban đầu của một người chấm, cũng là người phát triển công cụ nên có lợi ích gắn với công cụ, trên benchmark công khai, *mô tả*. Biên bản ký ngày 18/12/2026 ghi bộ phận tự đánh giá ở mức "đã hoặc đang áp dụng vào quy trình", nhưng chỉ cổng 1 đã có mã trong công cụ, ở mức gợi ý (mục 6.4.4). Đây chưa phải xác nhận hiệu quả triển khai tại bộ phận.

## Nguồn số

Không có số tự tính. Số và câu chép từ các nguồn dưới; đường dẫn đầy đủ ở `phu_luc_nguon.md`.

| Số hoặc câu trong mục | Nguồn |
|---|---|
| Câu kết của báo cáo kết quả, khoảng 63% token | `work/WS6-viet/xac_nhan/ket_qua.md` mục 4, 5 (qua `../pilot/goi/02_so_lieu.md`) |
| 9/0/2 ca của N1/N2/N3, N4 không xác định, 2 ca trong gói | `../pilot/README.md` (quy tắc, commit `8bfcb8e`, lên `main` qua #76), `../pilot/goi/chon_ca.md` |
| L1–L4, lý do, M1–M3, đồng ý ẩn danh | `work/WS1-hoang/bg10/phieu_p1.md` |
| P1 chạy lại CLI ngoại tuyến, khớp số tham chiếu | mục 6.2 của Việt; `work/WS6-viet/gates_offline/replay_p1/summary.json` |
| Biên bản ký 18/12, mức áp dụng và phạm vi | `Confirmation/README.md`; mục 8.5 (`work/WS1-hoang/bao_cao/ch8.md`) |
| Bắt 102/107 và một phần ba báo nhầm (51/153) trên mẫu gốc, 50 ca ngoài mẫu, 108/109 ca sinh lại | mục 6.1.6 (`work/WS3-thuyanh/bao_cao/ch6.md`) |
