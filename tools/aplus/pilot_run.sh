#!/bin/bash
# Pilot A+: chờ master-ba xong 3 feature -> dựng task A+ -> sinh test (gen.py) -> đánh giá mutation.
source ~/work/env.sh; export CODEX_HOME=$HOME/work/codex-home
O=$HOME/work/results/Aplus; W=$HOME/r2t-work/Aplus; T=$HOME/work/tools/overnight
until [ $(ls $O/logs/*.detail.ok 2>/dev/null | wc -l) -ge 3 ]; do sleep 60; done
python3 $HOME/work/tools/aplus/aplus_tasks.py $O/pilot.A.tasks.jsonl $O/pilot.Aplus.tasks.jsonl \
  python-docx/features/tbl-cell-access.feature=$W/mb/projects/PRJ-001:4 \
  python-docx/features/txt-parfmt-props.feature=$W/mb-txt-parfmt-props/projects/PRJ-001:4 \
  algorand-sdk/features/unit/v2indexerclient_paths.feature=$W/mb-v2indexerclient_paths/projects/PRJ-001:4 || exit 1
cd $HOME/r2t-work
for p in python-docx algorand-sdk; do
  grep "\"instance_id\": \"$p/" $O/pilot.Aplus.tasks.jsonl > $O/pilot.Aplus.$p.tasks.jsonl
  [ -f $O/gen-$p.done ] || { python3 $T/gen.py --branch Aplus --tasks $O/pilot.Aplus.$p.tasks.jsonl --out $W/gen/$p \
      --workers 3 --label Aplus-pilot-$p --logdir $O --max-resets 3 >> $O/logs/gen-$p.log 2>&1 && touch $O/gen-$p.done; }
done
for p in python-docx algorand-sdk; do
  python3 -c "import json;[print(json.loads(l)['instance_id']) for l in open('$W/gen/$p/predictions.jsonl')]" > $W/eval-$p.ids
  [ -f $O/eval-$p.done ] || { req2test evaluate --predictions $W/gen/$p/predictions.jsonl --project $p --instances $W/eval-$p.ids \
      --run-id Aplus-pilot-$p --workers 3 --metrics all >> $O/logs/eval-$p.log 2>&1 && req2test report --run-id Aplus-pilot-$p >> $O/logs/eval-$p.log 2>&1 \
      && rm -rf $O/runs/Aplus-pilot-$p && mkdir -p $O/runs && cp -r ~/.req2test/runs/Aplus-pilot-$p $O/runs/ && touch $O/eval-$p.done; }
done
touch $O/PILOT.finished
