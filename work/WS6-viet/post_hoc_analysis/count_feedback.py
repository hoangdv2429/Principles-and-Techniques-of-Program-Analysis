#!/usr/bin/env python3
"""Count human-reviewed E1 session evidence. Unknown != zero.
One row per session; line fields must point into that session JSONL.
This does not execute tests or infer causality from keyword matches.
"""
import csv,json,pathlib
B=pathlib.Path(__file__).resolve().parent
fields=['run','branch','instance_id','session_file','test_call_line','failure_output_line','edit_line','pass_output_line','ran_test','received_failure','edited_after_failure','failure_to_pass','context_table_edit','classification','duyet_boi']
p=B/'feedback_review.csv'
rs=list(csv.DictReader(p.open()))
links=json.loads((B/'session_links.json').read_text())
known={(x['experiment'],x['label'].split('-')[1],x['instance_id'],x['session_file']) for x in links if x['experiment'] in ['E1','E1r2']}
seen=set();groups={}
for n,r in enumerate(rs,2):
 if not r.get('duyet_boi','').strip():continue
 key=(r['run'],r['branch'],r['instance_id'],r['session_file'])
 if key not in known:raise ValueError(f'line {n}: session not linked to IID by quota')
 if key in seen:raise ValueError(f'line {n}: duplicate session review')
 seen.add(key)
 flags={f:r.get(f,'') for f in fields[8:13]}
 if any(v not in ['0','1'] for v in flags.values()):raise ValueError(f'line {n}: all five flags must be 0 or 1 after review')
 f={k:int(v) for k,v in flags.items()}
 def line(k):
  value=r.get(k,'')
  if not value.isdigit() or int(value)<1:raise ValueError(f'line {n}: missing {k}')
  return int(value)
 if f['ran_test']:line('test_call_line')
 if f['received_failure']:
  if not f['ran_test'] or line('failure_output_line')<=line('test_call_line'):raise ValueError(f'line {n}: invalid execution/failure order')
 if f['edited_after_failure']:
  if not f['received_failure'] or line('edit_line')<=line('failure_output_line'):raise ValueError(f'line {n}: invalid failure/edit order')
 if f['failure_to_pass']:
  if not f['edited_after_failure'] or line('pass_output_line')<=line('edit_line'):raise ValueError(f'line {n}: invalid edit/pass order')
 if f['context_table_edit'] and not f['edited_after_failure']:raise ValueError(f'line {n}: context.table repair needs failure/edit evidence')
 g=groups.setdefault(key[:2],dict(reviewed_sessions=0,**{k:0 for k in flags}));g['reviewed_sessions']+=1
 for k,v in f.items():g[k]+=v
out=[]
for exp in ['E1','E1r2']:
 for branch in ['A','B']:
  g=groups.get((exp,branch),dict(reviewed_sessions=0,**{k:None for k in fields[8:13]}))
  out.append(dict(run=exp,branch=branch,**g,scope='reviewed subset only; no extrapolation to missing sessions'))
(B/'e1_feedback_reviewed_counts.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))
