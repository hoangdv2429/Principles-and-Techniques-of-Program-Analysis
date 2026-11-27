# Kết quả ý kiến 1–2 (1 lượt, sơ bộ)

Số chép nguyên từ `ket_qua_y1.txt` (`tinh_y_kien_1.py`) và `ket_qua_y2.txt` (`tinh_y_kien_2.py`). Giao thức: `giao_thuc.md`, commit lúc 00:47, trước khi sinh test. 2 nhãn ý kiến 1 (`nhan_e2p.csv`) Hoàng duyệt 27/11; 7 nhãn lý do trượt B-norun (`nhan_bnorun.csv`) Hoàng duyệt 27/11; 2 nhãn lỗi nối / lỗi oracle của E2pctrl (`nhan_e2pctrl.csv`) Hoàng duyệt 27/11. Ý kiến 2 cập nhật 27/11 với đủ 45 instance.

```
Ý kiến 1 (E2 với prompt "kịch bản là chuẩn"), 30 instance, 1 lượt, sơ bộ
- Bắt được lỗi cài: cũ 26/30 → mới 28/30  (McNemar p = 0,625)
- Chép lỗi: cũ 0/30 → mới 0/30 (ca trượt duy nhất, atomic_transaction_composer:175, nhãn "lý do khác", Hoàng duyệt)
- Báo động giả trên code đúng: cũ 0/30 → mới 2/30  (trong đó lỗi oracle: cũ 0 → mới 1, atomic_transaction_composer:175; lỗi nối 1, v2algodclient_paths:94; Hoàng duyệt)
- Ca bỏ sót có dấu hiệu bị chỉnh (đã duyệt): 1/30 (feetest:7, Hoàng duyệt)
- Nhãn đọc: chưa thấy khác

Ý kiến 2 (ô "thấy code, không chạy test"), 45 instance python-docx, 1 lượt, sơ bộ
- Phiên chạy test thành công: 0 (phải = 0)
- Pass@1: A 84,4%  ·  B-norun 84,4%  ·  B 94,4%   (B-norun − A: 0,0 [0,0; 0,0]; B − B-norun: 10,0 [3,3; 17,8])
- KC@1:   A 46,7%  ·  B-norun 40,0%  ·  B 55,6%   (B-norun − A: −6,7 [−14,4; 0,0]; B − B-norun: 15,6 [6,7; 25,6])
- Nhãn đọc: chạy được test
- Ghi chú bất thường: 13/45 instance sinh sau, tối 27/11 (hạn mức hết lúc 01:20 ngày 26/11); Hoàng cho sinh nốt
```

## Cần đọc kèm

- **Ý kiến 1, so với E2 cũ lẫn khác biệt máy.** E2 cũ sinh trên máy khác (thành viên "zeki"); E2p sinh trên máy chính. E2pctrl và E2ctrl cũ cùng máy.
- **Ý kiến 2 sinh làm hai đợt.** 32 instance sinh đêm 25–26/11. 13 instance còn lại sinh tối 27/11, sau khi Hoàng cho sinh nốt (13 phiên, tổng 124/130). Cả hai đợt dùng cùng driver, model và cấu hình. Lần chấm thứ hai chấm lại cả 45 (run-id `Bnorun-python-docx-45`, vì harness không cho chấm lại run-id cũ khi file prediction đã đổi). 32 instance cũ ra đúng như lần chấm đầu (`passed`, `kill_complete`, `outcome`).
- **KTC [0,0; 0,0] không phải lỗi tính.** Trên cả 45 instance, Pass của B-norun trùng A ở từng instance. Trong E1, A không có instance nào đạt đúng 1/2 lượt. 7 instance A trượt cả hai lượt thì B-norun cũng trượt, và cả 7 đều do gán `context.table` (`nhan_bnorun.csv`, AI đề xuất, Hoàng duyệt 27/11).
- **KC@1 B-norun − A:** cận trên KTC là 0,0, nên chưa nói được B-norun thấp hơn A.

## Quan sát chi tiết (làm sau khi xem số; chỉ báo là thăm dò)

- **Ý kiến 1:** 4 ca test E2 cũ bị chỉnh theo lỗi (WS1 `phan-tich-ca`). Với prompt mới, 3 ca bắt được lỗi: `program_sanity_check:3`, `transactions:45`, `run-access-inner-content:23`. Ca `feetest:7` vẫn né `extraPages(0)` y như cũ.
- **Ý kiến 1:** ca E2p mất so với E2 cũ (`atomic_transaction_composer:175`) trượt vì assert thông báo lỗi đúng từng chữ theo kịch bản. E2pctrl trượt y hệt, nên không liên quan lỗi cài. Có thể prompt mới làm test bám câu chữ kịch bản hơn. Kiểm 28/11 (sau khi xem số, thăm dò):
  - Kịch bản ghi `If there is an error it is "zero group size error"`. Đây là tên loại lỗi, không phải thông báo thật của code (`should not build transaction group with 0 transaction in composer`).
  - E2 cũ và E2ctrl cũ: kiểm tham số bằng `"zero group size error"` rồi assert `hasMessage` bằng thông báo thật của code, nên đạt.
  - E2p và E2pctrl: assert `hasMessage(expectedError)`, tức coi tên loại lỗi trong kịch bản là thông báo đúng từng chữ, nên trượt trên cả code đúng lẫn code có lỗi.
  - Quét cả 30 instance ở 4 nhánh (E2, E2ctrl, E2p, E2pctrl): chỉ instance này có assert thông báo lỗi đúng từng chữ (`hasMessage` hoặc tương đương), ở cả 4 nhánh; assert thông báo lỗi dạng "chứa" có ở 3 instance, như nhau ở 4 nhánh. Mẫu chỉ có 1 cơ hội để thấy hiệu ứng này, nên không kết luận được prompt mới làm test bám câu chữ hơn nói chung. Chỉ nói được: ở ca duy nhất có cơ hội, prompt mới làm test chép câu chữ kịch bản thay vì đối chiếu với code.
- **Ý kiến 2:** khi không chạy được test, Pass của B-norun về đúng mức A ở từng instance. Trên 32 instance đầu, KC@1 của B-norun thấp hơn A (−10,9 điểm). Đủ 45 instance thì còn −6,7 điểm và KTC chạm 0. 1 lượt, sơ bộ.
