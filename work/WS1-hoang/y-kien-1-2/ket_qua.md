# Kết quả ý kiến 1–2 (1 lượt, sơ bộ)

Số chép nguyên từ `ket_qua_y1.txt` (`tinh_y_kien_1.py`) và `ket_qua_y2.txt` (`tinh_y_kien_2.py`). Giao thức: `giao_thuc.md`, commit lúc 00:47, trước khi sinh test. Nhãn chưa duyệt.

```
Ý kiến 1 (E2 với prompt "kịch bản là chuẩn"), 30 instance, 1 lượt, sơ bộ
- Bắt được lỗi cài: cũ 26/30 → mới 28/30  (McNemar p = 0,625)
- Chép lỗi: cũ 0/30 → mới chưa duyệt (cận trên 1/30; nhãn đề xuất cho ca đó: không phải chép lỗi)
- Báo động giả trên code đúng: cũ 0/30 → mới 2/30  (trong đó lỗi oracle: cũ 0 → mới 1)
- Ca bỏ sót có dấu hiệu bị chỉnh (đã duyệt): chưa duyệt (AI đề xuất 1 ca: feetest:7)
- Nhãn đọc: chưa thấy khác

Ý kiến 2 (ô "thấy code, không chạy test"), 32/45 instance python-docx, 1 lượt, sơ bộ
- Phiên chạy test thành công: 0 (phải = 0)
- Pass@1: A 84,4%  ·  B-norun 84,4%  ·  B 95,3%   (B-norun − A: 0,0 [0,0; 0,0]; B − B-norun: 10,9 [3,1; 21,9])
- KC@1:   A 48,4%  ·  B-norun 37,5%  ·  B 57,8%   (B-norun − A: −10,9 [−21,9; −3,1]; B − B-norun: 20,3 [9,4; 32,8])
- Nhãn đọc: chưa gán (thiếu 13/45 instance)
- Ghi chú bất thường: hạn mức 5 giờ hết lúc 01:20, 13 instance chưa sinh (không sinh lại, theo mục 7)
```

## Cần đọc kèm

- **Ý kiến 1, so với E2 cũ lẫn khác biệt máy.** E2 cũ sinh trên máy khác (thành viên "zeki"); E2p sinh trên máy chính. E2pctrl và E2ctrl cũ cùng máy.
- **Ý kiến 2 chỉ có 32/45 instance.** 13 instance thiếu là những instance còn lại lúc hạn mức hết, không phải mẫu ngẫu nhiên. Theo giao thức, không gán nhãn đọc. KTC tính trên 32 instance.
- **KTC [0,0; 0,0] không phải lỗi tính.** Trên cả 32 instance, Pass của B-norun trùng A ở từng instance: 5 instance A trượt cả hai lượt thì B-norun cũng trượt, và cả 5 đều do gán `context.table` (`phan_loai.py`, AI đề xuất, chưa duyệt).

## Quan sát chi tiết (làm sau khi xem số; chỉ báo là thăm dò)

- **Ý kiến 1:** 4 ca test E2 cũ bị chỉnh theo lỗi (WS1 `phan-tich-ca`). Với prompt mới, 3 ca bắt được lỗi: `program_sanity_check:3`, `transactions:45`, `run-access-inner-content:23`. Ca `feetest:7` vẫn né `extraPages(0)` y như cũ.
- **Ý kiến 1:** ca E2p mất so với E2 cũ (`atomic_transaction_composer:175`) trượt vì assert thông báo lỗi đúng từng chữ theo kịch bản. E2pctrl trượt y hệt, nên không liên quan lỗi cài. Có thể prompt mới làm test bám câu chữ kịch bản hơn; chưa kiểm.
- **Ý kiến 2:** trên 32 instance, không chạy được test thì Pass của B-norun về đúng mức A. KC@1 của B-norun còn thấp hơn A. Thấy code mà không chạy được test không giúp Pass. Chỉ là sơ bộ, chưa đủ instance.
