# E1+ pilot: A so với A+ (3 feature, 13 instance)

**Thiết kế (PLAN §5):** nhánh A+ = nhánh A (view target-hidden) cộng đặc tả unit test (UT) do master-ba sinh. Thử trước trên 3 feature.

| Feature | Instance | Nhánh A ở E1 lượt 1 |
|---|---|---|
| python-docx `tbl-cell-access` | 3 | 0/3 pass |
| python-docx `txt-parfmt-props` | 3 | 3/3 pass, 0/3 KillComplete |
| algorand-sdk `v2indexerclient_paths` | 7 | 4/7 pass, 3/7 KillComplete |

## Cách dựng
1. **Đầu vào master-ba** (`intake/`): một dòng giới thiệu sản phẩm cộng toàn bộ file feature.
2. **Chạy master-ba** BRD → SRS → basic design → detail design + UT (`tools/aplus/pipeline.sh`), không có review gate.
   - Model qua Codex + ChatGPT Plus, dùng adapter `tools/aplus/masterba_codex.py`.
   - gpt-6.1-sol, reasoning medium.
   - Không dùng API trả tiền, không sửa clone master-ba.
   - Kết quả: `masterba/<feature>/` (json, requirements, traceability).
3. **Chọn ca UT cho từng instance** bằng truy vết của master-ba (`tools/aplus/aplus_tasks.py`).
   - Đường truy vết: TC-UT → detail → basic → SRS → REQ. REQ mang khoảng dòng của intake.
   - Giữ các ca UT chạm vào dòng của scenario đang xét. Cả 13 instance đều khớp được, không instance nào phải nhận toàn bộ đặc tả.
   - Số ca theo `pilot.Aplus.tasks.jsonl.meta.json`: 2–8 ca trên tổng 24–38 ca.
4. **Task A+** = task A thêm đúng một fact (đặc tả UT đã chọn). Mọi thứ khác giống A.
   - Sinh test bằng gen.py `--branch Aplus` (view TH, gpt-6.1-sol high như A và B).
   - Đánh giá mutation đầy đủ.

## Chi phí master-ba
- 49 lượt gọi Codex (14, 17 và 18 lượt cho từng feature), không lượt nào lỗi.
- Mất 6–22 phút mỗi feature. Chi tiết: `llm_calls.tsv`, `timings.tsv`.

## Quan sát đầu tiên
Với `tbl-cell-access`, các ca UT gần như chỉ diễn đạt lại các dòng Examples của scenario: cùng đầu vào, cùng giá trị kỳ vọng. Chúng hầu như không thêm ca biên hay ca lỗi nào.

## Lưu ý về so sánh
Với algorand-sdk, file feature unit không có trong view TH. A+ vì vậy thấy thêm các scenario khác của cùng feature (qua đặc tả UT), trong khi A thì không. Xem `DECISIONS.md` 19/11.

## Kết quả pilot (19/11 19:20)

Mỗi ô ghi P/F (pass/fail), K (KillComplete) và mutant recall. A r2 mới có 1 instance vì E1r2 còn đang chạy.

| Instance | A (E1 lượt 1) | A+ | B (E1 lượt 1) |
|---|---|---|---|
| v2indexerclient_paths:18 | P K 1.00 | P – 0.97 | P K 1.00 |
| v2indexerclient_paths:62 | P – 0.87 | **F** | P K 1.00 |
| v2indexerclient_paths:79 | P K 1.00 | P K 1.00 | P K 1.00 |
| v2indexerclient_paths:100 | F | F | P K 1.00 |
| v2indexerclient_paths:238 | F | **P K 1.00** | P K 1.00 |
| v2indexerclient_paths:262 | P K 1.00 | **F** | P K 1.00 |
| v2indexerclient_paths:276 | F | **P K 1.00** | P K 1.00 |
| tbl-cell-access:6 | F | F | P K 1.00 |
| tbl-cell-access:18 | F | F | F |
| tbl-cell-access:30 | F | F | P K 1.00 |
| txt-parfmt-props:12 | P – 0.09 | P – 0.09 | P – 0.87 |
| txt-parfmt-props:23 | P – 0.23 | **P – 0.89** | P – 0.89 |
| txt-parfmt-props:136 | P – 0.08 | P – 0.08 | P – 0.08 |
| **Tổng** | **7 pass, 3 KC, recall 0.33** | **7 pass, 3 KC, recall 0.39** | **12 pass, 9 KC, recall 0.83** |

- **A+ không hơn A về tổng:** cùng 7/13 pass và 3/13 KillComplete. B vẫn hơn hẳn cả hai.
- **Từng instance thay đổi nhiều:** trên algorand-sdk có 2 instance từ fail thành KillComplete, nhưng 3 instance khác từ pass thành fail. Với 1 lượt chạy, chưa tách được ảnh hưởng của đặc tả UT khỏi độ dao động ngẫu nhiên giữa các lượt sinh. Cần lượt lặp của A (E1r2) để ước lượng mức dao động đó.
- **Mọi lần fail đều là `assertion_failure`** (sai oracle), giống A. Đặc tả UT không sửa được oracle ở `tbl-cell-access`, vì nó chỉ lặp lại giá trị kỳ vọng đã có trong scenario. Lỗi nằm ở cách dựng bảng có ô gộp, và chỉ nhìn code mới biết được.
- Một trường hợp đáng chú ý: ở `txt-parfmt-props:23`, recall tăng từ 0.23 lên 0.89, bằng nhánh B.

## Trạng thái
- 19/11 19:20: pilot xong (master-ba, sinh test, đánh giá mutation).
- Chưa mở rộng A+ ra toàn bộ 180 instance. Việc đó cần khoảng 80 lượt chạy master-ba (khoảng 1.300 lượt gọi) cộng 180 lượt sinh test, nên cần anh quyết.
