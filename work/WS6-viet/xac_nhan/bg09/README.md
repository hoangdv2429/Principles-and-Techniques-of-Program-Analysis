# BG-09 · Hồ sơ vận hành WS6

Runner resume hiện tại: xem [VAN_HANH_RESUME.md](VAN_HANH_RESUME.md),
`runs/continuous_checkpoint.json`, `runs/live_status.json` và log
`logs/unattended/continuous.log`. Các đoạn tiến độ dưới đây là snapshot lịch sử;
đối chiếu checkpoint/ledger/prediction thực tế trước mỗi resume. PR #38 đã gửi
yêu cầu G4 b01, không gửi trùng.

**Trạng thái mới của lần resume sau 14:20 ngày 10/12:** PR #35 đã merge; gối đầu
đã được Hoàng duyệt tại comment `7578243997`, không cần xin lại. Quyết định cũng
yêu cầu giữ cấu hình cũ trong bwrap, không chuyển workspace-write. Các mô tả
"chờ duyệt" và probe sandbox bên dưới là lịch sử của phiên trước, không còn là
cửa chặn. `async_approval.json` và `async_activation.py` kiểm bằng chứng thật,
hash đề xuất đã merge và hash adapter cũ; không sửa approval/giao thức gốc.

Receipt G2 lô đầu đã được kiểm và nhập vào `receipts/main-machine/`; không cần
sửa G2. Request tiếp theo: `requests/python-docx-b01-g4.json` và `.md`, đúng 10
mutant/instance đã khoá. BA hiện có 11/14 feature done, một feature dở detail
do capacity ở QA; dùng checkpoint/ledger thực tế để resume, không chạy lại stage done.

**Tiếp tục 10/12 lúc 11 giờ:** đã fetch `origin/main` tới `2eaaf89` và kiểm các
nhánh máy chính/PR #35; chưa thấy receipt G2 mới được công bố. Chỉ dẫn Hoàng lúc
11:04 do Việt truyền đạt đã ghi nguồn trong `receipts/resume_20261210.json`.
Đề xuất gối đầu ở `van_hanh_song_song_de_xuat.md` và patch chưa áp
`operations_order.patch`; chưa tự coi là amendment đã được duyệt.

Phần BA/task preparation vẫn hợp lệ theo bước 1–2 gốc và chạy độc lập receipt:
`python3 -B work/WS6-viet/xac_nhan/bg09/unattended_prepare.py --detach`.
Worker tmux `bg09-ws6-prepare`, lock chống chạy trùng, chỉ xử lý feature chưa done,
resume stage dở từ checkpoint mà không tăng round/call cap, giữ sandbox read-only.
Quota chỉ chờ cửa sổ tự nhiên theo metadata; không reset. Feature cần quyết định
QA/ngân sách được giữ pending, các feature độc lập khác vẫn được chuẩn bị.
Lỗi provider/hạ tầng chưa giải quyết hoặc quota không rõ reset thì dừng an toàn.
Log: `logs/unattended/worker.log`, journal: `logs/unattended/events.jsonl`,
checkpoint: `runs/prepare_checkpoint.json`. `runs/STOP` dừng trước model call tiếp.

Lệnh sinh cũ hiện fail closed vì có flag bypass sandbox. Chưa sinh thêm nhánh/lô
cho tới khi cấu hình an toàn và thứ tự gối đầu được kiểm, duyệt và ghi receipt.

Người phụ trách: Trần Tuấn Việt (git viettt). Bắt đầu 09/12/2026, nhánh ws6-viet.
AI ChatGPT hỗ trợ kiểm tra, viết script vận hành và lưu bằng chứng; BA sinh đặc tả
theo cấu hình đóng băng. Việt chịu trách nhiệm review. Phân tích cuối và kiểm chứng
độc lập của Duy chưa thực hiện.

**Trạng thái 10/12: chờ máy chính chạy sandbox cổng 2.** Lô `python-docx-b01`
đã có năm prediction gates và báo cáo tĩnh. Yêu cầu: `requests/python-docx-b01-g2.json`.
Chưa sinh control, chưa sửa theo cổng, chưa chấm mutation hoặc phân tích kết quả.
Yêu cầu đã đăng trong [PR #35](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/35),
có mention Duy; receipt giao gửi ở `receipts/request_delivery.json`. Chưa có xác nhận
Duy chuyển máy chính hoặc receipt G2. GitGuardian có cảnh báo Generic High Entropy
Secret ở trường Examples `authAddr` của feature Algorand. Đã đối chiếu nguyên tệp
với upstream công khai tại commit gốc, khớp hoàn toàn và checksum địa chỉ Algorand
hợp lệ; bằng chứng ở `receipts/gitguardian_fixture_review.json`. Duy cần xử lý
finding qua quyền maintainer trước merge; không sửa fixture, bypass check hay lịch sử git.

Giao thức giữ nguyên tại `../giao_thuc.md`, commit merge
`2e0602f2355704bf9ff83ddfbaa8d83fdef13a61`. Bản ghi `../approval.json` chép quyết định
thật của Hoàng từ [comment duyệt](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/29#issuecomment-7555114985),
không phải AI tự ký. Bằng chứng GitHub và hai merge commit nằm ở
`receipts/github_approval.json`; bản chép receipt/log dry-run có nguồn ở
`receipts/release-*/dryrun/`.

Tái kiểm không gọi model (từ gốc repo):

```sh
python3 -B work/WS6-viet/xac_nhan/test_pipeline.py
python3 -B work/WS6-viet/xac_nhan/preflight.py work/WS6-viet/xac_nhan/approval.json
python3 -B work/WS6-viet/xac_nhan/bg09/verify_release.py
python3 -B work/WS6-viet/xac_nhan/bg09/status.py
python3 -B work/WS6-viet/xac_nhan/bg09/verify_handoff.py
```

`verify_release.py` đọc toàn bộ file BG-08 và mọi hash trong inventory, đối chiếu
eval/mẫu/lịch, pool kit thực tế, receipt dry-run và phiên bản binary mà runner dùng.
Mỗi lần ghi thư mục receipt mới, kèm command, rc, thời gian và log; không ghi đè
file đóng băng. Script này không chạy runtime probe, model hoặc test benchmark.
Runtime probe riêng đã lưu command/rc ở `receipts/runtime_preflight*.json`, log ở
`logs/runtime-preflight-*.log`. Probe ban đầu bị sandbox công cụ chặn NETLINK_ROUTE;
chạy lại ngoài sandbox đạt cho cả hai project, không dựng môi trường mới.

`prepare_inputs.py` lấy task TH đúng ID từ catalog smoke, kiểm requirement bằng
eval đã khóa; chỉ đọc feature gốc trong archive view, không đọc gold body.
`inputs/provenance.json` ghi archive member, nguồn catalog, hash feature và intake.
Intake giữ format cũ, bốn dòng header; task A nguyên vẹn, UT sẽ chỉ thêm một fact
bằng bộ truy vết có sẵn. Không tái chạy prepare_inputs để ghi đè sau khi có provenance.

`run_feature.py <key>` là lệnh **tốn quota**. Chỉ chạy sau cửa duyệt và runtime đạt.
Nó chạy tuần tự BRD → SRS → basic → detail bằng `ba_guard.py`, dùng nguyên adapter,
schema và prompt BA cũ, model gpt-6.1-sol medium, timeout 1800 giây/lượt. Guard ghi
start trước mọi lần gọi, không cho vượt 20 lượt/feature; lỗi model/hạn mức tạo
`halt.json`, dừng, không tự retry hay reset. Phản hồi sai schema vẫn đi qua gate BA
trong cùng trần đã khóa. Prompt, response, session gốc và receipt mỗi lần ở
`logs/ba/<feature>/call-NN/`, chi phí adapter ở `logs/llm_calls.tsv`.
Các worktree BA cục bộ ở `specs/<key>/` được ignore vì có Git riêng; artefact cần
bàn giao phải xuất ra `specs/export/` trước commit, bỏ `.git` và `.masterba`.

`export_ba.py <key>` chép project BA vào snapshot có timestamp, ghi hash từng
file, nối session theo đúng prompt và giữ nguyên các bản chép/log gốc.
`build_tasks.py <batch>` chỉ chạy khi mọi feature của lô đã hoàn tất và xuất;
nó gọi nguyên bộ truy vết cũ, không sửa nội dung UT, lưu fallback-all và hash.
Mỗi task A+ được dùng chung cho hai nhánh.

Lệnh sinh test **tốn quota** là
`.venv/bin/python -B work/WS6-viet/xac_nhan/bg09/generate.py <batch> <arm>`.
`generate.py` dùng nguyên `tools/overnight/gen.py` trên đĩa, chèn timeout 1800 giây
vào command driver, workers=1, max-resets=0. Lỗi dừng để chẩn đoán trước khi
quyết định retry hạ tầng; không tự retry timeout. Run receipt ghi command thực,
task/prediction hash, session và token_count cuối; giữ raw log, quarantine và
artefact dở. Chạy hai nhánh theo đúng thứ tự schedule; không chạy lô sau trước
khi gates của lô hiện tại hoàn tất.

Đã dùng một retry hạ tầng được giao thức cho phép cho `sct-section.feature:96`
do lỗi provider "Selected model is at capacity", không có prediction ở lần đầu.
Lệnh có cờ `--retry-capacity-once`, chỉ nhận đúng một ID thiếu và log capacity;
không chạy lại bốn prediction hợp lệ. Đầu ra retry ở `gates-infra-retry01/`;
`gates/resolved.predictions.jsonl` chỉ ghép nguyên các bản ghi thô theo lịch.
Receipt `resolved.provenance.json` nối hai lượt. Counter `nonquota_retries=1`
trong gen_status lần đầu là counter quyết định sau lỗi; `launches=1` và session
gốc chứng minh lần đầu không có retry tự động. Lượt retry riêng thành công,
không đổi model, không reset; tính cả lượt lỗi vào chi phí, thiếu token giữ null.

`request_g2.py <batch>` cần đủ prediction gates của năm instance, chạy cổng tĩnh
đóng băng cho gates và tạo request năm instance. Script không gửi tin hoặc chấm.
Yêu cầu thật được gửi qua Duy sau khi commit/push/PR; receipt giao nhận ghi riêng.
Không lấy kết quả gates để thay prediction control.
Lô đầu có gates trước: gửi G2 ngay sau năm prediction gates, đợi receipt và hoàn
tất quy trình gates trước khi bắt đầu control. Guard kiểm final lock của gates
để giữ đúng câu "chạy đủ nhánh đầu rồi nhánh sau"; không đợi sinh control mới gửi G2.

`receipts/quota_before.json` chỉ là metadata phiên cũ, có timestamp; không coi là
quota hiện tại. Quota thực tế lấy từ session mới; không dùng reset thủ công hoặc
API trả tiền. Bản Codex trên PATH khác phiên bản runner, vì vậy chỉ dùng binary
đã ghim `tools/codex/.../bin/codex` 0.161.0.

Chưa yêu cầu máy chính chấm khi chưa có prediction. Khi có đủ lô theo schedule,
Việt khóa hash đầu vào, commit/push/PR, gửi yêu cầu qua Duy theo lô năm instance;
cổng 2 và slice cổng 4 do máy chính chạy theo README PR #33. Chưa có receipt thì
không tiến sang sửa/cổng tiếp theo hoặc lô kế. Không tự chấm trên máy Việt và
không tự viết biên bản kiểm chứng của Duy.
