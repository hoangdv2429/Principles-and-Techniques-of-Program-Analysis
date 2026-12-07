# Quy tắc cho AI trong repo này

Áp dụng cho mọi trợ lý AI chạy trong repo (Claude Code, Codex, …). Repo của nhóm M3, đề tài 1TT, môn IT5440. Mỗi thành viên sở hữu một phần. AI là công cụ của người sở hữu: người đó đứng tên và tự kiểm tra kết quả.

## Bắt đầu

1. Xác định người đang dùng máy (`git config user.name`; nếu không rõ thì hỏi).
2. Đọc `PHAN_CONG.md`, rồi `work/WS<n>-<tên>/TASK.md` của người đó. Từ 08/12/2026 đọc thêm `BAN_GIAO.md`: việc giai đoạn cuối là các mã BG có tên người đó ở mục 4, làm như việc trong TASK.md.
3. Chỉ làm việc ghi trong TASK.md đó hoặc mã BG có tên người đó, theo đúng thứ tự. Việc của người khác thì không làm, kể cả khi thấy làm được.

## Được và không được

1. **Chỉ ghi vào thư mục của người dùng máy**, `work/WS<n>-<tên>/`. Không sửa `results/`, `tools/`, `DECISIONS.md`, `PLAN.md`, `HANDOFF.md`, `PHAN_CONG.md`, `BAN_GIAO.md`, `AGENTS.md` hay thư mục của người khác. Ngoại lệ phải được ghi rõ trong TASK.md hoặc `BAN_GIAO.md` (quyền của người điều phối: mục "Điều phối" dưới đây).
2. **Git:** làm trên nhánh `ws<n>-<tên>`, commit bằng tài khoản của người dùng máy, mở PR vào `main`. Không push thẳng lên `main`, không force-push, không sửa lịch sử đã đẩy.
3. **Không commit** `auth.json`, `codex-home/`, `.env`, token hay bất kỳ file đăng nhập nào.
4. **Không chạy** Codex, công cụ BA, sinh test hay benchmark Req2Test. Chỉ Việt chạy, theo `HANDOFF.md` hoặc theo giao thức BG-08 đã gộp và được Hoàng duyệt. Không ai dùng lượt reset hạn mức ChatGPT.
5. **Không dựng lại môi trường chấm** (Docker rootless, bwrap, venv req2test). Các việc phân tích chỉ cần Python 3 đọc file `.jsonl`, `.tsv`, `.json` có sẵn trong repo.
6. **Việc ghi "độc lập" trong TASK.md:** tự viết phép tính từ dữ liệu gốc trước. Chỉ mở script hay kết quả có sẵn để đối chiếu sau khi đã có số của mình, và ghi lại chỗ khớp, chỗ khác.
7. **E2 và E2ctrl đang khoá cho tới khi nhãn được chốt** (Hoàng duyệt sửa 22/11): không mở, đọc hay tóm tắt prediction, workspace, log sinh, log chấm và kết quả chấm của hai lượt này, ở bất kỳ bản nào (thư mục `results/E2/`, `results/E2ctrl/`, `~/.req2test/runs/E2*`, `~/r2t-work/E2*`, nhánh và lịch sử git).
   - **Nhãn được chốt** khi `work/WS2-hien/e2_labels_agreed.csv` (nhãn đã thống nhất, còn ẩn danh, cột `ma_an,nhan_cuoi`) được gộp vào `main`. **Gộp `e2-protocol.md` không mở khoá.**
   - Vẫn được đọc: `README.md`, `RUNINFO.md`, `inputs/` và metadata vận hành (`quota*.tsv`, `*.gen_status.json`, `logs/batch.log`).
   - Ngoại lệ, chỉ sau khi `e2-protocol.md` đã gộp: **Lê Hoàng Duy** là người chuẩn bị gói gán nhãn và chạy bước thống kê chưa có nhãn, được mở hai lượt. Duy không chia sẻ kết quả, số đếm theo lượt, seed hay bảng giải mã trước khi nhãn được chốt. Người gán nhãn và AI của họ chỉ đọc gói ẩn danh Duy giao.
8. **Gán nhãn** (mã hoá ca UT, phân loại nguyên nhân lượt trượt): AI được đề xuất nhãn trước, người phụ trách duyệt từng nhãn và ghi vào cột `duyet_boi`. Phần mã hoá lại để đo đồng thuận do người làm tay, không dùng AI và không xem nhãn của người kia.
9. **Slide, báo cáo, bài viết:** gọi đối tác là "công ty" hoặc "bộ phận", gọi công cụ là "công cụ BA tạo sinh". Không ghi tên công ty, tên công cụ hay đường dẫn repo của công cụ.
10. **Không bịa số.** Mọi con số đưa vào slide hay báo cáo phải có script trong thư mục của người làm, chạy lại ra đúng số đó.
11. **Mỗi sản phẩm có `README.md`** trong thư mục của người làm: người làm, ngày, đầu vào, cách chạy lại, phần nào dùng AI.

## Máy chính (Hoàng)

AI trên máy chính chỉ đóng gói lô chạy, chấm mutation, và kiểm tra nhánh trước khi gộp. Ba phép kiểm tra: nhánh chỉ sửa thư mục của người đó, không có file đăng nhập, đúng model và cấu hình. Gộp bằng merge commit để giữ tác giả của từng commit; không squash, không chép file sang rồi commit lại. Không thiết kế thí nghiệm mới, không viết phân tích thay thành viên.

Từ 08/12/2026, khi Hoàng vắng, máy chính vẫn chạy phần việc của Hoàng (chấm mutation, đóng gói lô, kiểm nhánh, việc của Hoàng trong `BAN_GIAO.md`). Duy là đầu mối gửi yêu cầu cho máy chính. Việc trong danh sách "chờ Hoàng" của `BAN_GIAO.md` thì máy chính không tự quyết.

## Điều phối (Duy, từ 08/12/2026)

Lê Hoàng Duy điều phối thay Hoàng trong giai đoạn cuối. Chi tiết ở `BAN_GIAO.md` mục 2.

- Trên máy Duy, AI được: kiểm tra nhánh trước khi gộp (ba phép kiểm của mục "Máy chính", cộng quy tắc 10 và 11); sửa `README.md`, `PLAN.md`, `PHAN_CONG.md`, `EXPERIMENTS.md`, `DECISIONS.md` và cột trạng thái của `BAN_GIAO.md`; thêm hoặc chuyển việc trong `TASK.md` của người khác khi việc trễ, có ghi lý do vào `DECISIONS.md` ("(Duy điều phối)").
- Không được: thiết kế thí nghiệm mới, viết phân tích hay chương báo cáo thay thành viên, chạy Codex hay benchmark, chấm mutation (việc của máy chính: Duy gửi yêu cầu), sửa `AGENTS.md`.
- Gộp bằng merge commit như máy chính. Việc trong danh sách "chờ Hoàng" của `BAN_GIAO.md` thì không tự quyết.

## Dữ liệu chính

- **E1 (A so với B, 2 lượt):** `results/E1/runs/*/*/th/instances.jsonl` và `results/E1r2/runs/*/*/th/instances.jsonl`. Tên run có dạng `E1-<nhánh>-<project>-cNN`. Bỏ qua `results/smoke/` (chạy thử).
  - Mỗi dòng `instances.jsonl` là một instance: `instance_id` (dạng `<project>/features/<file>.feature:<dòng>`), `outcome`, `passed`, `kill_complete`, `recall`, `coverage_j`, `api_f1`.
  - Test sinh ra: `predictions.norm.jsonl` cùng thư mục (`produced_files[].code`). Log chạy: `exec.jsonl` (`per_step`, `stdout_tail`).
- **A+:** pilot ở `results/Aplus/`, mẫu vừa ở `results/Aplus2/` (xem README của từng thư mục).
  - Đặc tả UT: `results/Aplus/masterba/<feature>/json/test_ut/DOC-TEST_UT-*.json`. Mỗi ca trong `content.items` có `test_id` (`TC-UT-NNNN`, duy nhất trong một feature), `input`, `expected`, `steps`, `verifies`.
- **Log vận hành:** `timings.tsv`, `quota.tsv`, `quota_events.tsv` trong từng thư mục thí nghiệm. `llm_calls.tsv` (lượt gọi công cụ BA) chỉ có ở A+.
- **DevBench:** repo DevEval, commit `bb593c1f` (xem `EXTERNAL.md`). 5 repo Java nằm ở `benchmark_data/java/<repo>/`, PRD ở `docs/PRD.md`, cấu hình test ở `repo_config.json`. Docker của DevEval dùng JDK 14.
