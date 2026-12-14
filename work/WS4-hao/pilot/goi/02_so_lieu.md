# Số tổng hợp của lượt chạy

Chép nguyên từ `work/WS6-viet/xac_nhan/ket_qua.md` (Việt, 14/12/2026; Duy đối chiếu độc lập, `work/WS7-duy/bg09/doi_chieu.md`). Gói không tính lại số nào.

Loại bằng chứng: **theo giao thức** cho chỉ số chính KC_ngoài (hiệu, p, KTC); **mô tả** cho mọi số còn lại (giao thức BG-08 mục 6).

## Cải thiện, giới hạn và chi phí (ket_qua.md mục 5)

#### Cải thiện quan sát được

Trên 38 cặp, KC_ngoài tăng từ 15/38 lên 24/38 (+23,68 điểm phần trăm): 9 cặp tốt hơn, 0 kém đi, 29 không đổi; p = 0,015625, KTC 95% [+11,11; +36,84] điểm phần trăm. Pass tăng từ 33/38 lên 38/38; recall ngoài mẫu trung bình trên các test pass tăng từ 82,35% (n=33) lên 97,05% (n=38). KC_ngoài tăng ở cả python-docx (7/20 → 12/20) và algorand-sdk (8/18 → 12/18), chỉ mô tả theo project. Trong nhánh gates, cảnh báo G4 giảm từ 15/38 trước sửa xuống 2/38 trên candidate cuối, trên cùng mẫu mutant đã khóa; bước sửa nhắm đúng các cảnh báo này nên mức giảm là kết quả mong đợi của thiết kế, không phải bằng chứng độc lập. Các số này phù hợp với việc lợi ích của toàn quy trình kiểm/sửa không chỉ nằm ở mẫu mutant dùng làm feedback; vì feedback làm lộ một phần mã và mutant ngoài mẫu nằm cùng vùng mã, chưa tách được hai khả năng này.

#### Giới hạn và chi phí

- Loại hai instance đối xứng do BA cap, từ 40 xuống 38; đã được Hoàng duyệt và công bố trước phân tích cuối. Held-out theo instance, không phải theo feature hoặc repo.
- Gối đầu đã được duyệt 10/12 tại comment 7578243997; không xem như lịch tuần tự ban đầu. Chỉ một worker model, giữ nguyên model và cấu hình.
- Một retry lỗi provider capacity ở python-docx-b01 gates, không lấy phiên tốt hơn, giữ log và chi phí; token phiên lỗi thiếu.
- Feature v2indexerclient_paths có 22 lượt BA vật lý. Hai lượt 04–05 bị cách ly do lỗi recovery, không dùng output; [quyết định 11/12](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7609862099), [quyết định cập nhật 12/12](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7622784995) cho phép 20 lượt hợp lệ, giữ toàn bộ chi phí vật lý (hai lượt cách ly 83456 token). Không thay mẫu sau kết quả, không reset quota.
- Chỉ một model và hai project; 13 cụm feature, không suy rộng sang công cụ, repo hoặc môi trường doanh nghiệp khác. Mutant ngoài mẫu không đồng nghĩa chưa từng xuất hiện trong huấn luyện/historical corpus. Feedback mutation làm lộ một phần mã cho gates; đo hiệu ứng toàn quy trình G2/G4 + repair + feedback và chi phí, không tách đóng góp nhân quả của mỗi thành phần.
- Kết quả có ý nghĩa thống kê theo giao thức nhưng không phải bằng chứng hiệu quả triển khai doanh nghiệp; còn cần đánh giá chi phí và nhãn nghiệp vụ. Kết quả phục vụ RQ3/RQ4 và C4.

Tóm lại, quy trình G2/G4 kèm sửa và feedback cải thiện KC_ngoài theo phép kiểm định viết trước, đồng thời cải thiện Pass và recall quan sát; đánh đổi là tổng token sinh/sửa quan sát cao hơn khoảng 63% (còn một phiên thiếu token) cùng chi phí chạy cổng. Đây là bằng chứng tích cực trên benchmark, chưa phải xác nhận hiệu quả triển khai tại bộ phận.


## Bảng chi tiết (ket_qua.md mục 2–4)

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

FPR benchmark trước sửa ở gates không tính được vì chỉ có slice G4 trước sửa, không có full outcomes tương ứng. Không lấy full outcomes của candidate đã sửa thay thế. Số 0 của FPR cuối là hệ quả của định nghĩa và tính nhất quán của pool, không chứng minh độ đúng nghiệp vụ. Chưa có nhãn hợp đồng được người phụ trách duyệt; 15 cảnh báo gates trước sửa chưa được duyệt theo hợp đồng; không tính FDR, FPR hay độ nhạy nghiệp vụ. Các số trên candidate cuối là mô tả, không phải kiểm định độc lập về hiệu lực cảnh báo.

### 4. Chi phí


| Stage | Session | Thiếu token | Input quan sát | Output quan sát | Cached input (nằm trong input) | Total quan sát | Giây session |
|---|---:|---:|---:|---:|---:|---:|---:|
| Control initial | 38 | 0 | 5473298 | 66274 | 4393600 | 5539572 | 2037,978 |
| Gates initial | 39 | 1 | 5820503 | 71438 | 4604544 | 5891941 | 2186,472 |
| Gates G2 repair | 6 | 0 | 753135 | 15673 | 562688 | 768808 | 404,245 |
| Gates G4 repair | 15 | 0 | 2326666 | 39373 | 1841408 | 2366039 | 1024,782 |
| Gates tổng | 60 | 1 | 8900304 | 126484 | 7008640 | 9026788 | 3615,499 |

Gates có tổng token quan sát cao hơn control khoảng 63%; do một phiên lỗi capacity không có token_count, tổng chính xác gates là NA (không coi phiên thiếu là 0). Chi phí retry đã bao gồm ở stage initial. Thời gian session tổng control 33,97 phút, gates 60,26 phút. Không quy thành tiền hoặc % quota. Chưa có số wall-clock từng lô, thời gian chờ quota hoặc tĩnh tách riêng đã kiểm đầy đủ, giữ NA.

BA dùng chung: 206 dòng ledger vật lý (204 ok, 2 rc=1 ghi 0 input/output, không chứng minh không tiêu token), tổng thời gian 9647 s (160,78 phút), input ghi nhận 3784573, output 385660, tổng quan sát 4170233. Cached BA chưa có ở TSV. Hai lượt lỗi không có token thực được xác nhận nên tổng chính xác BA là NA. Không cộng BA hai lần; nếu phân bổ đều, mỗi nhánh chịu một nửa chi phí quan sát chung. Feature BA bị loại tiêu 20 lượt theo checkpoint; ledger ghi 336492 input, 31816 output (368308 token quan sát), 1084 s; chi phí này vẫn nằm trong tổng BA. 

| Chi phí máy chính, từ receipt_full | Control | Gates |
|---|---:|---:|
| Full evaluation | 3664,65 s | 4754,50 s |
| Các lượt cổng (G2/G4) | 0 s | 6814,42 s |
