# E1 lặp lại: 2 lượt (E1, E1r2), 180 cặp instance

Cùng đầu vào, cùng model và cấu hình; chỉ khác lần gọi model. Cụm = file feature; bootstrap 10000 lần, seed 20261118.


## Độ ổn định giữa hai lượt (từng instance)

| Nhánh | Chỉ số | Lượt 1 | Lượt 2 | Trùng | Kappa | Chỉ lượt 1 | Chỉ lượt 2 | McNemar p |
|---|---|---|---|---|---|---|---|---|
| A | Pass@1 | 158 | 159 | 173/180 (96%) | 0.82 | 3 | 4 | 1.000 |
| A | KillComplete@1 | 86 | 90 | 168/180 (93%) | 0.87 | 4 | 8 | 0.388 |
| B | Pass@1 | 173 | 171 | 170/180 (94%) | 0.35 | 6 | 4 | 0.754 |
| B | KillComplete@1 | 94 | 99 | 161/180 (89%) | 0.79 | 7 | 12 | 0.359 |

**Chiều chênh KC (B so với A) của từng instance qua các lượt:** luôn bằng nhau 149, đổi chiều giữa các lượt 25, luôn B > A 5, luôn A > B 1.


## Hiệu ứng B − A gộp 2 lượt (trung bình theo instance)


### Gộp (n = 180, 80 file feature)

| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) |
|---|---|---|---|---|
| Pass@1 | 88.1% | 95.6% | +7.5% | [+3.5%, +12.3%] |
| KillComplete@1 | 48.9% | 53.6% | +4.7% | [+0.6%, +9.0%] |
| KillComplete strict | 48.9% | 53.6% | +4.7% | [+0.8%, +9.0%] |
| KillComplete 95% | 69.2% | 74.2% | +5.0% | [+0.5%, +9.9%] |
| Mutant recall (lỗi = 0) | 0.819 | 0.899 | +0.081 | [+0.040, +0.127] |
| Coverage J (lỗi = 0) | 0.777 | 0.843 | +0.066 | [+0.026, +0.110] |
| API F1 (lỗi = 0) | 0.739 | 0.795 | +0.057 | [+0.017, +0.101] |

### algorand-sdk (n = 57, 13 file feature)

| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) |
|---|---|---|---|---|
| Pass@1 | 93.0% | 100.0% | +7.0% | [+0.0%, +15.6%] |
| KillComplete@1 | 47.4% | 50.9% | +3.5% | [-5.2%, +12.5%] |
| KillComplete strict | 47.4% | 50.9% | +3.5% | [-5.3%, +12.7%] |
| KillComplete 95% | 66.7% | 67.5% | +0.9% | [-7.4%, +9.6%] |
| Mutant recall (lỗi = 0) | 0.872 | 0.938 | +0.065 | [+0.000, +0.150] |
| Coverage J (lỗi = 0) | 0.869 | 0.918 | +0.049 | [-0.005, +0.128] |
| API F1 (lỗi = 0) | 0.753 | 0.812 | +0.059 | [-0.001, +0.144] |

### python-docx (n = 123, 67 file feature)

| Chỉ số | A | B | B − A | 95% CI (cluster bootstrap) |
|---|---|---|---|---|
| Pass@1 | 85.8% | 93.5% | +7.7% | [+2.8%, +13.6%] |
| KillComplete@1 | 49.6% | 54.9% | +5.3% | [+0.9%, +10.1%] |
| KillComplete strict | 49.6% | 54.9% | +5.3% | [+1.2%, +10.2%] |
| KillComplete 95% | 70.3% | 77.2% | +6.9% | [+1.2%, +13.2%] |
| Mutant recall (lỗi = 0) | 0.794 | 0.881 | +0.088 | [+0.039, +0.145] |
| Coverage J (lỗi = 0) | 0.734 | 0.808 | +0.074 | [+0.027, +0.127] |
| API F1 (lỗi = 0) | 0.732 | 0.788 | +0.056 | [+0.010, +0.108] |
