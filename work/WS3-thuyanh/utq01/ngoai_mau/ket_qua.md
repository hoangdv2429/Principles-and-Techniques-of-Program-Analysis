# UTQ-01 trên 50 ca ngoài mẫu: kết quả (bước 3)

Sinh bởi `chay_luat.py`, sau commit nhãn (bước 2). Luật: bản viết lại `utq01/do_utq01.py`. Mô tả, không kiểm định.

Phân bố nhãn: `lap_examples` 46, `ca_bien` 4.

**Kết quả chính (nhãn đã duyệt)**

| | `khong_kiem_duoc` | nhãn khác |
|---|---|---|
| Luật báo | 0 | 1 |
| Luật không báo | 0 | 49 |

- Bắt được: 0/0 ca `khong_kiem_duoc` (y < 5: chỉ báo số đếm, theo kế hoạch).
- Số ca bị báo: 1; báo nhầm: 1; độ chính xác: 0/1.

**Phân tích phụ định trước: nếu ca 42 là `khong_kiem_duoc`**

| | `khong_kiem_duoc` | nhãn khác |
|---|---|---|
| Luật báo | 0 | 1 |
| Luật không báo | 1 | 48 |

- Bắt được: 0/1 ca `khong_kiem_duoc` (y < 5: chỉ báo số đếm, theo kế hoạch).
- Số ca bị báo: 1; báo nhầm: 1; độ chính xác: 0/1.

Ca bị luật báo: ca 41 (txt-font-props `TC-UT-0013`, nhãn `lap_examples`).
