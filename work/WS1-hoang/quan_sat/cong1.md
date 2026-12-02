# Cổng 1 (đặc tả): bỏ ca UT `khong_kiem_duoc`

Sinh bởi `cong1.py`. Quan sát sau khi xem số; không sinh lại vì task sau cổng trùng task A. A, A+ mỗi bên 2 lượt, trung bình theo instance.

- Instance bị cổng chặn toàn bộ đặc tả UT: 7/45 (nhãn chưa được Thuỳ Anh duyệt trong số này: 2 ca).

| Phạm vi | Pass A | Pass A+ | Pass A+ sau cổng 1 | KC A | KC A+ | KC A+ sau cổng 1 |
|---|---|---|---|---|---|---|
| 7 instance bị chặn | 85.7% | 57.1% | 85.7% | 71.4% | 42.9% | 71.4% |
| Cả 45 instance A+ | 81.1% | 78.9% | 83.3% | 46.7% | 46.7% | 51.1% |

Đọc: ở các instance bị chặn, cổng đưa A+ về đúng mức A (tránh thiệt hại do đặc tả kiểm sai đối tượng, không thêm thông tin). Trên cả 45 instance, A+ sau cổng nhỉnh hơn A; phần nhỉnh đó đến từ các instance không bị chặn, n nhỏ, không kiểm định. Nhóm bị chặn được chọn sau khi đã thấy A+ kém ở đó, nên con số là ước lượng lạc quan.
