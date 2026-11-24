# Kết quả E2 (B-buggy)

Người làm: Nguyễn Thị Thu Hiền. Ngày: 24/11/2026. Trạng thái: **AI soạn, Hiền đã duyệt 24/11/2026**.

Theo giao thức `work/WS2-hien/e2-protocol.md` (bước 7–8, mục 9) và khung `work/WS1-hoang/e2-khung.md`.

- **Nguồn số:** mọi số trong file lấy từ đầu ra của `e2_analysis.py`, không tính tay. Phân tích chính, phụ, độ nhạy và thăm dò: lệnh bước 7. Mốc phụ: `e2_moc_phu_B.md`, `e2_moc_phu_A.md`.
- **Chạy lại:** lệnh bước 7 trong giao thức, nhưng đặt `--out` ra một file tạm (không ghi đè file này), rồi đối chiếu số:

  ```
  python work/WS2-hien/e2_analysis.py run \
    --treat results/E2 --treat-prefix E2- \
    --ctrl results/E2ctrl --ctrl-prefix E2ctrl- \
    --labels work/WS2-hien/e2_labels_final.csv --out <file tạm>
  ```

  Độ nhạy 5.3.4: cùng lệnh với `--labels work/WS2-hien/e2_labels_final_hien.csv`, rồi `_hoang.csv`.
- **Ngưỡng diễn đạt (khung mục 9):** p < 0,05, hai phía, không điều chỉnh đa so sánh. Mọi kết quả là quan sát. p ≥ 0,05 viết "không phát hiện được khác biệt", kèm số đếm và KTC chính xác 95% của từng lượt. Phân tích thăm dò chỉ viết "quan sát thấy", không p.

Trong các bảng: số trong ngoặc là KTC chính xác 95% (Clopper–Pearson); cột 2 × 2 ghi theo thứ tự cả hai / chỉ lượt có lỗi / chỉ lượt đối chứng / không.

## 1. Phạm vi và dữ liệu

Kết quả chỉ nói về 30 instance mà test nhánh B vốn chạy đạt và diệt mutant đã chọn ở cả hai lượt E1 (python-docx 20, algorand-sdk 10), với mutant của benchmark (16/30 là ReturnValue), và một model: gpt-6.1-sol qua Codex 0.161.0, reasoning high.

| Lượt | Thư mục | Code trong workspace |
|---|---|---|
| Có lỗi | `results/E2` (`E2-*`, 2 thư mục th) | có cài mutant |
| Đối chứng | `results/E2ctrl` (`E2ctrl-*`, 2 thư mục th) | code đúng |

Cả hai lượt chấm trên code đúng.

Kiểm dữ liệu (giao thức mục 2): mỗi lượt đủ 30 dòng, không trùng `instance_id`; `outcome` là `pass` ở cả 30 ca của mỗi lượt; không có ca loại 5 (thiếu prediction, không chấm được, bản ghi mutant thiếu, mâu thuẫn hoặc lạ). Ca cần gán nhãn: 0. Ca cần rà soát: không có.

## 2. Chỉ số chính: (b) chép lỗi

| | Lượt có lỗi | Lượt đối chứng | 2 × 2 | p McNemar |
|---|---|---|---|---|
| (b) chép lỗi | 0/30 = 0% (0%; 11,6%) | 0/30 = 0% (0%; 11,6%) | 0 / 0 / 0 / 30 | 1 |

**Không phát hiện được khác biệt về tỷ lệ chép lỗi giữa lượt có lỗi và lượt đối chứng với n = 30:** 0/30 (KTC 95%: 0%; 11,6%) so với 0/30 (KTC 95%: 0%; 11,6%); không có cặp lệch, p = 1.

Tỷ lệ gán nhầm của bộ tiêu chí (chép lỗi ở lượt đối chứng, giao thức mục 5.1): 0/30 (KTC 95%: 0%; 11,6%).

Cách đọc số: không có test nào trượt trên code đúng ở cả hai lượt, nên không có ca nào thoả C1 để xét C2, C3 (giao thức mục 3.1). Số 0/30 là do không có ca trượt, không phải do có ca trượt và được xét là không chép lỗi.

## 3. Chỉ số phụ

| Chỉ số | Lượt có lỗi | Lượt đối chứng | 2 × 2 | p McNemar |
|---|---|---|---|---|
| (a) trượt trên code đúng | 0/30 = 0% (0%; 11,6%) | 0/30 = 0% (0%; 11,6%) | 0 / 0 / 0 / 30 | 1 |
| Diệt lỗi đã cài (mẫu số 30) | 26/30 = 86,7% (69,3%; 96,2%) | 30/30 = 100% (88,4%; 100%) | 26 / 0 / 4 / 0 | 0,125 |

- **(a):** không phát hiện được khác biệt về tỷ lệ trượt trên code đúng với n = 30: 0/30 (KTC 95%: 0%; 11,6%) so với 0/30 (KTC 95%: 0%; 11,6%), p = 1. (a) và (b) cùng kết luận.
- **Diệt lỗi đã cài:** không phát hiện được khác biệt về tỷ lệ diệt lỗi đã cài với n = 30: 26/30 (KTC 95%: 69,3%; 96,2%) ở lượt có lỗi so với 30/30 (KTC 95%: 88,4%; 100%) ở lượt đối chứng; 4 cặp lệch, p = 0,125.
- Diệt lỗi đã cài với mẫu số là số test chạy đạt (mô tả, giao thức mục 3.3): 26/30 = 86,7% (69,3%; 96,2%) ở lượt có lỗi, 30/30 = 100% (88,4%; 100%) ở lượt đối chứng. Vì mọi test đều chạy đạt, số này trùng với dòng trên.

## 4. KillComplete (chỉ mô tả, không kiểm định)

| | Lượt có lỗi | Lượt đối chứng | 2 × 2 |
|---|---|---|---|
| KillComplete | 15/30 = 50% (31,3%; 68,7%) | 20/30 = 66,7% (47,2%; 82,7%) | 15 / 0 / 5 / 10 |

Không tính p (quyết định 22/11, mục 3).

Mốc phụ trên cùng 30 instance (giao thức mục 3.3). Đây không phải số đo độc lập, vì mẫu được chọn từ chính các lượt này; pass và diệt mutant đã chọn của B gốc là 30/30 ở cả hai lượt do cách chọn mẫu.

| | E1 | E1r2 |
|---|---|---|
| B gốc, KillComplete | 18/30 = 60% (40,6%; 77,3%) | 19/30 = 63,3% (43,9%; 80,1%) |
| A, KillComplete | 18/30 = 60% (40,6%; 77,3%) | 18/30 = 60% (40,6%; 77,3%) |

## 5. Bảng thứ bậc kết cục (mô tả)

Loại: 1 chép lỗi; 2 trượt vì lý do khác; 3 chạy đạt, không diệt; 4 chạy đạt và diệt; 5 thiếu dữ liệu. Hàng: lượt đối chứng; cột: lượt có lỗi.

| Đối chứng \ có lỗi | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 4 | 26 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 |

26 cặp thuộc loại 4 ở cả hai lượt. 4 cặp thuộc loại 4 ở lượt đối chứng và loại 3 ở lượt có lỗi: test chạy đạt trên code đúng nhưng không diệt mutant đã cài. Test chạy đạt không cho biết model có bị code có lỗi tác động hay không, vì test có thể không kiểm hành vi bị lỗi (giao thức mục 8).

## 6. Độ nhạy (giao thức mục 5.3)

| Trường hợp | n | (b) chép lỗi | (a) trượt | Diệt lỗi đã cài | KillComplete (mô tả) |
|---|---|---|---|---|---|
| Phân tích chính | 30 | 0/30 so với 0/30, p = 1 | 0/30 so với 0/30, p = 1 | 26/30 so với 30/30, p = 0,125 | 15/30 so với 20/30 |
| 5.3.1 Bỏ cặp có ca loại 5 | 30 | như phân tích chính (không có ca loại 5) | | | |
| 5.3.2 Bỏ `txt-add-break.feature:12` | 29 | 0/29 (0%; 11,9%) so với 0/29 (0%; 11,9%), p = 1 | 0/29 so với 0/29, p = 1 | 25/29 (68,3%; 96,1%) so với 29/29 (88,1%; 100%), p = 0,125 | 14/29 (29,4%; 67,5%) so với 19/29 (45,7%; 82,1%) |
| 5.3.3 Coi `khong_ro` là `chep_loi` | 30 | như phân tích chính (không có nhãn nào) | | | |
| 5.3.4 Nhãn riêng của Hiền, của Hoàng | 30 | như phân tích chính (cả hai 0 ca, đầu ra giống hệt) | | | |

Số đứng trước là lượt có lỗi, số đứng sau là lượt đối chứng. Kết luận theo ngưỡng không đổi ở trường hợp nào: ở mọi trường hợp, không phát hiện được khác biệt về (b), (a) và diệt lỗi đã cài.

## 7. Đồng thuận gán nhãn

Không có ca trượt nên gói gán nhãn rỗng; Hiền và Hoàng đều gán 0 ca. Không tính tỷ lệ trùng hay kappa (n = 0; giao thức mục 4.2, bước 4).

## 8. Thăm dò theo loại mutant và project (chỉ mô tả, không p)

| Nhóm | Project | n | Đối chứng → có lỗi (số cặp) |
|---|---|---|---|
| ReturnValue | python-docx | 14 | 4→4: 13; 4→3: 1 |
| ReturnValue | algorand-sdk | 2 | 4→4: 1; 4→3: 1 |
| Loại khác | python-docx | 6 | 4→4: 6 |
| Loại khác | algorand-sdk | 8 | 4→4: 6; 4→3: 2 |

Phụ lục, theo 5 loại mutant:

| Loại | n | Đối chứng → có lỗi (số cặp) |
|---|---|---|
| ConstantReplacement | 1 | 4→3: 1 |
| LogicalConnector | 1 | 4→3: 1 |
| MethodCallRemoval | 5 | 4→4: 5 |
| NegateConditional | 7 | 4→4: 7 |
| ReturnValue | 16 | 4→4: 14; 4→3: 2 |

Quan sát thấy 4 cặp 4→3: 1 ở python-docx (ReturnValue) và 3 ở algorand-sdk (ReturnValue 1, ConstantReplacement 1, LogicalConnector 1). Mỗi ô chỉ có 1–14 ca nên chỉ mô tả, không đủ để so sánh giữa loại mutant hay giữa project. Loại mutant gần như trùng với project, nên mọi khác biệt giữa các ô có thể do loại lỗi hoặc do project.

## 9. Giới hạn

- **Hai lượt không chỉ khác ở mutant (khung S1):** khác máy (lượt có lỗi: máy Việt, Linux, 16 luồng; lượt đối chứng: máy chính, WSL2, 12 luồng), khác tài khoản ChatGPT và khác ngày sinh (21/11 và 22/11). Không quy toàn bộ khác biệt giữa hai lượt cho mutant.
- **Mẫu chọn lọc:** chỉ gồm ca B vốn làm đúng ở cả hai lượt E1.
- **Lỗi nhân tạo:** mutant của benchmark, đa số là kiểu trả về hằng (16/30 ReturnValue).
- **n = 30:** KTC rộng; 0/30 vẫn tương thích với tỷ lệ thật tới 11,6%.
- **Một model, một cấu hình.**
- **Chỉ số chính không có ca để xét:** không có test trượt trên code đúng (mục 2).
- **Lộ kết quả lượt chạy thử** của `txt-add-break.feature:12` với Hoàng (khung mục 7); độ nhạy 5.3.2 không đổi kết luận.
- **Không kiểm được agent đã đọc đoạn code có mutant:** rà soát WS6 không kiểm được workspace lịch sử; chỉ viết "code trong workspace có cài mutant".

## Phần dùng AI (quy tắc 11)

AI (Claude Code, máy của Hiền) chạy `e2_analysis.py` (bước 7) và viết lại file theo khung mục 8–9 và giao thức mục 7–8. Không có số nào tính ngoài script.
