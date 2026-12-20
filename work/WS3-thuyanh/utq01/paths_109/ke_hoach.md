# Kế hoạch đo lại UTQ-01 trên 109 ca sinh lại của hai feature `*_paths`

Người làm: Thuỳ Anh · Ngày: 19/12/2026 · Việc anh Hoàng giao ở #50 (17/12), cho bản cuối 23/12. Gửi anh Hoàng duyệt **trước khi gán nhãn**.

**Trạng thái (20/12):** xong cả ba bước. Anh Hoàng duyệt kế hoạch khi gộp #155; nhãn và kết quả gộp ở #166. Kết quả: `ket_qua.md`. Phần kế hoạch dưới đây giữ nguyên như lúc gửi duyệt.

Kế hoạch viết trước khi đọc nội dung 109 ca, trước khi gán nhãn và trước khi chạy luật. Bước 1 chỉ đếm `test_id` của các ca còn hiệu lực.

## Mục đích

Trên 415 ca đã gán nhãn, cả 102 ca luật UTQ-01 bắt được đều thuộc hai feature `v2algodclient_paths` (64) và `v2indexerclient_paths` (38), cùng một kiểu kiểm lệch đối tượng: kịch bản kiểm đường dẫn URL, còn ca UT kiểm nội dung trả về. Mẫu 50 ca ngoài mẫu (17/12) không có ca nào không kiểm được, nên chưa biết luật bắt được bao nhiêu trên dữ liệu mới.

Lượt xác nhận bộ kiểm chứng có sẵn đặc tả UT sinh lại cho đúng hai feature này (không tốn hạn mức). Phép đo trả lời một câu hỏi hẹp: **trên đặc tả sinh lại của hai feature này, luật có còn bắt được ca không kiểm được, và có báo nhầm không?** Đây là số mô tả, không kiểm định.

## Bước 1: danh sách ca (commit này)

- Nguồn: `work/WS6-viet/xac_nhan/bg09/specs/export/algorand-sdk--v2algodclient_paths/` và `algorand-sdk--v2indexerclient_paths/`, mỗi feature một lượt xuất và một tệp đặc tả UT.
- **Lấy cả 109 ca còn hiệu lực, không lấy mẫu:** `v2algodclient_paths` 71 ca, `v2indexerclient_paths` 38 ca. Lý do: số ca vừa sức duyệt từng ca, và lấy hết thì không có sai số lấy mẫu.
- `danh_sach.py` → `ca_109.csv`. Script dừng nếu số ca khác 71 và 38, khớp số anh Hoàng báo ở #50.

## Bước 2: gán nhãn (commit riêng, trước khi chạy luật)

- Theo `work/WS3-thuyanh/codebook.md` như đã dùng cho 415 ca và 50 ca: 5 nhãn, thứ tự ưu tiên, các luật ranh giới mục 4, kể cả mục 4.5. Không thêm hay sửa luật nào.
- Căn cứ so sánh là kịch bản gốc trong `intake/` của từng feature, đúng như mục 3 của codebook.
- AI đề xuất nhãn và lý do cho từng ca. Thuỳ Anh duyệt **từng ca** (quy tắc 8) và ghi cột `duyet_boi`. Ca nào Thuỳ Anh không đồng ý thì ghi nhãn của Thuỳ Anh và lý do.
- Ghi lại cách duyệt thực tế khi commit nhãn: ai nhập cột `duyet_boi`, duyệt lúc nào, ca nào phải hỏi lại.
- Trong bước này không chạy UTQ-01 và không tính trùng từ giữa ca UT với bước `Then`.

## Bước 3: chạy luật (commit sau khi nhãn đã commit)

- Giữ nguyên `utq01/do_utq01.py`. Script mới `chay_luat.py` trong thư mục này lấy nguyên `STOP`, `words`, `then_steps` từ tệp đó (cách đã dùng cho 50 ca), áp lên kịch bản trong `intake/` của từng feature.
- Đây là bản viết lại của luật theo mô tả. Trên 415 ca, bản này bắt được đúng như bản của công cụ (102/107) nhưng báo nhầm ít hơn (29 so với 51).
- Ghi kết quả vào `ket_qua.md`, rồi vào cuối mục 6.1.6 và phần RQ4 bản arXiv, **dù tốt hay xấu**.

## Số sẽ báo

1. Phân bố nhãn của 109 ca, theo từng feature.
2. Bắt được x/y ca `khong_kiem_duoc` (y là số ca mang nhãn này), theo từng feature.
3. Số ca báo nhầm: bị báo nhưng nhãn khác `khong_kiem_duoc`.
4. Độ chính xác: số ca báo đúng / số ca bị báo.
5. Đặt cạnh số cũ trên 415 ca của hai feature này (64/64 và 38/38 ca, đều `khong_kiem_duoc`, luật bắt cả), chỉ để mô tả.

Nếu y < 5 thì chỉ báo số đếm x/y, không diễn giải tỷ lệ bắt được. Nếu không còn ca `khong_kiem_duoc` nào (y = 0) thì ghi rõ là công cụ đã sinh lại đặc tả khác kiểu cũ, và phép đo chỉ còn cho biết số báo nhầm.

## Giới hạn

- **Vẫn là hai feature đã dùng khi chọn luật**, và anh Hoàng ghi nhận ca mới khá giống ca cũ về câu chữ (chỉ là không trùng nguyên văn). Kết quả chỉ cho biết luật còn đúng trên đặc tả sinh lại của hai feature này, **không nói gì về feature khác**.
- Cả hai feature thuộc algorand-sdk, cùng một kiểu kịch bản (kiểm đường dẫn URL).
- AI đề xuất nhãn biết cách luật hoạt động, và biết ca cũ của hai feature này đều là `khong_kiem_duoc`. Để giảm thiên lệch: nhãn dựa vào câu hỏi của codebook (ca có kiểm đúng điều bước `Then` yêu cầu không), không dựa vào trùng từ; Thuỳ Anh duyệt từng ca.
- Một người gán nhãn, không đo đồng thuận trên 109 ca này.
- Dùng bản viết lại của luật, không phải mã của công cụ; số báo nhầm có thể khác bản của công cụ.

## Lịch

| Bước | Việc | Hạn |
|---|---|---|
| 1 | Kế hoạch và danh sách 109 ca, gửi anh Hoàng duyệt ở #50 | T7 19/12 |
| 2 | AI đề xuất nhãn, Thuỳ Anh duyệt từng ca, commit nhãn | sau khi anh Hoàng duyệt, trong CN 20/12 |
| 3 | Chạy luật, ghi `ket_qua.md`, 6.1.6 và RQ4 | T2 21/12, kịp Lưu dựng PDF trước 23:00 23/12 |

## Ghi chép bước 2 (20/12, viết khi commit nhãn, trước khi chạy luật)

- Anh Hoàng duyệt kế hoạch khi gộp #155 (20/12).
- AI đọc 109 ca và đề xuất nhãn, lý do (`nhan_109.csv`, cột `de_xuat_boi` = `ai`): cả 109 ca `khong_kiem_duoc`, kiểm lệch đối tượng. Kịch bản có 58 bước `Then` (30 + 28), bước nào cũng kiểm đường dẫn hoặc request; trong toàn văn input, steps, expected của 109 ca không có chữ `path`, `URL` hay `/v2`.
- 39 ca được đánh dấu gần ranh giới (cột `gan_ranh_gioi`): ca 36 (algod `TC-UT-0036`, có nói request giữ hash type) và cả 38 ca indexer (tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả). Không ca nào nêu đường dẫn, tên tham số hay chuỗi truy vấn.
- Thuỳ Anh duyệt trong một bảng tính (mỗi ca một dòng: test_id, expected, nhãn AI đề xuất, ô chọn "Đồng ý"/"Sửa"), tự chọn từng ô từ 19:16 đến 19:25 ngày 20/12. Kết quả: 109/109 "Đồng ý", không sửa ca nào, không ghi chú. Trước khi duyệt, Thuỳ Anh hỏi AI vì sao các ca đều không kiểm được, vì sao các nhãn khác không áp dụng (thứ tự ưu tiên, codebook mục 5), và hỏi riêng ca 36.
- Quyết định từng ô chép nguyên vào `duyet_bang_tinh.csv`. Cột `duyet_boi` của `nhan_109.csv` do AI nhập theo bảng tính đó, không phải Thuỳ Anh tự gõ vào tệp.
- Bảng duyệt đầy đủ: `bang_duyet.md`; bảng gọn: `bang_gon.md` (cùng sinh bởi `lam_bang_duyet.py`).
- Chưa chạy UTQ-01 và chưa tính trùng từ trên 109 ca này cho tới commit này.
