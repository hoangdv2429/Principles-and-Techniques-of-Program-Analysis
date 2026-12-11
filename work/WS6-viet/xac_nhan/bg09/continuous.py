"""Single model worker: resume BA, overlap independent batches, publish gate requests.

Only inter-batch order differs under Hoang's recorded approval. Original BA,
TH/bwrap driver, model, prompts, sample and gate dependencies remain fixed.
"""
import argparse
import fcntl
import json
import os
import subprocess
import sys
import time
from operations import HERE,ROOT,DEADLINE,now,event,quota,write_json
from async_activation import require_activation
from publish import git,commit_push,deliver
from collect_receipts import collect
from machine_flow import advance,rows,lock,full_requests
from model_jobs import execute
import unattended_prepare as ba
from effective_schedule import schedule as effective_schedule, active_features, EXCLUDED, FEATURE


def state(status,**kwargs):
    write_json(HERE/'runs/continuous_checkpoint.json',dict(status=status,timestamp=now(),pid=os.getpid(),**kwargs))


def report(batch_states):
    schedule=effective_schedule();features=ba.read(HERE/'inputs/provenance.json')
    counts={}
    for b in schedule:
        arms={}
        for arm in b['order']:
            legacy=HERE/'predictions/initial'/b['batch']/arm/'resolved.predictions.jsonl'
            if not legacy.exists():legacy=legacy.with_name('predictions.jsonl')
            p=legacy if legacy.exists() else HERE/'predictions/jobs'/(b['batch']+'-'+arm+'-initial')/'predictions.jsonl'
            rr=rows(p)
            if len(rr)!=len({r['instance_id'] for r in rr}):raise RuntimeError('Duplicate initial prediction')
            arms[arm]=len(rr)
        counts[b['batch']]=dict(initial=arms,status=batch_states.get(b['batch'],'not_advanced'))
    feature_status={}
    for f in features:
        folder=HERE/'logs/ba'/f['key'];ledger=rows(folder/'attempts.jsonl');halt=folder/'halt.json'
        feature_status[f['key']]=dict(complete=ba.completed(f['key']),calls=sum(r.get('event')=='start' for r in ledger),
            stages={s:(folder/(s+'.ok')).exists() for s in ba.STAGES},halt=ba.read(halt) if halt.exists() else None)
    data=dict(timestamp=now(),BA_complete=sum(ba.completed(f['key']) for f in features),BA_total=len(features),features=feature_status,
        initial_complete=sum(sum(v['initial'].values()) for v in counts.values()),initial_total=76,original_initial_total=80,
        BA_active_total=len(active_features(features)),excluded_instances=EXCLUDED,excluded_feature=FEATURE,
        batches=counts,quota=quota(),repairs={s:sum(len(rows(p)) for p in (HERE/'predictions/jobs').glob('*-gates-'+s+'/predictions.jsonl')) for s in ('g2','g4')})
    write_json(HERE/'runs/live_status.json',data)
    return data


def publish_pending(requests,label):
    from machine_flow import receipt
    pending=[]
    for p in requests:
        r=ba.read(p)
        # The original G2 handoff predates the delivery ledger. A valid receipt proves delivery.
        if r['stage'] in ('g2','g4') and receipt(dict(r,_request_name=p.name)):continue
        if not (HERE/'receipts/deliveries'/(p.stem+'.json')).exists():pending.append(p)
    if not pending:return False
    # Reuse the published request commit when only notification delivery is pending.
    # All request inputs were included in the original handoff; no repeat push.
    remote=git('rev-parse','--verify','origin/ws6-viet',check=False)
    commit=remote.stdout.strip() if remote.returncode==0 else None
    if commit:
        for p in pending:
            old=git('show',commit+':'+str(p.relative_to(ROOT)),check=False)
            if old.returncode or old.stdout.encode()!=p.read_bytes():
                commit=None
                break
    if commit is None:commit=commit_push(label)
    delivered=[deliver(p,commit) for p in pending]
    # Delivery receipts are local until the next required handoff/end.
    return not all(delivered)


def main(once=False):
    (HERE/'runs').mkdir(exist_ok=True)
    with (HERE/'runs/continuous.lock').open('a') as serial, (HERE/'runs/unattended_prepare.lock').open('a') as prep:
        for stream in (serial,prep):
            try:fcntl.flock(stream,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:raise RuntimeError('Another BG09 model/preparation worker is active')
        require_activation()
        from log_archive import require_live_logs
        require_live_logs()
        subprocess.run([sys.executable,'-B',str(HERE.parent/'preflight.py'),str(HERE.parent/'approval.json')],cwd=ROOT,check=True)
        if git('config','user.name').stdout.strip()!='viettt':raise RuntimeError('Expected Viet Git identity')
        # A previous worker predating these locks must be reconciled explicitly.
        processes=subprocess.check_output(['ps','-eo','pid,args'],text=True)
        active=[line for line in processes.splitlines() if any(s in line for s in ('tools/overnight/drive.py','bg09/run_feature.py','bg09/ba_guard.py'))]
        if active:raise RuntimeError('Existing model process; reconcile before starting a second worker')
        if not once:
            # Read-only release checks and existing runtime probes, never environment installation.
            subprocess.run([sys.executable,'-B',str(HERE/'verify_release.py')],cwd=ROOT,check=True)
            probes=[]
            for project in ('python-docx','algorand-sdk'):
                argv=[str(ROOT/'.venv/bin/req2test'),'runtime','preflight','--project',project,
                      '--workspace-root',str(HERE/'runs/runtime-probes')]
                start=time.time();p=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True)
                log=HERE/'logs'/('runtime-resume-'+project+'-'+str(time.time_ns())+'.log');log.write_text(p.stdout+p.stderr)
                probes.append(dict(project=project,timestamp=now(),argv=argv,rc=p.returncode,seconds=time.time()-start,log=str(log.relative_to(ROOT))))
                if p.returncode:raise RuntimeError('Existing runtime probe failed: '+project)
            write_json(HERE/'receipts'/('runtime_resume_'+str(time.time_ns())+'.json'),probes)
        schedule=effective_schedule();features=active_features(ba.read(HERE/'inputs/provenance.json'))
        feature_errors={};batch_errors={};last_fetch=0
        try:
            while time.time()<DEADLINE:
                if (HERE/'runs/STOP').exists():raise RuntimeError('Operator STOP; checkpoint preserved')
                if time.time()-last_fetch>120:
                    try:collect()
                    except Exception as exc:event('receipt_fetch_error',error=str(exc))
                    last_fetch=time.time()
                # Export already finished features/build tasks without consuming model quota.
                for f in features:
                    if ba.completed(f['key']) and not ba.exports(f['key']):
                        if ba.run('export_ba.py',f['key']):raise RuntimeError('BA export failed')
                byfeature={f['feature']:f for f in features}
                for b in schedule:
                    if all(ba.completed(byfeature[i.rsplit(':',1)[0]]['key']) for i in b['instances']):
                        p=HERE/'inputs'/(b['batch']+'.Aplus.tasks.jsonl')
                        if not p.exists() and ba.run('build_tasks.py',b['batch']):raise RuntimeError('Task build failed')
                        if p.exists():
                            from publish import sha
                            if sha(p)!=ba.read(HERE/'inputs'/(b['batch']+'.Aplus.provenance.json'))['task_sha256']:raise RuntimeError('Aplus task changed')
                jobs=[];statuses={};pending=[]
                for b in schedule:
                    if b['batch'] in batch_errors:
                        statuses[b['batch']]='blocked: '+batch_errors[b['batch']];continue
                    try:
                        j,requests,status=advance(b)
                        statuses[b['batch']]=status;pending+=requests
                        if status=='both_arms_locked':pending+=full_requests(b)
                        if j:jobs.append(j)
                    except Exception as exc:
                        batch_errors[b['batch']]=str(exc);statuses[b['batch']]='blocked: '+str(exc)
                        event('batch_blocked',batch=b['batch'],error=str(exc))
                report(statuses)
                delivery_pending=publish_pending(pending,'handoff ready gate requests')
                if once:
                    state('offline_plan_only',batches=statuses,model_jobs=jobs,feature_errors=feature_errors,batch_errors=batch_errors);return
                # Ready executable jobs take priority, in effective schedule order.
                if jobs:
                    j=jobs[0];state('running_model_job',job=j,batches=statuses)
                    result=execute(j)
                    event('local_checkpoint_only',job=j['job_id'],status=result['status'])
                    if result['status']=='blocked':batch_errors[j['batch']]=str(result.get('errors') or result.get('error'))
                    if result['status']=='quota' and not result.get('natural_resume_at'):
                        raise RuntimeError('Provider quota; checkpoint saved, natural reset time unavailable')
                    continue
                # Resume interrupted BA before new features; no completed stage is repeated.
                remaining=[f for f in features if not ba.completed(f['key']) and f['key'] not in feature_errors]
                remaining.sort(key=lambda f:not (HERE/'logs/ba'/f['key']/'attempts.jsonl').exists())
                if remaining:
                    f=remaining[0];key=f['key'];state('running_BA',feature=key,batches=statuses)
                    try:
                        ba.handle_halt(key)
                        rc=ba.run('run_feature.py',key)
                        while rc and ba.handle_halt(key):
                            rc=ba.run('run_feature.py',key)
                        if rc or not ba.completed(key):
                            if (HERE/'logs/ba'/key/'halt.json').exists():ba.handle_halt(key)
                            raise ba.FeatureDecision('BA QA/round checkpoint requires owner review: '+key)
                    except ba.FeatureDecision as exc:
                        feature_errors[key]=str(exc);event('feature_decision_required',feature=key,error=str(exc))
                    except Exception as exc:
                        # Provider/global infrastructure is a mandatory stop, not test failure.
                        raise RuntimeError('BA '+key+': '+str(exc)) from exc
                    event('local_checkpoint_only',feature=key)
                    continue
                waiting = delivery_pending or any(s.startswith('waiting_G') for s in statuses.values())
                state('waiting_receipts' if waiting else 'no_remaining_legal_model_job',batches=statuses,
                      feature_errors=feature_errors,batch_errors=batch_errors)
                if (all(s=='both_arms_locked' for s in statuses.values()) and not delivery_pending) or not waiting:
                    report(statuses)
                    commit_push('completed local work round; terminal checkpoint')
                    return
                time.sleep(30)
            raise RuntimeError('Frozen generation cutoff reached')
        except Exception as exc:
            state('blocked',error=str(exc),feature_errors=feature_errors,batch_errors=batch_errors)
            event('continuous_blocked',error=str(exc))
            try:commit_push('save blocked checkpoint')
            except Exception as publishing:event('checkpoint_publication_failed',error=str(publishing))
            raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--detach',action='store_true');p.add_argument('--once',action='store_true');p.add_argument('--status',action='store_true');p.add_argument('--publish-checkpoint',action='store_true');a=p.parse_args()
    if a.publish_checkpoint:
        from operations import natural_wait_until
        require_activation()
        cp=HERE/'runs/continuous_checkpoint.json';d=ba.read(cp) if cp.exists() else {}
        if d.get('status') not in ('blocked','waiting_receipts','no_remaining_legal_model_job') and not natural_wait_until(quota()):
            raise RuntimeError('Publication requested while worker can advance; let its normal checkpoint publish')
        for ledger in (HERE/'logs/ba').glob('*/attempts.jsonl'):
            rr=rows(ledger)
            if {r['attempt'] for r in rr if r['event']=='start'}!={r['attempt'] for r in rr if r['event']=='end'}:
                raise RuntimeError('Active BA call; defer publication to safe checkpoint')
        if any(ba.read(p).get('status')=='running' for p in (HERE/'predictions/jobs').glob('*/checkpoint.json')):
            raise RuntimeError('Active or unresolved generation job; use its checkpoint first')
        report(d.get('batches',{}))
        log=HERE/'logs/unattended/continuous.log'
        if log.exists():
            target=HERE/'logs/unattended'/('continuous-snapshot-'+str(time.time_ns())+'.log');target.write_bytes(log.read_bytes())
        print(commit_push('publish paused worker checkpoint and logs'))
    elif a.status:
        checkpoint=HERE/'runs/continuous_checkpoint.json'
        print(checkpoint.read_text() if checkpoint.exists() else 'No continuous checkpoint')
        wait=HERE/'runs/quota_wait.json'
        if wait.exists():print(wait.read_text())
        processes=subprocess.check_output(['ps','-eo','pid,ppid,etime,args'],text=True)
        for line in processes.splitlines():
            if any(s in line for s in ('bg09/continuous.py','bg09/run_feature.py','bg09/ba_guard.py','tools/overnight/drive.py')):
                if 'codex-linux-sandbox --' not in line and '__CODEX_SNAPSHOT' not in line:print(line)
        print(subprocess.run(['tmux','list-sessions'],capture_output=True,text=True).stdout)
    elif a.detach:
        name='bg09-ws6-continuous'
        if (HERE/'runs/STOP').exists():raise RuntimeError('Operator STOP is set; remove only when intentionally resuming')
        if subprocess.run(['tmux','has-session','-t',name],capture_output=True).returncode==0:print('Already running: '+name)
        else:
            (HERE/'logs/unattended').mkdir(exist_ok=True)
            subprocess.run(['tmux','new-session','-d','-s',name,'-c',str(ROOT),'/bin/bash',str(HERE/'continuous.sh')],check=True)
            print('Started '+name)
    else:
        try:main(a.once)
        except Exception as exc:
            state('blocked',error=str(exc),pid_exited=True)
            raise
