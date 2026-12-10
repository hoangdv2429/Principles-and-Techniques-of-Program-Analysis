"""Frozen initial-generation adapter, one arm/batch, with a 30-minute timeout.

Uses tools/overnight/gen.py unchanged on disk. Pauses on errors for diagnosis;
never auto-retries a timeout as if it were an infrastructure failure.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = HERE.parent
ROOT = FROZEN.parents[2]
os.environ.update(CODEX_HOME=str(ROOT/'codex-home'),PYTHONDONTWRITEBYTECODE='1')
sys.path.insert(0,str(ROOT/'tools/overnight'))
import gen
from async_activation import require_activation


def main(batch_name, arm, retry_missing=None):
    activation = require_activation()
    # Keep the frozen model/prompt settings, enforce both sandbox boundaries,
    # retain execpolicy rules, and deny rather than auto-approve escalation.
    gen.CODEX_ARGS = [v for v in gen.CODEX_ARGS if v not in ('--dangerously-bypass-approvals-and-sandbox','--ignore-rules')]
    gen.CODEX_ARGS[-1:-1] = ['--sandbox','workspace-write','-c','approval_policy="never"']
    assert retry_missing in (None,'--retry-capacity-once')
    batch = next(b for b in json.loads((FROZEN/'schedule.json').read_text()) if b['batch']==batch_name)
    assert arm in batch['order']
    assert datetime.now(timezone.utc).timestamp() <= datetime.fromisoformat('2026-12-16T23:59:00+07:00').timestamp()
    task = HERE/'inputs'/(batch_name+'.Aplus.tasks.jsonl')
    task_rows = [json.loads(l) for l in task.read_text().splitlines()]
    assert [r['instance_id'] for r in task_rows] == batch['instances']
    base_rows = [json.loads(l) for l in (HERE/'inputs'/(batch_name+'.A.tasks.jsonl')).read_text().splitlines()]
    for a,b in zip(base_rows,task_rows):
        expected = json.loads(json.dumps(a))
        assert len(b['environment']['facts']) == len(a['environment']['facts'])+1
        expected['environment']['facts'].append(b['environment']['facts'][-1])
        assert expected == b
    base_out = HERE/'predictions/initial'/batch_name/arm
    out = base_out
    retry_parent = None
    label = 'BG09-'+batch_name+'-'+arm+'-initial'
    if retry_missing:
        parent = json.loads((base_out/'provenance.json').read_text())
        assert parent['rc']!=0 and len(parent['launches'])==1
        valid = [json.loads(l) for l in (base_out/'predictions.jsonl').read_text().splitlines()]
        assert len({r['instance_id'] for r in valid})==len(valid)
        missing = set(batch['instances'])-{r['instance_id'] for r in valid}
        assert len(missing)==1, 'Diagnose other missing sets separately; never retry valid predictions'
        log_root = HERE/'logs/generation'/batch_name/arm
        mapping = gen.ws_map(log_root/(label+'.run_agent.log'))
        n = next(n for n,i in mapping.items() if i in missing)
        failed_log = base_out/'workspaces'/f'{n:04d}.log'
        assert 'Selected model is at capacity' in failed_log.read_text()
        assert not gen.QUOTA_RE.search(failed_log.read_text()), 'Quota requires waiting, not capacity retry'
        out = HERE/'predictions/initial'/batch_name/(arm+'-infra-retry01')
        assert not out.exists(), 'Only one infrastructure retry is authorized'
        task = HERE/'inputs'/(batch_name+'-'+arm+'-infra-retry01.tasks.jsonl')
        task.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in task_rows if r['instance_id'] in missing))
        retry_parent = dict(kind='capacity_without_prediction',attempt=2,instance_ids=sorted(missing),
            failure_log=str(failed_log.relative_to(ROOT)),failure_log_sha256=hashlib.sha256(failed_log.read_bytes()).hexdigest(),
            original_receipt=str((base_out/'provenance.json').relative_to(ROOT)),
            original_predictions_sha256=hashlib.sha256((base_out/'predictions.jsonl').read_bytes()).hexdigest(),
            note='Original gen_status nonquota_retries=1 is a failure-decision counter; launches=1 proves no retry was launched. Keep all four valid predictions unchanged.')
        label += '-infra-retry01'
    if (out/'provenance.json').exists():
        raise SystemExit('Existing run receipt: inspect before any resume; never regenerate a valid prediction.')
    if arm==batch['order'][1]:
        first = HERE/'predictions/initial'/batch_name/batch['order'][0]/'predictions.jsonl'
        resolved = first.with_name('resolved.predictions.jsonl')
        if resolved.exists():
            first = resolved
        assert first.exists() and len(first.read_text().splitlines()) == 5
        if batch['order'][0]=='gates':
            lock_path = HERE/'predictions/final'/batch_name/'gates/lock.json'
            assert lock_path.exists(), 'Complete gates, including bounded repairs/receipts, before starting control'
            lock = json.loads(lock_path.read_text())
            final = ROOT/lock['predictions_path']
            assert lock['stage']=='final' and lock['batch']==batch_name and lock['arm']=='gates'
            assert hashlib.sha256(final.read_bytes()).hexdigest()==lock['prediction_sha256']
    logdir = HERE/'logs/generation'/batch_name/(arm if not retry_missing else arm+'-infra-retry01')
    logdir.mkdir(parents=True,exist_ok=True)
    out.mkdir(parents=True,exist_ok=True)
    subprocess.run([sys.executable,'-B',str(FROZEN/'preflight.py'),str(FROZEN/'approval.json')],cwd=ROOT,check=True)
    original = subprocess.call
    launches = []

    def call(argv, **kwargs):
        assert str(ROOT/'tools/overnight/drive.py') in argv
        argv = list(argv)
        argv[argv.index(str(ROOT/'tools/overnight/drive.py'))] = str(HERE/'safe_drive.py')
        pos = argv.index('--')
        argv[pos:pos] = ['--timeout','1800']
        launches.append(dict(argv=argv,timestamp=datetime.now(timezone.utc).isoformat()))
        return original(argv,**kwargs)

    gen.subprocess.call = call
    gen.MAX_NONQUOTA_RETRIES = 0
    started = time.time()
    sys.argv = [str(ROOT/'tools/overnight/gen.py'),'--branch','Aplus','--tasks',str(task),
                '--out',str(out),'--workers','1','--label',label,'--logdir',str(logdir),'--max-resets','0']
    rc = 1
    try:
        rc = gen.main() or 0
    except SystemExit as exc:
        rc = exc.code or 0
    finally:
        mapping = gen.ws_map(logdir/(label+'.run_agent.log'))
        sessions = []
        for src in (ROOT/'codex-home/sessions').rglob('*.jsonl'):
            if src.stat().st_mtime < started-2:
                continue
            data = src.read_bytes()
            events = [json.loads(l) for l in data.decode().splitlines() if l.strip()]
            meta = events[0].get('payload') or {}
            cwd = Path(meta.get('cwd','/'))
            if not cwd.is_relative_to(out/'workspaces'):
                continue
            dst = logdir/'sessions'/src.name
            dst.parent.mkdir(exist_ok=True)
            shutil.copyfile(src,dst)
            contexts = [e['payload'] for e in events if e.get('type')=='turn_context']
            counts = [e['payload'] for e in events if e.get('payload',{}).get('type')=='token_count']
            sessions.append(dict(session_id=meta.get('id'),instance_id=mapping.get(int(cwd.name)),
                arm=arm,batch=batch_name,stage='initial',timestamp=meta.get('timestamp'),
                source=str(src.relative_to(ROOT)),path=str(dst.relative_to(ROOT)),
                sha256=hashlib.sha256(data).hexdigest(),model=contexts[-1].get('model') if contexts else None,
                effort=contexts[-1].get('effort') if contexts else None,
                final_token_count=counts[-1] if counts else None))
        pred = out/'predictions.jsonl'
        receipt = dict(schema='bg09-generation/1',timestamp=datetime.now(timezone.utc).isoformat(),
            batch=batch_name,arm=arm,stage='initial',rc=rc,seconds=time.time()-started,
            task=str(task.relative_to(ROOT)),task_sha256=hashlib.sha256(task.read_bytes()).hexdigest(),
            prediction_sha256=hashlib.sha256(pred.read_bytes()).hexdigest() if pred.exists() else None,
            launches=launches,sessions=sessions,retry_parent=retry_parent,async_approval=activation,
            note='Error pauses for diagnosis. No automatic nonquota retry; quota resets=0.')
        (out/'provenance.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
    if retry_missing and rc==0:
        original = [json.loads(l) for l in (base_out/'predictions.jsonl').read_text().splitlines()]
        retried = [json.loads(l) for l in (out/'predictions.jsonl').read_text().splitlines()]
        combined = original+retried
        by_id = {r['instance_id']:r for r in combined}
        assert len(by_id)==len(combined)==5 and set(by_id)==set(batch['instances'])
        resolved = base_out/'resolved.predictions.jsonl'
        assert not resolved.exists()
        resolved.write_text(''.join(json.dumps(by_id[i],ensure_ascii=False)+'\n' for i in batch['instances']))
        (base_out/'resolved.provenance.json').write_text(json.dumps(dict(original=retry_parent,
            retry_receipt=str((out/'provenance.json').relative_to(ROOT)),
            prediction_sha256=hashlib.sha256(resolved.read_bytes()).hexdigest(),
            note='Reorder raw records to frozen batch order; no test content changed and no valid candidate regenerated.'),indent=2)+'\n')
    return rc


if __name__=='__main__':
    raise SystemExit(main(*sys.argv[1:]))
