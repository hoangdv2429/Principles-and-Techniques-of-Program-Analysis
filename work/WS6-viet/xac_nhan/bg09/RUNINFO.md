# BG-09 · Lượt xác nhận trên máy Việt

**Cập nhật 10/12 tối (chưa chạy model):** Hoàng xác nhận G4 b01 có 50/50 outcome xác định, 3/5 cảnh báo; sửa G4 tối đa một lần cho đúng ba ID, rồi G2 và đúng S_i. Nguồn [PR #38 comment 7582074200](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7582074200), receipt nguồn commit ff6940b trên WS1 (runner nhập và kiểm hash). Hoàng giữ cap BA 20 cho v2algodclient_responses; hai ID :55 (b01), :95 (b03) ghi BA không hoàn tất trong trần, không sinh cả hai nhánh, không chọn thay. Mẫu gốc 40 giữ nguyên; 38 cặp vận hành / 76 prediction ban đầu; hai lô còn 4 ID. Chi phí BA vẫn tính và báo riêng, không coi hai ID là pass hoặc kill. Ledger adapter snapshot 20 dòng: 336492 input và 31816 output token (chưa đối chiếu token_count cuối phiên, không dùng làm số chính thức). Quyết định nguyên văn trong receipts/owner_ba_cap_decision_20261210.json. Sửa runner điều phối, không chạy thực nghiệm, không sửa giao thức đóng băng hay cấu hình quyền. AI hỗ trợ code; Việt kiểm thử và tự khởi chạy.

**Runner liên tục từ 14:48 ngày 10/12:** tmux `bg09-ws6-continuous`; hướng dẫn
và lệnh resume ở `VAN_HANH_RESUME.md`. `runs/continuous_checkpoint.json` và
`runs/live_status.json` là trạng thái cập nhật, các số bên dưới là snapshot có
thời điểm. Kiểm môi trường lần resume đạt (release-20261210T074844Z), gồm
test_pipeline/preflight, Codex 0.161.0, kit/pool, bwrap và hai runtime có sẵn.
Không dựng môi trường. Request G4 b01 đã bàn giao PR #38, SHA request
`3471176b0973ae3f22e92df131224953b50f054030fdcb6c2045a2662643b410`;
delivery ledger ngăn gửi lại. G2 5/5 không sửa. Một worker BA/sinh/sửa;
giữ thứ tự/dependency mỗi lô và task sinh đầu riêng khỏi feedback lô khác.


**Resume 10/12 sau 14:20 — trạng thái mới thay phần mô tả lịch sử bên dưới:**
PR #35 đã merge `961c77f6c21ac1be521be72bc4d501e879bd742f`. Hoàng duyệt gối đầu
tại comment `7578243997`, nhưng bác chuyển sandbox: giữ nguyên cấu hình thực
nghiệm cũ trong bwrap. `async_approval.json` ghi đúng hai phạm vi này; giao thức
và approval gốc không sửa. Các thử nghiệm cấu hình chưa áp đã được lưu archive,
không dùng cho sinh/sửa. Nếu execution review không cho chạy cấu hình cũ, cung
cấp lệnh runner đầy đủ để Việt chạy, không đổi cờ để né.

Đã kiểm 11 feature BA done và một feature dở detail. Log thực tế của
`algorand-sdk--v2indexerclient_responses`, call-14 là provider capacity (stderr
rỗng, lỗi nằm trong JSON stdout), không phải quota; worker cũ phân loại thiếu.
Chỉ resume detail từ checkpoint và dùng một retry hạ tầng trong cap 20, không
chạy lại BRD/SRS/basic hoặc feature đã done. Quota cuối quan sát 14:00 là
primary 45%, secondary 71%; ghi timestamp, không coi đó là truy vấn quota trực tiếp.

G2 `python-docx-b01` đạt 5/5, bảy input hash/ID khớp. Receipt PR #37 chưa merge
khi nhập nhưng có xác nhận Hoàng; nguồn commit `6036010d6bd204e451d25ba2cd6eb578d8dd8d59`
đã lưu cùng byte/hash. Không dùng phiên sửa G2. Request G4 đã chuẩn bị cho đúng
50 cặp của S_i, giữ nguyên prediction hash; tiếp tục các lô khác khi chờ máy chính.

Cập nhật phiên tiếp tục 10/12 sau 11:04: `origin/main` mới `2eaaf89` có đối chiếu
kit máy chính, không có receipt sandbox mới cho lô đầu ở các nguồn đã kiểm.
PR #35 chưa merge. Lưu căn cứ lời Hoàng do Việt truyền đạt, chưa coi là approval
sửa giao thức. Đang đề nghị Hoàng duyệt gối đầu giữa lô và cấu hình sandbox an toàn.
Phần chuẩn bị BA/task còn lại được chạy bằng worker checkpoint riêng; không sinh
lại năm feature đã done, không sửa năm prediction gates hiện có. Xem checkpoint,
journal và status.py để biết tiến độ thực, không suy từ dòng mô tả đầu phiên này.

- Người chạy: Trần Tuấn Việt (git viettt), nhánh ws6-viet.
- Khởi động kiểm tra 09/12/2026; phiên BA đầu từ 22:27:40 +07.
- Protocol merge: `2e0602f2355704bf9ff83ddfbaa8d83fdef13a61` (PR #29).
- Máy chính dry-run merge: `3c5665235f113431e332a12b48d57affe78853a1` (PR #33).
- Approval: `../approval.json`; bằng chứng GitHub nguyên văn và metadata merge ở
  `receipts/github_approval.json`.
- Runner Codex 0.161.0; gpt-6.1-sol medium cho BA, high cho sinh/sửa test;
  Plus của Việt, không reset hạn mức. Plan Plus và model/effort xác minh thêm
  từ session BA mới; `receipts/quota_latest.json` ghi timestamp số quota.
- Benchmark `c0d7138f408bb7935d2c82e0fed82884f519b199`, checkout sạch.
- Máy, kernel, RAM và đĩa: `receipts/release-20261209T152032Z/host.json`;
  SHA binary và các nguồn: summary, frozen_manifest và runtime_hashes cùng thư mục.
- `test_pipeline.py` và `preflight.py` exit 0, log gốc trong receipt release.
- Runtime Python/Java probe exit 0 ngoài sandbox công cụ; các lần thử trong và
  ngoài sandbox đều giữ log. Không cài lại, nâng cấp hoặc dựng môi trường chấm.
- `receipts/dryrun_comparison.json` đối chiếu từng cặp và mẫu dry-run máy chính.
- Mẫu/lịch/pool/cổng/chỉ số/kiểm định giữ nguyên; receipt release chứng minh byte
  hiện tại trùng commit đóng băng và hash kit khớp pool_sources.
- Đầu vào mới: `inputs/`, `intake/`, provenance và script tái lập; feature gốc
  lấy từ archive view, task TH chỉ lọc ID, không dùng prediction smoke.
- Tiến độ thực tế: chạy `python3 -B work/WS6-viet/xac_nhan/bg09/status.py` từ gốc
  repo; output lưu vào `receipts/status.json`. Không coi tiến độ này là kết quả KC.
- Cập nhật 10/12: năm feature BA của lô đầu hoàn tất, tổng 64 lượt gọi, từng
  feature dưới trần 20. Nguồn: attempts.jsonl và status.py. Task builder đã kiểm
  task A+ giữ nguyên requirement, chỉ thêm một fact UT; hai nhánh dùng chung task.
- Sinh gates bắt đầu 10/12 07:59:51 +07. Lần đầu có bốn prediction, một lỗi
  provider capacity không có prediction. Một retry hạ tầng riêng, cùng task và
  model, thành công; năm bản cuối ở `predictions/initial/python-docx-b01/gates/resolved.predictions.jsonl`.
  Bốn bản hợp lệ lần đầu không bị thay; log/session/lượt lỗi đều giữ lại.
- Cổng tĩnh hoàn tất; request sandbox năm instance ở `requests/python-docx-b01-g2.json`,
  kèm hash thực tế và run-id. Tạm dừng tại cổng 2 chờ máy chính qua Duy. Control,
  sửa G2/G4, sample/full mutation, các lô sau và phân tích chưa chạy.
- Yêu cầu G2 đã đăng trong PR #35, mention Duy lúc 10/12 08:16:21 +07, artefact
  commit `3ca9784306a9b2494e2e11412c19bcc418d42956`. Receipt giao gửi giữ URL và hash.
  GitGuardian báo một giá trị `authAddr` là Generic High Entropy Secret; đối chiếu
  upstream xác nhận fixture địa chỉ công khai khớp nguyên tệp và checksum hợp lệ.
  Bằng chứng đã lưu; chờ Duy xử lý finding và merge, rồi chuyển máy chính chạy G2.
- Cổng 2 sandbox, slice mutation và full scoring: máy chính làm sau yêu cầu qua
  Duy. Chưa có dữ liệu chấm BG-09; chưa phân tích chính, chưa có `ket_qua.md`.

Ghi chú vận hành: script chuẩn bị ban đầu dừng khi kiểm source_view như một enum
và khi chưa ánh xạ đường dẫn feature Java trong archive. Đã sửa cách đọc cấu trúc
đầu vào; không có phiên model nào ở hai bước lỗi đó. Header intake Algorand đã
đối chiếu lại đúng mẫu Aplus2 trước khi dùng; receipt riêng ghi hash trước/sau.
Các bản chép session đầu lấy thêm session lân cận theo mtime; khi xuất BA,
`export_ba.py` nối đúng một session bằng nội dung prompt và không cộng các bản
chép lặp vào chi phí. Không thay đổi prompt, phản hồi hay artefact gốc.

**11/12 resume fix (no new model calls):** machine-main confirmed all four python-docx full pools finished in [PR38 comment 7593133937](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7593133937). Local BRD `v2indexerclient_paths` interrupted by operator STOP after 3 completed calls, then duplicate intake CLI exits. Original log/ledger at d963d88, owner diagnosis [7591479345](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7591479345). Patch reuses verified identical intake and keeps remaining original BRD round budget, existing 20-call cap, native checkpoints and log history. Effective schedule already excludes only :55 and :95 under owner decision 7582074200; no additional exclusion. AI-assisted code; Viet runs offline checks and launches locally.

**11/12 orphan BRD recovery (no model calls):** the last CLI resume at 08:25 +07 failed before model with "run RUN-0001 does not exist". The pinned master-ba source supplied by Viet shows end-of-run summary/tasks/mailbox are required by native Team.reopen and were not persisted at STOP. Scoped recovery in orphan_brd.py validates the exact original three calls, saved draft, checkpoint token count and frozen intake; saves original checkpoint evidence and reconstructs in-memory native Team state with two spent rounds and max three. Missing task/mailbox history is explicitly recorded as unavailable. Native writer/QA/gates/finalization are unchanged; the remaining writer round starts from the saved draft, not a fresh BRD. Future STOP before a call goes through native LLMError, no ledger entry. No shared source/configuration change and no added budget. Local offline check required before launching.

**Deviation and owner decision 11/12 (PR38 comment [7609862099](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7609862099)):** STOP was between writer2 and QA2; prior recovery called writer3 with empty rejection reasons, causing invalid calls 04–05 (83,456 tokens). Both count against 20, quarantined from artifacts; native logical writer3 does not count because invalid. Owner explicitly retains all four affected instances, and prior two paired exclusions remain. Resume original call03 draft SHA 7b478e2f3e93eb1a8d15d2418df1330ba2781dbdfd324f1eb850cec1b6a6d3f2 at QA2, then at most writer3+QA3 only with actual QA2 feedback. Preserve original and quarantined evidence, no reset, no changed source pin/model/budget. AI-assisted recovery implementation; local check and operator launch required.

12/12 owner decision: https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7622784995. For v2indexerclient_paths only, calls 04/05 excluded from cap (still physical cost); 18 valid / 20 physical before pending Detail QA. Physical 21/22 only, native same-round QA on exact calls19/20. If a call 23 is required, stop and apply owner-approved symmetric exclusions in a separately verified schedule update. No model/prompt/pin/reset changes. AI-assisted runner patch, Viet verifies offline before launch.

12/12 local preflight correction: RUN-0004 native summary/checkpoint round=1, 139706 stage tokens, both draft hashes match physical calls 19/20; transcript 013-round-1-submit_qa_report-request.txt is the pending QA. Four writer/test calls were exchanges within one native round. Resume argument --rounds 2 restores max_rounds=3, not a grant of new rounds; QA-only path remains in round 1, no writer/UT calls. No physical call was consumed by the failed read-only preflight.
