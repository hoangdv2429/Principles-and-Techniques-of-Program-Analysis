# BG-09 resume trên máy Việt

Người làm: Trần Tuấn Việt · 10/12/2026. AI hỗ trợ kiểm checkpoint, đối chiếu receipt và viết runner; Việt chịu trách nhiệm vận hành. Đầu vào: giao thức/hash gốc, approval BG-08, quyết định Hoàng tại PR #35, schedule và artefact đã có. Không thay thiết kế thí nghiệm.

PR #35 merge `961c77f6c21ac1be521be72bc4d501e879bd742f`. Comment `7578243997` phê duyệt gối đầu giữa lô, đồng thời yêu cầu **giữ cấu hình cũ trong bwrap**. Token `APPROVE_BG09_ASYNC 2dbe23b893f34b2316c579bbb22317fd34f2bdaf5c72bf7c42e45379e122a8c1` được ghi trong `async_approval.json`, liên kết byte/hash bản ghi API thật. Không áp `operations_order.patch`; không dùng `safe_drive.py`; bản đề xuất cấu hình không được chấp nhận được bảo toàn ở archive. Giao thức gốc và hash không sửa.

```sh
cd /home/recollector/work
python3 -B work/WS6-viet/xac_nhan/bg09/continuous.py --detach
```

Runner dùng tmux `bg09-ws6-continuous`, log riêng `logs/unattended/continuous.log`, checkpoint `runs/continuous_checkpoint.json`, số thực tế `runs/live_status.json`. Chạy lại command chỉ nối tiếp; không tạo worker thứ hai. Không chạy đồng thời launcher BA cũ. Dừng có kiểm soát bằng tạo `runs/STOP`; bỏ marker chỉ khi người vận hành thực sự muốn resume. Không đổi quyền/sandbox để vượt lỗi; nếu cơ chế approval từ chối cấu hình cũ thì Việt tự chạy command trên, giữ nguyên cấu hình được duyệt.

Một flock chung giữ tối đa một worker BA/sinh/sửa. Trước model: kiểm approval bổ sung, `preflight.py`, `verify_release.py` (gồm `test_pipeline.py` và kit/runtime/hash), probe runtime đã có. Không cài hay dựng môi trường. BA bỏ qua stage `.ok`, xác minh export, dùng checkpoint native với số round còn lại; 20 call/feature. Lỗi capacity được đọc từ JSON stdout, chỉ một retry hạ tầng không có prediction; quota chờ cửa sổ tự nhiên có timestamp tin cậy, không reset. Không có timestamp thì lưu checkpoint và dừng.

`machine_flow.py` giữ dependency nội bộ mỗi lô: nhánh trước hoàn tất theo schedule rồi nhánh sau; G2 trước G4; tối đa một phiên sửa mỗi cổng. `model_jobs.py` dùng nguyên driver TH/bwrap và `gen.CODEX_ARGS`, high, 1 worker, 1800 giây/instance, `--max-resets 0`, không tự retry lỗi thường. Task sinh đầu chỉ là task A+ đã khóa của lô, không thêm feedback lô khác. Mỗi task sửa riêng thêm candidate/feedback đúng cổng và prompt cố định. Mọi prediction hợp lệ được giữ; trước retry bảo toàn log/state/workspace lỗi. Job gián đoạn đang `running` mà chưa đủ prediction phải đối chiếu tiến trình/session trước khi chạy lại.

`collect_receipts.py` fetch origin, chỉ nhập receipt G2/G4 cho run-id đã yêu cầu từ main/nhánh WS1; không checkout hoặc sửa thư mục WS1. Giữ byte gốc, hash, source commit và log kèm. Receipt G2 phải đúng request/input hashes/ID, không hạ tầng; receipt G4 phải đúng prediction, ID, mẫu, đủ 10 outcome xác định/instance, verdict nhất quán. Không chọn receipt thuận lợi khi kết quả mâu thuẫn. Incomplete/drop/timeout giữ unknown.

Đầu ra sẵn sàng được commit/push `ws6-viet`, request chuyển Duy/Hoàng qua PR đang mở, marker SHA chống gửi trùng. Receipt/delivery đã có không gửi lại. Publisher dùng credential helper Git hiện có trong bộ nhớ, không ghi/in token, không xin thêm scope; nếu không dùng được thì lưu `requests/outbox/` cho connector GitHub xử lý. Chỉ stage WS6, dừng nếu index có việc khác hoặc phát hiện pattern đăng nhập. Không push main/force/cherry-pick.

Lô chờ receipt không chặn lô khác. Sau khi hai nhánh mỗi lô khóa final hash, runner bàn giao full scoring riêng; không lấy full feedback sửa prediction. Khi chỉ còn chờ receipt, runner poll mỗi 120 giây; log/checkpoint giữ rõ trạng thái. Các lỗi feature/candidate riêng được ghi và thử phần độc lập còn lại; lỗi provider toàn cục phải dừng. Chưa tự phân tích chính hoặc nhận thay việc kiểm chứng độc lập của Duy.

Kiểm không gọi model:

```sh
.venv/bin/python -B work/WS6-viet/xac_nhan/bg09/test_operations.py
python3 -B work/WS6-viet/xac_nhan/test_pipeline.py
python3 -B work/WS6-viet/xac_nhan/preflight.py work/WS6-viet/xac_nhan/approval.json
```

Các số trong test pipeline là dữ liệu kiểm mã, không phải kết quả BG-09. `test_operations.py` kiểm receipt thực b01 không sinh lại/gửi trùng, cùng các trường hợp sample sai, hash sai, survivor thiếu warning và dropped không được thành kill.

## Compact log publication

Fresh checkout: run `python3 -B work/WS6-viet/xac_nhan/bg09/log_archive.py --restore` before preflight/resume. Original raw paths remain local; publisher refreshes three archives at checkpoints. See logs/README.md. Do not remove STOP until offline checks pass.

## 10/12 evening: direct unattended resume

Start from the human operator's terminal, not an interactive Codex chat. After checking the stopped worker and offline tests, remove STOP intentionally and launch the existing tmux command. No model, sandbox, worker count, cutoff, prompt or repair limit change. Ready executable jobs in frozen batch order take priority, then BA. Poll independent receipts despite blocked features. Record quota wait separately; use STOP-aware natural 90%/97% guard at each BA call and executable-job launch. The original one-worker batch driver can process multiple instances in a launch: proactive quota control is job-boundary, not per-instance. Actual quota errors are quarantined/reconciled as before; natural resume only with reliable metadata. Unknown failure stays blocked. Two IDs excluded by explicit Hoang decision PR #38 comment 7582074200; original 40 IDs and schedule unchanged, operational target 38 pairs / 76 initial predictions. Restore raw logs before fresh-checkout resume. Offline tests must pass before launch.

## 11/12: BRD intake reuse after operator STOP

`v2indexerclient_paths` stopped immediately before QA at attempt 4 (three completed model calls: two writer calls and one QA). The subsequent CLI errors were intake conflicts, not model calls. Sources: original `20261210T080711Z-brd.log` / ledger at commit d963d88, Hoang PR38 comment 7591479345. Verify the original and stored intake SHA256; add `--reuse-intake` even when a prior run has no team-summary. If a native BRD checkpoint exists, resume its original run within the remaining rounds. Without one, reuse the identical intake with at most the one unspent writer round; preserve partial artifacts, no reset, no new call budget. No completed stage rerun. Existing 20-call feature cap still applies. Test offline with `python3 -B work/WS6-viet/xac_nhan/bg09/test_brd_resume.py` before resuming. Native master-ba workspace is local and must be preserved. If the native CLI rejects a checkpoint, do not delete it or silently start a new run.

## 11/12: exact orphan recovery (supersedes fallback above)

Pinned master-ba Team.reopen requires team-summary, team-tasks and mailbox, written at the end of a run. STOP interrupted RUN-0001 before QA2, leaving a valid checkpoint but no end files. The subsequent CLI exit ("run RUN-0001 does not exist") consumed no model calls. The original ledger SHA and response SHA are pinned in orphan_brd.py. Verify the checkpoint draft equals call-03, its round=2 and pre-QA feedback=[], the exact three call ledger, token count and both intake copies. The scoped in-memory Team.reopen shim carries only real checkpoint fields; missing tasks/mailbox are explicitly unavailable, not fabricated. Preserve original checkpoint bytes and provenance receipt. Native run_brd and run_writer_review then use the draft as start in the remaining third writer round (native resume does not jump directly to QA). No new run, no changed prompts/gates, no reset, no extra rounds, existing 20-call cap. Future operator STOP before a call is translated to native LLMError to allow finalization. Unknown or mismatched recovery fails closed. Before launch run the local offline check with the pinned BA Python: PYTHONPATH=master-ba/src tools/aplus/.venv/bin/python -B work/WS6-viet/xac_nhan/bg09/orphan_brd.py --check. This imports actual native schemas and reconstructs Team in memory, no LLM, no workspace mutation. Do not create missing native summary or delete original run. AI-assisted recovery, Viet reviews the receipt.

## 11/12 late morning: owner-approved QA2 correction (supersedes the prior orphan shim)

Hoang PR38 comment 7609862099: retain four instances, quarantine calls 04/05 (83,456 tokens) but count all physical calls toward 20; native recovery incorrectly skipped QA2 and called writer with empty feedback. `qa_recovery.py --check` validates source pin, hashes, original call03 and original checkpoint, native Git isolation and quarantine scope; no model/no mutation. At launch archive all invalid native run records/questions to the receipt ZIP, verify hashes, remove only derived invalid active files, preserve native Git history with a local quarantine commit. Keep original round1/2 transcripts, original draft and same run ID. Locally replay call03 into native loop without invoking or charging a model; first live call must be QA2; if blocking, writer3 receives nonempty actual QA feedback then QA3. Native gate/review/finalize unchanged. No extra writer rounds, no sample change. Invalid 04/05 outputs never feed later stages. If any local precondition fails or a corrective call already started but did not finalize, stop and inspect, never reset or force retry. Run `python3 -B work/WS6-viet/xac_nhan/bg09/test_qa_recovery.py` and `PYTHONPATH=master-ba/src tools/aplus/.venv/bin/python -B work/WS6-viet/xac_nhan/bg09/qa_recovery.py --check` before launch.

Local preflight follow-up: feature-native Git root contains an existing untracked `templates/` directory and no tracked/staged changes (operator status output). Permit only `?? templates/` at the feature root; reject every other change, reject a symlink, and leave templates untouched. The remaining quarantine checks, source pin, model and budget are unchanged.

## 11/12: consolidated publication and local-only logs

User requested one work-round commit rather than repeated pushes. Only new machine requests requiring remote scoring and terminal/explicit blocked handoffs are published; per-job, per-BA, delivery-only and receipt polling checkpoints stay local. Pending delivery retries reuse the existing published request commit. The raw archive ZIPs/manifest and verbose workspace logs are ignored; previous versions are recoverable by immutable Git blob index `receipts/log_archive_baseline.json` at 91cce711862a65444685598a4badbdc7c108213f. Before resuming after pull, run `log_archive.py --restore` then `--verify` with worker stopped; the runner checks live archive/ledger availability. Preserve new local raw evidence until the final separately reviewed bundle; no history rewrite, no change to frozen protocol or current cap/owner decision. Do not launch while waiting for Hoang's new cap decision.

## 12/12: owner-approved Detail QA-only continuation

PR38 comment 7622784995 supersedes the cap treatment for this one feature: 20 physical / 18 valid calls; calls 04–05 excluded only from cap, included in all costs. Native Detail checkpoint must equal call19/20, RUN-0004 round 1, gates passed before QA. Operator's actual native summary/checkpoint/transcript listing confirms all four writer/test calls were exchanges inside round 1 (139,706 tokens), not two native rounds. CLI --rounds 2 preserves the original native max_rounds=3 (summary.rounds+more_rounds); the QA-only loop never enters another round or calls a writer. `detail_qa_resume.py --check` in the pinned BA interpreter is read-only, verifies the exact local checkpoint, ledger and pending QA transcript. Native reopen and same-round `_review` only, first QA prompt byte-identical to the original blocked request; no writer or UT generation. At most two QA physical calls (21/22). If another model call is needed, stop and report; owner has authorized paired removal of four instances at that boundary, not yet applied in effective_schedule. No automatic repeat of a started continuation. Old halt is preserved by verified rename. Do not remove STOP until check passes. New raw logs remain local, prior evidence and all costs retained. PR38 merged; continue from main, new PR on next actual handoff.
