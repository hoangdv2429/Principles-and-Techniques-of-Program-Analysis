#!/bin/bash
# Sinh test cho nghiên cứu ý kiến 1 mở rộng (giao_thuc.md mục 5). Chỉ máy chính, gọi Codex.
#   bash chay.sh thu     : pilot, 20 instance x 2 nhánh (40 phiên)
#   bash chay.sh chinh   : 153 instance còn lại x 2 nhánh (306 phiên)
#   bash chay.sh m2      : mutant thứ hai, chỉ khi quy tắc mục 4 cho phép (294 phiên)
#   bash chay.sh <đợt> <project> : chỉ chạy các lô của một project (chia máy theo trọn lô, DECISIONS 30/11)
# Thứ tự lô và nhánh theo lo/ORDER. Chạy lại cùng lệnh thì gen.py chỉ sinh phần còn thiếu.
# --max-resets 0: hết hạn mức thì dừng, không dùng lượt reset. Đầu ra thô: ~/r2t-work/Y1MR/.
set -u
STAGE=${1:-}; case $STAGE in thu|chinh|m2) ;; *) echo "dùng: bash chay.sh {thu|chinh|m2} [python-docx|algorand-sdk]"; exit 1 ;; esac
ONLY=${2:-}; case $ONLY in ''|python-docx|algorand-sdk) ;; *) echo "project không hợp lệ: $ONLY"; exit 1 ;; esac
PROJS=${ONLY:-python-docx algorand-sdk}
HERE=$(cd "$(dirname "$0")" && pwd); R=$HOME/r2t-work/Y1MR
source ~/work/env.sh; export CODEX_HOME=$HOME/work/codex-home
python3 -B $HERE/kiem_prompt.py || exit 1
if [ $STAGE = m2 ]; then export E2_MUTANTS=$HERE/mutants_2.json; else export E2_MUTANTS=$HERE/mutants_1.json; fi
mkdir -p $R/logs; cd $HOME/r2t-work
log() { echo "$(date -Is) $*" >> $R/logs/batch.log; }
g() {  # g <arm> <block>
  local t=$HERE/lo/$STAGE/$2.tasks.jsonl lab=$STAGE-$1-$2
  log "bắt đầu $lab ($(wc -l < $t) task, E2_MUTANTS=$(basename $E2_MUTANTS))"
  python3 $HERE/gen_ym.py --branch $1 --tasks $t --out $R/gen/$lab --label $lab --logdir $R/logs \
      --workers 3 --max-resets 0 >> $R/logs/gen-$lab.log 2>&1
  local rc=$?; log "xong $lab rc=$rc"; return $rc
}
log "== đợt $STAGE ${ONLY:+(chỉ $ONLY)}"
while IFS=$'\t' read -r s proj b first second; do
  [ "$s" = $STAGE ] || continue
  [ -z "$ONLY" ] || [ "$proj" = "$ONLY" ] || continue
  g $first $b || { log "DỪNG ở $STAGE-$first-$b"; exit 1; }
  g $second $b || { log "DỪNG ở $STAGE-$second-$b"; exit 1; }
done < $HERE/lo/ORDER
# Gộp prediction theo nhánh và project cho cham.sh
mkdir -p $R/pred
for arm in E2o E2p; do for p in $PROJS; do
  cat $R/gen/$STAGE-$arm-$p-b*/predictions.jsonl > $R/pred/$STAGE-$arm-$p.jsonl 2>/dev/null
done; done
log "xong đợt $STAGE ${ONLY:+(chỉ $ONLY)}"
