#!/usr/bin/env python3
"""Read-only post-hoc extraction. Standard library only; never runs generated tests.
Session bodies are opened ONLY by names in allowed E1/A+ quota manifests.
No E2 outputs, workspaces or session bodies are read, even if labels unlock later.
"""
import argparse, collections, csv, hashlib, json, pathlib, re, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--sessions', action='append', default=[], help='Additional session root, e.g. on main machine')
a=ap.parse_args()
roots=[ROOT/'codex-home/sessions',pathlib.Path.home()/'.codex/sessions']+[pathlib.Path(p).expanduser() for p in a.sessions]
ev=[]; manifest={}
def relative(p):
 try:return str(p.relative_to(ROOT))
 except ValueError:return str(p)
def read(p):
 p=pathlib.Path(p);b=p.read_bytes();manifest[relative(p)]=hashlib.sha256(b).hexdigest();return b.decode()
def js(p):return json.loads(read(p))
def rows(p):
 for n,line in enumerate(read(p).splitlines(),1):
  if line.strip():yield n,json.loads(line)
def save(name,obj):
 (OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def csvout(name,rs):
 if not rs:return
 with (OUT/name).open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rs[0]),lineterminator='\n');w.writeheader();w.writerows(rs)
def evidence(kind,source,location,instance,branch,run,observation,**kw):
 ev.append(dict(kind=kind,source=relative(pathlib.Path(source)),location=location,instance_id=instance,branch=branch,run=run,observation=observation,**kw))
# Gate checked from main only, never inspect E2 outcomes.
gate=subprocess.run(['git','ls-tree','-r','--name-only','main','--','work/WS2-hien/e2_labels_agreed.csv'],cwd=ROOT,capture_output=True,text=True,check=True).stdout.strip()
head=subprocess.run(['git','rev-parse','HEAD'],cwd=ROOT,capture_output=True,text=True,check=True).stdout.strip()
save('scope.json',dict(head=head,e2_labels_file_on_local_main=bool(gate),e2_outputs_read=False,session_roots=list(map(str,roots))))
# E2 permitted inputs only; task/gold definitions are not generation logs.
mutants=js(ROOT/'results/E2/inputs/mutants.json')
tasks={d['instance_id']:(n,d) for n,d in rows(ROOT/'results/E2/inputs/Bbuggy.tasks.jsonl')}
e2=[]
for short in ['run-access-inner-content:23','program_sanity_check:3','feetest:7','transactions:45']:
 matches=[i for i in mutants if i.endswith(short.replace(':','.feature:'))]
 for iid in matches:
  m=mutants[iid];n,t=tasks[iid]
  e2.append(dict(instance_id=iid,mutant_id=m['id'],file=m['file'],line=m['start_line'],original=m['original'],mutated=m['mutated'],requirement=t['task']['criterion'].get('gherkin',''),prediction_comparison='NOT_READ_LOCKED',session_timeline='NOT_READ_LOCKED',status='INCONCLUSIVE'))
  evidence('E2_input','results/E2/inputs/mutants.json',f'/{iid}',iid,'B-buggy','E2',m)
  evidence('E2_requirement','results/E2/inputs/Bbuggy.tasks.jsonl',f'line {n} /task/criterion/gherkin',iid,'B-buggy','E2',t['task']['criterion'])
csvout('e2_instances.csv',e2)
# Independent E1 aggregates. Final harness execution is not agent feedback.
agg={}; ex=[]
for exp in ['E1','E1r2']:
 for p in sorted((ROOT/f'results/{exp}/runs').glob('*/*/th/instances.jsonl')):
  run=p.parents[2].name;branch=re.search(r'-(A|B)-',run).group(1)
  key=(exp,branch);s=agg.setdefault(key,collections.Counter())
  for n,d in rows(p):
   s['instances']+=1;s['passed']+=bool(d.get('passed'));s['kill_complete']+=bool(d.get('kill_complete'));s['outcome_'+d['outcome']]+=1
   evidence('E1_final_score',p,f'line {n}',d['instance_id'],branch,run,{k:d.get(k) for k in ['outcome','passed','kill_complete','recall']})
  ep=p.with_name('exec.jsonl')
  if ep.exists():
   for n,d in rows(ep):
    # Search only execution results, not produced code which might contain the token.
    text=json.dumps({k:d.get(k) for k in ['stdout_tail','per_step']})
    if 'context.table' in text or re.search(r"NoneType.{0,100}(subscript|iterable|headings|rows)",text):
     ex.append(dict(run=run,branch=branch,instance_id=d.get('item_id'),source=relative(ep),line=n,excerpt=text[-12000:]))
     evidence('E1_final_context_candidate',ep,f'line {n} /stdout_tail,/per_step',d.get('item_id'),branch,run,text[-12000:])
save('e1_scores.json',[dict(run=k[0],branch=k[1],**v) for k,v in sorted(agg.items())]);save('e1_context_candidates.json',ex)
# Paths lineage: export all doc items plus joined chains for UTs actually given.
trace=[]; selected=[]; predrows=[]
for exp,feat in [('Aplus2','v2algodclient_paths'),('Aplus','v2indexerclient_paths')]:
 base=ROOT/f'results/{exp}';docs={};loc={}
 for stage in ['brd','srs','basic_design','detail_design','test_ut']:
  p=next((base/f'masterba/{feat}/json/{stage}').glob('*.json'));d=js(p)
  for j,item in enumerate(d['content']['items']):
   docs[item['item_id']]=item;loc[item['item_id']]=(p,f'/content/items/{j}')
   if stage=='brd':docs[item['requirement_id']]=item
   evidence('E1plus_document',p,f'/content/items/{j}',None,'A+',exp, item,feature=feat,stage=stage)
 intake=base/f'intake/{feat}.md';txt=read(intake)
 evidence('E1plus_intake',intake,'line 1..EOF',None,'A+',exp,txt,feature=feat)
 # Walk actual explicit edges, never assume same numeric ID means same requirement.
 def ancestors(ref,seen=None):
  seen=set() if seen is None else seen
  if ref in seen or ref not in docs:return []
  seen.add(ref);item=docs[ref];out=[item]
  for field in ['verifies','refines','realizes','derives_from']:
   for parent in item.get(field,[]):out+=ancestors(parent,seen)
  return out
 tp=base/('Aplus.tasks.jsonl' if exp=='Aplus2' else 'pilot.Aplus.tasks.jsonl')
 for n,t in rows(tp):
  iid=t['instance_id']
  if feat+'.feature:' not in iid:continue
  fact=t['environment']['facts'][-1]
  evidence('E1plus_selected_fact',tp,f'line {n} /environment/facts/-1',iid,'A+',exp,fact)
  given=[]
  for ref,item in docs.items():
   tid=item.get('test_id')
   if tid and tid in fact:
    given.append(tid);chain=ancestors(ref)
    trace.append(dict(feature=feat,instance_id=iid,ut=tid,chain=json.dumps(chain,ensure_ascii=False),locations=json.dumps([dict(source=relative(loc[x['item_id']][0]),pointer=loc[x['item_id']][1]) for x in chain]),gherkin=t['task']['criterion'].get('gherkin','')))
  selected.append(dict(instance_id=iid,run=exp,ut_ids=given,fact=fact))
 for pp in sorted((base/'predictions').glob('*.jsonl')):
  for n,d in rows(pp):
   if feat+'.feature:' not in d['instance_id']:continue
   files=d.get('files',d.get('produced_files',[])); code='\n'.join(f.get('content',f.get('code','')) for f in files)
   # Screening flag only: actual snippets exported for manual review.
   snippets=[f'{i}: {line}' for i,line in enumerate(code.splitlines(),1) if re.search(r'@Then|assert|verifyPathUrls|getRequestUrl|expectedPath|TC-UT',line)]
   predrows.append(dict(run=exp,instance_id=d['instance_id'],source=relative(pp),line=n,path_check_candidate=bool(re.search(r'verifyPathUrls|expectedPath|getRawPath',code)),snippets=snippets,files=files))
   evidence('E1plus_prediction',pp,f'line {n} /files',d['instance_id'],'A+',exp,files)
csvout('e1plus_lineage.csv',trace);save('e1plus_selected_ut.json',selected);save('e1plus_predictions.json',predrows)
# Exact session linkage via quota; inspect no unlinked session bodies.
index=collections.defaultdict(list)
for root in roots:
 if root.exists():
  for p in root.rglob('*.jsonl'):index[p.name].append(p)
links=[];session_records=[];feedback=[]
for exp in ['E1','E1r2','Aplus','Aplus2','Aplus2r2']:
 q=ROOT/f'results/{exp}/quota.tsv'
 if not q.exists():continue
 qr=list(csv.DictReader(read(q).splitlines(),delimiter='\t'));seen=set()
 for qline,r in enumerate(qr,2):
  name=r.get('session_file','');iid=r.get('instance_id','');label=r.get('label','')
  if not iid:continue
  if (name,label,iid) in seen:continue
  seen.add((name,label,iid))
  if exp not in ['E1','E1r2'] and not any(f+'.feature:' in iid for f in ['v2algodclient_paths','v2indexerclient_paths']):continue
  paths=index.get(name,[])
  links.append(dict(experiment=exp,label=label,instance_id=iid,session_file=name,available=bool(paths),source=relative(q),line=qline))
  if not paths:continue
  p=paths[0]; calls={};records=[]
  for n,d in rows(p):
   pay=d.get('payload',{});typ=pay.get('type','')
   if d.get('type')=='response_item' and (typ in ['function_call','custom_tool_call','function_call_output','custom_tool_call_output'] or pay.get('role')=='assistant'):
    text=json.dumps(pay,ensure_ascii=False)
    rec=dict(source=relative(p),line=n,timestamp=d.get('timestamp'),kind=typ,instance_id=iid,branch=('A+' if exp.startswith('Aplus') else re.search(r'-(A|B)-',label).group(1)),run=label,payload=pay)
    records.append(rec)
    if 'call' in typ and not typ.endswith('output'):calls[pay.get('call_id')]=rec
  session_records.extend(records)
  # Conservative candidate extraction. Does not claim causality or success from token hits.
  for rec in records:
   if rec['kind'] in ['function_call','custom_tool_call']:
    inp=rec['payload'].get('input',rec['payload'].get('arguments',''))
    if re.search(r'\b(behave|pytest|mvn|gradle|gradlew)\b',str(inp)):
     out=[x for x in records if x['kind'].endswith('output') and x['payload'].get('call_id')==rec['payload'].get('call_id')]
     feedback.append(dict(instance_id=iid,run=label,source=relative(p),call_line=rec['line'],input=inp,outputs=out,classification='CANDIDATE_REQUIRES_REVIEW'))
save('session_links.json',links);save('session_events.json',session_records);save('execution_candidates.json',feedback)
# E1 coverage and null counts when source logs missing.
summary=[]
for exp in ['E1','E1r2']:
 for b in ['A','B']:
  group=[x for x in links if x['experiment']==exp and re.search(r'-(A|B)-',x['label']).group(1)==b]
  summary.append(dict(run=exp,branch=b,quota_sessions=len({x['session_file'] for x in group}),linked_instances=len({x['instance_id'] for x in group}),available_sessions=sum(x['available'] for x in group),sessions_running_tests=None,sessions_receiving_failure=None,sessions_editing_after_failure=None,sessions_failure_to_pass=None,context_table_repairs=None,note='NULL = not adjudicated; never infer zero from missing logs. See execution_candidates.json on a machine with sessions.'))
save('e1_feedback_summary.json',summary)
# Store exact static excerpts as provenance; no external source access needed.
for rel,terms in {
 'Req2Test-Bench/req2test/inference/prompt.py':['The scenario can be run','unmodified production code'],
 'tools/overnight/drive.py':['branch ==','materialize'],
 'tools/overnight/gen.py':['CODEX_ARGS','features.multi_agent','sandbox'],
 'Req2Test-Bench/req2test/inference/run_agent.py':['bubblewrap sandbox','commands it ran','runtime'],
 'tools/aplus/pipeline.sh':['no-review-gates'],
 'tools/aplus/masterba_codex.py':['MODEL =','EFFORT =','Do not run commands'],
 'master-ba/agents/requirements-analyst.md':['Never invent','Cite the source'],
 'master-ba/skills/qa-review/checklists/brd.toml':['No solution or implementation detail'],
 'master-ba/src/masterba/agents/srs_writer.py':['<brd>'],
 'master-ba/src/masterba/agents/unit_test_writer.py':['<basic_design>','<detail_design>'],
 'master-ba/agents/unit-test-design.md':['Never invent','Everything is tested'],
}.items():
 for n,line in enumerate(read(ROOT/rel).splitlines(),1):
  if any(t in line for t in terms):evidence('configuration',rel,f'line {n}',None,'A/B/A+','static snapshot',line)
for rec in session_records:
 evidence('session_event',rec['source'],f"line {rec['line']}",rec['instance_id'],rec['branch'],rec['run'],rec['payload'])
with (OUT/'evidence.jsonl').open('w') as f:
 for d in ev:f.write(json.dumps(d,ensure_ascii=False)+'\n')
save('source_hashes.json',manifest)
print(json.dumps(dict(e2_inputs=len(e2),lineage_rows=len(trace),predictions=len(predrows),session_links=len(links),available_sessions=sum(x['available'] for x in links),e1_summary=summary,e1_scores=[dict(run=k[0],branch=k[1],**v) for k,v in sorted(agg.items())]),ensure_ascii=False,indent=2))
