# Đánh giá của bộ phận

Người làm: Đoàn Chính Hào · 19/12/2026 · Tóm từ phiếu của P1, biên bản phỏng vấn và bản ẩn danh của biên bản ghi nhận; chép nguyên, không tính số mới. Báo cáo: mục 6.4 và 8.5. · 23/12/2026 sửa theo góp ý lần 3 của thầy: gọi điểm phiếu là ý kiến ban đầu (AI soạn).

## 1. Phiếu của người phát triển công cụ (P1, 16/12/2026): ý kiến ban đầu

- **Gói gửi P1:** số tổng hợp của lượt xác nhận, chép nguyên từ báo cáo kết quả, nêu cả cải thiện lẫn chi phí (token cao hơn khoảng 63%); 2 ca minh hoạ (N1, N3) chọn bằng hàm băm theo quy tắc chốt ngày 12/12 (commit `8bfcb8e`), trước báo cáo kết quả tổng hợp ngày 14/12; lúc đó kho đã có kết quả thô của 20 trong 38 cặp, gồm cả hai ca này. Việt kiểm kỹ thuật gói trước khi gửi. Gói: [`pilot/goi/`](../work/WS4-hao/pilot/goi/); quy tắc: [`pilot/README.md`](../work/WS4-hao/pilot/README.md).
- **Phiếu:** Likert 5 mức cho 4 ý, 3 câu hỏi mở, ô đồng ý dùng ẩn danh ([`phieu_danh_gia.md`](../work/WS4-hao/pilot/phieu_danh_gia.md)). Hoàng nhận phiếu qua tin nhắn và chép nguyên ([`phieu_p1.md`](../work/WS1-hoang/bg10/phieu_p1.md)); Lưu tổng hợp ([`tong_hop.md`](../work/WS4-hao/pilot/tong_hop.md)).
- **Cách đọc:** phiếu do một người chấm, cũng là người phát triển công cụ, nên các điểm dưới đây là **ý kiến ban đầu**, không phải số đo hiệu quả.

| # | Ý kiến | Điểm (1–5) |
|---|---|---|
| L1 | Tin test đã qua các cổng hơn test sinh một lần không qua cổng | 5 |
| L2 | Báo cáo của các cổng hữu ích cho người review test | 5 |
| L3 | Chi phí thêm (thời gian chờ, token) của các cổng là chấp nhận được | 4 |
| L4 | Có thể đưa bộ kiểm chứng vào quy trình của bộ phận | 5 |

Câu hỏi mở, chép nguyên văn:

- **M1. Giữ, bỏ cổng nào?** "Giữ cả 4 cổng vì mỗi cổng có một tác dụng riêng." Lượt xác nhận chỉ đo cổng 2 và cổng 4, nên đây là ý kiến, không phải bằng chứng cho cổng 1 và cổng 3.
- **M2. Khi nào chặn, khi nào cảnh báo?** "Khi nào nó gây thay đổi đến spec, source of truth thì cần human in the loop cho các critical decision."
- **M3. Còn thiếu gì để dùng thật?** "Cần có dự án sẵn sàng sử dụng quy trình AI để đưa toàn bộ vào thực tiễn."

**Đặt cạnh số đo.** P1 kỳ vọng các cổng giúp truy lỗi nhanh hơn, "gián tiếp giảm số lượng token và chi phí gọi LLM" (lý do ở L2); số đo của lượt xác nhận cho thấy token sinh và sửa của nhánh có cổng cao hơn khoảng 63%, và chưa có số đo cho bước review sau đó. L4 kèm điều kiện ở M3.

## 2. Ý của P2 về chi phí (17/12/2026)

Hoàng kể lại, không phải trích nguyên văn: chi phí token chưa phải điều phải quá lo; P2 muốn tập trung vào chất lượng của quy trình và của sản phẩm trước. P2 đồng ý dùng ý này ở dạng ẩn danh. Đây không phải nội dung phiếu của P1 ([B §9], [`bien_ban_phong_van.md`](../work/WS1-hoang/phong_van/bien_ban_phong_van.md)).

## 3. Biên bản ghi nhận (ký 18/12/2026)

Bản ẩn danh và đối chiếu minh chứng: [`Confirmation/README.md`](../Confirmation/README.md). Bản ký có tên đơn vị và chữ ký, nộp riêng cho giảng viên, không đưa vào repo.

- **Người ký:** trưởng bộ phận. **Các ô được tích:** mức cao nhất ở cả ba chỗ có ô.
- **Bộ phận xác nhận:** công cụ là sản phẩm đang được bộ phận phát triển, bộ phận đồng ý cho nhóm thử nghiệm cho mục đích nghiên cứu; nhóm chỉ dùng repo mã nguồn mở công khai; bộ phận đã xem các kết quả chính của nhóm; bộ phận đồng ý góp ý và đánh giá kết quả lượt xác nhận.
- **Khả năng áp dụng:** "đã hoặc đang áp dụng vào quy trình", tính từ 15/12/2026, khi kết quả của bộ kiểm chứng được ghi vào repo công cụ (commit `eeb6b36`).
- **Phạm vi ghi trong biên bản:** cổng 1 đã có mã trong công cụ, ở mức gợi ý cho người review. Cổng 2, 3 và 4 có đặc tả và đề xuất vị trí trong quy trình, kèm kết quả thực nghiệm của cổng 2 và cổng 4.
- **Công bố:** đồng ý cho công bố số liệu tổng hợp, chỉ gọi đơn vị là "công ty" và "bộ phận".

**Đọc biên bản thế nào.** Biên bản xác nhận quá trình làm, phạm vi và mức áp dụng do bộ phận tự đánh giá. Nó không phải số đo hiệu quả trên dự án của công ty. Tới 18/12/2026, PR chứa commit `eeb6b36` chưa được chủ repo công cụ gộp. Không viết "cả bốn cổng đã áp dụng" hay "cả bốn cổng đã chạy trong công cụ".

## 4. Giới hạn

- P1 là người phát triển công cụ, có thể thiên về công cụ; phiếu vì vậy chỉ hỏi về bộ kiểm chứng, không hỏi về chất lượng công cụ.
- Một người đánh giá, 2 ca minh hoạ, trên benchmark công khai; câu trả lời ngắn, một vòng. Nhóm N2 (cổng làm hại) rỗng; nhóm N4 (cảnh báo giả theo hợp đồng) chưa xác định được.
- Phiếu đi qua Hoàng, cũng là thành viên nhóm; điểm chép từ ô "ok" P1 đánh dấu.
- Người ký biên bản cùng bộ phận với P1; biên bản là tự đánh giá của bộ phận.
