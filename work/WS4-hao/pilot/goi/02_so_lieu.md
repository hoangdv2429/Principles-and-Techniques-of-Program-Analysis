# Số tổng hợp của lượt chạy

Chép nguyên từ `work/WS6-viet/xac_nhan/ket_qua.md` (Việt, 14/12/2026; Duy đối chiếu độc lập, `work/WS7-duy/bg09/doi_chieu.md`). Gói không tính lại số nào.

Loại bằng chứng: **theo giao thức** cho chỉ số chính KC_ngoài (hiệu, p, KTC); **mô tả** cho mọi số còn lại (giao thức BG-08 mục 6).


### 2. Chỉ số chính


| Chỉ số | Control | Gates |
|---|---:|---:|
| Pass | 33/38 (86,84%) | 38/38 (100%) |
| KC_full (mô tả) | 15/38 (39,47%) | 24/38 (63,16%) |
| KC_ngoài (chính) | 15/38 (39,47%) | 24/38 (63,16%) |
| Recall ngoài mẫu, trung bình trên test pass | 82,35% (n=33) | 97,05% (n=38) |
| Số cặp instance–mutant đã chấm full | 3069 | 3227 |

Hiệu KC_ngoài gates − control = 9/38 = **+23,68 điểm phần trăm**. Ghép cặp: 9 cải thiện, 0 suy giảm, 29 không đổi. Hoán dấu theo cụm feature, hai phía, chính xác trên 7 cụm có tổng chênh khác 0: p = 2/128 = **0,015625**. KTC 95% bootstrap cụm phân tầng theo project, 10.000 lượt, seed 20261207, thứ hạng 250 và 9750: **[+11,11; +36,84] điểm phần trăm**. Theo quyết định viết trước (alpha 0,05, hiệu dương), có bằng chứng cải thiện KC_ngoài trên mẫu phân tích. Không suy ra hiệu ứng riêng của từng cổng.

| Project | Control KC_ngoài | Gates KC_ngoài | Hiệu (điểm %) |
|---|---:|---:|---:|
| python-docx | 7/20 (35,00%) | 12/20 (60,00%) | +25,00 |
| algorand-sdk | 8/18 (44,44%) | 12/18 (66,67%) | +22,22 |

### 3. Cổng và báo động giả


G4 trước sửa G4 (sau G2 nếu có): 15/38 cảnh báo, 38/38 mẫu có kết quả xác định; sửa 15 instance. Sau khóa, từ full outcomes trên cùng S_i, gates còn 2/38 cảnh báo (txt-parfmt-props.feature:118 và v2algodclient_paths.feature:120); control có 14/33 test pass cảnh báo khi đánh giá ngoại tuyến. Không biến năm control nonpass thành ca không cảnh báo hợp lệ.

| Chỉ số | Control | Gates |
|---|---:|---:|
| FPR benchmark trên candidate cuối (mô tả) | 0/15 | 0/24 |
| Độ nhạy mẫu trên test pass nhưng không full KC, candidate cuối | 14/18 | 2/14 |
| FPR benchmark trước sửa G4 | NA | NA |
| FDR theo hợp đồng scenario | NA | NA |

### 4. Chi phí


| Stage | Session | Thiếu token | Input quan sát | Output quan sát | Cached input (nằm trong input) | Total quan sát | Giây session |
|---|---:|---:|---:|---:|---:|---:|---:|
| Control initial | 38 | 0 | 5473298 | 66274 | 4393600 | 5539572 | 2037,978 |
| Gates initial | 39 | 1 | 5820503 | 71438 | 4604544 | 5891941 | 2186,472 |
| Gates G2 repair | 6 | 0 | 753135 | 15673 | 562688 | 768808 | 404,245 |
| Gates G4 repair | 15 | 0 | 2326666 | 39373 | 1841408 | 2366039 | 1024,782 |
| Gates tổng | 60 | 1 | 8900304 | 126484 | 7008640 | 9026788 | 3615,499 |

Gates có tổng token quan sát cao hơn control khoảng 63%; do một phiên lỗi capacity không có token_count, tổng chính xác gates là NA (không coi phiên thiếu là 0). Chi phí retry đã bao gồm ở stage initial. Thời gian session tổng control 33,97 phút, gates 60,26 phút. Không quy thành tiền hoặc % quota. Chưa có số wall-clock từng lô, thời gian chờ quota hoặc tĩnh tách riêng đã kiểm đầy đủ, giữ NA.

| Chi phí máy chính, từ receipt_full | Control | Gates |
|---|---:|---:|
| Full evaluation | 3664,65 s | 4754,50 s |
| Các lượt cổng (G2/G4) | 0 s | 6814,42 s |
