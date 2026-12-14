# BG-09 · Phần việc của máy chính

Người làm: Đỗ Việt Hoàng (máy chính). AI máy chính (Claude Code) viết script và chạy thử theo yêu cầu của Hoàng, 09/12/2026. Căn cứ: comment duyệt BG-08 của Hoàng trên PR #29, mục 4: BG-09 chỉ bắt đầu sau khi máy chính chạy thử trọn 1 instance (chạy thử cổng 2 và chấm đúng 10 mutant mẫu).

Thư mục này chỉ có công cụ chấm của máy chính. Không sinh test, không gọi model, không sửa harness, kit hay pool.

## Vì sao cần `slice_eval.py`

`req2test evaluate` chỉ lọc được theo instance (`--instances`), không chọn được tập mutant. Cổng 4 cần chấm đúng S_i (10 mutant đã khoá trong `work/WS6-viet/xac_nhan/mutant_sample.json`), không chấm toàn bộ G_i.

`slice_eval.py` chạy đúng lệnh `req2test evaluate --metrics all`, nhưng trong tiến trình của nó thay hai hàm đọc G_i (`mutate.kill_sets`, `score.reference`) để G_i thành G_i ∩ S_i. Harness, kit và pool trên đĩa không đổi.

- Trước khi chạy, script kiểm: mỗi instance có mẫu; mọi mutant mẫu thuộc G_i. Sai thì dừng.
- KC trong `instances.jsonl` của run này nghĩa là "diệt hết S_i", **không phải KC chính thức**. KC chính thức (trên mutant ngoài mẫu) tính từ lượt chấm full cuối.

## Hai lệnh cho mỗi lô (Duy gửi yêu cầu: nhánh hoặc commit, file predictions, danh sách ID, run-id)

```sh
cd ~/work && source ~/work/env.sh   # PATH tới Docker rootless, bwrap, venv như các script chấm cũ
# Cổng 2, chạy thử trên code đúng (harness có sẵn)
.venv/bin/req2test evaluate --predictions <preds.jsonl> --project <project> \
    --instances <ids.txt> --run-id <BG09-...-g2> --metrics exec
# Cổng 4, chấm đúng mẫu S_i, chỉ cho instance đã qua cổng 2
.venv/bin/python -I work/WS1-hoang/bg09-may-chinh/slice_eval.py \
    --predictions <preds.jsonl> --project <project> --instances <ids_pass.txt> \
    --sample work/WS6-viet/xac_nhan/mutant_sample.json \
    --run-id <BG09-...-g4> --receipt <receipt.json>
```

Receipt trả cho Việt: hash đầu vào, lệnh, thời gian, verdict từng cặp (kill, survived, dropped, missing), `warning` (có mutant sống), `status` (complete, incomplete, not_passed). Prediction phải ở định dạng đầu vào của `req2test evaluate` (khoá `instance_id`, `files`, ...), không phải `predictions.norm.jsonl`.

## Chạy thử 09/12 (`dryrun/`)

- Instance cũ, không thuộc mẫu BG-09: `python-docx/features/hlk-props.feature:27`, prediction của E1 lượt 1 nhánh A (`results/E1/predictions/A-python-docx-c06.jsonl`). Không tốn hạn mức, không chạm 40 instance held-out.
- Mẫu 10 mutant rút bằng cùng quy tắc của `pipeline.py sample` (seed 20261207) từ G_i có 98 mutant: `dryrun/sample.json`.
- Kết quả mong đợi lấy từ lượt chấm full của E1 trên đúng 10 cặp đó: `dryrun/expected_E1.json`.
- Log: `dryrun/dryrun.log`; receipt: `dryrun/receipt_g4.json`; kết quả so sánh: mục dưới.

- Chạy thêm 1 instance algorand-sdk (Java, engine mutation khác): `algorand-sdk/features/unit/v2indexerclient_responses.feature:55`, prediction E1 lượt 1 nhánh A c06; đầu vào và kết quả ở `dryrun/algorand/`.

### Kết quả (09/12/2026)

| Instance | Cổng 2 (exec) | Cổng 4 (10 mutant mẫu) | Khớp chấm full E1 từng cặp | Thời gian cổng 2 / cổng 4 |
|---|---|---|---|---|
| python-docx `hlk-props.feature:27` | pass | 9 diệt, 1 sống → cảnh báo | 10/10 | 54 giây / 78 giây |
| algorand-sdk `v2indexerclient_responses.feature:55` | pass | 9 diệt, 1 sống → cảnh báo | 10/10 | 3 phút 21 giây / 8 phút 44 giây |

- `slice_eval.py` chỉ chạy đúng 10 cặp đã khoá (`mutate: ... 10 G pairs`), receipt `status: complete`.
- Thời gian là của 1 instance, gồm cả dựng môi trường mỗi lần; lô 5 instance dùng chung một lần dựng.
- Hai lần chạy hỏng trước đó đã ghi trong `dryrun/dryrun.log`: dùng nhầm `predictions.norm.jsonl` (sai định dạng), và quên nạp `env.sh`. Lỗi đọc `exec.jsonl` (khoá `item_id`) của script đã sửa trước khi lấy kết quả trên.
- Kết luận: máy chính chạy được cổng 2 và cổng 4 theo giao thức BG-08 cho cả hai project. Điều kiện mục 4 trong comment duyệt PR #29 đã đạt.

## Lô thật BG-09

- `g2_receipt.py <request.json> <run_dir> <log_dir> <out.json>`: đọc `exec.jsonl` của harness, ghi receipt cổng 2 theo các trường Việt yêu cầu trong request (lệnh, hash đầu vào kiểm lại, thời điểm, rc, outcome và log từng instance, phân loại lỗi test hay lỗi hạ tầng). Không chấm lại.
- Mỗi lô một thư mục `runs/<run-id>/`: `start.txt`, `end.txt`, `seconds.txt`, `rc.txt`, `evaluate.log`, `receipt_g2.json` (hoặc `receipt_g4.json`).
- 10/12: `BG09-python-docx-b01-gates-initial-g2-20261210`, theo `work/WS6-viet/xac_nhan/bg09/requests/python-docx-b01-g2.json` (Hoàng gộp #35 thay Duy đang bận). Hash 7 đầu vào khớp request.
- `g4_survivors.py <receipt_g4.json> <run_dir_th> <out.json>`: từ receipt cổng 4 và `cache/manifest.json` của harness, xuất vị trí (file, dòng, cột), toán tử và diff (`original` → `mutated`) của các mutant **sống trong S_i**. Không chấm lại, không xuất mutant ngoài mẫu. Đầu ra `survivors_g4.json` cạnh receipt, là phản hồi cho phiên sửa G4 của Việt.
- 10/12: `BG09-python-docx-b01-gates-initial-g4-20261210`, theo `work/WS6-viet/xac_nhan/bg09/requests/python-docx-b01-g4.json` (PR #38, Hoàng đồng ý chạy). Năm hash đầu vào (predictions, ids, mutant_sample, effective_pools, pool_sources) trên đĩa khớp request; ID mutant từng instance khớp đúng `sampled_mutant_ids`. rc=0, 71 giây, cả 50 cặp có kết quả xác định (0 dropped, 0 missing). Cảnh báo ở 3/5 instance; chi tiết từng cặp trong `receipt_g4.json`, survivor trong `survivors_g4.json`. Đây là KC trên S_i, không phải KC chính thức.
- 10/12: `BG09-python-docx-b01-gates-after-g4-g2-20261210`, cổng 2 cho 3 instance đã qua phiên sửa G4, theo `work/WS6-viet/xac_nhan/bg09/requests/python-docx-b01-g2-after-g4.json` (request SHA `e8894499…`). PR #38 chưa gộp nên chạy trong git worktree tạm tại commit `1c3b080` của `ws6-viet`, đúng lệnh trong request (đường dẫn tương đối tính từ gốc worktree); harness, venv, kit dùng chung với máy chính. Bảy hash đầu vào khớp; `mutant_sample`, `effective_pools`, `pool_sources` và `tools/` trùng `main`. rc=0, 64 giây, 3/3 pass, không lỗi hạ tầng.
- 10/12: `BG09-python-docx-b02-gates-initial-g2-20261210`, cổng 2 lô b02 nhánh gates (bản sinh đầu), theo `work/WS6-viet/xac_nhan/bg09/requests/python-docx-b02-g2.json` (request SHA `32ba7dc3…`), chạy cùng cách trong worktree tạm tại commit `d03e131` của `ws6-viet`. Bảy hash khớp; file đóng băng và `tools/` trùng `main`. rc=0, 44 giây, 5/5 pass, không lỗi hạ tầng.
- 10/12, bốn request cùng đợt (commit `a9cca4d` của `ws6-viet`, worktree tạm như trên), chạy tuần tự bằng một script lặp đọc `command` từ từng request. Lần gọi đầu hỏng vì shell zsh không có `mapfile`, lệnh chấm chưa chạy (rc=126 trong 0,2 giây); đã xoá thư mục rỗng và chạy lại bằng bash. Mọi hash đầu vào khớp; ID mutant của hai lượt cổng 4 khớp `sampled_mutant_ids`; cả hai lượt cổng 4 dùng đúng bản đã qua cổng 2 (b01 sau sửa: nội dung `files` trùng `python-docx-b01-g4-repair-check.jsonl`; b02: cùng đường dẫn và hash với request G2).
  - `BG09-python-docx-b01-gates-after-g4-g4-20261210`: chấm lại cùng S_i cho 3 instance sau sửa. rc=0, 74 giây, 30/30 cặp xác định, không còn cảnh báo.
  - `BG09-python-docx-b02-gates-initial-g4-20261210`: rc=0, 76 giây, 50/50 cặp xác định, cảnh báo 3/5 instance; survivor ở `survivors_g4.json`.
  - `BG09-python-docx-b03-gates-initial-g2-20261210`: rc=0, 52 giây, 5/5 pass.
  - `BG09-python-docx-b04-gates-initial-g2-20261210`: rc=0, 53 giây, 4/5 pass; `cmt-mutations.feature:7` là lỗi test (bước assert thất bại), không phải lỗi hạ tầng.
  - `BG09-python-docx-b03-gates-initial-g4-20261210` (request gửi 22:20, commit `3f596dd`): rc=0, 79 giây, 50/50 cặp xác định, cảnh báo 1/5 instance (`txt-font-props.feature:62`, 8 mutant sống); dùng đúng bản đã qua cổng 2.

### Chấm full pool (KC chính thức)

- `full_receipt.py <request.json> <run_dir_th> <log_dir> <out_dir>`: chép nguyên `instances.jsonl`, `exec.jsonl`, `mutation.baseline.jsonl`, `summary.json` của harness, gộp outcome từng cặp (instance, mutant) vào `mutation.jsonl`, ghi `receipt_full.json` (lệnh, rc, thời gian, hash đầu vào kiểm lại, tóm tắt từng instance, chi phí máy các lượt cổng cùng lô và nhánh tách khỏi lượt full). Không tính chỉ số chính (G_i trừ S_i): việc của Việt, Duy kiểm độc lập.
- Kèm `report.txt` là output của `req2test report --run-id <run-id>` theo `report_command` trong request.
- 10/12: `BG09-python-docx-b01-gates-final-20261210` và `BG09-python-docx-b01-control-final-20261210`, theo `requests/python-docx-b01-{gates,control}-full.json` (commit `109f41a` của `ws6-viet`, worktree tạm như trên), chạy tuần tự. Trước khi chạy đã kiểm: hash 6 đầu vào và `final_lock` khớp; bản cuối gates gồm 3 instance sau sửa (trùng bản đã qua G2/G4 sau sửa) và 2 instance bản đầu; control khác bản gates đầu ở cả 5 instance (độ giống dòng 0,47–0,74). Mỗi lượt rc=0, khoảng 210 giây, 645 cặp. Outcome 50 cặp S_i của gates trong lượt full khớp 50/50 với các receipt cổng 4 (không có mâu thuẫn sample/full).
- Script lặp gọi nhầm `g2_receipt.py` sau lượt full (KeyError `static_input`, không ghi file). Receipt full lập lại bằng `full_receipt.py`.

### Chạy request từ nhánh chưa gộp

- `run_requests.sh`: với `WT` là git worktree tại commit chứa request (`git worktree add --detach <WT> <commit>`, symlink `.venv` của máy chính vào WT), chạy nguyên trường `command` của từng request, ghi start/end/seconds/rc/evaluate.log vào `runs/<run-id>/`, rồi lập receipt theo trường `stage` (`g2` → `g2_receipt.py`, `g4` → chép `receipt_g4.json` và `g4_survivors.py`, `full` → `full_receipt.py` và `report_command`). Bản đầu chọn loại receipt theo tên request nên hai request `*-g2-after-g4` bị lập nhầm sang nhánh G4 (lệnh chấm đã chạy đúng, chỉ bước receipt sai); đã lập lại receipt G2 cho hai run đó và sửa script chọn theo `stage`.
- 10/12, ba request cổng 2 kiểm lại (commit `44b7e97` của `ws6-viet`), hash khớp, rc=0:
  - `BG09-python-docx-b02-gates-after-g4-g2-20261210`: 3/3 pass, 57 giây.
  - `BG09-python-docx-b03-gates-after-g4-g2-20261210`: 1/1 pass, 52 giây.
  - `BG09-python-docx-b04-gates-after-g2-g2-20261210`: 1/1 pass (`cmt-mutations.feature:7` sau sửa G2), 51 giây.
- 10/12, ba request cổng 4 (commit `89fe68b` của `ws6-viet`), chạy bằng `run_requests.sh`. Hash và `sampled_mutant_ids` khớp; bản chấm ở từng instance trùng nội dung `files` của bản đã qua cổng 2 gần nhất. rc=0, 74–76 giây mỗi run, mọi cặp xác định.
  - `BG09-python-docx-b02-gates-after-g4-g4-20261210`: chấm lại cùng S_i 3 instance sau sửa, 30/30 diệt, hết cảnh báo.
  - `BG09-python-docx-b03-gates-after-g4-g4-20261210`: chấm lại cùng S_i 1 instance sau sửa, 10/10 diệt, hết cảnh báo.
  - `BG09-python-docx-b04-gates-after-g2-g4-20261210`: cổng 4 lần đầu của b04 (sau sửa G2), cảnh báo 3/5 instance; survivor ở `survivors_g4.json`.
- 10/12: full pool lô b02 và b03, hai nhánh (commit `46e005e` của `ws6-viet`), chạy tuần tự bằng `run_requests.sh`. Trước khi chạy đã kiểm: hash và `final_lock` khớp; bản cuối gates ở từng instance trùng bản đã qua cổng 4 gần nhất; control khác bản gates cuối ở mọi instance. Bốn run rc=0, 227–245 giây; b02 745 cặp, b03 694 cặp mỗi nhánh. Outcome 50 cặp S_i của gates trong lượt full khớp 50/50 với receipt cổng 4 ở cả hai lô.
- 10/12: `BG09-python-docx-b04-gates-after-g4-g2-20261210` (commit `3b0a3e2`), cổng 2 kiểm lại 3 instance b04 sau sửa G4: hash khớp, rc=0, 50 giây, 3/3 pass.
- 10/12: `BG09-python-docx-b04-gates-after-g4-g4-20261210` (commit `b9aa7b1`), chấm lại cùng S_i 3 instance b04 sau sửa G4: hash và mẫu khớp, bản chấm trùng bản đã qua cổng 2 sau sửa, rc=0, 78 giây, 30/30 cặp xác định; `txt-parfmt-props.feature:118` vẫn còn 1 mutant sống (cảnh báo giữ nguyên), hai instance kia 10/10.
- 10/12: full pool lô b04, hai nhánh (commit `6ba9943` của `ws6-viet`). Đã kiểm hash, `final_lock`, bản cuối gates trùng bản đã qua cổng 4 gần nhất ở từng instance, control khác gates. Hai run rc=0, khoảng 210 giây, 631 cặp mỗi nhánh. Outcome 50 cặp S_i của gates trong lượt full khớp 50/50 với receipt cổng 4. Xong full pool cả bốn lô python-docx.

### Lô algorand-sdk

- 13/12 (giờ +07; UTC 12/12 18:39–18:52): cổng 2 bản sinh đầu nhánh gates bốn lô `algorand-sdk-b01`…`b04`, theo `requests/algorand-sdk-b0{1,2,3,4}-g2.json` trên PR #57, chạy bằng `run_requests.sh` trong worktree tạm tại commit `4851069` của `ws6-viet` (chứa cả bốn request). Trước khi chạy đã kiểm: nhánh chỉ sửa `work/WS6-viet/`, không có file đăng nhập; model và cấu hình đúng `giao_thuc.md` mục 3 (Codex 0.161.0, gpt-6.1-sol, test mức high, công cụ BA mức medium, một worker); `tools/`, `mutant_sample.json`, `effective_pools.jsonl`, `pool_sources.json` trùng `main`; file ids trùng danh sách instance của request. Receipt kiểm lại 7 hash đầu vào, khớp cả bốn lô; SHA request khớp dấu BG09 trong comment của Việt. `v2indexerclient_paths` dừng ở 22 call vật lý (trong trần Hoàng duyệt ở comment 7622784995 trên #38), nên 4 instance `:290`, `:204`, `:171`, `:213` vẫn ở trong lô.
  - `BG09-algorand-sdk-b01-gates-initial-g2-20261212`: rc=0, 190 giây, 1/4 pass; `v2algodclient_paths.feature:25`, `:238` và `v2indexerclient_paths.feature:290` là lỗi test.
  - `BG09-algorand-sdk-b02-gates-initial-g2-20261212`: rc=0, 184 giây, 5/5 pass.
  - `BG09-algorand-sdk-b03-gates-initial-g2-20261212`: rc=0, 215 giây, 3/4 pass; `v2indexerclient_paths.feature:171` là lỗi test.
  - `BG09-algorand-sdk-b04-gates-initial-g2-20261212`: rc=0, 182 giây, 4/5 pass; `v2algodclient_paths.feature:177` là lỗi test.
  - Không có lỗi hạ tầng, timeout hay thiếu kết quả ở cả bốn lô.
- 13/12: bốn request của PR #59 (Việt), chạy bằng `run_requests.sh` trong worktree tạm tại merge commit `68dbb80` trên `main` (Hoàng đồng ý gộp và chạy). Trước khi chạy đã kiểm: nhánh chỉ sửa `work/WS6-viet/`, không có file đăng nhập; lệnh sinh của ba lô g2 trùng các lô đã gộp (Codex 0.161.0, gpt-6.1-sol, high, một worker, timeout 1800), chỉ khác đường dẫn; 26 hash đầu vào của bốn request khớp; `tools/` trùng `main`. Chạy tuần tự, không lỗi hạ tầng, timeout hay thiếu kết quả.
  - `BG09-algorand-sdk-b02-gates-initial-g4-20261212`: rc=0, 705 giây, 50/50 cặp xác định (47 diệt, 3 sống); ID mutant từng instance khớp đúng `sampled_mutant_ids`. Cảnh báo ở 2/5 instance (`v2indexerclient_responses.feature:124` 2 mutant sống, `:15` 1 mutant sống); survivor ở `survivors_g4.json`. Đây là KC trên S_i, không phải KC chính thức.
  - `BG09-algorand-sdk-b01-gates-after-g2-g2-20261212`: cổng 2 sau phiên sửa, rc=0, 178 giây, 3/3 pass.
  - `BG09-algorand-sdk-b03-gates-after-g2-g2-20261212`: rc=0, 163 giây, 1/1 pass (`v2indexerclient_paths.feature:171`).
  - `BG09-algorand-sdk-b04-gates-after-g2-g2-20261212`: rc=0, 162 giây, 1/1 pass (`v2algodclient_paths.feature:177`).
- 13/12: ba request G4 của PR #65 (Việt), chạy bằng `run_requests.sh` trong worktree tạm tại merge commit `119c63d` trên `main` (Hoàng đồng ý gộp và chạy). Trước khi chạy đã kiểm: nhánh chỉ sửa `work/WS6-viet/`, không có file đăng nhập, không có phiên sinh mới; 15 hash đầu vào khớp; `tools/` và file đóng băng trùng `main`; danh sách instance G4 của mỗi lô đúng bằng các instance đã qua cổng 2, và nội dung `files` trùng đúng bản đã qua cổng 2 (bản sinh đầu hoặc bản sau sửa). Chạy tuần tự; mọi cặp có kết quả xác định (0 dropped, 0 missing); ID mutant từng instance khớp `mutant_sample.json`. Đây là KC trên S_i, không phải KC chính thức.
  - `BG09-algorand-sdk-b01-gates-after-g2-g4-20261213`: rc=0, 615 giây, 40/40 cặp diệt, không cảnh báo.
  - `BG09-algorand-sdk-b03-gates-after-g2-g4-20261213`: rc=0, 602 giây, 39 diệt, 1 sống; cảnh báo 1/4 instance (`v2indexerclient_responses.feature:65`).
  - `BG09-algorand-sdk-b04-gates-after-g2-g4-20261213`: rc=0, 673 giây, 47 diệt, 3 sống; cảnh báo 2/5 instance (`v2algodclient_paths.feature:120` 1 sống, `v2indexerclient_responses.feature:115` 2 sống). Survivor ở `survivors_g4.json` của từng run.
- 13/12: bốn request của PR #67 (Việt), chạy bằng `run_requests.sh` trong worktree tạm tại merge commit `f1c17f2` trên `main` (Hoàng đồng ý gộp và chạy). Trước khi chạy đã kiểm: nhánh chỉ sửa `work/WS6-viet/`, không có file đăng nhập; lệnh chạy hai phiên sửa G4 (b03, b04) trùng các lô đã gộp, chỉ khác đường dẫn; 26 hash đầu vào khớp, kiểm lại tại merge commit; `tools/` và file đóng băng trùng `main`; bản cuối gates b01 trùng đúng bản đã chấm G4 (không cảnh báo nên không sửa G4); bản control b01 đã có trên `main`, không đổi, khác gates ở cả 4 instance; G2 sau sửa G4 đúng các instance có cảnh báo G4. Chạy tuần tự, không lỗi hạ tầng, timeout hay thiếu kết quả.
  - `BG09-algorand-sdk-b03-gates-after-g4-g2-20261213`: rc=0, 171 giây, 1/1 pass (`v2indexerclient_responses.feature:65`).
  - `BG09-algorand-sdk-b04-gates-after-g4-g2-20261213`: rc=0, 184 giây, 2/2 pass (`v2algodclient_paths.feature:120`, `v2indexerclient_responses.feature:115`).
  - `BG09-algorand-sdk-b01-gates-final-20261213`: chấm full pool, rc=0, 1126 giây, 155 cặp, mọi outcome xác định; outcome 40 cặp S_i trong lượt full khớp 40/40 với receipt G4 (`BG09-algorand-sdk-b01-gates-after-g2-g4-20261213`).
  - `BG09-algorand-sdk-b01-control-final-20261213`: chấm full pool, rc=0, 651 giây, 82 cặp, mọi outcome xác định (2 instance trượt trên code đúng nên không chấm mutation).
  - Không tính KC_ngoài (việc của Việt, Duy kiểm độc lập); hai `receipt_full.json` kiểm lại hash đầu vào, khớp.
- 13/12: hai request G4 sau sửa G4 của PR #69 (Việt), chạy bằng `run_requests.sh` trong worktree tạm tại merge commit `fc5df89` trên `main` (Hoàng đồng ý gộp và chạy). Trước khi chạy đã kiểm: nhánh chỉ sửa `work/WS6-viet/`, không có file đăng nhập, không có phiên sinh mới; 10 hash đầu vào khớp; `mutant_sample.json`, `effective_pools.jsonl`, `pool_sources.json` trùng `main`; candidate G4 trùng đúng từng byte bản đã qua cổng 2 sau sửa G4 (`BG09-algorand-sdk-b0{3,4}-gates-after-g4-g2-20261213`); receipt G2 Việt chép vào `receipts/main-machine/` trùng bản gốc. Chạy tuần tự; mọi cặp xác định; ID mutant từng instance khớp `mutant_sample.json`. Đây là KC trên S_i, không phải KC chính thức.
  - `BG09-algorand-sdk-b03-gates-after-g4-g4-20261213`: rc=0, 394 giây, 10/10 cặp diệt (`v2indexerclient_responses.feature:65`, trước sửa 1 sống), hết cảnh báo.
  - `BG09-algorand-sdk-b04-gates-after-g4-g4-20261213`: rc=0, 458 giây, 19 diệt, 1 sống. `v2indexerclient_responses.feature:115` 10/10 diệt (trước sửa 2 sống). `v2algodclient_paths.feature:120` vẫn 1 sống, đúng mutant trước sửa (`de5bf54e3f394f8b`, `Query.java:45`, ConstantReplacement); theo `giao_thuc.md` đã hết phiên sửa G4, giữ bản cuối kèm cảnh báo.
- 13/12 (chạy bù): request G2 sau sửa G4 lô b02, Việt gửi trong comment trên PR #65 (commit `5d14ab2`), máy chính bỏ sót khi chạy #65. Chạy bằng `run_requests.sh` trong worktree tạm tại `8bf3dd9` trên `main`. Trước khi chạy đã kiểm: 7 hash đầu vào khớp; file ids và prediction đúng 2 instance của request; lệnh phiên sửa G4 b02 (`predictions/jobs/algorand-sdk-b02-gates-g4/provenance-01.json`) trùng phiên sửa G4 b03, b04 đã kiểm ở #67, chỉ khác đường dẫn.
  - `BG09-algorand-sdk-b02-gates-after-g4-g2-20261213`: rc=0, 173 giây, 2/2 pass (`v2indexerclient_responses.feature:124`, `:15`). Không lỗi hạ tầng, timeout hay thiếu kết quả.
- 13/12: năm request của PR #73 (Việt), chạy bằng `run_requests.sh` trong worktree tạm tại đầu nhánh `2631ee2` của `ws6-viet`; PR gộp sau khi chạy (`6768299`), `work/WS6-viet/`, `tools/` và script chấm ở merge commit trùng bản đã chạy. Trước khi chạy đã kiểm: nhánh chỉ sửa `work/WS6-viet/`, không có file đăng nhập; SHA năm request khớp dấu BG09 trong comment; hash đầu vào và `final_lock` khớp; `tools/`, file đóng băng, `slice_eval.py`, `full_receipt.py`, `g4_survivors.py` trùng `main`. Bản cuối gates ở từng instance trùng bản đã chấm G4 gần nhất. Bản cuối control trùng bản sinh đầu của phiên mới (`algorand-sdk-b0{3,4}-control-initial`), khác gates ở mọi instance; lệnh sinh trùng phiên control b01 (Codex 0.161.0, gpt-6.1-sol, high, một worker, timeout 1800); task control trùng task sinh đầu nhánh gates ở mọi trường, không có phản hồi lọt sang. Chạy tuần tự, không lỗi hạ tầng, timeout hay thiếu kết quả.
  - `BG09-algorand-sdk-b02-gates-after-g4-g4-20261213`: G4 sau sửa G4, rc=0, 476 giây, 20/20 cặp diệt (`v2indexerclient_responses.feature:124` trước sửa 2 sống, `:15` trước sửa 1 sống), hết cảnh báo. Candidate trùng từng byte bản đã qua G2 sau sửa G4; ID mutant khớp `mutant_sample.json`. Đây là KC trên S_i, không phải KC chính thức.
  - `BG09-algorand-sdk-b03-gates-final-20261213`: full pool, rc=0, 912 giây, 118 cặp, mọi outcome xác định; tập mutant từng instance đúng bằng `effective_pools.jsonl`. Outcome 40 cặp S_i khớp 40/40 với receipt G4 gần nhất.
  - `BG09-algorand-sdk-b03-control-final-20261213`: full pool, rc=0, 652 giây, 82 cặp (`v2indexerclient_paths.feature:171` trượt trên code đúng nên không chấm mutation).
  - `BG09-algorand-sdk-b04-gates-final-20261213`: full pool, rc=0, 980 giây, 134 cặp, mọi outcome xác định. Outcome 50 cặp S_i khớp 50/50 với receipt G4 gần nhất (gồm mutant `de5bf54e3f394f8b` của `v2algodclient_paths.feature:120` vẫn sống, như cảnh báo đã giữ).
  - `BG09-algorand-sdk-b04-control-final-20261213`: full pool, rc=0, 657 giây, 85 cặp (`v2algodclient_paths.feature:120`, `:177` trượt trên code đúng nên không chấm mutation).
  - Không tính KC_ngoài (việc của Việt, Duy kiểm độc lập). Còn full pool lô b02 (chờ request của Việt sau G4 này).
- 14/12 (đêm 13/12): hai request full pool lô b02 của PR #77 (Việt), chạy bằng `run_requests.sh` trong worktree tạm tại đầu nhánh `afc61dd` của `ws6-viet` (PR chưa gộp). Trước khi chạy đã kiểm: nhánh chỉ sửa `work/WS6-viet/`, không có file đăng nhập; SHA hai request khớp dấu BG09 trong comment; hash đầu vào và `final_lock` khớp; `tools/`, file đóng băng, `full_receipt.py` trùng `main`. Bản cuối gates ở từng instance trùng bản đã chấm G4 gần nhất (`:124`, `:15` bản sau sửa G4; ba instance còn lại bản sinh đầu). Bản cuối control (đã có trên `main`) trùng bản sinh đầu phiên control b02, khác gates ở mọi instance; task control trùng task sinh đầu nhánh gates; lệnh sinh trùng các phiên control khác. Receipt G4 b02 Việt chép vào `receipts/main-machine/` trùng bản gốc. Chạy tuần tự, không lỗi hạ tầng, timeout hay thiếu kết quả.
  - `BG09-algorand-sdk-b02-gates-final-20261213`: full pool, rc=0, 844 giây, 105 cặp, mọi outcome xác định; tập mutant từng instance đúng bằng `effective_pools.jsonl`. Outcome 50 cặp S_i khớp 50/50 với receipt G4 gần nhất.
  - `BG09-algorand-sdk-b02-control-final-20261213`: full pool, rc=0, 815 giây, 105 cặp, mọi outcome xác định (cả 5 instance qua code đúng).
  - Không tính KC_ngoài (việc của Việt, Duy kiểm độc lập). Xong full pool cả bốn lô algorand-sdk.
