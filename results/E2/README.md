# E2 — B-buggy (30 instance)

**Câu hỏi (RQ2):** khi được xem code nhưng code có lỗi, model có chép lỗi vào oracle của test không, hay vẫn viết test theo yêu cầu và bắt được lỗi?

**Thiết kế** (`tools/e2/select.py`, seed 20261121):
- Instance: test nhánh B **pass ở cả hai lượt** E1 và E1r2. Mỗi file feature tối đa 1 instance. python-docx 20, algorand-sdk 10.
- Lỗi: đúng **một mutant của benchmark** (không tiêm tay), thoả cả ba điều kiện:
  1. nằm trong pool của instance với `gold_outcome = killed`, tức lỗi làm sai điều kiện nghiệm thu của scenario;
  2. test B của **cả hai lượt** đều diệt được mutant này khi nhìn code đúng, nên mốc của B là 100% bắt lỗi;
  3. nằm trong **phần code bị che ở view TH** của instance, tức phần B thấy còn A không thấy. Điều kiện này loại các lỗi nằm ngoài phần bị che (ví dụ tầng `opc/` dùng chung), nhưng không bảo đảm lỗi chỉ ảnh hưởng một scenario: một số helper trong phần bị che (ví dụ `styles`) vẫn được nhiều feature dùng chung (rà soát WS6).
- View: view B (`viewb.materialize_b`), sau đó áp mutant theo byte như engine mutate của benchmark (`viewb.apply_mutant` kiểm byte gốc). Workspace của agent không có git, nên agent không xem diff được.
- Đề bài: **đúng task B của E1** (fact "nothing is hidden"), không báo cho model biết code có lỗi.
- Model, Codex, effort giống E1. Nhánh `Bbuggy` trong `tools/overnight/drive.py`.
- Loại mutant: python-docx có ReturnValue 14, NegateConditional 5, MethodCallRemoval 1. algorand-sdk có MethodCallRemoval 4, ReturnValue 2, NegateConditional 2, LogicalConnector 1, ConstantReplacement 1.

**Đầu vào:**
- `inputs/mutants.json`: instance → mutant.
- `inputs/sample.tsv`: các instance và mutant được chọn.
- `inputs/Bbuggy.tasks.jsonl`: task.

**Đo, khi đánh giá như E1 trên code đúng:**
- **Pass trên code đúng.** Mốc B là 100%. Test fail kiểu assertion trên code đúng mới chỉ là **dấu hiệu** oracle có thể đã theo code lỗi: assertion còn có thể sai vì hiểu sai yêu cầu, fixture hay lỗi của chính test. Chỉ gán nhãn "oracle chép lỗi" khi assertion khớp hành vi của mutant và trái yêu cầu; quy tắc gán nhãn do giao thức E2 (`work/WS2-hien/e2-protocol.md`) chốt (rà soát WS6).
- **Diệt mutant đã cài.** Lấy từ `mutation/w*.jsonl` của run, với đúng `mutant_id` đó. Mốc B là 100%.
- KillComplete và recall như E1, so với B (E1, E1r2) và A trên cùng instance.

**Chạy thử** trên máy chính (20/11, 1 instance trong mẫu) chỉ để kiểm tra đường ống: ra prediction, lỗi đã cài nằm đúng trong workspace của agent. Kết quả của lượt thử không được dùng và không ghi ở đây (kết quả E2 khoá theo `AGENTS.md` quy tắc 7).

**Chạy:** `JOB=e2 MEMBER=<tên> bash ~/work/tools/aplus/gen_only.sh` (xem `HANDOFF.md`). Đánh giá: `EXP=E2 bash tools/aplus/eval_aplus2.sh`.
