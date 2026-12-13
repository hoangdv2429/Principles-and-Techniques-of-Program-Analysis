# Bảng số chương 8

Sinh bởi `ch8_so.py`. Không sửa tay.

## RQ1

- Lượt trượt trong phạm vi (E1 hai lượt hai nhánh + A+ pilot + A+ mẫu vừa): 73 (E1 59, A+ 14); `outcome`: {'assertion_failure': 73}
- `fail_causes.csv`: 73 dòng; nhãn {'goi_sai_api': 72, 'sai_gia_tri_ky_vong': 1}; duyệt bởi {'Hiền': 73}
- Gọi sai API hoặc framework: 72/73

## RQ2 · E1 (A che code, B thấy code)

180 instance, 80 file feature; bootstrap 10000 lần, seed 20261118.

| Chỉ số | Lượt | A | B | Chỉ A | Chỉ B | McNemar p |
|---|---|---|---|---|---|---|
| Pass | 1 | 158/180 | 173/180 | 0 | 15 | < 0,001 |
| Pass | 2 | 159/180 | 171/180 | 0 | 12 | < 0,001 |
| KC | 1 | 86/180 | 94/180 | 5 | 13 | = 0,096 |
| KC | 2 | 90/180 | 99/180 | 5 | 14 | = 0,064 |

| Chỉ số | A (TB 2 lượt) | B (TB 2 lượt) | B − A | KTC 95% |
|---|---|---|---|---|
| Pass | 88,1% | 95,6% | +7,5 điểm | [+3,5; +12,3] |
| KC | 48,9% | 53,6% | +4,7 điểm | [+0,6; +9,0] |

## RQ2 · y1-mo-rong (E2p so với E2o) và B-norun

- Cặp: 320; M1 E2o 245/320 (76,6%) · E2p 280/320 (87,5%)
- Hiệu: +10,9 điểm, KTC 95% [+5,4; +16,6], p = 0,0007
- Trượt trên code đúng (báo động giả): E2o 20/320 · E2p 25/320
- Chép lỗi: E2o 0/320 · E2p 0/320; nhãn duyệt bởi 'hoang'
- B-norun (python-docx, 1 lượt): Pass A 84,4% · B-norun 84,4% · B 94,4%; B − B-norun +10,0 điểm [3,3; 17,8]
- B-norun: KC A 46,7% · B-norun 40,0% · B 55,6%; B − B-norun +15,6 điểm [6,7; 25,6]
- Chạy lại ra đúng file kết quả đã commit: có

## RQ3 · E1, test đã đạt (A và B gộp)

| Lượt | n đạt | KC | P(KC \| pass) | AUC coverage J |
|---|---|---|---|---|
| 1 | 331 | 180 | 54,4% | 0,87 |
| 2 | 330 | 189 | 57,3% | 0,89 |

## RQ4 · A so với A+ (45 instance mẫu vừa)

| Chỉ số | Lượt | A | A+ | Chỉ A | Chỉ A+ |
|---|---|---|---|---|---|
| Pass | 1 | 37/45 | 37/45 | 1 | 1 |
| Pass | 2 | 36/45 | 34/45 | 4 | 2 |
| KC | 1 | 20/45 | 23/45 | 1 | 4 |
| KC | 2 | 22/45 | 19/45 | 5 | 2 |
