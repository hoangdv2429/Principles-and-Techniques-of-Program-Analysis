"""Run one frozen BA feature, serially, with ba_guard.py and stage receipts."""
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parents[2]


def main(key):
    release = sorted((HERE/'receipts').glob('release-*/summary.json'))[-1]
    assert json.loads(release.read_text())['all_checks_passed']
    probes = json.loads((HERE/'receipts/runtime_preflight_host.json').read_text())
    assert {p['project'] for p in probes if p['rc']==0} == {'python-docx','algorand-sdk'}
    rows = json.loads((HERE/'inputs/provenance.json').read_text())
    feature = next(r for r in rows if r['key']==key)
    root = HERE/'specs'/key
    logs = HERE/'logs/ba'/key
    logs.mkdir(parents=True,exist_ok=True)
    env = dict(os.environ,PYTHONPATH=str(ROOT/'master-ba/src'),PYTHONDONTWRITEBYTECODE='1',
               BG09_FEATURE=key,CODEX_HOME=str(ROOT/'codex-home'),TMPDIR=str(HERE/'runs/tmp'))

    def command(stage, args):
        cmd = [str(ROOT/'tools/aplus/.venv/bin/python'),'-B',str(HERE/'ba_guard.py'),'--root',str(root),*args]
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        log = logs/(stamp+'-'+stage+'.log')
        started = time.time()
        print('START',stage,stamp,flush=True)
        with log.open('w') as f:
            p = subprocess.run(cmd,cwd=ROOT,env=dict(env,BG09_STAGE=stage),stdout=f,stderr=subprocess.STDOUT)
        receipt = dict(stage=stage,feature=feature['feature'],timestamp=stamp,argv=cmd,rc=p.returncode,
                       seconds=time.time()-started,log=str(log.relative_to(ROOT)))
        (logs/(stamp+'-'+stage+'.receipt.json')).write_text(json.dumps(receipt,indent=2)+'\n')
        print('END',stage,'rc='+str(p.returncode),flush=True)
        return p.returncode

    if not root.exists():
        rc = command('setup',['doctor','--init'])
        if rc:
            return rc
    if not (root/'projects/PRJ-001').exists():
        rc = command('init',['init-project','--project','PRJ-001','--language','en','--no-review-gates','--unlimited-token-budget'])
        if rc:
            return rc
    for stage in ['brd','srs','basic','detail']:
        # Never infer successful completion from partial project files.
        if (logs/(stage+'.ok')).exists():
            continue
        if (logs/'halt.json').exists():
            print('BLOCK: inspect halt.json; no automatic retry',flush=True)
            return 1
        args = ['run',stage,'--project','PRJ-001']
        if stage=='brd':
            args += ['--input',str(ROOT/feature['intake'])]
        stage_name = {'brd':'BRD','srs':'SRS','basic':'BASIC_DESIGN','detail':'DETAIL_DESIGN'}[stage]
        paths = sorted((root/'projects/PRJ-001/runs').glob('*/team-summary.json'))
        prior = [(p,json.loads(p.read_text())) for p in paths if json.loads(p.read_text())['stage']==stage_name]
        if prior:
            path, summary = prior[-1]
            if summary['status']=='done':
                (logs/(stage+'.ok')).write_text('Recovered completed '+summary['run_id']+'; no model call\n')
                continue
            if summary['status']!='escalated' or not any('model request failed' in str(e) for e in summary.get('escalations',[])):
                print('BLOCK: BA business/QA checkpoint needs human decision',flush=True)
                return 1
            if (path.parent/'checkpoint.json').exists():
                remaining = 3-summary['rounds']
                if remaining<1:
                    print('BLOCK: cannot expand the original BA round limit',flush=True)
                    return 1
                args += ['--resume',summary['run_id'],'--rounds',str(remaining)]
            elif stage=='brd':
                args += ['--reuse-intake']  # No valid draft exists; preserve intake, use remaining feature call budget.
        rc = command(stage,args)
        if rc:
            return rc
        summaries = [json.loads(p.read_text()) for p in sorted((root/'projects/PRJ-001/runs').glob('*/team-summary.json'))]
        matching = [r for r in summaries if r['stage']==stage_name]
        if not matching or matching[-1]['status']!='done':
            print('BLOCK: BA stage is not done; preserve questions/escalations',flush=True)
            return 1
        (logs/(stage+'.ok')).write_text(datetime.now(timezone.utc).isoformat()+'\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1]))
