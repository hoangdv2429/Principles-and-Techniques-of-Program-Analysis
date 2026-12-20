# Kế hoạch đo UTQ-01 ngoài mẫu (viết trước khi gán nhãn và trước khi chạy luật)

Người làm: Thuỳ Anh · Ngày: 15/12/2026 · Anh Hoàng đồng ý ở #54 (15/12), hạn tối T5 17/12.

**Trạng thái (17/12):** xong cả ba bước (#138). Kết quả: `ket_qua.md`. Phần kế hoạch dưới đây giữ nguyên như lúc viết.

## Mục đích

Luật UTQ-01 được chọn sau khi xem nhãn của 415 ca và chỉ được đo trên chính 415 ca đó (mục 6.1.6). Phép đo này kiểm luật trên 50 ca UT mà luật chưa từng thấy. Đây là số mô tả, không kiểm định.

## Mẫu (bước 1, commit này)

- Nguồn: đặc tả UT công cụ BA tạo sinh viết cho BG-09 (`work/WS6-viet/xac_nhan/bg09/specs/export/`).
- Chỉ lấy 7 feature chưa có trong 415 ca: `cmt-props`, `par-access-inner-content`, `sty-latent-props`, `sty-style-props`, `tbl-row-props`, `txt-font-props` (python-docx) và `v2indexerclient_responses` (algorand-sdk). Có 164 ca còn hiệu lực.
- 50 ca chia theo tỷ lệ số ca từng feature, bốc ngẫu nhiên trong từng feature, seed `20261215`: `chon_mau.py` → `mau_50.csv`.

## Gán nhãn (bước 2, commit riêng)

- Theo `work/WS3-thuyanh/codebook.md` như đã dùng cho 415 ca (5 nhãn, thứ tự ưu tiên, các luật ranh giới mục 4, kể cả mục 4.5), không thêm hay sửa luật.
- AI đề xuất nhãn và lý do cho từng ca. Thuỳ Anh duyệt **từng ca** (quy tắc 8) và ghi cột `duyet_boi`.
- Trong bước này không chạy UTQ-01 và không tính trùng từ giữa ca UT với bước `Then`.

## Chạy luật (bước 3, commit sau khi nhãn đã commit)

- Chạy UTQ-01 trên 50 ca bằng bản viết lại theo mô tả (cùng cách tách từ với `utq01/do_utq01.py`), vì mã của công cụ không có trên máy Thuỳ Anh. Bản viết lại khớp công cụ ở số bắt được trên 415 ca (102/107) nhưng báo nhầm ít hơn (29 so với 51).

## Số sẽ báo

1. Bắt được x/y ca `khong_kiem_duoc` (y là số ca mang nhãn này trong 50 ca).
2. Số ca bị báo nhầm (bị báo nhưng nhãn khác `khong_kiem_duoc`).
3. Độ chính xác: số ca bị báo đúng / số ca bị báo.
4. Phân bố nhãn của 50 ca.

Nếu y < 5 thì chỉ báo số đếm x/y, không diễn giải tỷ lệ bắt được. Kết quả thế nào cũng ghi vào cuối mục 6.1.6.

## Giới hạn biết trước

- 6/7 feature là python-docx. Trong 415 ca, ca `khong_kiem_duoc` của python-docx ít, nên y có thể nhỏ.
- AI đề xuất nhãn biết cách luật hoạt động. Để giảm thiên lệch, nhãn dựa vào việc ca UT có kiểm đúng điều kịch bản yêu cầu không, không dựa vào trùng từ; Thuỳ Anh duyệt từng ca.
- Một người gán nhãn, không đo đồng thuận trên 50 ca này.

## Ghi chép bước 2 (17/12, viết khi commit nhãn, trước khi chạy luật)

- AI đề xuất nhãn và lý do cho 50 ca (`nhan_50.csv`, cột `de_xuat_boi` = `ai`): 46 `lap_examples`, 4 `ca_bien` (ca 4, 10, 12, 42), 0 `khong_kiem_duoc`.
- Thuỳ Anh đọc bảng duyệt (bản gốc tiếng Anh, kèm một bản AI dịch tóm tắt tiếng Việt để đọc nhanh; bản dịch không đưa lên repo) và nhắn "đã đọc, đồng ý hết" lúc 16:56 17/12. Ca 42 là ca ranh giới: Thuỳ Anh hỏi AI giải thích rồi chọn `ca_bien`.
- Cột `duyet_boi` do AI nhập theo tin nhắn đó, không phải Thuỳ Anh tự gõ vào tệp.
- Chưa chạy UTQ-01 và chưa tính trùng từ trên 50 ca này cho tới commit này.
- Phân tích phụ đã định trước: báo thêm kết quả nếu ca 42 là `khong_kiem_duoc`.
