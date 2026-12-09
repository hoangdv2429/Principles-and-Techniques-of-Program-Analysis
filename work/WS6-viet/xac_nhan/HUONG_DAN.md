# Pipeline và tái lập BG-08/BG-09

Người làm: Trần Tuấn Việt · 07/12/2026 · AI hỗ trợ viết và kiểm mã. Python 3 + Git; chỉ bước xuất metadata nén dùng zstd đã có. Không cài package, dựng môi trường hay gọi model trong BG-08.

## A. Tái lập ngay, không tiêu hạn mức

Từ gốc repo, trên nhánh ws6-viet, worktree sạch trước chạy:

```sh
python3 -B work/WS6-viet/xac_nhan/audit_data.py --eval /home/recollector/.req2test/data/dataset-v1.1/eval.jsonl
python3 -B work/WS6-viet/xac_nhan/history.py
python3 -B work/WS6-viet/xac_nhan/export_pools.py --kits /home/recollector/.req2test/kits
python3 -B work/WS6-viet/xac_nhan/pipeline.py plan
python3 -B work/WS6-viet/xac_nhan/pipeline.py sample work/WS6-viet/xac_nhan/effective_pools.jsonl
```

Script chỉ ghi vào thư mục xac_nhan. Mỗi lệnh phải exit 0; không chạy lệnh sau nếu lệnh trước lỗi. Dùng `git diff --check`, so hash các đầu ra với bản commit; danh sách file lịch sử có hash ở source_inventory.json. Nếu dữ liệu mới được thêm vào main, audit có thể đổi danh sách: đây là lý do dừng và duyệt lại trước sinh, không sửa mẫu ngầm. Không tái chạy audit ghi đè bản khóa sau khi BG-09 bắt đầu.

`audit_data.py` kiểm ID/syntax JSON và lập inventory, không chứng nhận logic chấm, không kiểm mọi tệp nhị phân/log phiên. `history.py` kiểm duplicate trong mỗi run và đếm outcome/Pass/KC; có cùng IID giữa nhiều run là lặp có chủ đích. `export_pools.py` chỉ giải nén metadata kit, không gọi harness. Mẫu mutant đã đóng băng trong mutant_sample.json; máy chính phải đối chiếu pool_sources.json với kit thực tế trước chấm. Khác hash thì dừng.

## B. Cửa mở BG-09 — chỉ sau Hoàng duyệt và merge main

1. Việt tự rà giao thức, 40 ID, ngân sách và code; mở PR nhánh ws6-viet vào main. Duy kiểm phạm vi, thông tin đăng nhập, cấu hình, nguồn số và README. Hoàng đã duyệt có điều kiện ngày 09/12 tại PR #29; Duy kiểm bản sửa chỉ số chính và threats rồi merge bằng merge commit. Không coi việc tạo PR, lời đồng ý của Duy hay merge riêng giao thức cũ là duyệt chạy.
2. Copy approval.example.json thành approval.json trong WS6. Điền người duyệt **Đỗ Việt Hoàng**, thời điểm duyệt và tham chiếu bằng chứng duyệt; `decision=approved`, commit đầy đủ chứa giao thức đã merge và SHA256 từng file mà preflight.FILES yêu cầu. Người vận hành ghi theo quyết định thật, không để AI tự ký. Đây là bản ghi duyệt, không phải chữ ký xác thực tự động.
3. Chạy `python3 -B work/WS6-viet/xac_nhan/preflight.py work/WS6-viet/xac_nhan/approval.json`. Script kiểm commit thuộc main, nội dung hiện tại giống commit, hash và cấu hình. Nó không sinh test hoặc chứng thực người điền JSON; phải đối chiếu approval với review thật.
4. Kiểm runtime hiện có: Codex 0.161.0, benchmark c0d7138, model high, Plus của Việt, máy/CPU/RAM/kernel, kit/runtime hashes. Không lấy cấu hình máy hiện tại làm cấu hình lịch sử. Không in auth/token. Không dựng lại Docker/bwrap/venv; thiếu môi trường báo người điều phối.
5. Trước mọi BA/sinh/sửa BG-09, máy chính phải chạy thử trọn 1 instance (sandbox cổng 2 và chấm chính xác 10 mutant trong mẫu khóa), có receipt gồm command, run-id, ID và outcome từng mutant, hash slice. Duy gom yêu cầu theo lô 5 instance, riêng lượt smoke một instance là điều kiện mở chạy. Chưa có receipt đạt thì báo Hoàng và dừng; không tự đổi thiết kế.

## C. Luồng tác nghiệp sau cửa duyệt

Các bước dưới là hợp đồng vận hành, cần người chạy và máy chính phối hợp; script BG-08 không tự gọi model hoặc benchmark. Không dùng `gen_only.sh` cho BG-09: các job cũ chỉ biết Aplus2r2/E2 và có thể ghi results/push tự động.

| Bước | Ai | Đầu vào → đầu ra | Điều kiện tiếp tục |
|---|---|---|---|
| 0 | Việt | approval + nguồn → preflight đạt, RUNINFO mới | Duyệt thật, merge main, khớp hash, receipt thử máy chính đạt |
| 1 | Việt | heldout.jsonl + feature gốc → intake, BA UT, traceability | Một UT/feature dùng chung hai nhánh; medium; lưu mọi llm_calls/timings |
| 2 | Việt | task TH cho đúng heldout.ids + UT → common.Aplus.tasks.jsonl | Đúng ID; task A chỉ thêm một fact; Gherkin/Examples giữ nguyên |
| 3 | Việt | schedule + common tasks → initial prediction hai nhánh | Sinh độc lập; một worker; log phiên/model/quota; không cherry-pick |
| 4 | Việt/Duy/máy chính | gates initial → static + sandbox receipts → một repair nếu cần | Cổng 2 theo giao thức; chỉ candidate cuối pass mới tới bước 5 |
| 5 | Duy/máy chính/Việt | sample khóa + candidate → sampled outcomes → một repair nếu báo | Không dùng mutant ngoài mẫu; kiểm lại cổng 2 và cùng mẫu |
| 6 | Việt | control initial, gates cuối → final predictions + provenance | Khóa SHA256 trước chấm full, giữ mọi phiên trung gian |
| 7 | Duy/máy chính | final hai nhánh + IDs → full instances/exec/mutation | Máy chính chấm và gửi dữ liệu qua quy trình nhóm |
| 8 | Việt, Duy độc lập | full scores + receipts → final_rows, số chính/phụ | Hoàn tất 40 cặp; Duy chưa mở analysis.json của Việt trước tính riêng |

Task TH có thể lấy từ kho task đầy đủ trong results/smoke (lọc đúng heldout.ids, đối chiếu scenario với heldout.jsonl), không phải lấy các prediction smoke. Nếu cần xuất task bằng CLI hiện có sau duyệt: `req2test tasks --split eval --project <project> --view th --out <WS6 task file>`. Không phải chạy benchmark; không đưa gold test body vào task. Dùng đường truy vết của `tools/aplus/aplus_tasks.py` để thêm fact, lưu meta fallback-all. Đầu vào BA giữ format Aplus2, không sửa prompt BA khi xem kết quả mới. Trần 20 lượt gọi/feature gồm QA/retry.

Đối với phiên sinh đầu, adapter hiện có là `tools/overnight/gen.py --branch Aplus --tasks <batch.tasks.jsonl> --out <WS6 outdir> --workers 1 --label <BG09-arm-project-batch> --logdir <WS6 logs> --max-resets 0`. Lệnh tốn quota, **chỉ chạy sau cửa duyệt**. `--max-resets 0` hạn chế vòng tự chờ của runner; không phải cơ chế ngăn tài khoản dùng reset thủ công. Hết quota thì dừng, chờ khung tự nhiên và resume; không chọn lại prediction đã hợp lệ.

Phiên sửa cũng dùng task Aplus với **một fact bổ sung** gồm candidate hiện tại, cảnh báo/feedback theo đúng cổng và yêu cầu sửa dưới đây, không sửa driver chung. Lưu task repair riêng, không ghi đè common task. Chỉ áp prediction vào produced_files hợp lệ; không copy source sửa trong workspace model sang evaluator. Prompt sửa cố định:

> Preserve the original Gherkin and all Examples as the acceptance contract. Repair only the generated test files. Do not change production code, features, dependencies or the expected behavior to match an implementation. Use the attached candidate and gate feedback to fix framework/API usage or add assertions justified by the scenario. If feedback conflicts with the contract, retain the contract and report the conflict. Return test files using the original output schema.

Lời nhắc này + JSON feedback được gắn sau fact UT; BA UT giữ nguyên. Mỗi cổng chỉ một phiên sửa, cả trường hợp output sửa lỗi. Compile/binding/test fail vẫn tính kết quả thật. Phiên sửa cần source visibility TH như phiên đầu; feedback là khác biệt can thiệp có chủ đích.

Kiểm tĩnh dùng `python3 -B work/WS6-viet/xac_nhan/gates.py <static_input.jsonl>` (schema trong docstring). Chỉ đưa Python files cho project Python và Java files cho Java. Sandbox máy chính chạy đúng scenario/Examples, `req2test evaluate --metrics exec` theo run-id mới, không dùng full mutation. Mutation chọn lọc không có CLI `--k` trong harness hiện tại: gửi máy chính danh sách cặp từ mutant_sample.json để đóng gói slice bằng engine sẵn có. **Không chạy full rồi giả làm chi phí k=10, không tự sửa kit/pool/harness chung.** Máy chính cần giao command, run-id, hash slice và outcome receipts; chưa có khả năng chạy slice thì dừng trước BG-09, báo Duy/Hoàng, không dựng môi trường mới. BG-08 chuẩn bị danh sách/hợp đồng slice, chưa thực thi hoặc xác minh runtime của slice.

Chấm full cuối dùng CLI hiện có trên máy chính: `req2test evaluate --predictions <final.jsonl> --project <project> --instances <project.ids> --run-id <BG09-arm-project-final> --workers 3 --metrics all`, sau đó `req2test report --run-id <same-id>`. Không chạy lệnh này trong BG-08. Chấm full các candidate trước sửa riêng chỉ để đo chỉ số phụ, sau khi final đã khóa; không trả kết quả đó về agent. Chi phí chấm reference phụ phải tách chi phí vận hành cổng.

## D. Hợp đồng artefact và phân tích

Tất cả sản phẩm mới trong `work/WS6-viet/xac_nhan/bg09/`: inputs/, intake/, specs/, predictions/{initial,g2,g4,final}/, logs/, requests/, receipts/, runs/, RUNINFO.md. Mỗi bản ghi nối `instance_id, arm, batch, stage, attempt, task_sha256, prediction_sha256, session_id, timestamp, run_id`. Lưu command, exit code, log và chi phí; không chỉ lưu cờ done. Chi phí token từ phiên cuối đã nối đúng ID, thiếu để null. Dữ liệu gốc máy chính khi giao chép vào WS6, ghi hash và đường dẫn nguồn.

`final_rows.jsonl`: đúng một dòng mỗi ID/arm (80 dòng), trường `instance_id, arm, passed, kill_complete, mutant_outcomes, mutation_status, infrastructure_excluded, tokens, generation_seconds, gate_seconds, scoring_seconds`. `kill_complete` là KC toàn bộ G_i; `mutant_outcomes` là object ánh xạ chính xác từng mutant ID của effective G_i sang `failed` (diệt) hoặc `passed` (sống), từ score thô, không có ID ngoài pool. Không gộp/ghi đè ID trùng khi chuẩn hóa. Boolean JSON thật; token/time thiếu là null. Lỗi sinh hoặc test không pass có passed=false, KC=false, mutation_status=not_run và mutant_outcomes={}; pass cần mutation_status=scored và đủ outcome toàn G_i, không timeout/unknown. Hạ tầng chưa giải quyết không được chuẩn hóa thành lỗi test. Script tính KC_ngoài từ G_i trừ S_i cho cả hai nhánh, kiểm hash pool, mẫu khóa và đối chiếu KC toàn bộ; không nhập tay KC_ngoài. Chi phí mỗi dòng gồm mọi lần sinh/sửa/retry của chính nhánh đó, gate time gồm tĩnh+sandbox+sample, scoring time là full reference cuối; ghi thời gian chờ và BA chung riêng, không cộng hai lần. Export từ score thô và receipts, không tự gõ kết quả đã suy ra.

`g4_reference.jsonl`: candidate **trước sửa**, chỉ test đã pass, schema của secondary.py. `full_KC` tham chiếu full chấm cùng candidate hash; mọi sampled outcome đúng sample đã khóa, không lấy bản sau sửa để gán nhãn bản trước. Xuất thêm nhãn hợp đồng và người duyệt; script không thay người duyệt. Dòng chưa review hoặc sample thiếu có unknown riêng.

```sh
python3 -B work/WS6-viet/xac_nhan/pipeline.py analyze work/WS6-viet/xac_nhan/bg09/final_rows.jsonl
python3 -B work/WS6-viet/xac_nhan/secondary.py work/WS6-viet/xac_nhan/bg09/g4_reference.jsonl
```

Không chạy hai lệnh phân tích trên dữ liệu giả rồi gọi là kết quả BG-09. `analysis.json` chưa có trong gói BG-08. `analysis.json` phân biệt `delta_KC_outside_sample` (chính, kèm p/KTC/quyết định) với `delta_KC_full_descriptive` (phụ, không kiểm định); `arms` báo KC ngoài mẫu, KC toàn bộ và recall ngoài mẫu trung bình trên test pass, kèm mẫu số. Duy đọc score/receipts thô và tự viết phép tính trước xem file này. Kết quả chỉ được ghi ket_qua.md sau đủ số chính, CI, false alarms, cost, deviations và biên bản đối chiếu của Duy.
