#!/bin/bash
# Chấm như E1 (req2test evaluate --metrics all). Chỉ máy chính.
#   bash cham.sh <đợt> [project]   đợt = thu | chinh | m2 ; run-id Y1MR-<đợt>-<nhánh>-<project>
# Prediction: ~/r2t-work/Y1MR/pred/<đợt>-<nhánh>-<project>.jsonl (chay.sh gộp).
# Chép vào runs/<run-id>/<project>/th/: instances.jsonl, predictions.norm.jsonl, exec.jsonl, mutation/.
set -u
STAGE=$1; PROJS=${2:-python-docx algorand-sdk}; HERE=$(cd "$(dirname "$0")" && pwd); R=$HOME/r2t-work/Y1MR
source ~/work/env.sh; cd $HOME/r2t-work; mkdir -p $R/eval
for arm in E2o E2p; do for p in $PROJS; do
  pred=$R/pred/$STAGE-$arm-$p.jsonl
  [ -s $pred ] || continue
  rid=Y1MR-$STAGE-$arm-$p
  python3 -c "import json;[print(json.loads(l)['instance_id']) for l in open('$pred')]" > $R/eval/$rid.ids
  echo "$(date -Is) chấm $rid ($(wc -l < $R/eval/$rid.ids) instance)" >> $R/logs/batch.log
  req2test evaluate --predictions $pred --project $p --instances $R/eval/$rid.ids --run-id $rid \
      --workers 3 --metrics all >> $R/logs/eval-$rid.log 2>&1 \
    && req2test report --run-id $rid >> $R/logs/eval-$rid.log 2>&1 \
    || { echo "$(date -Is) LỖI chấm $rid" >> $R/logs/batch.log; exit 1; }
  src=$HOME/.req2test/runs/$rid/$p/th; dst=$HERE/runs/$rid/$p/th
  rm -rf $HERE/runs/$rid; mkdir -p $dst
  cp $src/instances.jsonl $src/predictions.norm.jsonl $src/exec.jsonl $dst/
  cp -r $src/mutation $dst/
  echo "$(date -Is) xong chấm $rid" >> $R/logs/batch.log
done; done
