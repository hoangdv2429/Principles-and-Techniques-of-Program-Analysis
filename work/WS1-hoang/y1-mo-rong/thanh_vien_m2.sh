#!/bin/bash
# Máy thành viên: sinh đợt m2 phần algorand-sdk (6 lô x 2 nhánh = 112 phiên) bằng tài khoản Plus của chính bạn.
# Chia máy theo trọn lô, như giao_thuc.md mục 3 cho phép (DECISIONS 30/11/2026). Chỉ sinh test, không chấm.
#   bash thanh_vien_m2.sh --check        chỉ kiểm tra máy
#   MEMBER=<ten> bash thanh_vien_m2.sh   kiểm tra, sinh test, gom kết quả vào work/WS6-viet/y1mr-m2/,
#                                         commit + push nhánh y1mr-m2-<ten>, rồi quay repo về main
# Chạy lại đúng lệnh nếu bị ngắt: lô đã xong được bỏ qua. Hướng dẫn: HUONG_DAN_m2.md.
set -u
HERE=$(cd "$(dirname "$0")" && pwd); R=$HOME/r2t-work/Y1MR; P=algorand-sdk; MEMBER=${MEMBER:-}
source ~/work/env.sh 2>/dev/null; export CODEX_HOME=$HOME/work/codex-home
bad=0
ok()   { printf 'ok    %s\n' "$*"; }
fail() { printf 'LỖI  %s\n' "$*"; bad=1; }
chk()  { local msg=$1; shift; if "$@" >/dev/null 2>&1; then ok "$msg"; else fail "$msg"; fi; }

[ "$HERE" = "$HOME/work/work/WS1-hoang/y1-mo-rong" ] && ok "repo nhóm ở ~/work" || fail "repo nhóm phải được clone vào ~/work (đang chạy từ $HERE)"
h=$(git -C ~/work/Req2Test-Bench rev-parse --short=7 HEAD 2>/dev/null)
[ "$h" = c0d7138 ] && ok "Req2Test-Bench @ c0d7138" || fail "Req2Test-Bench phải ở commit c0d7138 (đang: '${h:-không có}')"
v=$($HOME/work/tools/codex/bin/codex --version 2>/dev/null | awk '{print $NF}')
[ "$v" = 0.161.0 ] && ok "Codex 0.161.0" || fail "Codex phải là 0.161.0 ở ~/work/tools/codex (đang: '${v:-không có}')"
chk "Codex đã đăng nhập (CODEX_HOME=~/work/codex-home)" $HOME/work/tools/codex/bin/codex login status
CXB=$HOME/work/tools/codex/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex
[ -x "$CXB" ] && ok "binary Codex đúng chỗ gen.py dùng" || fail "không thấy $CXB"
chk "req2test import được" ~/work/.venv/bin/python -c "import req2test.inference.run_agent"
chk "bwrap chạy được (user namespace)" bwrap --ro-bind / / --unshare-user --unshare-pid true
chk "tmux có" tmux -V
[ -f ~/.req2test/views/$P/base.tar.zst ] && ok "dữ liệu req2test: $P" || fail "thiếu ~/.req2test/views/$P (chạy req2test fetch --split eval --project $P)"
chk "prompt E2p khớp y-kien-1-2 (kiem_prompt.py)" ~/work/.venv/bin/python -B $HERE/kiem_prompt.py
chk "git có user.name và user.email" bash -c 'git config user.name && git config user.email'
chk "push được lên origin (git ls-remote)" git -C ~/work ls-remote origin HEAD
git -C ~/work ls-files | grep -qE 'codex-home|auth\.json' && fail "có file đăng nhập trong git!" || ok "không có file đăng nhập trong git"
[ $bad = 0 ] || { echo "CHƯA SẴN SÀNG: sửa các dòng LỖI rồi chạy lại"; exit 1; }
echo "SẴN SÀNG"
[ "${1:-}" = --check ] && exit 0

case $MEMBER in ''|hoang) echo "đặt MEMBER=<tên bạn, viết thường không dấu>, ví dụ MEMBER=viet"; exit 1 ;; esac
mkdir -p $R/logs
START=$(cat $R/START 2>/dev/null || { date -Is | tee $R/START; })
REPO=$(git -C ~/work rev-parse --short=7 HEAD)
bash $HERE/chay.sh m2 $P; rc=$?

# Gom kết quả vào thư mục WS6 (AGENTS.md quy tắc 1): chỉ prediction và log, không workspace, không file đăng nhập.
OUT=$HOME/work/work/WS6-viet/y1mr-m2; rm -rf $OUT; mkdir -p $OUT/gen $OUT/logs
for d in $R/gen/m2-*-$P-b*; do [ -d $d ] && mkdir -p $OUT/gen/$(basename $d) && cp $d/predictions.jsonl $OUT/gen/$(basename $d)/ 2>/dev/null; done
cp $R/logs/m2-*-$P-b*.gen_status.json $R/logs/m2-*-$P-b*.run_agent.log $R/logs/gen-m2-*-$P-b*.log \
   $R/logs/quota.tsv $R/logs/quota_events.tsv $R/logs/batch.log $OUT/logs/ 2>/dev/null
n() { cat $OUT/gen/m2-$1-$P-b*/predictions.jsonl 2>/dev/null | wc -l; }
cat > $OUT/RUNINFO.md <<EOF
# y1-mo-rong m2 algorand-sdk: thông tin lượt chạy trên máy thành viên
- member: $MEMBER
- bắt đầu: $START
- kết thúc: $(date -Is); chay.sh rc=$rc
- máy: $(uname -srm), $(nproc) luồng
- codex: $v; model gpt-6.1-sol high (gen.py nguyên vẹn, gen_ym.py)
- Req2Test-Bench: $h; repo: $REPO
- prediction: E2o $(n E2o)/56, E2p $(n E2p)/56
EOF
if grep -rlqE 'access_token|refresh_token|id_token' $OUT; then echo "DỪNG: thấy chuỗi giống token trong $OUT, không commit. Báo người điều phối."; exit 1; fi
cd ~/work && { git switch y1mr-m2-$MEMBER 2>/dev/null || git switch -c y1mr-m2-$MEMBER; } \
  && git add work/WS6-viet/y1mr-m2 \
  && git commit -q -m "y1-mo-rong m2 algorand-sdk: sinh trên máy $MEMBER (E2o $(n E2o)/56, E2p $(n E2p)/56, rc=$rc)" \
  && git push -q -u origin y1mr-m2-$MEMBER \
  && echo "$(date -Is) pushed y1mr-m2-$MEMBER" | tee -a $R/logs/batch.log
git -C ~/work switch -q main
cat $OUT/RUNINFO.md
[ $rc = 0 ] || echo "chay.sh dừng giữa chừng (rc=$rc): chạy lại đúng lệnh này một lần; vẫn lỗi thì gửi $OUT/logs cho người điều phối."
