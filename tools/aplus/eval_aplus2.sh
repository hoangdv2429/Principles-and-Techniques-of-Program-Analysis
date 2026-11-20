#!/bin/bash
# Đánh giá mutation cho một lô do thành viên sinh (EXP=Aplus2|Aplus2r2|E2, mặc định Aplus2), prediction ở results/$EXP/predictions.
# Cấu hình giống E1: req2test evaluate --metrics all, run-id $EXP-<project>.
source ~/work/env.sh
EXP=${EXP:-Aplus2}; O=$HOME/work/results/$EXP; W=$HOME/r2t-work/$EXP-eval; mkdir -p $W $O/logs $O/runs
cd $HOME/r2t-work
for p in algorand-sdk python-docx; do
  [ -s $O/predictions/$p.jsonl ] || continue
  pred=$O/predictions/$p.jsonl
  python3 -c "import json;[print(json.loads(l)['instance_id']) for l in open('$pred')]" > $W/eval-$p.ids
  [ -f $O/eval-$p.done ] && continue
  s=$(date +%s)
  req2test evaluate --predictions $pred --project $p --instances $W/eval-$p.ids --run-id $EXP-$p \
      --workers 3 --metrics all >> $O/logs/eval-$p.log 2>&1 \
    && req2test report --run-id $EXP-$p >> $O/logs/eval-$p.log 2>&1 \
    && rm -rf $O/runs/$EXP-$p && cp -r ~/.req2test/runs/$EXP-$p $O/runs/ && touch $O/eval-$p.done \
    && echo "$(date -Is) eval-$p $(( $(date +%s) - s ))s" >> $O/logs/eval.log \
    || { echo "$(date -Is) eval-$p LỖI" >> $O/logs/eval.log; exit 1; }
done
touch $O/EVAL.finished
