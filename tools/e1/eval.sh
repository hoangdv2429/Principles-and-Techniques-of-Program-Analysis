#!/bin/bash
# Hàng đợi đánh giá (mutation đầy đủ): chạy song song với gen.sh, lần lượt từng chunk A rồi B.
. ~/work/tools/e1/common.sh
evalrun() {  # PROJECT PRED IDS RUNID WORKERS
  req2test evaluate --predictions $2 --project $1 --instances $3 --run-id $4 --workers $5 --metrics all \
  && req2test report --run-id $4 && mkdir -p $O/runs && rm -rf $O/runs/$4 && cp -r $HOME/.req2test/runs/$4 $O/runs/$4
}
for c in $(cat $C/ORDER); do
  p=${c%-c[0-9][0-9]}
  for arm in A B; do
    until [ -f $O/gen-$arm-$c.done ] || [ -f $O/GEN.finished ]; do sleep 60; done
    pred=$W/gen/$arm/$c/predictions.jsonl
    [ -f $pred ] || continue
    python3 -c "
import json; p=set(json.loads(l)['instance_id'] for l in open('$pred'))
print('\n'.join(i.strip() for i in open('$C/$c.ids.txt') if i.strip() in p))" > $W/eval-$arm-$c.ids
    [ -s $W/eval-$arm-$c.ids ] || continue
    step eval-$arm-$c evalrun $p $pred $W/eval-$arm-$c.ids $EXP-$arm-$c $(workers $c)
  done
done
touch $O/EVAL.finished
