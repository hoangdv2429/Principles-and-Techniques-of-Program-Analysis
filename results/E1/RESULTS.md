# Kết quả E1: A (target-hidden) so với B (không giấu code)

180 cặp instance; cụm = file feature; bootstrap 10000 lần, seed 20261118, phân tầng theo project. McNemar là kiểm định nhị thức chính xác trên cặp lệch, hai phía.


## Tóm tắt (19/11/2026)

- **Pass@1 tăng rõ khi cho xem code:** A 87,8% → B 96,1% (+8,3 điểm, CI [+3,5; +13,9], McNemar p < 0,001). 15 cặp chỉ B pass, 0 cặp chỉ A pass.
- **Tất cả lỗi của cả hai nhánh đều là `assertion_failure`** (A 22, B 7), không có lỗi biên dịch, binding hay thực thi. Nghĩa là model viết được test chạy được, nhưng ở nhánh A thì đoán sai oracle nhiều gấp 3 lần (RQ2: tỷ lệ oracle sai).
- **KillComplete@1 tăng ít và chưa có ý nghĩa thống kê:** 47,8% → 52,2% (+4,4 điểm, CI [−1,1; +10,9], p = 0,096). Mutant recall và coverage tăng có ý nghĩa (+0,10 và +0,08) nhưng chủ yếu do tính 0 cho instance fail.
- **Phần tăng KC đến hoàn toàn từ việc pass thêm:** trong các test đã pass, P(KC | pass) gần như bằng nhau (A 54,4%, B 54,3%). Xem code giúp test đúng oracle hơn, chưa thấy giúp test mạnh hơn.
- **RQ3:** trong các test đã pass, coverage J dự báo KC khá tốt (AUC 0,87; python-docx 0,90, algorand-sdk 0,75). Pass một mình không đủ: chỉ khoảng 54% test pass đạt KC.
- **Giới hạn:** mới 1 lần chạy mỗi nhánh (chưa có lượt lặp), một model (gpt-6.1-sol qua Codex + ChatGPT Plus), 2 project. algorand-sdk chỉ 13 file feature nên CI rộng. Dòng "A+B" ở bảng RQ3 gộp cả hai thành viên của cặp nên chỉ mang tính mô tả.

## Gộp (n = 180, 80 file feature)

| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) | Chỉ A | Chỉ B | McNemar p |
|---|---|---|---|---|---|---|---|
| Pass@1 | 158/180 (87.8%) | 173/180 (96.1%) | +8.3% | [+3.5%, +13.9%] | 0 | 15 | <0.001 |
| KillComplete@1 | 86/180 (47.8%) | 94/180 (52.2%) | +4.4% | [-1.1%, +10.9%] | 5 | 13 | 0.096 |
| KillComplete strict | 86/180 (47.8%) | 94/180 (52.2%) | +4.4% | [-1.1%, +10.7%] | 5 | 13 | 0.096 |
| KillComplete 95% | 125/180 (69.4%) | 135/180 (75.0%) | +5.6% | [-1.1%, +12.6%] | 9 | 19 | 0.087 |
| Mutant recall (lỗi = 0) | 0.810 | 0.907 | +0.097 | [+0.046, +0.153] | – | – | – |
| Coverage J (lỗi = 0) | 0.771 | 0.851 | +0.080 | [+0.032, +0.138] | – | – | – |
| API F1 (lỗi = 0) | 0.737 | 0.801 | +0.063 | [+0.017, +0.118] | – | – | – |

## algorand-sdk (n = 57, 13 file feature)

| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) | Chỉ A | Chỉ B | McNemar p |
|---|---|---|---|---|---|---|---|
| Pass@1 | 53/57 (93.0%) | 57/57 (100.0%) | +7.0% | [+0.0%, +17.2%] | 0 | 4 | 0.125 |
| KillComplete@1 | 25/57 (43.9%) | 27/57 (47.4%) | +3.5% | [-11.5%, +20.0%] | 4 | 6 | 0.754 |
| KillComplete strict | 25/57 (43.9%) | 27/57 (47.4%) | +3.5% | [-11.1%, +19.6%] | 4 | 6 | 0.754 |
| KillComplete 95% | 38/57 (66.7%) | 38/57 (66.7%) | +0.0% | [-15.0%, +16.4%] | 6 | 6 | 1.000 |
| Mutant recall (lỗi = 0) | 0.871 | 0.937 | +0.065 | [-0.003, +0.176] | – | – | – |
| Coverage J (lỗi = 0) | 0.870 | 0.915 | +0.046 | [-0.027, +0.164] | – | – | – |
| API F1 (lỗi = 0) | 0.761 | 0.810 | +0.050 | [-0.027, +0.161] | – | – | – |

## python-docx (n = 123, 67 file feature)

| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) | Chỉ A | Chỉ B | McNemar p |
|---|---|---|---|---|---|---|---|
| Pass@1 | 105/123 (85.4%) | 116/123 (94.3%) | +8.9% | [+3.3%, +15.5%] | 0 | 11 | <0.001 |
| KillComplete@1 | 61/123 (49.6%) | 67/123 (54.5%) | +4.9% | [+0.8%, +10.0%] | 1 | 7 | 0.070 |
| KillComplete strict | 61/123 (49.6%) | 67/123 (54.5%) | +4.9% | [+0.0%, +10.2%] | 1 | 7 | 0.070 |
| KillComplete 95% | 87/123 (70.7%) | 97/123 (78.9%) | +8.1% | [+1.5%, +15.6%] | 3 | 13 | 0.021 |
| Mutant recall (lỗi = 0) | 0.782 | 0.894 | +0.112 | [+0.052, +0.179] | – | – | – |
| Coverage J (lỗi = 0) | 0.725 | 0.822 | +0.097 | [+0.039, +0.161] | – | – | – |
| API F1 (lỗi = 0) | 0.727 | 0.796 | +0.069 | [+0.018, +0.128] | – | – | – |

## RQ1: thang kết quả theo nhánh

| Project | Nhánh | pass | assertion_failure | khác |
|---|---|---|---|---|
| Gộp | A | 158 | 22 | 0 |
| Gộp | B | 173 | 7 | 0 |
| algorand-sdk | A | 53 | 4 | 0 |
| algorand-sdk | B | 57 | 0 | 0 |
| python-docx | A | 105 | 18 | 0 |
| python-docx | B | 116 | 7 | 0 |

## Chuyển trạng thái trong cặp (A → B)

| A \ B | fail | pass, chưa KC | KC |
|---|---|---|---|
| fail | 7 | 7 | 8 |
| pass, chưa KC | 0 | 67 | 5 |
| KC | 0 | 5 | 81 |

## RQ3: trong các test đã chạy qua, coverage có dự báo KillComplete không

KillComplete chỉ có thể đạt khi test pass, nên Pass là điều kiện cần. Bảng dưới xét riêng các instance pass. AUC = xác suất một instance KC có chỉ số cao hơn một instance không KC (0,5 = không dự báo được).

| Nhóm | n pass | P(KC \| pass) | AUC coverage J | AUC API F1 |
|---|---|---|---|---|
| Gộp / A | 158 | 54.4% | 0.87 | 0.85 |
| Gộp / B | 173 | 54.3% | 0.88 | 0.84 |
| Gộp / A+B | 331 | 54.4% | 0.87 | 0.85 |
| algorand-sdk / A | 53 | 47.2% | 0.75 | 0.88 |
| algorand-sdk / B | 57 | 47.4% | 0.75 | 0.85 |
| algorand-sdk / A+B | 110 | 47.3% | 0.74 | 0.86 |
| python-docx / A | 105 | 58.1% | 0.89 | 0.83 |
| python-docx / B | 116 | 57.8% | 0.92 | 0.84 |
| python-docx / A+B | 221 | 57.9% | 0.90 | 0.84 |
