# Smoke test python-docx — 2026-11-17
- RAM WSL nâng lên 23 GiB (+8 GiB swap) qua C:\Users\OTT\.wslconfig
- 01 fetch: 9 s, OK (SHA256 khớp)
- 02 validate --sample 20 --workers 6: 5m57s, pass 20/20, KillComplete 20/20, API F1 1.0, coverage J 1.0, 2649 cặp G đều killed, 0 flip -> OK
- 03 runtime preflight: FAIL ngay (0.13 s): `bwrap: Unknown option --clearenv`. bwrap hệ thống 0.4.0 (Ubuntu 20.04); --clearenv cần >=0.5.0
  -> chặn run_agent (bước 4.4). Đang chờ anh chọn cách nâng bwrap.
- Build bubblewrap 0.11.0 (sha256 988fd6b2...8646) vào ~/work/tools/bwrap, libcap-dev giải nén cục bộ (không cài hệ thống); thêm vào PATH trong env.sh
- 03b preflight: bwrap ngoài OK, nhưng rt/libexec/run của pack gọi bwrap lồng bên trong sandbox (PATH=/usr/sbin:/usr/bin:...) -> vẫn trúng /usr/bin/bwrap 0.4.0 -> lỗi --clearenv
- Đề xuất: sudo install bwrap 0.11.0 vào /usr/sbin/bwrap (không ghi đè /usr/bin/bwrap của dpkg; gỡ bằng rm)
- 03c preflight (sau khi cài /usr/sbin/bwrap 0.11.0): OK, 0.39 s, probe in "Python 3.12.13"
- Codex CLI 0.161.0 cài vào ~/work/tools/codex; đăng nhập ChatGPT Plus ở ~/work/codex-home (tách khỏi ~/.codex cá nhân)
- 04a tasks: 237 task eval python-docx; chọn 3 dòng đầu (tasks-python-docx-3.jsonl)
- 04b run_agent 1 task: exit 125 "no python3 for the network bridge" (1.2 s)
  nguyên nhân: /usr/bin/python3 -> /etc/alternatives/python3 -> python3.8; sandbox không bind /etc/alternatives nên link treo
  đề xuất: sudo ln -sfn python3.8 /usr/bin/python3 (đúng mặc định Ubuntu, đích không đổi)
- 04c/04d run_agent: Codex gọi api.openai.com (không chỉ chatgpt.com) -> thêm --allow api.openai.com. Sau đó 401 "Missing bearer": auth.json đã mất do một lượt `codex login --device-auth` mới khởi động lúc 16:52 mà chưa hoàn tất (xoá phiên cũ). Đang đăng nhập lại (tmux codex-login).
  Host Codex còn thử và bị chặn (không cần cho chạy): github.com, api.github.com, files.openai.com, ab.chatgpt.com
- 05a fetch algorand-sdk: 1m54s OK; 05b preflight: OK (Temurin 11.0.23)
- 04e-04h python-docx 3 task (Codex 0.161.0 + ChatGPT Plus, gpt-6.1-sol mặc định): agent ~50 s/task, ~14k token/task; evaluate --metrics all 3 worker 3m25s (351 cặp G trong ~182 s); Pass 3/3, KC 2/3 (blk-add-paragraph:6 bỏ sót 1/175 mutant). CHỈ LÀ SMOKE, không dùng làm số liệu.
- 05d algorand 3 task: agent 3m07s, 15–27k token/task, 3/3 prediction
- 05c validate algorand: execute 20/20 pass trong ~4 phút; mutation 1953 cặp.
  Máy Windows NGỦ từ 17:32 đến 19:26 (journal trống, /proc/uptime thiếu ~2.5 h) -> job đứng, không phải lỗi benchmark.
  Tốc độ đo 19:27–19:32: 38 cặp/5 phút ≈ 7.6 cặp/phút (6 worker, load ~24/12 luồng). Còn ~1760 cặp ≈ 4 giờ.
- 05c validate algorand-sdk: OK — pass 20/20, KC 20/20, 1953/1953 cặp killed, 0 flip. Wall 5h53 trong đó ~1h54 máy ngủ -> thực ~4h, ≈8 cặp/phút với 6 worker (quá tải, load ~24).
- 05e evaluate algorand 3 task (3 worker, máy không tải khác): 15m07s; mutation 125 cặp trong ~830 s ≈ 9 cặp/phút. Pass 3/3, KC 3/3, API F1 0.917, coverage J 0.951. CHỈ LÀ SMOKE.
  -> 3 worker cho algorand nhanh ngang/hơn 6 worker: dùng 3–4 worker cho Java.
# Kết luận mục 4 (2026-11-17 23:13): cả chuỗi fetch→validate→preflight→run_agent→evaluate→report chạy thông cho python-docx và algorand-sdk.
Ước lượng thô mutation 1 lượt đủ 348 instance (Pass ~0.8): algorand ~6.2k cặp ≈ 11–12 h; python-docx ~22k cặp ≈ 3 h; ≈ 15 h/lượt; ~5 lượt (≈1.700 sinh) ≈ 45–75 h máy (PLAN ước 17–25 h).
