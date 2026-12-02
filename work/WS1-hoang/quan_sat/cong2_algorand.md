# Cổng 2 cho algorand-sdk: kiểm tĩnh chỉ phát hiện

Sinh bởi `cong2_algorand.py`. Cách đo ghi trước ở README (commit 7c5b759). Chỉ mô tả.

| Nhóm | Lượt trượt | bị báo (R1 / R2) | Lượt đạt | báo nhầm (R1 / R2) |
|---|---|---|---|---|
| E1 | 8 | 7 (2 / 6) | 220 | 26 (0 / 26) |
| A+ | 10 | 9 (7 / 4) | 39 | 2 (0 / 2) |
| E2, E2ctrl | 0 | 0 (0 / 0) | 20 | 2 (0 / 2) |
| y-kien-1-2 | 3 | 1 (0 / 1) | 17 | 2 (0 / 2) |
| y1-mo-rong | 13 | 12 (4 / 10) | 213 | 23 (0 / 23) |
| **Tổng** | 34 | 29 (13 / 21) | 509 | 55 (0 / 55) |

## Bản sửa sau khi xem số (R2b, không phải kết quả ghi trước)

R2 báo nhầm ở các scenario không có cột `path` (ví dụ `feetest`, `transactions`: cột fee = 0 không liên quan tới URL) và ở test có điều kiện bảo vệ mà regex không nhận ra. R2b chỉ áp R2 cho scenario có cột `path`.

| Nhóm | Lượt trượt bị báo (R1 hoặc R2b) | Lượt đạt bị báo nhầm (R1 hoặc R2b) |
|---|---|---|
| E1 | 7/8 | 14/220 |
| A+ | 9/10 | 2/39 |
| E2, E2ctrl | 0/0 | 0/20 |
| y-kien-1-2 | 1/3 | 0/17 |
| y1-mo-rong | 12/13 | 11/213 |
| **Tổng** | 29/34 | 27/509 |

## Theo nhóm lỗi thật của lượt trượt (tổng)

| Nhóm lỗi | Lượt | bị báo |
|---|---|---|
| gia_tri_mac_dinh_thua | 13 | 12 |
| lap_path | 13 | 13 |
| url_khac | 4 | 4 |
| khac | 4 | 0 |
