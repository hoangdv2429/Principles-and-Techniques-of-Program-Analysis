"""Freeze a five-instance G2 request for Duy; no message or scoring execution."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = HERE.parent
ROOT = FROZEN.parents[2]


def file_info(path):
    return dict(path=str(path.relative_to(ROOT)),sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def main(name):
    batch = next(b for b in json.loads((FROZEN/'schedule.json').read_text()) if b['batch']==name)
    request = HERE/'requests'/(name+'-g2.json')
    assert not request.exists(), 'Keep requests immutable'
    predictions = {}
    for arm in ('gates','control'):
        p = HERE/'predictions/initial'/name/arm/'predictions.jsonl'
        resolved = p.with_name('resolved.predictions.jsonl')
        if resolved.exists():
            p = resolved
        if arm=='control' and not p.exists():
            predictions[arm] = None
            continue
        rows = [json.loads(l) for l in p.read_text().splitlines()]
        assert [r['instance_id'] for r in rows]==batch['instances']
        assert all(isinstance(r['files'],list) for r in rows)
        predictions[arm] = file_info(p)
    gates = [json.loads(l) for l in (ROOT/predictions['gates']['path']).read_text().splitlines()]
    evals = {r['instance_id']:r for r in map(json.loads,(FROZEN/'heldout.jsonl').read_text().splitlines())}
    static = HERE/'inputs'/(name+'-gates-initial-static.jsonl')
    rows = [dict(instance_id=r['instance_id'],project=evals[r['instance_id']]['project'],
                  scenario=evals[r['instance_id']]['scenario']['gherkin'],
                  produced_files=[dict(path=f['path'],code=f['content']) for f in r['files']
                                  if f['path'].endswith('.py' if name.startswith('python-docx') else '.java')]) for r in gates]
    static.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
    cmd = [sys.executable,'-B',str(FROZEN/'gates.py'),str(static)]
    p = subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
    p.check_returncode()
    warnings = HERE/'receipts'/(name+'-gates-initial-static.jsonl')
    warnings.write_text(p.stdout)
    run_id = 'BG09-'+name+'-gates-initial-g2-'+datetime.now(timezone.utc).strftime('%Y%m%d')
    doc = dict(schema='bg09-machine-request/1',timestamp=datetime.now(timezone.utc).isoformat(),
        recipient='Duy (leeduy0403), chuyển máy chính sau khi merge PR WS6',branch='ws6-viet',
        stage='g2',arm='gates',batch=name,project=name.rsplit('-b',1)[0],run_id=run_id,
        instances=batch['instances'],predictions=predictions['gates'],control_locked=predictions['control'],
        ids=file_info(HERE/'inputs'/(name+'.ids')),sample=file_info(FROZEN/'mutant_sample.json'),
        pools=file_info(FROZEN/'effective_pools.jsonl'),pool_sources=file_info(FROZEN/'pool_sources.json'),
        static_input=file_info(static),static_output=file_info(warnings),static_command=cmd,
        sandbox_timeout_seconds=600,metrics='exec',
        requested_receipt=['command','run_id','input_sha256','start/end','seconds','rc','instance outcome',
                           'stage/compile/binding/runtime logs','infrastructure vs test failure'],
        next_step='Return G2 receipts first. Việt applies at most one G2 repair; only passing candidates go to frozen S_i slice. No full mutation or control feedback now.')
    request.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
    print(str(request.relative_to(ROOT)))


if __name__=='__main__':
    main(sys.argv[1])
