#!/bin/bash
# Đánh giá mutation cho Aplus2 (prediction do thành viên sinh, đã gộp vào results/Aplus2/predictions).
# Cấu hình giống E1: req2test evaluate --metrics all, run-id Aplus2-<project>.
source ~/work/env.sh
O=$HOME/work/results/Aplus2; W=$HOME/r2t-work/Aplus2-eval; mkdir -p $W $O/logs $O/runs
cd $HOME/r2t-work
for p in algorand-sdk python-docx; do
  pred=$O/predictions/$p.jsonl
  python3 -c "import json;[print(json.loads(l)['instance_id']) for l in open('$pred')]" > $W/eval-$p.ids
  [ -f $O/eval-$p.done ] && continue
  s=$(date +%s)
  req2test evaluate --predictions $pred --project $p --instances $W/eval-$p.ids --run-id Aplus2-$p \
      --workers 3 --metrics all >> $O/logs/eval-$p.log 2>&1 \
    && req2test report --run-id Aplus2-$p >> $O/logs/eval-$p.log 2>&1 \
    && rm -rf $O/runs/Aplus2-$p && cp -r ~/.req2test/runs/Aplus2-$p $O/runs/ && touch $O/eval-$p.done \
    && echo "$(date -Is) eval-$p $(( $(date +%s) - s ))s" >> $O/logs/eval.log \
    || { echo "$(date -Is) eval-$p LỖI" >> $O/logs/eval.log; exit 1; }
done
touch $O/EVAL.finished
