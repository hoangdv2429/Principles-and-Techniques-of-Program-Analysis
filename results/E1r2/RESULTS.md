# Kết quả E1r2: A (target-hidden) so với B (không giấu code)

180 cặp instance; cụm = file feature; bootstrap 10000 lần, seed 20261118, phân tầng theo project. McNemar là kiểm định nhị thức chính xác trên cặp lệch, hai phía.


## Gộp (n = 180, 80 file feature)

| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) | Chỉ A | Chỉ B | McNemar p |
|---|---|---|---|---|---|---|---|
| Pass@1 | 159/180 (88.3%) | 171/180 (95.0%) | +6.7% | [+2.7%, +11.4%] | 0 | 12 | <0.001 |
| KillComplete@1 | 90/180 (50.0%) | 99/180 (55.0%) | +5.0% | [+1.0%, +9.6%] | 5 | 14 | 0.064 |
| KillComplete strict | 90/180 (50.0%) | 99/180 (55.0%) | +5.0% | [+1.0%, +9.6%] | 5 | 14 | 0.064 |
| KillComplete 95% | 124/180 (68.9%) | 132/180 (73.3%) | +4.4% | [+0.0%, +9.1%] | 6 | 14 | 0.115 |
| Mutant recall (lỗi = 0) | 0.827 | 0.891 | +0.064 | [+0.024, +0.110] | – | – | – |
| Coverage J (lỗi = 0) | 0.783 | 0.835 | +0.052 | [+0.014, +0.096] | – | – | – |
| API F1 (lỗi = 0) | 0.740 | 0.790 | +0.050 | [+0.013, +0.094] | – | – | – |

## algorand-sdk (n = 57, 13 file feature)

| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) | Chỉ A | Chỉ B | McNemar p |
|---|---|---|---|---|---|---|---|
| Pass@1 | 53/57 (93.0%) | 57/57 (100.0%) | +7.0% | [+0.0%, +14.3%] | 0 | 4 | 0.125 |
| KillComplete@1 | 29/57 (50.9%) | 31/57 (54.4%) | +3.5% | [+0.0%, +11.5%] | 2 | 4 | 0.688 |
| KillComplete strict | 29/57 (50.9%) | 31/57 (54.4%) | +3.5% | [+0.0%, +11.8%] | 2 | 4 | 0.688 |
| KillComplete 95% | 38/57 (66.7%) | 39/57 (68.4%) | +1.8% | [-4.3%, +8.2%] | 3 | 4 | 1.000 |
| Mutant recall (lỗi = 0) | 0.873 | 0.939 | +0.065 | [+0.002, +0.130] | – | – | – |
| Coverage J (lỗi = 0) | 0.869 | 0.921 | +0.052 | [+0.003, +0.101] | – | – | – |
| API F1 (lỗi = 0) | 0.746 | 0.814 | +0.068 | [+0.014, +0.127] | – | – | – |

## python-docx (n = 123, 67 file feature)

| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) | Chỉ A | Chỉ B | McNemar p |
|---|---|---|---|---|---|---|---|
| Pass@1 | 106/123 (86.2%) | 114/123 (92.7%) | +6.5% | [+1.6%, +12.7%] | 0 | 8 | 0.008 |
| KillComplete@1 | 61/123 (49.6%) | 68/123 (55.3%) | +5.7% | [+0.0%, +11.6%] | 3 | 10 | 0.092 |
| KillComplete strict | 61/123 (49.6%) | 68/123 (55.3%) | +5.7% | [+0.8%, +11.3%] | 3 | 10 | 0.092 |
| KillComplete 95% | 86/123 (69.9%) | 93/123 (75.6%) | +5.7% | [+0.0%, +11.8%] | 3 | 10 | 0.092 |
| Mutant recall (lỗi = 0) | 0.806 | 0.869 | +0.063 | [+0.014, +0.126] | – | – | – |
| Coverage J (lỗi = 0) | 0.744 | 0.795 | +0.051 | [+0.001, +0.111] | – | – | – |
| API F1 (lỗi = 0) | 0.738 | 0.780 | +0.042 | [-0.007, +0.099] | – | – | – |

## RQ1: thang kết quả theo nhánh

| Project | Nhánh | pass | assertion_failure | khác |
|---|---|---|---|---|
| Gộp | A | 159 | 21 | 0 |
| Gộp | B | 171 | 9 | 0 |
| algorand-sdk | A | 53 | 4 | 0 |
| algorand-sdk | B | 57 | 0 | 0 |
| python-docx | A | 106 | 17 | 0 |
| python-docx | B | 114 | 9 | 0 |

## Chuyển trạng thái trong cặp (A → B)

| A \ B | fail | pass, chưa KC | KC |
|---|---|---|---|
| fail | 9 | 4 | 8 |
| pass, chưa KC | 0 | 63 | 6 |
| KC | 0 | 5 | 85 |

## RQ3: trong các test đã chạy qua, coverage có dự báo KillComplete không

KillComplete chỉ có thể đạt khi test pass, nên Pass là điều kiện cần. Bảng dưới xét riêng các instance pass. AUC = xác suất một instance KC có chỉ số cao hơn một instance không KC (0,5 = không dự báo được).

| Nhóm | n pass | P(KC \| pass) | AUC coverage J | AUC API F1 |
|---|---|---|---|---|
| Gộp / A | 159 | 56.6% | 0.87 | 0.86 |
| Gộp / B | 171 | 57.9% | 0.91 | 0.87 |
| Gộp / A+B | 330 | 57.3% | 0.89 | 0.86 |
| algorand-sdk / A | 53 | 54.7% | 0.73 | 0.88 |
| algorand-sdk / B | 57 | 54.4% | 0.79 | 0.87 |
| algorand-sdk / A+B | 110 | 54.5% | 0.76 | 0.87 |
| python-docx / A | 106 | 57.5% | 0.90 | 0.85 |
| python-docx / B | 114 | 59.6% | 0.94 | 0.87 |
| python-docx / A+B | 220 | 58.6% | 0.92 | 0.86 |
