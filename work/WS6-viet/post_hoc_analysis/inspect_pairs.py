#!/usr/bin/env python3
"""Extract final A/B pair evidence; never interprets this as an edit timeline."""
import json,pathlib
B=pathlib.Path(__file__).resolve().parent;R=B.parents[2];out=[]
for exp in ['E1','E1r2']:
 for p in sorted((R/f'results/{exp}/runs').glob('*/*/th/exec.jsonl')):
  for n,line in enumerate(p.open(),1):
   d=json.loads(line)
   if not d['item_id'].endswith(('tbl-merge-cells.feature:42','doc-add-table.feature:7')):continue
   out.append(dict(run=p.parents[2].name,instance_id=d['item_id'],source=str(p.relative_to(R)),line=n,outcome=d['outcome'],per_step=d['per_step'],stdout_tail=d['stdout_tail'],produced_files=d['produced_files']))
(B/'e1_pairs.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Wrote',len(out),'final A/B records; these are not agent sessions.')
