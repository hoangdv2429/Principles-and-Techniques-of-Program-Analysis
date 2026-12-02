# Đồng thuận mã hoá ca UT (Việc 3)

Sinh bởi `agreement.py`. Nhãn của Thuỳ Anh: `ut_codes.csv` (dòng đã duyệt). Nhãn của Hiền: `work/WS2-hien/ut_recode.csv`, mã hoá tay, độc lập.

## Pilot (Aplus)

- Số ca: 10
- Tỷ lệ trùng: 90.0% (9/10)
- Đồng thuận do ngẫu nhiên (pe): 0.500
- Cohen's kappa: 0.800

Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: Hiền):

| | lap_examples | ca_bien | ca_loi | mau_thuan | khong_kiem_duoc |
|---|---|---|---|---|---|
| lap_examples | 5 | 0 | 0 | 0 | 1 |
| ca_bien | 0 | 0 | 0 | 0 | 0 |
| ca_loi | 0 | 0 | 0 | 0 | 0 |
| mau_thuan | 0 | 0 | 0 | 0 | 0 |
| khong_kiem_duoc | 0 | 0 | 0 | 0 | 4 |

Các ca lệch (1):

| thi_nghiem | feature | test_id | Thuỳ Anh | Hiền | Lý do của Thuỳ Anh |
|---|---|---|---|---|---|
| Aplus | txt-parfmt-props | TC-UT-0002 | lap_examples | khong_kiem_duoc | Gộp các dòng Examples của scenario Get tab stops (dòng 11); mọi đầu vào và kỳ vọng đều có sẵn, không thêm giá trị mới. |

## A+ mẫu vừa (Aplus2)

Hiền chưa mã hoá phần này.
