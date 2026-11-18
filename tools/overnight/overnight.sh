#!/bin/bash
# Chạy đêm 18/11 — PILOT. Mỗi bước có dấu .done để chạy lại thì tiếp tục, không làm lại.
source ~/work/env.sh
export CODEX_HOME=$HOME/work/codex-home
O=$HOME/work/results/overnight; T=$HOME/work/tools/overnight; W=$HOME/r2t-work/overnight
I=$O/inputs; mkdir -p $O $W; cd $HOME/r2t-work

step() {  # step NAME CMD... : chạy, ghi log + thời gian; bỏ qua nếu đã xong
  local n=$1; shift
  if [ -f $O/$n.done ]; then echo "$(date -Is) $n: đã xong trước đó, bỏ qua" >> $O/steps.tsv; return 0; fi
  echo "# $(date -Is) \$ $*" >> $O/$n.log
  local t0=$(date +%s); "$@" >> $O/$n.log 2>&1; local rc=$?
  local dt=$(( $(date +%s) - t0 )); local hms=$(printf '%d:%02d:%02d' $((dt/3600)) $((dt%3600/60)) $((dt%60)))
  printf '%s\t%s\trc=%s\n' "$n" "$hms" "$rc" >> $O/timings.tsv
  echo "$(date -Is) $n: rc=$rc ($hms)" >> $O/steps.tsv
  [ $rc = 0 ] && touch $O/$n.done
  return $rc
}
have_preds() {  # ids có prediction (giao với mẫu)
  python3 -c "
import json,sys
ids=[l.strip() for l in open('$1') if l.strip()]
p=set(json.loads(l)['instance_id'] for l in open('$2'))
print('\n'.join(i for i in ids if i in p))" > $3; [ -s $3 ]
}
evalrun() {  # evalrun PROJECT PRED IDS RUNID WORKERS
  req2test evaluate --predictions $2 --project $1 --instances $3 --run-id $4 --workers $5 --metrics all \
  && req2test report --run-id $4 && cp -r $HOME/.req2test/runs/$4 $O/run-$4
}

# BƯỚC 2 — nhánh A
step 2a-gen-A-pydocx python3 $T/gen.py --branch A --tasks $I/A-python-docx-20.tasks.jsonl --out $W/A-python-docx-20 --workers 4 --label A-python-docx-20 --logdir $O
step 2b-gen-A-algo   python3 $T/gen.py --branch A --tasks $I/A-algorand-sdk-5.tasks.jsonl  --out $W/A-algorand-sdk-5 --workers 3 --label A-algorand-sdk-5 --logdir $O

# BƯỚC 3 — nhánh B: kiểm tra trước, chỉ gọi model nếu đạt
head -5 $I/A-python-docx-20.ids.txt > $I/B-python-docx-5.ids.txt
python3 -c "
import json,sys; sys.path.insert(0,'$T'); import viewb
ids=[l.strip() for l in open('$I/B-python-docx-5.ids.txt')]
rows={json.loads(l)['instance_id']:json.loads(l) for l in open('$I/A-python-docx-20.tasks.jsonl')}
open('$I/B-python-docx-5.tasks.jsonl','w').writelines(json.dumps(viewb.b_task(rows[i]))+'\n' for i in ids)"
step 3a-checkB python3 $T/checkb.py $I/B-python-docx-5.ids.txt $W/checkB $O/checkB.json
if [ -f $O/3a-checkB.done ]; then
  step 3b-gen-B-pydocx python3 $T/gen.py --branch B --tasks $I/B-python-docx-5.tasks.jsonl --out $W/B-python-docx-5 --workers 4 --label B-python-docx-5 --logdir $O
else
  echo "$(date -Is) 3b: KHÔNG chạy model cho nhánh B vì kiểm tra gt_tests trên view B không đạt (xem checkB.json)" >> $O/steps.tsv
fi

# Đánh giá (có mutation) + report — chỉ trên instance có prediction
have_preds $I/A-python-docx-20.ids.txt $W/A-python-docx-20/predictions.jsonl $I/eval-A-pydocx.ids.txt \
  && step 2c-eval-A-pydocx evalrun python-docx $W/A-python-docx-20/predictions.jsonl $I/eval-A-pydocx.ids.txt overnight-A-pydocx-20 4
if [ -f $W/B-python-docx-5/predictions.jsonl ] && have_preds $I/B-python-docx-5.ids.txt $W/B-python-docx-5/predictions.jsonl $I/eval-B-pydocx.ids.txt; then
  step 3c-eval-B-pydocx evalrun python-docx $W/B-python-docx-5/predictions.jsonl $I/eval-B-pydocx.ids.txt overnight-B-pydocx-5 4
fi
have_preds $I/A-algorand-sdk-5.ids.txt $W/A-algorand-sdk-5/predictions.jsonl $I/eval-A-algo.ids.txt \
  && step 2d-eval-A-algo evalrun algorand-sdk $W/A-algorand-sdk-5/predictions.jsonl $I/eval-A-algo.ids.txt overnight-A-algo-5 3

for d in A-python-docx-20 A-algorand-sdk-5 B-python-docx-5; do
  [ -d $W/$d ] && mkdir -p $O/gen-$d && cp $W/$d/*.jsonl $O/gen-$d/ 2>/dev/null && cp $W/$d/workspaces/*.log $W/$d/workspaces/*.runs.jsonl $O/gen-$d/ 2>/dev/null
done
python3 $T/report.py $O
echo "$(date -Is) overnight.sh xong" >> $O/steps.tsv
touch $O/ALL.done
