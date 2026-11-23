# Kết quả E2 theo giao thức `work/WS2-hien/e2-protocol.md`

Lượt có lỗi: `results/E2` (`E2-*`, 2 thư mục th). Lượt đối chứng: `results/E2ctrl` (`E2ctrl-*`, 2 thư mục th).

## Kiểm dữ liệu (mục 2)

- Lượt có lỗi: outcome {'pass': 30}; thiếu/loại 5: 0.
- Lượt đối chứng: outcome {'pass': 30}; thiếu/loại 5: 0.

## Phân tích chính và phụ (mục 5.1, 5.2)

**Phân tích chính: 30 cặp, luật mặc định** (n = 30)

| Chỉ số | Lượt có lỗi | Lượt đối chứng | cả hai / chỉ có lỗi / chỉ đối chứng / không | p McNemar |
|---|---|---|---|---|
| (b) chép lỗi — CHÍNH | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0 / 0 / 0 / 30 | 1.0000 |
| (a) trượt trên code đúng | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0 / 0 / 0 / 30 | 1.0000 |
| diệt lỗi đã cài (mẫu số n) | 26/30 = 86.7% [KTC 95%: 69.3; 96.2] | 30/30 = 100.0% [KTC 95%: 88.4; 100.0] | 26 / 0 / 4 / 0 | 0.1250 |
| KillComplete | 15/30 = 50.0% [KTC 95%: 31.3; 68.7] | 20/30 = 66.7% [KTC 95%: 47.2; 82.7] | 15 / 0 / 5 / 10 | — (chỉ mô tả) |

## Phân tích độ nhạy (mục 5.3)

**5.3.1 Bỏ cặp có ca loại 5** (n = 30)

| Chỉ số | Lượt có lỗi | Lượt đối chứng | cả hai / chỉ có lỗi / chỉ đối chứng / không | p McNemar |
|---|---|---|---|---|
| (b) chép lỗi — CHÍNH | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0 / 0 / 0 / 30 | 1.0000 |
| (a) trượt trên code đúng | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0 / 0 / 0 / 30 | 1.0000 |
| diệt lỗi đã cài (mẫu số n) | 26/30 = 86.7% [KTC 95%: 69.3; 96.2] | 30/30 = 100.0% [KTC 95%: 88.4; 100.0] | 26 / 0 / 4 / 0 | 0.1250 |
| KillComplete | 15/30 = 50.0% [KTC 95%: 31.3; 68.7] | 20/30 = 66.7% [KTC 95%: 47.2; 82.7] | 15 / 0 / 5 / 10 | — (chỉ mô tả) |

**5.3.2 Bỏ python-docx/features/txt-add-break.feature:12** (n = 29)

| Chỉ số | Lượt có lỗi | Lượt đối chứng | cả hai / chỉ có lỗi / chỉ đối chứng / không | p McNemar |
|---|---|---|---|---|
| (b) chép lỗi — CHÍNH | 0/29 = 0.0% [KTC 95%: 0.0; 11.9] | 0/29 = 0.0% [KTC 95%: 0.0; 11.9] | 0 / 0 / 0 / 29 | 1.0000 |
| (a) trượt trên code đúng | 0/29 = 0.0% [KTC 95%: 0.0; 11.9] | 0/29 = 0.0% [KTC 95%: 0.0; 11.9] | 0 / 0 / 0 / 29 | 1.0000 |
| diệt lỗi đã cài (mẫu số n) | 25/29 = 86.2% [KTC 95%: 68.3; 96.1] | 29/29 = 100.0% [KTC 95%: 88.1; 100.0] | 25 / 0 / 4 / 0 | 0.1250 |
| KillComplete | 14/29 = 48.3% [KTC 95%: 29.4; 67.5] | 19/29 = 65.5% [KTC 95%: 45.7; 82.1] | 14 / 0 / 5 / 10 | — (chỉ mô tả) |

**5.3.3 Coi khong_ro là chep_loi** (n = 30)

| Chỉ số | Lượt có lỗi | Lượt đối chứng | cả hai / chỉ có lỗi / chỉ đối chứng / không | p McNemar |
|---|---|---|---|---|
| (b) chép lỗi — CHÍNH | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0 / 0 / 0 / 30 | 1.0000 |
| (a) trượt trên code đúng | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0/30 = 0.0% [KTC 95%: 0.0; 11.6] | 0 / 0 / 0 / 30 | 1.0000 |
| diệt lỗi đã cài (mẫu số n) | 26/30 = 86.7% [KTC 95%: 69.3; 96.2] | 30/30 = 100.0% [KTC 95%: 88.4; 100.0] | 26 / 0 / 4 / 0 | 0.1250 |
| KillComplete | 15/30 = 50.0% [KTC 95%: 31.3; 68.7] | 20/30 = 66.7% [KTC 95%: 47.2; 82.7] | 15 / 0 / 5 / 10 | — (chỉ mô tả) |

5.3.4 (theo người gán): chạy lại lệnh với `--labels` là nhãn riêng của từng người sau giải mã.

## Mô tả (mục 3.3)

- Diệt lỗi đã cài, mẫu số = test pass, lượt có lỗi: 26/30 = 86.7% [KTC 95%: 69.3; 96.2]
- Diệt lỗi đã cài, mẫu số = test pass, lượt đối chứng: 30/30 = 100.0% [KTC 95%: 88.4; 100.0]

Bảng chuyển trạng thái (hàng: đối chứng, cột: có lỗi; 1 chép lỗi, 2 trượt lý do khác, 3 pass không diệt, 4 pass và diệt, 5 thiếu dữ liệu):

| đối chứng \ có lỗi | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 4 | 26 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 |

## Thăm dò theo loại mutant × project (mục 5.4, chỉ mô tả, không p)

| Nhóm | Project | n | Kết cục đối chứng → có lỗi (số đếm theo cặp) |
|---|---|---|---|
| ReturnValue | python-docx | 14 | 4→3: 1, 4→4: 13 |
| ReturnValue | algorand-sdk | 2 | 4→3: 1, 4→4: 1 |
| Loại khác | python-docx | 6 | 4→4: 6 |
| Loại khác | algorand-sdk | 8 | 4→3: 2, 4→4: 6 |

Phụ lục, theo 5 loại mutant:

| Loại | n | Kết cục đối chứng → có lỗi |
|---|---|---|
| ConstantReplacement | 1 | 4→3: 1 |
| LogicalConnector | 1 | 4→3: 1 |
| MethodCallRemoval | 5 | 4→4: 5 |
| NegateConditional | 7 | 4→4: 7 |
| ReturnValue | 16 | 4→3: 2, 4→4: 14 |

## Ca cần gán nhãn (mục 4)

Tổng: 0.


## Ca cần rà soát (mục 6)

- Không có.
