# BG-09 — Kết quả lượt xác nhận bộ cổng G2/G4

**Người phụ trách:** Trần Tuấn Việt (WS6). **Ngày:** 14/12/2026. **Trạng thái:** kết quả của Việt, Duy đã kiểm chứng độc lập; bổ sung diễn giải theo yêu cầu Hoàng, Hoàng duyệt cuối ngày 16/12 (issue #54). AI hỗ trợ đọc receipt, viết script, tính toán và soạn tài liệu; Việt chịu trách nhiệm rà soát trước khi nộp.

## 1. Thiết kế và phạm vi

Theo [giao thức BG-08](giao_thuc.md), so sánh ghép cặp control (A+ sinh một lần) với gates (A+ cùng đặc tả UT, cổng 2, cổng 4 và sửa giới hạn). Model gpt-6.1-sol, Codex 0.161.0, mức high cho test, medium cho BA. Đơn vị phân tích là instance, cụm là file feature; không coi hai prediction là hai mẫu độc lập.

Mẫu đóng băng 40 instance thuộc hai project; quyết định [10/12](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7582074200) loại đối xứng hai instance algorand-sdk/features/unit/v2algodclient_responses.feature:55 và :95 do BA không hoàn tất sau 20 lượt, không thay mẫu. Mẫu phân tích cuối 38 cặp (python-docx 20, algorand-sdk 18), 13 cụm feature. Có 76 prediction đầu, 6 lượt sửa G2, 15 lượt sửa G4. Tất cả 8 lô khóa cả hai nhánh. Full pool đã có ở main qua các PR #77–79 và các lô trước; BAN_GIAO.md xác nhận đủ 38/38 cặp.

## 2. Chỉ số chính

KC_ngoài = pass trên code đúng và diệt mọi mutant thuộc G_i trừ S_i. G_i là effective pool đóng băng; S_i gồm 10 mutant đã khóa trước sinh. Cả hai nhánh dùng cùng pool và mẫu. Outcome failed là diệt, passed là sống. Test trượt trên code đúng có KC bằng 0; trạng thái harness not_passed được diễn giải là không chấm mutation, không phải dữ liệu thiếu. Các receipt full có rc=0 và hash đầu vào khớp; không phát hiện thiếu outcome trong các test pass khi đối chiếu từng ID mutant.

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

Bảng theo project chỉ mô tả, không kiểm định bổ sung. KC_full trùng số đếm KC_ngoài trong mẫu này; vẫn giữ định nghĩa riêng. Năm control trượt assertion ở Algorand; gates pass toàn bộ. Số mutation pair ít hơn ở control do không chấm test nonpass.

## 3. Cổng và báo động giả

G2 ban đầu: 32 pass, 6 test_failure; tĩnh cảnh báo 2/38 instance, cả hai thuộc 6 test_failure, tức phát hiện 2/6 lỗi runtime, bỏ sót 4/6 nếu lấy runtime làm tham chiếu; 0/32 cảnh báo ở test pass. Đây là đối chiếu heuristic với sandbox, không phải oracle nghiệp vụ. G2 sửa 6 instance; candidate cuối gates pass 38/38.

G4 trước sửa G4 (sau G2 nếu có): 15/38 cảnh báo, 38/38 mẫu có kết quả xác định; sửa 15 instance. Sau khóa, từ full outcomes trên cùng S_i, gates còn 2/38 cảnh báo (txt-parfmt-props.feature:118 và v2algodclient_paths.feature:120); control có 14/33 test pass cảnh báo khi đánh giá ngoại tuyến. Không biến năm control nonpass thành ca không cảnh báo hợp lệ.

| Chỉ số | Control | Gates |
|---|---:|---:|
| FPR benchmark trên candidate cuối (mô tả) | 0/15 | 0/24 |
| Độ nhạy mẫu trên test pass nhưng không full KC, candidate cuối | 14/18 | 2/14 |
| FPR benchmark trước sửa G4 | NA | NA |
| FDR theo hợp đồng scenario | NA | NA |

Trong phân tích BG-09 ban đầu, FPR benchmark trước sửa ở gates không tính được vì chỉ có slice G4 trước sửa, chưa có full outcomes tương ứng. Không lấy full outcomes của candidate đã sửa thay thế. Số 0 của FPR cuối là hệ quả của định nghĩa và tính nhất quán của pool, không chứng minh độ đúng nghiệp vụ. Chưa có nhãn hợp đồng được người phụ trách duyệt; 15 cảnh báo gates trước sửa chưa được duyệt theo hợp đồng; không tính FDR, FPR hay độ nhạy nghiệp vụ. Các số trên candidate cuối là mô tả, không phải kiểm định độc lập về hiệu lực cảnh báo.

**Bổ sung 16/12 — đối chiếu hậu nghiệm, mô tả (không thay bảng/đầu ra BG-09 ban đầu).** Sau #102, có full outcomes của lượt sinh đầu khác candidate cuối. Dùng receipt G2/G4 khóa và kiểm đúng `files` của candidate trước G4: 15 ca có cảnh báo G4 dùng outcome lượt sinh đầu của #102 (không ca nào đồng thời sửa G2); 23 ca còn lại dùng outcome candidate cuối, chỉ khi nội dung test đúng bằng candidate tại G4. Kiểm hash prediction của receipt G4/final, pool/mẫu khóa, rc, ID, đủ outcome trên toàn effective pool, đối chiếu 380 cặp mutant mẫu với full outcomes (0 mâu thuẫn). Trong 38 ca, 19 full-KC, 0 ca full-KC có cảnh báo: **FPR benchmark trước sửa G4 = 0/19**. Số 0 là hệ quả của định nghĩa với cùng pool và outcome nhất quán, không phải hiệu lực oracle nghiệp vụ; FDR theo hợp đồng vẫn NA. Không tính p mới, không đổi phân tích chính hay chạy chấm mới. #102 lưu đầu vào, rc và outcome nhưng không có receipt hash runtime như BG-09; phép đối chiếu dựa trên test file lưu trong repo và kết quả #102, không khẳng định đã tái chạy. Chạy từ gốc repo: `python3 -B work/WS6-viet/xac_nhan/check_pre_g4.py` (JSON từng ID, nguồn outcome và sai khác). AI ChatGPT chuẩn bị script và chạy kiểm trên bản sao tệp đối chiếu Git blob; Việt và người rà soát xác nhận trước khi gộp.

## 4. Chi phí

Dữ liệu model: metadata export cục bộ BG09_analysis_export.json SHA256 b253de0f465d7661763045651a8626afaf49088cd243e2aed082749c2df2c696, lọc workspace BG-09, dedup session ID, lấy token_count tổng cuối mỗi session, không cộng cached/reasoning lần nữa. Bản tổng hợp theo lô/stage đã bỏ đường dẫn cá nhân và session ID: [model_cost_observed.csv](model_cost_observed.csv). Không commit export nguyên bản có session ngoài BG-09. Thời gian session là chênh timestamp đầu/cuối, không phải wall-clock lô hoặc quota wait.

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

Các thời gian là tổng thời lượng receipt, không phải thời gian người dùng phải ngồi đợi hay CPU-time; không cộng lẫn để suy ra wall-clock toàn thí nghiệm. Gate time là số ghi trong receipt_full, cần đối chiếu lại từng run nếu có khác biệt với receipt riêng.

## 5. Deviation, giới hạn và diễn giải

### Cải thiện quan sát được

Trên 38 cặp, KC_ngoài tăng từ 15/38 lên 24/38 (+23,68 điểm phần trăm): 9 cặp tốt hơn, 0 kém đi, 29 không đổi; p = 0,015625, KTC 95% [+11,11; +36,84] điểm phần trăm. Pass tăng từ 33/38 lên 38/38; recall ngoài mẫu trung bình trên các test pass tăng từ 82,35% (n=33) lên 97,05% (n=38). KC_ngoài tăng ở cả python-docx (7/20 → 12/20) và algorand-sdk (8/18 → 12/18), chỉ mô tả theo project. Trong nhánh gates, cảnh báo G4 giảm từ 15/38 trước sửa xuống 2/38 trên candidate cuối, trên cùng mẫu mutant đã khóa; bước sửa nhắm đúng các cảnh báo này nên mức giảm là kết quả mong đợi của thiết kế, không phải bằng chứng độc lập. Các số này phù hợp với việc lợi ích của toàn quy trình kiểm/sửa không chỉ nằm ở mẫu mutant dùng làm feedback; vì feedback làm lộ một phần mã và mutant ngoài mẫu nằm cùng vùng mã, chưa tách được hai khả năng này.

### Giới hạn và chi phí

- Loại hai instance đối xứng do BA cap, từ 40 xuống 38; đã được Hoàng duyệt và công bố trước phân tích cuối. Held-out theo instance, không phải theo feature hoặc repo.
- Gối đầu đã được duyệt 10/12 tại comment 7578243997; không xem như lịch tuần tự ban đầu. Chỉ một worker model, giữ nguyên model và cấu hình.
- Một retry lỗi provider capacity ở python-docx-b01 gates, không lấy phiên tốt hơn, giữ log và chi phí; token phiên lỗi thiếu.
- Feature v2indexerclient_paths có 22 lượt BA vật lý. Hai lượt 04–05 bị cách ly do lỗi recovery, không dùng output; [quyết định 11/12](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7609862099), [quyết định cập nhật 12/12](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7622784995) cho phép 20 lượt hợp lệ, giữ toàn bộ chi phí vật lý (hai lượt cách ly 83456 token). Không thay mẫu sau kết quả, không reset quota.
- Chỉ một model và hai project; 13 cụm feature, không suy rộng sang công cụ, repo hoặc môi trường doanh nghiệp khác. Mutant ngoài mẫu không đồng nghĩa chưa từng xuất hiện trong huấn luyện/historical corpus. Feedback mutation làm lộ một phần mã cho gates; đo hiệu ứng toàn quy trình G2/G4 + repair + feedback và chi phí, không tách đóng góp nhân quả của mỗi thành phần.
- Kết quả có ý nghĩa thống kê theo giao thức nhưng không phải bằng chứng hiệu quả triển khai doanh nghiệp; còn cần đánh giá chi phí và nhãn nghiệp vụ. Kết quả phục vụ RQ3/RQ4 và C4.

Tóm lại, quy trình G2/G4 kèm sửa và feedback cải thiện KC_ngoài theo phép kiểm định viết trước, đồng thời cải thiện Pass và recall quan sát; đánh đổi là tổng token sinh/sửa quan sát cao hơn khoảng 63% (còn một phiên thiếu token) cùng chi phí chạy cổng. Đây là bằng chứng tích cực trên benchmark, chưa phải xác nhận hiệu quả triển khai tại bộ phận.

## 6. Tái lập và bàn giao

Từ gốc repo (main đã có receipt, nhánh WS6 đã có script):

```sh
python3 -B work/WS6-viet/xac_nhan/analyze_final.py
# Kiểm lại bảng token từ export local nếu có:
python3 -B work/WS6-viet/xac_nhan/analyze_final.py --cost-export ~/BG09_analysis_export.json
```

Script đọc heldout.ids, effective_pools.jsonl, mutant_sample.json, schedule.json, quyết định loại mẫu và receipt gốc tại work/WS1-hoang/bg09-may-chinh/runs/, kiểm pool/outcome/hash, tính số chính theo thuật toán pipeline.py mà không sửa giao thức đóng băng. Chi phí BA từ bg09/logs/llm_calls.tsv; bảng model từ model_cost_observed.csv, đối chiếu export tùy chọn. Không gọi model hoặc chạy benchmark. Việt đã chạy end-to-end script với --cost-export trên máy cá nhân ngày 14/12/2026; kết quả JSON khớp các số trong báo cáo. Duy và máy chính cũng chạy lại script thành công (rc=0).

**Biên bản kiểm chứng độc lập của Duy:** [doi_chieu.md](../../WS7-duy/bg09/doi_chieu.md), PR #82. Các số chính, p và chỉ số phụ đã đối chiếu đều khớp; cận trên KTC của Duy là 36,67 điểm %, của Việt là 36,84 điểm %, do thứ tự duyệt cụm bootstrap khác nhau (heldout.ids so với thứ tự tên feature). Khi sắp cụm như Việt, Duy tái lập đúng 36,84; giao thức không quy định thứ tự, kết luận không đổi. Giữ KTC của Việt. Duy không kiểm độc lập chi phí và cảnh báo trước sửa. PR #82 và #83 đã gộp; Hoàng duyệt cuối ngày 16/12 theo cập nhật của Duy tại issue #54.
