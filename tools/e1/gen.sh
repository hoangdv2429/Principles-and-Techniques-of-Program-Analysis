#!/bin/bash
# Sinh test theo từng chunk: A rồi B (B chỉ chạy khi checkB.ok). gen.py tự chờ khi hạn mức sắp cạn.
. ~/work/tools/e1/common.sh
for c in $(cat $C/ORDER); do
  w=$(workers $c)
  step gen-A-$c python3 $T/gen.py --branch A --tasks $C/$c.A.tasks.jsonl --out $W/gen/A/$c \
       --workers $w --label $EXP-A-$c --logdir $O --max-resets 3 --pause-week ${PAUSE_WEEK:-97}
  until [ -f $O/checkB.ok ] || [ -f $O/checkB.fail ]; do sleep 30; done
  if [ -f $O/checkB.ok ]; then
    step gen-B-$c python3 $T/gen.py --branch B --tasks $C/$c.B.tasks.jsonl --out $W/gen/B/$c \
         --workers $w --label $EXP-B-$c --logdir $O --max-resets 3 --pause-week ${PAUSE_WEEK:-97}
  fi
done
touch $O/GEN.finished
