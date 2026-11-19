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

## Trạng thái
- 19/11 18:35: master-ba xong cả 3 feature.
- Đang sinh test A+; phải chờ khung 5 giờ của Plus reset lúc 18:31.
- Còn lại: đánh giá mutation, rồi so với A ở E1 lượt 1 và lượt 2.
