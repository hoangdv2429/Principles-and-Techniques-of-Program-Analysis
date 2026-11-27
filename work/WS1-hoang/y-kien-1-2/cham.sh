#!/bin/bash
# Chấm ý kiến 1–2 như E1 (req2test evaluate --metrics all), run-id <EXP>-<project>.
#   bash cham.sh E2p | E2pctrl | Bnorun
#   RID_SUFFIX=-45 bash cham.sh Bnorun : chấm dưới run-id mới (harness không cho chấm lại run-id cũ khi file prediction đã đổi);
#   kết quả vẫn chép vào runs/<EXP>-<project>/.
# Prediction: ~/r2t-work/<EXP>/gen/<EXP>-<project>/predictions.jsonl. Run gốc: ~/.req2test/runs/<run-id>.
# Chép vào y-kien-1-2/runs/<run-id>/: instances.jsonl, predictions.norm.jsonl, exec.jsonl, mutation/ (đủ cho script tính số).
set -u
HERE=$(cd "$(dirname "$0")" && pwd); EXP=$1
source ~/work/env.sh; cd $HOME/r2t-work
for p in python-docx algorand-sdk; do
  pred=$HOME/r2t-work/$EXP/gen/$EXP-$p/predictions.jsonl
  [ -s $pred ] || continue
  rid=$EXP-$p${RID_SUFFIX:-}; out=$EXP-$p; W=$HOME/r2t-work/$EXP/eval; mkdir -p $W
  python3 -c "import json;[print(json.loads(l)['instance_id']) for l in open('$pred')]" > $W/$p.ids
  echo "$(date -Is) chấm $rid ($(wc -l < $W/$p.ids) instance)" >> $HOME/r2t-work/$EXP/logs/batch.log
  req2test evaluate --predictions $pred --project $p --instances $W/$p.ids --run-id $rid \
      --workers 3 --metrics all >> $HOME/r2t-work/$EXP/logs/eval-$p.log 2>&1 \
    && req2test report --run-id $rid >> $HOME/r2t-work/$EXP/logs/eval-$p.log 2>&1 \
    || { echo "$(date -Is) LỖI chấm $rid" >> $HOME/r2t-work/$EXP/logs/batch.log; exit 1; }
  src=$HOME/.req2test/runs/$rid/$p/th; dst=$HERE/runs/$out/$p/th
  rm -rf $HERE/runs/$out; mkdir -p $dst
  cp $src/instances.jsonl $src/predictions.norm.jsonl $src/exec.jsonl $dst/
  cp -r $src/mutation $dst/
  echo "$(date -Is) xong chấm $rid" >> $HOME/r2t-work/$EXP/logs/batch.log
done
