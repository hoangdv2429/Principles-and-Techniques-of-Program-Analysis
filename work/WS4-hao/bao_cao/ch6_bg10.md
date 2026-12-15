# Chương 6 (phần BG-10): đánh giá của người dùng bộ phận trên benchmark công khai

Người viết: Đoàn Chính Hào · Khung 14/12/2026, đánh số mục theo thứ tự ghép và điền mục 6.4.2 ngày 15/12/2026; phần kết quả điền sau khi có tổng hợp phiếu (Lưu, `../pilot/tong_hop.md`) · AI (Claude Code) dựng khung từ `work/WS1-hoang/bg10/quyet_dinh.md` mục 4 và `../pilot/README.md`; Hào duyệt.

> **Ghi chú khi ghép (xoá khi ghép):** phần này là mục 6.4 khi ghép. Chọn **một** trong hai bản ở mục 6.4.3 tuỳ có phiếu hay không lúc 12:00 T6 18/12/2026 (Hoàng gửi gói cho P1 ngày 15/12, hạn phiếu 10:00 18/12; #54, đánh giá lần 2). Sửa đoạn "Đánh giá tại bộ phận" ở mục 1.6 (`ch1.md`) theo bản đã chọn. Loại bằng chứng: **mô tả**. Không có số tự tính: các số ở 6.4.2 chép từ `work/WS6-viet/xac_nhan/ket_qua.md` qua gói (`../pilot/goi/02_so_lieu.md`), điểm Likert chép từ `tong_hop.md`.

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

### Bản A: có phiếu

Đánh giá của người dùng bộ phận trên benchmark công khai: một người phát triển công cụ ở bộ phận xem *[n]* ca tiêu biểu chọn theo quy tắc ghi trước khi có kết quả, và trả lời phiếu Likert 5 mức. Đây là ý kiến của một người, không khái quát cho cả bộ phận.

*Bảng 6.10. Ý kiến của P1 về bộ kiểm chứng (1 = rất không đồng ý, 5 = rất đồng ý)*

| # | Ý kiến | Điểm | Lý do P1 ghi |
|---|---|---|---|
| L1 | Tin test đã qua các cổng hơn test sinh một lần | *[ ]* | *[ ]* |
| L2 | Báo cáo của các cổng hữu ích cho người review | *[ ]* | *[ ]* |
| L3 | Chi phí thêm của các cổng chấp nhận được | *[ ]* | *[ ]* |
| L4 | Có thể đưa bộ kiểm chứng vào quy trình của bộ phận | *[ ]* | *[ ]* |

- **Giữ, bỏ cổng nào (M1):** *[ý chính, trích từ tong_hop.md]*
- **Khi nào chặn, khi nào cảnh báo (M2):** *[ý chính]*. Đối chiếu với trả lời bổ sung [B §8 câu 1] và ô "ngưỡng chặn" của Hình 1.2.
- **Còn thiếu gì để dùng thật (M3):** *[ý chính]*

### Bản B: không có phiếu đúng hạn

Đánh giá tại bộ phận được thiết kế và duyệt trước khi có kết quả lượt xác nhận (phiếu và quy tắc chọn ca, `work/WS4-hao/pilot/`, commit `8bfcb8e`); tại thời điểm nộp chưa có phiếu trả lời. Bộ phận đã ký biên bản xác nhận cho đề tài.

## 6.4.4 Giới hạn

Ghi trong cả hai bản (`quyet_dinh.md` mục 4):

- P1 là người phát triển công cụ BA tạo sinh, có thể thiên về công cụ của mình. Bộ kiểm chứng là phần nhóm thêm vào, nên L1–L4 hỏi về bộ kiểm chứng, không hỏi về chất lượng công cụ.
- Một người đánh giá, hai ca minh hoạ, trên benchmark công khai. Nhóm N2 rỗng nên gói không có ca cổng làm hại; nhóm N4 chưa xác định được nên gói chưa cho P1 thấy cái giá của cảnh báo giả theo hợp đồng.
- "Cảnh báo" và "báo đúng" của cổng 4 là theo benchmark (còn mutant sống), chưa phải theo nghiệp vụ.

## 6.4.5 Trả lời cho RQ4

*[Một đến hai câu, tô đoạn tương ứng trên thang kết quả của chương 6: bản A đặt ở bậc "người dùng bộ phận đánh giá trên benchmark"; bản B dừng ở bậc "kế hoạch đã duyệt trước". Chờ phiếu.]*
