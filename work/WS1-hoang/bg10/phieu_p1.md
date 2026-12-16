# BG-10 · Phiếu P1 đã trả lời (ẩn danh)

- **Nhận:** 16/12/2026, trước hạn 10:00 18/12 (`quyet_dinh.md` mục 3). Hoàng nhận qua tin nhắn với P1 rồi chép vào phiếu. Chỉ Hoàng liên hệ P1 (`BAN_GIAO.md` mục 2).
- **Gói P1 xem:** tin 2 bản gửi thật (`thu_p1.md`) trỏ P1 tới nhánh tạm `ws1-hoang-bg10-gui`, thư mục `work/WS1-hoang/temp/bg10_goi_P1/`, commit `61a6290`. Máy chính so ngày 16/12: sáu tệp ở commit đó giống hệt `work/WS4-hao/pilot/goi/` (`01_giai_thich.md`, `02_so_lieu.md`, `chon_ca.md`, `ca_N1.md`, `ca_N3.md`) và `work/WS4-hao/pilot/phieu_danh_gia.md` trên `main`. Gói có 2 ca (N1, N3).
- **Đồng ý sử dụng (Phần 3):** có. P1 đánh dấu ô đồng ý cho nhóm dùng câu trả lời trong báo cáo và bài viết ở dạng ẩn danh.
- **Chép nguyên:** điểm và câu chữ giữ đúng như P1 gửi, kể cả lỗi gõ ("thực nghiêm" ở L3). Trên phiếu, P1 ghi "ok" vào ô được chọn; bảng dưới ghi thành điểm số. Phiếu không có tên người, tên công ty hay tên công cụ (quy tắc 9).
- **Dùng cho:** Lưu tổng hợp vào `work/WS4-hao/pilot/tong_hop.md`, Hào viết mục 6.4 (`work/WS4-hao/bao_cao/ch6_bg10.md`). Đây là ý kiến của một người, không khái quát cho cả bộ phận.

## Phần 1. Mức đồng ý

1 = rất không đồng ý · 2 = không đồng ý · 3 = trung lập · 4 = đồng ý · 5 = rất đồng ý

| # | Ý kiến | Điểm P1 chọn | Lý do P1 ghi |
|---|---|---|---|
| L1 | Tôi tin test đã qua các cổng hơn test sinh một lần không qua cổng. | 5 | kết quả trên các benchmark public khiến tôi thấy được sự chặt chẽ hơn của các test khi sinh qua các cổng. |
| L2 | Báo cáo của các cổng hữu ích cho người review test. | 5 | Báo cáo giúp tôi thấy được khi sử dụng các cổng có thể truy lỗi nhanh hơn. từ đó gián tiếp giảm số lượng token và chi phí gọi LLM. |
| L3 | Chi phí thêm (thời gian chờ, token) của các cổng là chấp nhận được. | 4 | Tôi thấy chấp nhận được. Đây mới là thực nghiêm có thể tối ưu trong quá trình về sau. |
| L4 | Có thể đưa bộ kiểm chứng vào quy trình của bộ phận. | 5 | Tôi thấy hữu ích |

## Phần 2. Câu hỏi mở

**M1. Nên giữ cổng nào, bỏ cổng nào? Vì sao?**

> Giữ cả 4 cổng vì mỗi cổng có một tác dụng riêng.

**M2. Mỗi cổng nên chặn (không cho đi tiếp) khi nào, và khi nào chỉ cảnh báo?**

> Khi nào nó gây thay đổi đến spec, source of truth thì cần human in the loop cho các critical decision.

P1 viết câu trả lời mới, không ghi "như câu 1". Câu 1 của 7 câu hỏi bổ sung ngày 14/12 ở `../phong_van/bien_ban_phong_van.md` mục 8.

**M3. Còn thiếu gì để bộ phận dùng thật?**

> Cần có dự án sẵn sàng sử dụng quy trình AI để đưa toàn bộ vào thực tiễn.

## Phần 3. Đồng ý sử dụng

> [x] Tôi đồng ý cho nhóm dùng các câu trả lời trên trong báo cáo và bài viết, ở dạng ẩn danh.
