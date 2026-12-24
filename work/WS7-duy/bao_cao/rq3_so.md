| Tập | n | n pass | P(KC \| pass) | AUC coverage J | AUC API F1|
|---|---|---|---|---|---|
| E1 lượt 1 / A | 180 | 158 | 86/158 (54,4%) | 0,87 | 0,85 |
| E1 lượt 1 / A / algorand-sdk | 57 | 53 | 25/53 (47,2%) | 0,75 | 0,88 |
| E1 lượt 1 / A / python-docx | 123 | 105 | 61/105 (58,1%) | 0,89 | 0,83 |
| E1 lượt 1 / B | 180 | 173 | 94/173 (54,3%) | 0,88 | 0,84 |
| E1 lượt 1 / B / algorand-sdk | 57 | 57 | 27/57 (47,4%) | 0,75 | 0,85 |
| E1 lượt 1 / B / python-docx | 123 | 116 | 67/116 (57,8%) | 0,92 | 0,84 |
| E1 lượt 2 / A | 180 | 159 | 90/159 (56,6%) | 0,87 | 0,86 |
| E1 lượt 2 / A / algorand-sdk | 57 | 53 | 29/53 (54,7%) | 0,73 | 0,88 |
| E1 lượt 2 / A / python-docx | 123 | 106 | 61/106 (57,5%) | 0,90 | 0,85 |
| E1 lượt 2 / B | 180 | 171 | 99/171 (57,9%) | 0,91 | 0,87 |
| E1 lượt 2 / B / algorand-sdk | 57 | 57 | 31/57 (54,4%) | 0,79 | 0,87 |
| E1 lượt 2 / B / python-docx | 123 | 114 | 68/114 (59,6%) | 0,94 | 0,87 |
| A+ lượt 1 / A+ | 45 | 37 | 23/37 (62,2%) | 0,81 | 0,79 |
| A+ lượt 1 / A+ / algorand-sdk | 21 | 19 | 11/19 (57,9%) | 0,76 | 0,93 |
| A+ lượt 1 / A+ / python-docx | 24 | 18 | 12/18 (66,7%) | 0,83 | 0,67 |
| A+ lượt 2 / A+ | 45 | 34 | 19/34 (55,9%) | 0,83 | 0,75 |
| A+ lượt 2 / A+ / algorand-sdk | 21 | 16 | 8/16 (50,0%) | 0,81 | 0,97 |
| A+ lượt 2 / A+ / python-docx | 24 | 18 | 11/18 (61,1%) | 0,88 | 0,64 |

BG-09 control: P(KC_ngoài | pass) = 15/33

BG-09 gates: P(KC_ngoài | pass) = 24/38

5.3.4, mutant sống của test đạt chưa KC ở E1 (chạy lại `e1_dat_chua_kc.py` mục 3):

| Nhóm | Không chạy qua dòng chứa mutant | Đã chạy qua dòng chứa mutant nhưng chưa diệt được |
|---|---|---|
| tự dựng tài liệu | 3351 (94%) | 214 (6%) |
| mở tài liệu mẫu | 43 (61%) | 28 (39%) |
| algorand-sdk | 887 (68%) | 422 (32%) |
| python-docx, gộp hai nhóm | 3394/3636 (93,3%) | 242 (6,7%) |

5.3.5, cổng 4 trên dữ liệu cũ (chạy lại `cong4.py`, dòng Tổng): 1429 lượt đạt, 650 không KC; k = 10: cảnh báo / chi phí = 50% / 8%
