# BG-10 · Tổng hợp phiếu đánh giá của người dùng bộ phận

Người làm: Ngô Văn Tấn Lưu (tổng hợp) · Khung 14/12/2026; điền từ phiếu 16/12/2026 · Hào commit vào `work/WS4-hao/pilot/tong_hop.md` (`BAN_GIAO.md` BG-10; `work/WS1-hoang/bg10/quyet_dinh.md` mục 3b). AI (Claude Code) dựng khung, chép phiếu vào bảng và soạn nháp phần "Ý chính" và "Ghi chú khi đọc"; Lưu duyệt từng dòng với phiếu.

- **Nguồn:** phiếu đã ẩn danh do Hoàng chép, `work/WS1-hoang/bg10/phieu_p1.md` (#113; chỉ Hoàng liên hệ P1). Mẫu phiếu: `work/WS4-hao/pilot/phieu_danh_gia.md`. Gói P1 đã xem: `work/WS4-hao/pilot/goi/` (máy chính so ngày 16/12: giống hệt bản gửi P1, xem `phieu_p1.md`).
- **Trạng thái:** *có phiếu*, nhận 16/12/2026, trước hạn 10:00 T6 18/12/2026. Dùng bản có phiếu (bản A, `quyet_dinh.md` mục 4); bỏ câu dự phòng.

## Quy tắc tổng hợp

- **Chép nguyên** điểm và câu trả lời của P1, kể cả lỗi gõ ("thực nghiêm" ở L3). Phần "Ý chính" là tóm tắt của Lưu, ghi tách riêng, không thay câu gốc.
- **Một người trả lời:** không tính trung bình hay tỷ lệ. Báo từng điểm, kèm câu "đây là ý kiến của một người, không khái quát cho cả bộ phận".
- **Loại bằng chứng:** *mô tả* (`quyet_dinh.md` mục 4).
- Ô nào P1 bỏ trống thì ghi "không trả lời", không suy đoán.
- Không ghi tên P1, tên công ty hay tên công cụ (quy tắc 9). Phiếu không có tên nào, nên không phải thay chữ.

## Thông tin phiếu

| Mục | Giá trị |
|---|---|
| Ngày nhận phiếu | 16/12/2026 |
| Số ca trong gói P1 xem | 2 (N1, N3; `goi/chon_ca.md`) |
| P1 có xem hết gói không | không nêu |
| Đồng ý sử dụng (Phần 3) | có, ở dạng ẩn danh |

## Phần 1. Mức đồng ý (L1–L4)

Thang: 1 = rất không đồng ý · 2 = không đồng ý · 3 = trung lập · 4 = đồng ý · 5 = rất đồng ý

| # | Ý kiến | Điểm (1–5) | Lý do P1 ghi (chép nguyên) |
|---|---|---|---|
| L1 | Tôi tin test đã qua các cổng hơn test sinh một lần không qua cổng. | 5 | kết quả trên các benchmark public khiến tôi thấy được sự chặt chẽ hơn của các test khi sinh qua các cổng. |
| L2 | Báo cáo của các cổng hữu ích cho người review test. | 5 | Báo cáo giúp tôi thấy được khi sử dụng các cổng có thể truy lỗi nhanh hơn. từ đó gián tiếp giảm số lượng token và chi phí gọi LLM. |
| L3 | Chi phí thêm (thời gian chờ, token) của các cổng là chấp nhận được. | 4 | Tôi thấy chấp nhận được. Đây mới là thực nghiêm có thể tối ưu trong quá trình về sau. |
| L4 | Có thể đưa bộ kiểm chứng vào quy trình của bộ phận. | 5 | Tôi thấy hữu ích |

Đây là ý kiến của một người, không khái quát cho cả bộ phận.

## Phần 2. Câu hỏi mở (M1–M3)

### M1. Nên giữ cổng nào, bỏ cổng nào? Vì sao?

- **Trả lời (chép nguyên):** "Giữ cả 4 cổng vì mỗi cổng có một tác dụng riêng."
- **Ý chính (Lưu tóm tắt):** giữ cả 4 cổng, không bỏ cổng nào; lý do là mỗi cổng có tác dụng riêng. P1 không nêu tác dụng của từng cổng.

### M2. Mỗi cổng nên chặn (không cho đi tiếp) khi nào, và khi nào chỉ cảnh báo?

- **Trả lời (chép nguyên):** "Khi nào nó gây thay đổi đến spec, source of truth thì cần human in the loop cho các critical decision."
- **Ý chính (Lưu tóm tắt):** chặn và cần người quyết khi thay đổi đụng tới đặc tả hoặc nguồn chuẩn. P1 không nêu ngưỡng cho từng cổng, và không nêu khi nào chỉ cảnh báo.
- Liên quan: P1 viết câu trả lời mới, không ghi "như câu 1". Ý này khớp câu 1 của 7 câu hỏi bổ sung ngày 14/12 [B §8 câu 1]: "Khi có dấu hiệu spec chưa rõ ràng hoặc có thể sai: bắt buộc phải dừng lại và có người đủ thẩm quyền đọc và duyệt. Khi source of truth không bị ảnh hưởng thì có thể chỉ cảnh báo, vì sẽ có harness ngăn chặn sai sót lan rộng." Ô "ngưỡng chặn" của TO-BE: `work/WS4-hao/khao_sat/to_be.md`.

### M3. Còn thiếu gì để bộ phận dùng thật?

- **Trả lời (chép nguyên):** "Cần có dự án sẵn sàng sử dụng quy trình AI để đưa toàn bộ vào thực tiễn."
- **Ý chính (Lưu tóm tắt):** điều kiện để dùng thật là có một dự án sẵn sàng dùng quy trình AI. P1 không nêu thiếu gì ở bản thân bộ kiểm chứng.

## Ghi chú khi đọc

Theo hướng dẫn của Hoàng ngày 16/12 (#54), để câu chữ ở mục 6.4 khớp với số trong gói:

1. **Nêu cải thiện trước, rồi giới hạn.** Cả 4 ý đều ở mức đồng ý trở lên: L3 = 4, L1, L2, L4 = 5.
2. **M1 là ý kiến, không phải bằng chứng cho cổng 1 và cổng 3.** BG-09 và gói chỉ đo cổng 2 và cổng 4.
3. **L2: lý do của P1 trái với số trong gói.** P1 ghi các cổng "gián tiếp giảm số lượng token và chi phí gọi LLM". Gói P1 đã xem lại đo được tổng token sinh và sửa của nhánh có cổng **cao hơn khoảng 63%** so với nhánh không cổng; một phiên lỗi không có số token nên tổng chính xác là NA (`goi/02_so_lieu.md` dòng 22 và 70). Ghi câu của P1 là *kỳ vọng*, đặt ngay cạnh số đo. Lý do của L3 ("có thể tối ưu trong quá trình về sau") cũng là kỳ vọng, chưa đo. Lưu ý: "63%" ở đây là mức tăng token, khác KC_ngoài của nhánh có cổng (24/38 = 63,16%) dù trùng số; ghi rõ đơn vị để người đọc không nhầm.
4. **L4 = 5 kèm điều kiện M3:** cần có dự án sẵn sàng dùng quy trình AI.
5. **M2 khớp [B §8 câu 1]**: khi đụng tới đặc tả hay nguồn chuẩn thì chặn và cần người duyệt. P1 không nêu ngưỡng cho từng cổng.
6. Không có câu bỏ trống, không có chỗ phải thay tên.

Các giới hạn phải ghi trong báo cáo (`quyet_dinh.md` mục 4; `ch6_bg10.md` mục 6.4.4):
- P1 là người phát triển công cụ BA tạo sinh, có thể thiên về công cụ của mình.
- Bộ kiểm chứng là phần nhóm thêm vào; L1–L4 hỏi về bộ kiểm chứng, không hỏi về chất lượng công cụ.
- Một người đánh giá, 2 ca minh hoạ, trên benchmark công khai. Nhóm N2 rỗng (gói không có ca cổng làm hại); nhóm N4 chưa xác định (gói chưa cho P1 thấy cái giá của cảnh báo giả theo hợp đồng).

## Cho chương 6 (Hào viết)

- Dùng câu mẫu bản A ở `quyet_dinh.md` mục 4 với n = 2 ca, kèm điểm L1–L4 và ý chính M1–M3 ở trên, theo thứ tự ở "Ghi chú khi đọc".
