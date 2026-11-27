#!/bin/bash
# Sinh test cho ý kiến 1–2 bằng gen_yk.py (gen.py nguyên vẹn + drive_yk.py).
#   bash chay.sh thu    : chạy thử 6 phiên vào ~/r2t-work/yk-thu (không tính số)
#   bash chay.sh y1     : E2p (30) rồi E2pctrl (30) vào ~/r2t-work/{E2p,E2pctrl}
#   bash chay.sh y2     : Bnorun (45) vào ~/r2t-work/Bnorun
# Chạy lại cùng lệnh thì gen.py chỉ sinh instance còn thiếu. --max-resets 0: hết hạn mức thì dừng.
set -u
HERE=$(cd "$(dirname "$0")" && pwd); T=$HERE/tasks
source ~/work/env.sh; export CODEX_HOME=$HOME/work/codex-home
cd $HOME/r2t-work
g() {  # g <branch> <tasks> <dir> <label>
  mkdir -p $3/logs
  echo "$(date -Is) bắt đầu $4 ($(wc -l < $2) task)" >> $3/logs/batch.log
  python3 $HERE/gen_yk.py --branch $1 --tasks $2 --out $3/gen/$4 --label $4 --logdir $3/logs \
      --workers 3 --max-resets 0 >> $3/logs/gen-$4.log 2>&1
  rc=$?; echo "$(date -Is) xong $4 rc=$rc" >> $3/logs/batch.log; return $rc
}
case ${1:-} in
  thu)
    D=$HOME/r2t-work/yk-thu; mkdir -p $D/tasks
    head -1 $T/E2.python-docx.tasks.jsonl > $D/tasks/e2p-docx.jsonl
    head -1 $T/E2.algorand-sdk.tasks.jsonl > $D/tasks/e2p-algo.jsonl
    sed -n 2p $T/E2.python-docx.tasks.jsonl > $D/tasks/e2pctrl-docx.jsonl
    head -3 $T/Bnorun.python-docx.tasks.jsonl > $D/tasks/bnorun-docx.jsonl
    g E2p $D/tasks/e2p-docx.jsonl $D thu-E2p-python-docx
    g E2p $D/tasks/e2p-algo.jsonl $D thu-E2p-algorand-sdk
    g E2pctrl $D/tasks/e2pctrl-docx.jsonl $D thu-E2pctrl-python-docx
    g Bnorun $D/tasks/bnorun-docx.jsonl $D thu-Bnorun-python-docx ;;
  y1)
    for b in E2p E2pctrl; do for p in python-docx algorand-sdk; do
      g $b $T/E2.$p.tasks.jsonl $HOME/r2t-work/$b $b-$p || exit 1
    done; done ;;
  y2)
    g Bnorun $T/Bnorun.python-docx.tasks.jsonl $HOME/r2t-work/Bnorun Bnorun-python-docx ;;
  *) echo "dùng: bash chay.sh {thu|y1|y2}"; exit 1 ;;
esac
