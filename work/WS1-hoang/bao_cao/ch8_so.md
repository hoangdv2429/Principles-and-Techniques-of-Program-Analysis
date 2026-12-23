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
| Coverage J trung bình (lượt trượt tính 0) | 1 | 0,71 | 0,73 | | |
| Coverage J trung bình (lượt trượt tính 0) | 2 | 0,72 | 0,64 | | |

## RQ4 · BG-09 (38 cặp, chạy lại `work/WS6-viet/xac_nhan/analyze_final.py`)

| Chỉ số | Control | Gates |
|---|---|---|
| Pass | 33/38 | 38/38 |
| KC_ngoài (chính) | 15/38 | 24/38 |

- Hiệu gates − control: +23,7 điểm; tốt hơn 9, kém đi 0, không đổi 29
- p (hoán dấu theo cụm, chính xác, 7/13 cụm có chênh) = 0,0156; KTC 95% [+11,1; +36,8]
- Cổng 2 tĩnh ban đầu cảnh báo 2/38; chạy trên code đúng trượt 6/38. Cổng 4 cảnh báo 15/38 trước sửa, 2/38 trên bản cuối
- Token sinh/sửa quan sát: control 5539572, gates 9026788 (thiếu token 1 phiên); gates cao hơn 63%
- Giây chạy cổng (receipt máy chính): 6814,42

## RQ4 · Hai lần sinh một lần so với bộ cổng (#102, sau khi xem số)

- KC_ngoài: control 15/38; lượt sinh đầu của gates 13/38; chọn theo Pass 15/38; tốt nhất trong hai 15/38; gates 24/38; gates tốt hơn B2max ở 9 cặp
- Token: hai lần sinh 11431513 (11,4 triệu); gates 9026788 (9,0 triệu)
- `tinh.py --check` khớp `ket_qua.json`: có

## RQ4 · BG-10 (phiếu P1, `work/WS1-hoang/bg10/phieu_p1.md`)

- Likert: L1 = 5, L2 = 5, L3 = 4, L4 = 5
- Đồng ý dùng ẩn danh: có

## 8.4 · Luật UTQ-01 đo lại trên đặc tả sinh lại của hai feature `*_paths` (`paths_109/ket_qua.md`)

- Bắt được: 108/109 ca không kiểm được, trên 109 ca

## Gói tối thiểu bộ kiểm chứng (CLI v0.3, chạy lại ngoại tuyến, `replay_result/summary.json`)

- Cảnh báo tĩnh cổng 2: 2/38; cảnh báo cổng 4: 15/38; khớp số tham chiếu BG-09, không ID lệch: có

## 8.5 · CLI do người của bộ phận (P1) chạy lại (`replay_p1/summary.json`)

- Python 3.15.3; cảnh báo cổng 2: 2/38; cảnh báo cổng 4: 15/38; khớp số tham chiếu BG-09, không ID lệch: có
