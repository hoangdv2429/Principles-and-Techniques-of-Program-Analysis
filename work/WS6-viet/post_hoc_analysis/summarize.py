#!/usr/bin/env python3
"""Derived tables, narrow mechanical screening; no new test execution."""
import collections,csv,json,pathlib,re
B=pathlib.Path(__file__).resolve().parent
R=B.parents[2]
def load(n):return json.loads((B/n).read_text())
def save(n,x):(B/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
cs=load('e1_context_candidates.json');scores=load('e1_scores.json')
for s in scores:
 s['pass_rate']=s['passed']/s['instances'];s['kc_given_pass']=s['kill_complete']/s['passed']
 s['context_table_log_mentions']=sum(x['run'].split('-')[0]==s['run'] and x['branch']==s['branch'] and 'context.table' in json.loads(x['excerpt'])['stdout_tail'] for x in cs)
 # Exclude warnings/assertions: narrower direct traceback signature.
 s['context_table_nonetype_tracebacks']=sum(x['run'].split('-')[0]==s['run'] and x['branch']==s['branch'] and re.search(r'context\.table\.[^\n]+\n[^\n]*\n\s*AttributeError: .NoneType',json.loads(x['excerpt'])['stdout_tail']) is not None for x in cs)
save('summary_tables.json',dict(e1=scores,path_predictions=[dict(run=e,number=sum(x['run']==e for x in load('e1plus_predictions.json')),path_check_candidates=sum(x['run']==e and x['path_check_candidate'] for x in load('e1plus_predictions.json'))) for e in ['Aplus','Aplus2']]))
# Human-readable table from every actual UT lineage (not matching by numeric IDs).
rs=list(csv.DictReader((B/'e1plus_lineage.csv').open()))
lines=['# Truy vết UT đã được đưa vào task A+','', 'Sinh bởi summarize.py. Nội dung nguyên vẹn và con trỏ JSON: e1plus_lineage.csv.', '', '| Feature / instance | UT | BRD → SRS → BD → DD |', '|---|---|---|']
for r in rs:
 chain=json.loads(r['chain']);ids=[x['item_id'].replace('DOC-','').replace('-0001#item.',' #') for x in reversed(chain)];lines.append('| '+r['instance_id']+' | '+r['ut']+' | '+' → '.join(ids)+' |')
(B/'e1plus_traceability.md').write_text('\n'.join(lines)+'\n')
# Review sheet for absent E1 logs: unknowns must be filled using source line/call IDs.
review=B/'feedback_review.csv'
if not review.exists():
 with review.open('w') as f:
  csv.writer(f,lineterminator='\n').writerow(['run','branch','instance_id','session_file','test_call_line','failure_output_line','edit_line','pass_output_line','ran_test','received_failure','edited_after_failure','failure_to_pass','context_table_edit','classification','duyet_boi'])
print(json.dumps(load('summary_tables.json'),ensure_ascii=False,indent=2))
