# Hướng dẫn chạy A+ mẫu vừa (Aplus2) trên máy của bạn

Bạn chạy phần **sinh test** của nhánh A+ cho 15 feature (45 instance) bằng tài khoản ChatGPT Plus của chính bạn, rồi đẩy kết quả lên một nhánh git. Phần đánh giá mutation do người điều phối chạy trên máy chính, bạn không cần làm.

Việc này gồm hai bước:
1. **master-ba** đọc file feature và viết đặc tả unit test, qua 4 giai đoạn: BRD → SRS → basic design → detail design + UT.
2. **Codex** viết test cho từng instance. Đề bài giống hệt nhánh A, chỉ thêm các ca UT do master-ba viết.

Các lô chạy tiếp sau Aplus2 (chỉ sinh test): xem `HANDOFF.md`.

Bối cảnh và kết quả pilot: `results/Aplus/README.md`. Các quyết định thiết kế: `DECISIONS.md` (ngày 19/11 và 20/11).

**Thời gian ước tính:**
- Cài đặt: khoảng 1 giờ, phần lớn là chờ tải dữ liệu.
- Chạy: khoảng 250 lượt gọi master-ba và 45 lượt sinh test, vừa trong 2–3 khung 5 giờ của Plus. Nếu không bị chặn hạn mức thì mất khoảng nửa ngày.

**Hạn mức:** script tự dừng khi khung 5 giờ dùng tới 90% (hoặc khung tuần tới 97%), rồi tự chạy tiếp khi khung reset. Bạn chỉ cần để máy chạy.

## Những điều KHÔNG được làm
- **Không commit, gửi hay chia sẻ** thư mục `~/work/codex-home` hoặc file `auth.json`. Trong đó có token đăng nhập ChatGPT của bạn. Repo này **private**, nhưng mọi thành viên đều đọc được file đã commit.
- **Không đổi phiên bản hay model:**
  - Codex phải là đúng 0.161.0;
  - model là gpt-6.1-sol (reasoning high khi sinh test, medium khi chạy master-ba), các script đã đặt sẵn;
  - Req2Test-Bench ở commit `c0d7138`, master-ba ở commit `4d85128`.
- **Không sửa** file trong `results/E1*`, `results/Aplus/` hay `tools/`. Có lỗi thì báo người điều phối.
- **Không sửa gì** trong thư mục `~/work/Req2Test-Bench`: engine ghi lại commit của nó, nên thư mục phải sạch.

## 1. Yêu cầu máy
- Linux x86_64 (Ubuntu 20.04 trở lên, hoặc WSL2). Khoảng 8 GB đĩa trống, từ 8 GB RAM.
- Gói hệ thống, cần sudo một lần:
  ```sh
  sudo apt install -y git tmux zstd bubblewrap python3 curl
  ```
- Node.js từ 18 trở lên (để cài Codex). Kiểm tra bằng `node --version`. Nếu thiếu, cài qua https://github.com/nvm-sh/nvm.
- Git đã đặt tên và email: `git config --global user.name "..."` và `git config --global user.email "..."`.
- Quyền push lên repo nhóm: người điều phối mời bạn làm collaborator. Nên dùng SSH key.

## 2. Lấy mã nguồn, đúng đường dẫn
Các script dùng đường dẫn cố định `~/work` và `~/r2t-work`, nên phải clone đúng chỗ:
```sh
git clone git@github.com:hoangdv2429/Principles-and-Techniques-of-Program-Analysis.git ~/work
cd ~/work
git clone https://github.com/code-philia/Req2Test-Bench.git && git -C Req2Test-Bench checkout c0d7138
# Kho công cụ BA tạo sinh là kho riêng của bộ phận: hỏi Hoàng đường dẫn, rồi checkout commit 4d85128
mkdir -p ~/r2t-work
```

## 3. Python và Req2Test-Bench
Cần Python 3.12. Cách dễ nhất, không cần sudo, là dùng `uv`:
```sh
curl -LsSf https://astral.sh/uv/install.sh | sh      # rồi mở lại terminal
uv venv --python 3.12 ~/work/.venv
uv pip install --python ~/work/.venv/bin/python -e ~/work/Req2Test-Bench
source ~/work/env.sh                                   # đưa ~/work/.venv/bin vào PATH
req2test fetch --split eval --project python-docx --project algorand-sdk     # tải dữ liệu, view, runtime pack
req2test runtime preflight --project python-docx  --workspace-root ~/r2t-work/ws
req2test runtime preflight --project algorand-sdk --workspace-root ~/r2t-work/ws
```
Cả hai lệnh `preflight` phải kết thúc với exit 0. Nếu lỗi bubblewrap, kiểm tra user namespace: `bwrap --ro-bind / / --unshare-user true` phải chạy được. Trên Ubuntu 24.04 có thể phải bật AppArmor cho bwrap; gửi lỗi cho người điều phối.

Bạn **không cần Docker**, vì Docker chỉ dùng cho phần đánh giá.

## 4. Codex 0.161.0 và đăng nhập bằng tài khoản của bạn
```sh
npm install -g --prefix ~/work/tools/codex @openai/codex@0.161.0
~/work/tools/codex/bin/codex --version                 # phải in: codex-cli 0.161.0
CODEX_HOME=~/work/codex-home ~/work/tools/codex/bin/codex login
```
Đăng nhập bằng tài khoản **ChatGPT Plus của bạn**. Nếu máy không có trình duyệt, làm theo hướng dẫn mà lệnh login in ra.

## 5. Môi trường cho master-ba
```sh
uv venv --python 3.12 ~/work/tools/aplus/.venv
uv pip install --python ~/work/tools/aplus/.venv/bin/python -r ~/work/tools/aplus/requirements-masterba.txt
```
Không chạy `pip install -e` cho master-ba: script gọi thẳng mã nguồn qua `PYTHONPATH`, nên thư mục clone giữ nguyên.

## 6. Kiểm tra máy
```sh
bash ~/work/tools/aplus/member_check.sh            # mọi dòng phải là "ok", cuối cùng in "SẴN SÀNG"
bash ~/work/tools/aplus/member_check.sh --smoke    # sinh thử 1 instance (tốn 1 lượt Plus, khoảng 5 phút)
```
Có dòng `LỖI` nào thì sửa theo nội dung dòng đó rồi chạy lại. Nếu smoke test lỗi, gửi người điều phối file `~/r2t-work/smoke/gen.log`.

## 7. Chạy
Thay `<ten>` bằng tên của bạn, viết thường, không dấu, ví dụ `lan`:
```sh
tmux new -s aplus2 'MEMBER=<ten> bash ~/work/tools/aplus/batch_run.sh; exec bash'
```
- Thoát khỏi tmux (job vẫn chạy): `Ctrl-b d`. Vào xem lại: `tmux attach -t aplus2`.
- Theo dõi tiến độ: `tail -f ~/work/results/Aplus2/logs/batch.log`.
- Nếu tắt máy hoặc script dừng giữa chừng, chạy lại đúng lệnh trên: các bước đã xong được bỏ qua.
- Khi script chờ hạn mức, nó in `throttle: ... chờ đến <giờ>`. Đó là bình thường, không phải lỗi.

Script tự làm 4 bước:
1. Chạy master-ba cho 15 feature. Mỗi feature mất 5–25 phút.
2. Dựng task A+.
3. Sinh test cho 45 instance.
4. Gom kết quả vào `results/Aplus2/`, commit lên nhánh `aplus2-<ten>` và push.

## 8. Khi xong
Khi `batch.log` có dòng `pushed aplus2-<ten>`, nhắn người điều phối, kèm số prediction ghi trong `results/Aplus2/RUNINFO.md` (phải là 45/45).

Nếu script dừng với dòng `DỪNG: ...`:
- chạy lại lệnh ở bước 7 một lần;
- nếu vẫn lỗi, nén thư mục `~/work/results/Aplus2/logs/` và gửi người điều phối.

**Không gửi** thư mục `codex-home`.
