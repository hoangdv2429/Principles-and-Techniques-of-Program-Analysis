"""Checkpointed initial/repair jobs using the unchanged original generator.

No new sandbox settings. Per-job tasks are immutable; valid predictions are
skipped by the existing harness. Failed-attempt logs/state are archived first.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from operations import HERE, ROOT, DEADLINE, now, write_json, event, before_call
from async_activation import require_activation
from effective_schedule import schedule as effective_schedule

sys.path.insert(0,str(ROOT/'tools/overnight'))
import gen


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def read_rows(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()] if Path(p).exists() else []


def execute(job):
    require_activation()
    task=ROOT/job['task']; expected=job['ids']
    if sha(task)!=job['task_sha256'] or [r['instance_id'] for r in read_rows(task)]!=expected:
        raise RuntimeError('Immutable job task mismatch')
    out=ROOT/job['out'];out.mkdir(parents=True,exist_ok=True)
    cp=out/'checkpoint.json'; state=json.loads(cp.read_text()) if cp.exists() else {'rounds':0,'infra_retries':{},'status':'new'}
    if state['status']=='blocked':
        return state
    existing=read_rows(out/'predictions.jsonl')
    if len({r['instance_id'] for r in existing})!=len(existing) or not {r['instance_id'] for r in existing}<=set(expected):
        raise RuntimeError('Duplicate/unexpected prediction')
    if state['status']=='running':
        return dict(state,status='blocked',error='Interrupted running job: reconcile process/log/session before retry')
    if len(existing)==len(expected):
        if state['status']!='complete':
            return dict(state,status='blocked',error='Predictions without completed quota/provenance processing: reconcile, do not rerun')
        return state
    if state['status']=='quota':
        from operations import quota, quota_failure_resume_at, wait_naturally
        until=state.get('natural_resume_at') or quota_failure_resume_at(quota(), state.get('started_at'))
        if until is None:
            return dict(state,status='blocked',error='Quota: no trustworthy natural reset time; preserve checkpoint')
        wait_naturally(until,'resume interrupted generation after natural quota window')
        state.pop('natural_resume_at',None)
    before_call()
    if state['rounds']:
        snapshot=out/'attempts'/f'round-{state["rounds"]:02d}'
        if not snapshot.exists():
            snapshot.mkdir(parents=True)
            for p in out.glob('*.json*'):
                if p.is_file():shutil.copyfile(p,snapshot/p.name)
            ws=out/'workspaces'
            if ws.exists():
                for p in ws.iterdir():
                    if p.is_file():shutil.copyfile(p,snapshot/p.name)
                    elif p.is_dir():
                        q=HERE/'runs/model_quarantine'/job['job_id']/f'round-{state["rounds"]:02d}'/p.name
                        if not q.exists():shutil.copytree(p,q,symlinks=True)
    # Count actual generation/repair sessions, including failed provider sessions.
    session_ids=set()
    for p in (HERE/'logs').rglob('sessions/*.jsonl'):
        try:session_ids.add(json.loads(p.open().readline())['payload']['id'])
        except (ValueError,KeyError):pass
    for p in (ROOT/'codex-home/sessions').rglob('*.jsonl'):
        try:
            meta=json.loads(p.open().readline())['payload']
            if Path(meta.get('cwd','/')).is_relative_to(HERE/'predictions'):
                session_ids.add(meta['id'])
        except (ValueError,KeyError):pass
    # The frozen 80+80 design slots exclude documented quota/infra retry calls.
    # Do not silently consume a repair slot for an allowed failed-provider retry.
    schedule=effective_schedule()
    batch=next(b for b in schedule if b['batch']==job['batch'])
    if not set(expected)<=set(batch['instances']) or job['arm'] not in ('control','gates'):
        raise RuntimeError('Job outside frozen sample')
    if job['stage'] not in ('initial','g2','g4') or (job['arm']=='control' and job['stage']!='initial'):
        raise RuntimeError('Repair beyond frozen gate budget')
    slots={'initial':set(),'repair':set()}
    for p in (HERE/'inputs/jobs').glob('*.json'):
        d=json.loads(p.read_text());kind='initial' if d['stage']=='initial' else 'repair'
        slots[kind].update((i,d['arm'],d['stage']) for i in d['ids'])
    if any(len(s)>80 for s in slots.values()):raise RuntimeError('Frozen 80 initial / 80 repair slots exceeded')
    state['rounds']+=1
    attempt_started=now()
    state['started_at']=attempt_started
    logdir=HERE/'logs/jobs'/job['job_id'];logdir.mkdir(parents=True,exist_ok=True)
    label='BG09-'+job['job_id']
    os.environ['CODEX_HOME']=str(ROOT/'codex-home')
    gen.CODEX_HOME=ROOT/'codex-home'
    gen.MAX_NONQUOTA_RETRIES=0
    original=subprocess.call;original_throttle=gen.throttle;launches=[]

    def call(argv,**kwargs):
        argv=list(argv)
        if str(ROOT/'tools/overnight/drive.py') not in argv:
            raise RuntimeError('Only the frozen original TH driver is allowed')
        before_call()
        write_json(cp,dict(state,status='running',started_at=attempt_started,pid=os.getpid()))
        index=argv.index('--');argv[index:index]=['--timeout',str(min(1800,max(1,int(DEADLINE-time.time()))))]
        launches.append(dict(timestamp=now(),argv=argv))
        return original(argv,**kwargs)

    gen.subprocess.call=call
    # Preserve the driver and its sandbox; use the BG09 STOP-aware natural throttle.
    gen.throttle=lambda *args: before_call()
    gen_args=[str(ROOT/'tools/overnight/gen.py'),'--branch','Aplus','--tasks',str(task),'--out',str(out),
              '--workers','1','--label',label,'--logdir',str(logdir),'--max-resets','0']
    old_argv=sys.argv;sys.argv=gen_args;started=time.time()
    try:
        rc=gen.main()
    finally:
        sys.argv=old_argv;gen.subprocess.call=original;gen.throttle=original_throttle
    mapping=gen.ws_map(logdir/(label+'.run_agent.log'))
    captured=[]
    for src in (ROOT/'codex-home/sessions').rglob('*.jsonl'):
        if src.stat().st_mtime<started-2:continue
        data=src.read_bytes();events=[]
        for line in data.decode().splitlines():
            try:events.append(json.loads(line))
            except ValueError:pass
        if not events:continue
        meta=events[0].get('payload') or {};cwd=Path(meta.get('cwd','/'))
        if not cwd.is_relative_to(out/'workspaces'):continue
        target=logdir/'sessions'/src.name;target.parent.mkdir(exist_ok=True);shutil.copyfile(src,target)
        captured.append(dict(session_id=meta.get('id'),instance_id=mapping.get(int(cwd.name)),path=str(target.relative_to(ROOT)),sha256=sha(target)))
    rows=read_rows(out/'predictions.jsonl');by_id={r['instance_id']:r for r in rows}
    for previous in existing:
        if by_id.get(previous['instance_id'])!=previous:raise RuntimeError('A valid prediction changed')
    record=dict(timestamp=now(),job=job,round=state['rounds'],rc=rc,seconds=time.time()-started,
                launches=launches,sessions=captured,prior_generation_sessions=len(session_ids),
                generator_sha256=sha(ROOT/'tools/overnight/gen.py'),driver_sha256=sha(ROOT/'tools/overnight/drive.py'),
                adapter_sha256=sha(Path(__file__)),prediction_sha256=sha(out/'predictions.jsonl') if rows else None)
    write_json(out/('provenance-'+str(state['rounds']).zfill(2)+'.json'),record)
    if set(by_id)==set(expected):
        state.update(status='complete',completed_at=now(),pid=None)
    else:
        missing=set(expected)-set(by_id); errors={};quota_failure=False;retryable=True
        for n,i in mapping.items():
            if i not in missing:continue
            p=out/'workspaces'/f'{n:04d}.log';text=p.read_text(errors='replace') if p.exists() else ''
            if gen.QUOTA_RE.search(text):quota_failure=True;errors[i]='quota'
            elif 'Selected model is at capacity' in text or any(s in text.lower() for s in ('connection error','http 502','http 503')):
                used=state['infra_retries'].get(i,0)
                if used>=1:retryable=False;errors[i]='infrastructure retry exhausted'
                else:state['infra_retries'][i]=used+1;errors[i]='infrastructure; one retry queued'
            else:retryable=False;errors[i]='unknown/timeout; preserve partial artefact, diagnose'
        if len(errors)!=len(missing):retryable=False
        state.update(status='quota' if quota_failure else ('retry_ready' if retryable else 'blocked'),
                     missing=sorted(missing),errors=errors,pid=None)
        if quota_failure:
            from operations import quota,quota_failure_resume_at
            state['natural_resume_at']=quota_failure_resume_at(quota(),attempt_started)
    write_json(cp,state);event('model_job_checkpoint',job_id=job['job_id'],status=state['status'])
    return state
