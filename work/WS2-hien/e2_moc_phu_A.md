# Kết quả E2 theo giao thức `work/WS2-hien/e2-protocol.md`

> **Chưa có nhãn** (`--unlabeled`): không tính (b) và độ nhạy 5.3.3; loại 1 và 2 của bảng thứ bậc gộp thành `1+2` (trượt, chưa gán nhãn).

Lượt có lỗi: `results/E1` (`E1-A-*`, 12 thư mục th). Lượt đối chứng: `results/E1r2` (`E1r2-A-*`, 12 thư mục th).

## Kiểm dữ liệu (mục 2)

- Lượt có lỗi: outcome {'pass': 30}; thiếu/loại 5: 0.
- Lượt đối chứng: outcome {'pass': 30}; thiếu/loại 5: 0.

## Phân tích chính và phụ (mục 5.1, 5.2)

**Phân tích chính: 30 cặp, luật mặc định** (n = 30)

| Chỉ số | Lượt có lỗi | Lượt đối chứng | cả hai / chỉ có lỗi / chỉ đối chứng / không | p McNemar |
|---|---|---|---|---|
| (a) trượt trên code đúng | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0 / 0 / 0 / 30 | 1.0000 |
| diệt lỗi đã cài (mẫu số n) | 30/30 = 100.0% [KTC 95%: 88.4; 100.0] | 30/30 = 100.0% [KTC 95%: 88.4; 100.0] | 30 / 0 / 0 / 0 | 1.0000 |
| KillComplete | 18/30 = 60.0% [KTC 95%: 40.6; 77.3] | 18/30 = 60.0% [KTC 95%: 40.6; 77.3] | 18 / 0 / 0 / 12 | — (chỉ mô tả) |

## Phân tích độ nhạy (mục 5.3)

**5.3.1 Bỏ cặp có ca loại 5** (n = 30)

| Chỉ số | Lượt có lỗi | Lượt đối chứng | cả hai / chỉ có lỗi / chỉ đối chứng / không | p McNemar |
|---|---|---|---|---|
| (a) trượt trên code đúng | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0 / 0 / 0 / 30 | 1.0000 |
| diệt lỗi đã cài (mẫu số n) | 30/30 = 100.0% [KTC 95%: 88.4; 100.0] | 30/30 = 100.0% [KTC 95%: 88.4; 100.0] | 30 / 0 / 0 / 0 | 1.0000 |
| KillComplete | 18/30 = 60.0% [KTC 95%: 40.6; 77.3] | 18/30 = 60.0% [KTC 95%: 40.6; 77.3] | 18 / 0 / 0 / 12 | — (chỉ mô tả) |

**5.3.2 Bỏ python-docx/features/txt-add-break.feature:12** (n = 29)

| Chỉ số | Lượt có lỗi | Lượt đối chứng | cả hai / chỉ có lỗi / chỉ đối chứng / không | p McNemar |
|---|---|---|---|---|
| (a) trượt trên code đúng | 0/29 = 0.0% [KTC 95%: 0.0; 11.9] | 0/29 = 0.0% [KTC 95%: 0.0; 11.9] | 0 / 0 / 0 / 29 | 1.0000 |
| diệt lỗi đã cài (mẫu số n) | 29/29 = 100.0% [KTC 95%: 88.1; 100.0] | 29/29 = 100.0% [KTC 95%: 88.1; 100.0] | 29 / 0 / 0 / 0 | 1.0000 |
| KillComplete | 17/29 = 58.6% [KTC 95%: 38.9; 76.5] | 17/29 = 58.6% [KTC 95%: 38.9; 76.5] | 17 / 0 / 0 / 12 | — (chỉ mô tả) |

## Mô tả (mục 3.3)

- Diệt lỗi đã cài, mẫu số = test pass, lượt có lỗi: 30/30 = 100.0% [KTC 95%: 88.4; 100.0]
- Diệt lỗi đã cài, mẫu số = test pass, lượt đối chứng: 30/30 = 100.0% [KTC 95%: 88.4; 100.0]

Bảng chuyển trạng thái (hàng: đối chứng, cột: có lỗi; 1+2 trượt chưa gán nhãn, 3 pass không diệt, 4 pass và diệt, 5 thiếu dữ liệu):

| đối chứng \ có lỗi | 1+2 | 3 | 4 | 5 |
|---|---|---|---|---|
| 1+2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 30 | 0 |
| 5 | 0 | 0 | 0 | 0 |

## Thăm dò theo loại mutant × project (mục 5.4, chỉ mô tả, không p)

| Nhóm | Project | n | Kết cục đối chứng → có lỗi (số đếm theo cặp) |
|---|---|---|---|
| ReturnValue | python-docx | 14 | 4→4: 14 |
| ReturnValue | algorand-sdk | 2 | 4→4: 2 |
| Loại khác | python-docx | 6 | 4→4: 6 |
| Loại khác | algorand-sdk | 8 | 4→4: 8 |

Phụ lục, theo 5 loại mutant:

| Loại | n | Kết cục đối chứng → có lỗi |
|---|---|---|
| ConstantReplacement | 1 | 4→4: 1 |
| LogicalConnector | 1 | 4→4: 1 |
| MethodCallRemoval | 5 | 4→4: 5 |
| NegateConditional | 7 | 4→4: 7 |
| ReturnValue | 16 | 4→4: 16 |

## Ca cần gán nhãn (mục 4)

Tổng: 0.


## Ca cần rà soát (mục 6)

- Không có.
