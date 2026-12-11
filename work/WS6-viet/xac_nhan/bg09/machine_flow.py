"""Per-batch G2/G4 dependencies, immutable tasks/requests and candidate locks."""
import copy
import difflib
import hashlib
import json
import subprocess
from pathlib import Path
from operations import HERE, ROOT, now, write_json
from publish import sha
from effective_schedule import input_path

FROZEN=HERE.parent


def rows(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()] if Path(p).exists() else []


def fixed_file(path,data):
    raw=json.dumps(data,ensure_ascii=False,indent=2)+'\n'
    if path.exists():
        if json.loads(path.read_text())!=data:raise RuntimeError('Immutable JSON changed: '+str(path))
    else:
        path.parent.mkdir(parents=True,exist_ok=True);path.write_text(raw)
    return path


def candidate_file(batch,point,data):
    p=HERE/'predictions/candidates'/(batch+'-'+point+'.jsonl')
    raw=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in data)
    if p.exists() and rows(p)!=data:raise RuntimeError('Candidate changed: '+str(p))
    if not p.exists():p.parent.mkdir(parents=True,exist_ok=True);p.write_text(raw)
    return p


def info(p):
    return {'path':str(p.relative_to(ROOT)),'sha256':sha(p)}


def job(batch,arm,stage,tasks):
    name=batch+'-'+arm+'-'+stage;p=HERE/'inputs/jobs'/(name+'.tasks.jsonl')
    raw=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in tasks)
    if p.exists() and p.read_text()!=raw:raise RuntimeError('Original job prompt would change')
    if not p.exists():p.parent.mkdir(parents=True,exist_ok=True);p.write_text(raw)
    desc={'job_id':name,'batch':batch,'arm':arm,'stage':stage,'ids':[r['instance_id'] for r in tasks],
          'task':str(p.relative_to(ROOT)),'task_sha256':sha(p),
          'out':str((HERE/'predictions/jobs'/name).relative_to(ROOT))}
    fixed_file(HERE/'inputs/jobs'/(name+'.json'),desc)
    return desc


def result(j):
    p=ROOT/j['out']/'predictions.jsonl';rr=rows(p)
    if len(rr)!=len(j['ids']) or {r['instance_id'] for r in rr}!=set(j['ids']):return None
    checkpoint=p.parent/'checkpoint.json'
    if not checkpoint.exists() or json.loads(checkpoint.read_text()).get('status')!='complete':return None
    state=json.loads(checkpoint.read_text())
    provenance=json.loads((p.parent/('provenance-'+str(state['rounds']).zfill(2)+'.json')).read_text())
    if provenance['prediction_sha256']!=sha(p):raise RuntimeError('Completed job prediction hash changed')
    return {r['instance_id']:r for r in rr}


def receipt(req):
    expected=req['run_id']; found={}
    for p in (HERE/'receipts/main-machine').rglob('receipt_g*.json'):
        r=json.loads(p.read_text())
        if r.get('run_id')!=expected:continue
        found[sha(p)]=(p,r)
    if not found:return None
    complete=[]
    for p,r in found.values():
        if r.get('rc')!=0:continue
        if req['stage']=='g2':
            request_path=HERE/'requests'/req['_request_name']
            if r['request']['sha256']!=sha(request_path):raise RuntimeError('G2 request hash mismatch')
            for key,pair in r['inputs_sha256_checked'].items():
                if key not in req or pair['actual']!=pair['expected'] or pair['actual']!=req[key]['sha256']:
                    raise RuntimeError('G2 candidate/input hash mismatch')
            if {v['instance_id'] for v in r['instances']}!=set(req['instances']):raise RuntimeError('G2 IDs mismatch')
            if r['summary'].get('infrastructure') or r['summary'].get('timeout_undetermined') or r['summary'].get('missing'):continue
            if any(v.get('classification') not in ('pass','test_failure') for v in r['instances']):continue
            if any((v['classification']=='pass')!=(v['outcome']=='passed') for v in r['instances']):raise RuntimeError('G2 classification mismatch')
            if any(len(set(v.get('outcomes_all_runs',[])))>1 for v in r['instances']):
                raise RuntimeError('Unstable sandbox outcome; do not choose a favorable run')
        else:
            hashes=r.get('sha256',{})
            if any(hashes.get(k)!=req[key]['sha256'] for k,key in [('predictions','predictions'),('instances','ids'),('sample','sample')]):
                raise RuntimeError('G4 input hash mismatch')
            if {v['instance_id'] for v in r['instances']}!=set(req['instances']):raise RuntimeError('G4 IDs mismatch')
            samples={v['instance_id']:set(v['mutant_ids']) for v in json.loads((FROZEN/'mutant_sample.json').read_text())['rows']}
            valid=True
            for v in r['instances']:
                pairs=v.get('pairs',[])
                if len(pairs)!=10 or {x['mutant_id'] for x in pairs}!=samples[v['instance_id']]:raise RuntimeError('G4 differs from frozen S_i')
                if v.get('status')!='complete' or v.get('dropped') or v.get('missing'):valid=False;continue
                if any(x.get('outcome') not in ('passed','failed') for x in pairs):valid=False
                if any(x.get('verdict')!=('survived' if x.get('outcome')=='passed' else 'kill') for x in pairs):valid=False
                if bool(v['warning'])!=any(x.get('outcome')=='passed' for x in pairs):raise RuntimeError('G4 warning mismatch')
            if not valid:continue
        complete.append((p,r))
    if not complete:return None
    signatures={json.dumps([(v['instance_id'],v.get('classification'),v.get('outcome'),v.get('pairs')) for v in r['instances']],sort_keys=True) for _,r in complete}
    if len(signatures)>1:raise RuntimeError('Conflicting complete receipts; operator must resolve')
    return complete[0]


def request(batch,stage,point,pred,ids,project):
    suffix='' if point=='initial' else '-'+point
    p=HERE/'requests'/(batch+'-'+stage+suffix+'.json')
    if p.exists():
        r=json.loads(p.read_text())
        if r['predictions']['sha256']!=sha(ROOT/r['predictions']['path']) or r['instances']!=ids:
            raise RuntimeError('Existing request/input changed')
        if rows(ROOT/r['predictions']['path'])!=rows(pred):raise RuntimeError('Existing request points to a different candidate')
        r['_request_name']=p.name;return r,p
    idfile=HERE/'inputs'/('ids-'+batch+'-'+stage+suffix+'.ids')
    idfile.write_text('\n'.join(ids)+'\n')
    r={'schema':'bg09-machine-request/1','stage':stage,'point':point,'batch':batch,'project':project,'arm':'gates',
       'branch':'ws6-viet','run_id':'BG09-'+batch+'-gates-'+point+'-'+stage+'-'+now()[:10].replace('-',''),
       'instances':ids,'predictions':info(pred),'ids':info(idfile),'sample':info(FROZEN/'mutant_sample.json'),
       'pools':info(FROZEN/'effective_pools.jsonl'),'pool_sources':info(FROZEN/'pool_sources.json')}
    if stage=='g2':
        ev={x['instance_id']:x for x in rows(FROZEN/'heldout.jsonl')}
        source=[{'instance_id':v['instance_id'],'project':project,'scenario':ev[v['instance_id']]['scenario']['gherkin'],
                 'produced_files':[{'code':f['content'],'path':f['path']} for f in v['files'] if f['path'].endswith('.py' if project=='python-docx' else '.java')]} for v in rows(pred)]
        inp=HERE/'inputs'/(batch+'-static-'+point+'.jsonl');inp.write_text(''.join(json.dumps(v)+'\n' for v in source))
        output=HERE/'receipts'/(batch+'-static-'+point+'.jsonl')
        run=subprocess.run([str(ROOT/'.venv/bin/python'),'-B',str(FROZEN/'gates.py'),str(inp)],capture_output=True,text=True,check=True,cwd=ROOT)
        output.write_text(run.stdout);r.update(static_input=info(inp),static_output=info(output),metrics='exec',sandbox_timeout_seconds=600)
        r['command']=['.venv/bin/req2test','evaluate','--predictions',r['predictions']['path'],'--project',project,'--instances',r['ids']['path'],'--run-id',r['run_id'],'--metrics','exec']
    else:
        r['command']=['.venv/bin/python','-I','work/WS1-hoang/bg09-may-chinh/slice_eval.py','--predictions',r['predictions']['path'],'--project',project,'--instances',r['ids']['path'],'--sample',r['sample']['path'],'--run-id',r['run_id'],'--receipt','work/WS1-hoang/bg09-may-chinh/runs/'+r['run_id']+'/receipt_g4.json']
        sample={v['instance_id']:v['mutant_ids'] for v in json.loads((FROZEN/'mutant_sample.json').read_text())['rows']}
        r['sampled_mutant_ids']={i:sample[i] for i in ids}
        r['note']='Exactly frozen S_i, not full mutation. Return outcome per pair and survivor location/diff if warning.'
    fixed_file(p,r);r=dict(r,_request_name=p.name);return r,p


def mutation_feedback(project,i,survivors):
    samples={v['instance_id']:set(v['mutant_ids']) for v in json.loads((FROZEN/'mutant_sample.json').read_text())['rows']}
    if not set(survivors)<=samples[i]:raise RuntimeError('Non-sample feedback refused')
    source=next(r for r in json.loads((FROZEN/'pool_sources.json').read_text())['sources'] if r['project']==project)
    manifest=Path.home()/'.req2test/kits'/project/'1.1/mutation/manifest.json.zst'
    if sha(manifest)!=source['manifest_sha256']:raise RuntimeError('Mutation manifest hash mismatch')
    data=json.loads(subprocess.check_output(['zstd','-dc',str(manifest)],text=True))
    selected={v['id']:v for v in data['mutants'] if v['id'] in survivors}
    if set(selected)!=set(survivors):raise RuntimeError('Survivor metadata absent')
    out=[]
    for m in survivors:
        row=selected[m];original=row['original'];mutated=row['mutated']
        if not isinstance(original,str) or not isinstance(mutated,str):raise RuntimeError('Unsupported mutation diff schema')
        out.append({k:row[k] for k in ('id','file','start_line','start_col','end_line','end_col','original','mutated','operator')})
    return out


def repair_job(batch,stage,base_tasks,candidates,feedback):
    prompt=next(line[2:] for line in (FROZEN/'HUONG_DAN.md').read_text().splitlines() if line.startswith('> Preserve the original Gherkin'))
    tasks=[]
    for task in base_tasks:
        i=task['instance_id']
        if i not in feedback:continue
        r=copy.deepcopy(task)
        r['environment']['facts'].append(prompt+'\n\n'+json.dumps({'candidate':candidates[i],'gate_feedback':feedback[i]},ensure_ascii=False))
        tasks.append(r)
    return job(batch,'gates',stage,tasks)


def lock(batch,arm,candidates,source):
    p=candidate_file(batch,'final-'+arm,list(candidates.values()))
    target=HERE/'predictions/final'/batch/arm/'lock.json'
    fixed_file(target,dict(stage='final',batch=batch,arm=arm,predictions_path=str(p.relative_to(ROOT)),prediction_sha256=sha(p),source=source))
    return target


def full_requests(batch):
    """Prepare full scoring only after both final arm hashes have been locked."""
    name=batch['batch'];project=name.rsplit('-b',1)[0];out=[]
    locks={arm:HERE/'predictions/final'/name/arm/'lock.json' for arm in batch['order']}
    if not all(p.exists() for p in locks.values()):return out
    ids=input_path(batch,'.ids')
    if ids.read_text().splitlines()!=batch['instances']:raise RuntimeError('Final IDs changed')
    for arm,p in locks.items():
        d=json.loads(p.read_text());pred=ROOT/d['predictions_path']
        if sha(pred)!=d['prediction_sha256']:raise RuntimeError('Final prediction hash changed')
        path=HERE/'requests'/(name+'-'+arm+'-full.json')
        if path.exists():out.append(path);continue
        run_id='BG09-'+name+'-'+arm+'-final-'+now()[:10].replace('-','')
        fixed_file(path,dict(schema='bg09-machine-request/1',stage='full',batch=name,arm=arm,project=project,
            branch='ws6-viet',run_id=run_id,instances=batch['instances'],predictions=info(pred),ids=info(ids),
            sample=info(FROZEN/'mutant_sample.json'),pools=info(FROZEN/'effective_pools.jsonl'),
            pool_sources=info(FROZEN/'pool_sources.json'),final_lock=info(p),
            command=['.venv/bin/req2test','evaluate','--predictions',str(pred.relative_to(ROOT)),
                     '--project',project,'--instances',str(ids.relative_to(ROOT)),'--run-id',run_id,'--workers','3','--metrics','all'],
            report_command=['.venv/bin/req2test','report','--run-id',run_id],
            requested_receipt=['command/rc/time','all input/runtime hashes','raw instances/exec/mutation outcomes with IDs','gate and full costs separately'],
            note='Final candidate locked before full scoring. Return raw score; no feedback to initial generation or control. Duy computes independently.'))
        out.append(path)
    return out


def advance(batch):
    """Return one legal model action plus all pending requests; never skips a gate."""
    name=batch['batch'];project=name.rsplit('-b',1)[0];base=HERE/'inputs'/(name+'.Aplus.tasks.jsonl');pending=[]
    if not base.exists():return None,pending,'waiting_BA'
    tasks=rows(base)
    if [r['instance_id'] for r in tasks]!=batch['instances']:raise RuntimeError('Effective task IDs mismatch')
    for arm in batch['order']:
        final=HERE/'predictions/final'/name/arm/'lock.json'
        if final.exists():
            d=json.loads(final.read_text())
            if sha(ROOT/d['predictions_path'])!=d['prediction_sha256']:raise RuntimeError('Final lock changed')
            continue
        legacy=HERE/'predictions/initial'/name/arm/'resolved.predictions.jsonl'
        if not legacy.exists():legacy=legacy.with_name('predictions.jsonl')
        initial=job(name,arm,'initial',tasks)
        data={r['instance_id']:r for r in rows(legacy)} if legacy.exists() else result(initial)
        if not data or set(data)!=set(batch['instances']):return initial,pending,'ready_initial'
        candidates={i:data[i] for i in batch['instances']}
        if arm=='control':lock(name,arm,candidates,'single initial prediction; no feedback');continue
        pred=legacy if legacy.exists() else candidate_file(name,'initial',list(candidates.values()))
        req,rp=request(name,'g2','initial',pred,list(candidates),project);pending.append(rp);g2=receipt(req)
        if not g2:return None,pending,'waiting_G2'
        static={r['instance_id']:r['warnings'] for r in rows(ROOT/req['static_output']['path'])}
        outcomes={r['instance_id']:r for r in g2[1]['instances']}
        needs={i for i,r in outcomes.items() if r['classification']!='pass' or static.get(i)}
        passed={i for i,r in outcomes.items() if r['classification']=='pass'}
        if needs:
            feedback={i:{'stage':'g2','warnings':static.get(i,[]),'command':g2[1]['command'],
                         'outcome':outcomes[i]['outcome'],'exit_codes':outcomes[i]['exit_codes'],'stdout_tail':outcomes[i]['stdout_tail']} for i in needs}
            fix=repair_job(name,'g2',tasks,candidates,feedback);fixed=result(fix)
            if fixed is None:return fix,pending,'ready_G2_repair'
            candidates.update(fixed);part=candidate_file(name,'g2-repair-check',[candidates[i] for i in batch['instances'] if i in needs])
            recheck,p=request(name,'g2','after-g2',part,[i for i in batch['instances'] if i in needs],project);pending.append(p);checked=receipt(recheck)
            if not checked:return None,pending,'waiting_G2_recheck'
            passed-=needs;passed|={r['instance_id'] for r in checked[1]['instances'] if r['classification']=='pass'}
        if not passed:lock(name,'gates',candidates,'G2 failed after bounded repair');continue
        point='after-g2' if needs else 'initial'
        sample_pred=pred if not needs and len(passed)==len(batch['instances']) else candidate_file(name,'g4-'+point,[candidates[i] for i in batch['instances'] if i in passed])
        sample,p=request(name,'g4',point,sample_pred,[i for i in batch['instances'] if i in passed],project);pending.append(p);g4=receipt(sample)
        if not g4:return None,pending,'waiting_G4'
        warned={r['instance_id']:r for r in g4[1]['instances'] if r['warning']}
        if warned:
            feedback={i:{'stage':'g4','surviving_sample_mutants':mutation_feedback(project,i,[x['mutant_id'] for x in row['pairs'] if x['outcome']=='passed'])} for i,row in warned.items()}
            fix=repair_job(name,'g4',tasks,candidates,feedback);fixed=result(fix)
            if fixed is None:return fix,pending,'ready_G4_repair'
            candidates.update(fixed);ids=[i for i in batch['instances'] if i in warned]
            after=candidate_file(name,'g4-repair-check',[candidates[i] for i in ids])
            recheck,p=request(name,'g2','after-g4',after,ids,project);pending.append(p);checked=receipt(recheck)
            if not checked:return None,pending,'waiting_G2_after_G4'
            ids=[r['instance_id'] for r in checked[1]['instances'] if r['classification']=='pass']
            if ids:
                after=candidate_file(name,'g4-repaired-sample',[candidates[i] for i in batch['instances'] if i in ids])
                again,p=request(name,'g4','after-g4',after,[i for i in batch['instances'] if i in ids],project);pending.append(p)
                if not receipt(again):return None,pending,'waiting_G4_recheck'
        lock(name,'gates',candidates,'G2/G4 complete; at most one repair per gate; keep final even if warning')
    return None,pending,'both_arms_locked'
