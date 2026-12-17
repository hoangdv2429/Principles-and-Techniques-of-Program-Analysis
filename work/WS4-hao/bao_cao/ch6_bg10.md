# Chương 6 (phần BG-10): đánh giá của người dùng bộ phận trên benchmark công khai

Người viết: Đoàn Chính Hào · Khung 14/12/2026, đánh số mục theo thứ tự ghép và điền mục 6.4.2 ngày 15/12/2026; điền mục 6.4.3 và 6.4.5 từ phiếu của P1 ngày 16/12/2026 · Loại bằng chứng: **mô tả**. Không có số tự tính: số ở 6.4.2 chép từ `work/WS6-viet/xac_nhan/ket_qua.md` qua gói (`../pilot/goi/02_so_lieu.md`); điểm và câu trả lời ở 6.4.3 chép nguyên từ phiếu (`work/WS1-hoang/bg10/phieu_p1.md`). · AI (Claude Code) dựng khung từ `work/WS1-hoang/bg10/quyet_dinh.md` mục 4 và `../pilot/README.md`, soạn 6.4.3 và 6.4.5 từ phiếu theo các điểm Hoàng nêu ở #54 (16/12); Hào duyệt.

## 6.4.1 Mục đích và cách làm

Lượt xác nhận BG-09 đo bộ kiểm chứng trên benchmark công khai. Phần này hỏi thêm một câu mà benchmark không trả lời được: người làm việc trong bộ phận đọc kết quả thì thấy bộ kiểm chứng có dùng được không. Đây **không** phải thử nghiệm trên module thật của bộ phận (thoả thuận bảo mật, `DECISIONS.md` 07/12/2026).

- **Người đánh giá:** một người phát triển công cụ BA tạo sinh ở bộ phận (P1). Chỉ một người, nên đây là ý kiến cá nhân, không khái quát cho cả bộ phận.
- **Gói gửi P1** (`../pilot/goi/`): trang giải thích cổng 2, cổng 4 và KC_ngoài; số tổng hợp của lượt BG-09, chép nguyên từ kết quả, nêu cả cải thiện lẫn giới hạn và chi phí; các ca minh hoạ.
- **Chọn ca theo quy tắc ghi trước khi có kết quả** (`../pilot/README.md`, commit `8bfcb8e`, lên `main` qua #76 trước `ket_qua.md`): xếp 38 cặp vào 4 nhóm, mỗi nhóm lấy một ca có SHA256(`BG10|<instance_id>`) nhỏ nhất. Kết quả: N1 (cổng giúp) 9 ca, N2 (cổng không giúp hoặc làm hại) 0 ca, N3 (cổng báo theo benchmark nhưng sửa chưa được) 2 ca, N4 (cảnh báo giả theo hợp đồng kịch bản) không xác định được vì chưa có nhãn hợp đồng được duyệt. Gói có 2 ca: N1 và N3 (`../pilot/goi/chon_ca.md`).
- **Phiếu** (`../pilot/phieu_danh_gia.md`): Likert 5 mức cho 4 ý (L1–L4), 3 câu hỏi mở (M1–M3), đồng ý sử dụng ở dạng ẩn danh.
- **Kiểm kỹ thuật:** Việt kiểm và duyệt gói trước khi gửi (#85).

## 6.4.2 Gói cho P1 thấy gì

Gói cho P1 thấy kết quả lượt xác nhận BG-09 (mục 6.2) đúng như câu kết của báo cáo kết quả: "quy trình G2/G4 kèm sửa và feedback cải thiện KC_ngoài theo phép kiểm định viết trước, đồng thời cải thiện Pass và recall quan sát; đánh đổi là tổng token sinh/sửa quan sát cao hơn khoảng 63% (còn một phiên thiếu token) cùng chi phí chạy cổng. Đây là bằng chứng tích cực trên benchmark, chưa phải xác nhận hiệu quả triển khai tại bộ phận." (`work/WS6-viet/xac_nhan/ket_qua.md`, mục 5). Gói nêu cả cải thiện lẫn giới hạn và chi phí, để P1 không chỉ thấy mặt tốt.

## 6.4.3 Kết quả

Đánh giá của người dùng bộ phận trên benchmark công khai: một người phát triển công cụ ở bộ phận xem 2 ca tiêu biểu chọn theo quy tắc ghi trước khi có kết quả, và trả lời phiếu Likert 5 mức. Đây là ý kiến của một người, không khái quát cho cả bộ phận.

P1 trả lời ngày 16/12/2026, trước hạn 10:00 18/12/2026, sau khi xem gói 2 ca (N1, N3). Gói P1 xem giống hệt `../pilot/goi/` (máy chính so ngày 16/12). Hoàng nhận phiếu qua tin nhắn và chép nguyên vào `work/WS1-hoang/bg10/phieu_p1.md`; P1 đánh "ok" vào ô được chọn, bảng dưới ghi thành điểm. P1 đồng ý cho nhóm dùng câu trả lời ở dạng ẩn danh. Cùng ngày, P1 tự chạy lại CLI của bộ kiểm chứng ở chế độ ngoại tuyến trên dữ liệu BG-09 và ra đúng số tham chiếu (mục 6.2, *kiểm tích hợp ngoại tuyến, mô tả*); P1 không gửi nhận xét về báo cáo của CLI.

*Bảng 6.10. Ý kiến của P1 về bộ kiểm chứng (1 = rất không đồng ý, 5 = rất đồng ý; lý do chép nguyên văn)*

| # | Ý kiến | Điểm | Lý do P1 ghi |
|---|---|---|---|
| L1 | Tin test đã qua các cổng hơn test sinh một lần không qua cổng | 5 | "kết quả trên các benchmark public khiến tôi thấy được sự chặt chẽ hơn của các test khi sinh qua các cổng." |
| L2 | Báo cáo của các cổng hữu ích cho người review test | 5 | "Báo cáo giúp tôi thấy được khi sử dụng các cổng có thể truy lỗi nhanh hơn. từ đó gián tiếp giảm số lượng token và chi phí gọi LLM." |
| L3 | Chi phí thêm (thời gian chờ, token) của các cổng là chấp nhận được | 4 | "Tôi thấy chấp nhận được. Đây mới là thực nghiêm có thể tối ưu trong quá trình về sau." |
| L4 | Có thể đưa bộ kiểm chứng vào quy trình của bộ phận | 5 | "Tôi thấy hữu ích" |

**Cải thiện quan sát được.** Cả 4 ý đều ở mức đồng ý trở lên: L1, L2, L4 là 5 (rất đồng ý), L3 là 4 (đồng ý). P1 tin test qua các cổng hơn test sinh một lần, thấy báo cáo của cổng giúp người review truy lỗi nhanh hơn, và cho rằng có thể đưa bộ kiểm chứng vào quy trình của bộ phận.

**Câu hỏi mở** (chép nguyên văn):

- **M1. Giữ, bỏ cổng nào?** "Giữ cả 4 cổng vì mỗi cổng có một tác dụng riêng." Đây là ý kiến của P1. BG-09 và gói chỉ đo cổng 2 và cổng 4, nên câu này không phải bằng chứng cho cổng 1 và cổng 3.
- **M2. Khi nào chặn, khi nào cảnh báo?** "Khi nào nó gây thay đổi đến spec, source of truth thì cần human in the loop cho các critical decision." Câu này khớp trả lời ngày 14/12 [B §8 câu 1]: khi đụng tới đặc tả hay nguồn chuẩn thì chặn và cần người duyệt. P1 không nêu ngưỡng cho từng cổng. Nhóm vẫn giữ cổng 1 ở mức gợi ý cho tới khi đo được tỷ lệ báo nhầm ngoài mẫu (mục 6.1.6, mục 1.5).
- **M3. Còn thiếu gì để dùng thật?** "Cần có dự án sẵn sàng sử dụng quy trình AI để đưa toàn bộ vào thực tiễn."

**Đặt ý kiến cạnh số đo.**

- **L2 và chi phí.** P1 cho rằng các cổng "gián tiếp giảm số lượng token và chi phí gọi LLM". Đây là kỳ vọng của P1. Số đo trong gói cho thấy ngược lại ở lượt BG-09: tổng token sinh và sửa quan sát của nhánh có cổng cao hơn nhánh không cổng khoảng 63% (mục 6.2). Chưa có số đo nào cho việc truy lỗi nhanh hơn giảm chi phí ở các bước sau.
- **L3.** P1 chấp nhận chi phí thêm và coi đây là bản thực nghiệm, có thể tối ưu sau. Gói không đo thời gian người review.
- **L4 kèm điều kiện.** L4 là 5, nhưng ở M3 P1 nêu điều kiện: cần có dự án sẵn sàng dùng quy trình AI. Tức là P1 thấy bộ kiểm chứng đưa được vào quy trình, khi bộ phận có dự án như vậy; hiện chưa có.

## 6.4.4 Giới hạn

Theo `quyet_dinh.md` mục 4, cộng các giới hạn của chính phiếu:

- P1 là người phát triển công cụ BA tạo sinh, có thể thiên về công cụ của mình. Bộ kiểm chứng là phần nhóm thêm vào, nên L1–L4 hỏi về bộ kiểm chứng, không hỏi về chất lượng công cụ.
- Một người đánh giá, hai ca minh hoạ, trên benchmark công khai. Nhóm N2 rỗng nên gói không có ca cổng làm hại; nhóm N4 chưa xác định được nên gói chưa cho P1 thấy cái giá của cảnh báo giả theo hợp đồng.
- "Cảnh báo" và "báo đúng" của cổng 4 là theo benchmark (còn mutant sống), chưa phải theo nghiệp vụ.
- P1 đánh giá trên số tổng hợp và 2 ca của benchmark công khai, không chạy bộ kiểm chứng trên dự án của bộ phận. Câu trả lời ngắn, chỉ có một vòng, nhóm không hỏi lại.
- Phiếu đi qua Hoàng (người nhận và chép), cũng là thành viên nhóm; điểm chép từ ô "ok" P1 đánh dấu.
- **Mức triển khai** (bốn mức theo thông báo của học phần, `work/WS1-hoang/ke-hoach-nop-cuoi.md` mục 5): không dùng dữ liệu hay mã của doanh nghiệp (thoả thuận bảo mật); chưa đủ căn cứ cho thực nghiệm trong môi trường doanh nghiệp, vì hồ sơ chưa ghi P1 chạy CLI ở môi trường nào; có người dùng thực tế tham gia, ở quy mô một người (P1 đánh giá gói và tự chạy lại CLI, đều trên dữ liệu công khai); chưa có bằng chứng tích hợp vào quy trình đang vận hành, vì luật UTQ-01 còn ở PR nháp, chưa gộp vào công cụ (mục 8.5).

## 6.4.5 Trả lời cho RQ4

Phần cuối của RQ4 hỏi người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao. Sau khi xem kết quả BG-09 và 2 ca minh hoạ trên benchmark công khai, P1 đồng ý hoặc rất đồng ý với cả 4 ý về bộ kiểm chứng (5, 5, 4, 5), muốn giữ cả 4 cổng, và thấy có thể đưa vào quy trình khi bộ phận có dự án sẵn sàng dùng quy trình AI. Đây là ý kiến của một người có lợi ích gắn với công cụ, trên benchmark công khai, *mô tả*; chưa phải xác nhận hiệu quả triển khai tại bộ phận.
