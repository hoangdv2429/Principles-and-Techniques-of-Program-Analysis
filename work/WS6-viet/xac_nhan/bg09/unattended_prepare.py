"""One-worker, resumable BG-09 BA/task preparation under the existing approval.

No executable-test generation, scoring, security bypass or approval inference.
Uses an OS lock, immutable checkpoints and existing BA CLI --resume semantics.
"""
import argparse
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

from operations import HERE, ROOT, DEADLINE, now, event, quota, natural_wait_until, wait_naturally, write_json

STAGES = ('brd','srs','basic','detail')
NAMES = dict(brd='BRD',srs='SRS',basic='BASIC_DESIGN',detail='DETAIL_DESIGN')


class FeatureDecision(RuntimeError):
    """Keep this feature pending; other independent feature preparation may proceed."""


def read(path):
    return json.loads(Path(path).read_text())


def completed(key):
    return all((HERE/'logs/ba'/key/(s+'.ok')).exists() for s in STAGES)


def run(script, *args):
    return subprocess.run([sys.executable,'-B',str(HERE/script),*args],cwd=ROOT,
                          env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')).returncode


def exports(key):
    result = sorted((HERE/'receipts').glob(key+'-*-export.json'))
    if result:
        doc = read(result[-1])
        for r in doc['files']:
            if hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()!=r['sha256']:
                raise RuntimeError('BA export changed: '+r['path'])
        return True
    return False


def handle_halt(key):
    path = HERE/'logs/ba'/key/'halt.json'
    if not path.exists():
        return False
    halt = read(path)
    message = json.dumps(halt)
    call=path.parent/('call-'+str(halt.get('attempt',0)).zfill(2))
    stdout=call/'codex.stdout.jsonl'
    if stdout.exists():
        errors=[]
        for line in stdout.read_text().splitlines():
            try:
                row=json.loads(line)
            except ValueError:
                continue
            if row.get('type') in ('error','turn.failed'):
                errors.append(row.get('message') or (row.get('error') or {}).get('message',''))
        message+=' '.join(errors)
    count = sum(json.loads(l).get('event')=='start' for l in (path.parent/'attempts.jsonl').read_text().splitlines())
    if key=='algorand-sdk--v2indexerclient_paths' and count==20 and halt.get('reason')=='BA feature cap reached':
        from detail_qa_resume import pending,owner,old_halt
        if pending():
            owner();old_halt()
            return False  # Special run_feature path performs full native validation.
    if count>=20 or halt.get('reason')=='BA feature cap reached':
        raise FeatureDecision('BA feature reached frozen 20-call cap: '+key)
    if 'TimeoutExpired' in message:
        raise FeatureDecision('BA timeout: preserve partial artefact; do not regenerate: '+key)
    if any(s in message.lower() for s in ('quota','usage_limit','usage limit','hit your usage','429 too many')):
        from operations import quota_failure_resume_at
        until = quota_failure_resume_at(quota(), halt.get('timestamp'))
        if until is None:
            raise RuntimeError('Quota failure without trustworthy natural reset time: '+key)
        wait_naturally(until, 'BA provider quota; preserve original stopped run')
        kind = 'quota'
    elif any(s in message.lower() for s in ('capacity','connection','timed out connecting','network','http 502','http 503')):
        prior = list(path.parent.glob('halt.infrastructure-resumed-*.json'))
        if prior:
            raise FeatureDecision('One infrastructure retry already used; keep feature pending: '+key)
        kind = 'infrastructure'
    else:
        raise RuntimeError('Unclassified BA failure requires diagnosis: '+key)
    target = path.with_name('halt.'+kind+'-resumed-'+str(time.time_ns())+'.json')
    os.replace(path,target)
    event('ba_resume_allowed', feature=key, reason=kind, original_halt=str(target.relative_to(ROOT)))
    return True


def main():
    (HERE/'runs').mkdir(exist_ok=True)
    with (HERE/'runs/unattended_prepare.lock').open('a') as lock:
        try:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit('Another BA preparation worker is already active')
        state = HERE/'runs/prepare_checkpoint.json'
        event('prepare_start', pid=os.getpid(), existing_predictions_preserved=True)
        subprocess.run([sys.executable,'-B',str(HERE.parent/'preflight.py'),str(HERE.parent/'approval.json')],cwd=ROOT,check=True)
        schedule = read(HERE.parent/'schedule.json')
        info = {r['feature']:r for r in read(HERE/'inputs/provenance.json')}
        ordered = list(dict.fromkeys(i.rsplit(':',1)[0] for b in schedule for i in b['instances']))
        feature_blockers = {}
        try:
            for feature in ordered:
                key = info[feature]['key']
                if time.time()>=DEADLINE:
                    raise RuntimeError('Frozen cutoff reached')
                if completed(key):
                    if not exports(key):
                        if run('export_ba.py',key):
                            raise RuntimeError('Export failed: '+key)
                    event('skip_completed_ba', feature=key)
                else:
                    write_json(state, dict(status='running_BA',feature=key,timestamp=now(),pid=os.getpid()))
                    try:
                        handle_halt(key)
                        rc = run('run_feature.py',key)
                        if rc:
                            if handle_halt(key):
                                rc = run('run_feature.py',key)
                            if rc:
                                handle_halt(key)
                                summaries = [read(p) for p in sorted((HERE/'specs'/key/'projects/PRJ-001/runs').glob('*/team-summary.json'))]
                                if summaries and summaries[-1]['status'] in ('escalated','waiting_for_input'):
                                    raise FeatureDecision('BA checkpoint needs human QA/business decision: '+key)
                                raise RuntimeError('BA execution failed; diagnose before more calls: '+key)
                    except FeatureDecision as exc:
                        feature_blockers[key] = str(exc)
                        event('feature_decision_required',feature=key,error=str(exc),sample_not_dropped=True)
                        continue
                    if not completed(key):
                        raise RuntimeError('BA CLI returned without completed stages: '+key)
                    if not exports(key) and run('export_ba.py',key):
                        raise RuntimeError('Export failed: '+key)
                    event('ba_feature_complete', feature=key)
                for batch in schedule:
                    if not all(completed(info[i.rsplit(':',1)[0]]['key']) for i in batch['instances']):
                        continue
                    task = HERE/'inputs'/(batch['batch']+'.Aplus.tasks.jsonl')
                    if not task.exists():
                        if run('build_tasks.py',batch['batch']):
                            raise RuntimeError('Task build failed: '+batch['batch'])
                        event('tasks_ready',batch=batch['batch'])
                    else:
                        source = read(HERE/'inputs'/(batch['batch']+'.Aplus.provenance.json'))
                        if hashlib.sha256(task.read_bytes()).hexdigest()!=source['task_sha256']:
                            raise RuntimeError('Existing task hash changed: '+str(task))
                run('status.py')
            write_json(state,dict(status='all_BA_and_tasks_prepared' if not feature_blockers else 'independent_preparation_complete_with_feature_blockers',
                                  feature_blockers=feature_blockers,timestamp=now(),pid=None,
                                  next_gate='approved continuous.py; per-batch G2/G4 receipts'))
            event('prepare_complete',features=len(ordered),batches=len(schedule))
        except Exception as exc:
            write_json(state,dict(status='blocked',timestamp=now(),error=str(exc),pid=None))
            event('prepare_blocked',error=str(exc))
            raise


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--detach',action='store_true')
    a=ap.parse_args()
    if a.detach:
        name='bg09-ws6-prepare'
        exists=subprocess.run(['tmux','has-session','-t',name],capture_output=True).returncode==0
        if exists:
            print('Already running: '+name)
        else:
            log=HERE/'logs/unattended/worker.log'
            log.parent.mkdir(parents=True,exist_ok=True)
            # A constant, repo-owned launcher redirects output; no model text is a shell command.
            subprocess.run(['tmux','new-session','-d','-s',name,'-c',str(ROOT),
                '/bin/bash',str(HERE/'unattended_prepare.sh')],check=True)
            print('Started tmux '+name+'; log '+str(log))
    else:
        main()
