#!/bin/bash
# Kiểm tra máy thành viên trước khi chạy batch_run.sh.  bash member_check.sh [--smoke]
# --smoke: sinh thử 1 instance python-docx (tốn 1 lượt Plus), kết quả ở ~/r2t-work/smoke (không commit).
source ~/work/env.sh 2>/dev/null; export CODEX_HOME=$HOME/work/codex-home
bad=0
ok()   { printf 'ok    %s\n' "$*"; }
fail() { printf 'LỖI  %s\n' "$*"; bad=1; }
chk()  { local msg=$1; shift; if "$@" >/dev/null 2>&1; then ok "$msg"; else fail "$msg"; fi; }

[ "$(git -C ~/work rev-parse --show-toplevel 2>/dev/null)" = "$HOME/work" ] && ok "repo nhóm ở ~/work" || fail "repo nhóm phải được clone vào ~/work"
for c in "Req2Test-Bench c0d7138" "master-ba 4d85128"; do
  set -- $c; h=$(git -C ~/work/$1 rev-parse --short=7 HEAD 2>/dev/null)
  [ "$h" = "$2" ] && ok "$1 @ $2" || fail "$1 phải ở commit $2 (đang: '${h:-không có}')"
done
v=$($HOME/work/tools/codex/bin/codex --version 2>/dev/null | awk '{print $NF}')
[ "$v" = 0.161.0 ] && ok "Codex 0.161.0" || fail "Codex phải là 0.161.0 ở ~/work/tools/codex (đang: '${v:-không có}')"
chk "Codex đã đăng nhập (CODEX_HOME=~/work/codex-home)" $HOME/work/tools/codex/bin/codex login status
CXB=$HOME/work/tools/codex/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex
[ -x "$CXB" ] && ok "binary Codex đúng chỗ gen.py dùng" || fail "không thấy $CXB"
chk "python của venv ~/work/.venv là 3.12" bash -c '~/work/.venv/bin/python -c "import sys; assert sys.version_info[:2]==(3,12)"'
chk "req2test import được" ~/work/.venv/bin/python -c "import req2test.inference.run_agent"
chk "bwrap chạy được (user namespace)" bwrap --ro-bind / / --unshare-user --unshare-pid true
chk "zstd có" zstd --version
chk "tmux có" tmux -V
for p in python-docx algorand-sdk; do
  [ -f ~/.req2test/views/$p/base.tar.zst ] && ok "dữ liệu req2test: $p" || fail "thiếu ~/.req2test/views/$p (chạy req2test fetch --split eval --project $p)"
done
chk "venv master-ba (~/work/tools/aplus/.venv) import được" \
  env PYTHONPATH=$HOME/work/master-ba/src $HOME/work/tools/aplus/.venv/bin/python -c "import masterba.cli, masterba.pipeline.detail"
chk "git có user.name và user.email" bash -c 'git config user.name && git config user.email'
chk "push được lên origin (git ls-remote)" git -C ~/work ls-remote origin HEAD
git -C ~/work ls-files | grep -qE 'codex-home|auth\.json' && fail "có file đăng nhập trong git!" || ok "không có file đăng nhập trong git"

if [ "${1:-}" = --smoke ] && [ $bad = 0 ]; then
  echo "== smoke test: sinh 1 instance python-docx (nhánh A), khoảng 3-5 phút"
  rm -rf ~/r2t-work/smoke; mkdir -p ~/r2t-work/smoke
  head -1 ~/work/results/E1/inputs/chunks/python-docx-c01.A.tasks.jsonl > ~/r2t-work/smoke/t.jsonl
  (cd ~/r2t-work && python3 ~/work/tools/overnight/gen.py --branch A --tasks ~/r2t-work/smoke/t.jsonl \
     --out ~/r2t-work/smoke/out --workers 1 --label smoke --logdir ~/r2t-work/smoke --max-resets 0) \
     > ~/r2t-work/smoke/gen.log 2>&1
  [ -s ~/r2t-work/smoke/out/predictions.jsonl ] && ok "smoke test: có prediction" \
    || fail "smoke test không ra prediction, xem ~/r2t-work/smoke/gen.log và ~/r2t-work/smoke/*.run_agent.log"
fi
[ $bad = 0 ] && echo "== SẴN SÀNG" || echo "== CHƯA ĐẠT: sửa các dòng LỖI rồi chạy lại"
exit $bad
