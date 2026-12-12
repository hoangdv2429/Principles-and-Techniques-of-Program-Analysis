"""Run one frozen BA feature, serially, with ba_guard.py and stage receipts."""
import json
import hashlib
import csv
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parents[2]


def reuse_intake(project, source, expected_sha):
    """Reuse only the identical frozen input, never overwrite the existing copy."""
    if hashlib.sha256(source.read_bytes()).hexdigest()!=expected_sha:
        raise RuntimeError('Frozen intake hash mismatch')
    stored=project/'intake'/source.name
    if not stored.exists():
        return []
    if stored.is_symlink() or hashlib.sha256(stored.read_bytes()).hexdigest()!=expected_sha:
        raise RuntimeError('Stored BA intake differs from frozen input')
    return ['--reuse-intake']


def stopped_brd_args(project, logs, ledger_path, key):
    """Recover a BRD interrupted at the STOP/QA boundary, without granting new rounds.

    Prior CLI intake-conflict exits consume no model calls. A native BRD checkpoint,
    when present, takes precedence. Do not guess how to resume other failed stages.
    """
    receipts=sorted(logs.glob('*-brd.receipt.json'))
    logs_text=[p.read_text(errors='replace') for p in sorted(logs.glob('*-brd.log'))]
    if not receipts or not any('Operator STOP checkpoint; no further model calls' in t for t in logs_text):
        raise RuntimeError('Existing BRD intake without verified STOP history; inspect before resume')
    if not ledger_path.exists():
        raise RuntimeError('Missing BA attempt ledger')
    rows=[json.loads(l) for l in ledger_path.read_text().splitlines() if l.strip()]
    starts=[r for r in rows if r['event']=='start']; ends=[r for r in rows if r['event']=='end']
    if len(starts)!=len(ends) or {r['attempt'] for r in starts}!={r['attempt'] for r in ends}:
        raise RuntimeError('Unreconciled BA attempt')
    if not starts or len(starts)>=20 or any(r['stage']!='brd' for r in rows):
        raise RuntimeError('Unexpected BA budget or stage in interrupted BRD')
    with (logs.parent.parent/'llm_calls.tsv').open(newline='') as f:
        calls=[r for r in csv.DictReader(f,delimiter='\t') if r['label']==key+'/brd']
    if len(calls)!=len(starts):
        raise RuntimeError('BA call ledger and TSV disagree')
    writers=sum(r['tool']=='submit_brd' for r in calls)
    if not 1<=writers<=3:
        raise RuntimeError('Unexpected BRD writer-round count')
    candidates=[]
    for p in (project/'runs').glob('*/checkpoint.json'):
        cp=json.loads(p.read_text())
        if cp.get('stage')=='BRD':
            candidates.append((p,cp))
    if candidates:
        p,cp=sorted(candidates,key=lambda x:x[0])[-1]
        round_no=cp.get('round')
        if type(round_no)!=int or not 1<=round_no<=writers:
            raise RuntimeError('Invalid native BRD checkpoint round')
        if round_no!=writers:
            raise RuntimeError('Native checkpoint trails actual writer calls; reconcile before resume')
        if not (p.parent/'team-summary.json').exists():
            if key!='algorand-sdk--v2indexerclient_paths' or p.parent.name!='RUN-0001':
                raise RuntimeError('Unrecognized orphan checkpoint; no automatic recovery')
            from orphan_brd import inspect_checkpoint
            inspect_checkpoint(project,logs)
        remaining=3-round_no
        if remaining<1:
            raise RuntimeError('Original BRD round limit exhausted')
        return ['--resume',p.parent.name,'--rounds',str(remaining)]
    # The pinned CLI ignores --rounds without --resume. Do not create a new run
    # or grant more rounds after an interrupted run without a usable draft.
    raise RuntimeError('No validated BRD checkpoint; cannot safely resume within original rounds')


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
        if key=='algorand-sdk--v2indexerclient_paths' and stage=='detail':
            from detail_qa_resume import pending,owner,NATIVE_RESUME_ROUNDS
            if not pending():
                print('BLOCK: exact approved Detail QA boundary no longer pending; inspect',flush=True)
                return 1
            owner()
            # Validate in pinned BA interpreter inside ba_guard; do not use
            # generic --resume, which may enter another writer cycle.
            detail_runs=[p.parent for p in (root/'projects/PRJ-001/runs').glob('*/team-summary.json')
                         if json.loads(p.read_text()).get('stage')=='DETAIL_DESIGN']
            if len(detail_runs)!=1:
                raise RuntimeError('Expected one stopped Detail run')
            rc=command(stage,['run','detail','--project','PRJ-001','--resume',detail_runs[0].name,'--rounds',str(NATIVE_RESUME_ROUNDS)])
            if rc:return rc
            summary=json.loads((detail_runs[0]/'team-summary.json').read_text())
            if summary.get('status')!='done':
                raise RuntimeError('Detail QA returned without native done receipt')
            (logs/(stage+'.ok')).write_text(datetime.now(timezone.utc).isoformat()+'\n')
            continue
        if (logs/'halt.json').exists():
            print('BLOCK: inspect halt.json; no automatic retry',flush=True)
            return 1
        args = ['run',stage,'--project','PRJ-001']
        reuse=[]
        if stage=='brd':
            source=ROOT/feature['intake']
            args += ['--input',str(source)]
            reuse=reuse_intake(root/'projects/PRJ-001',source,feature['intake_sha256'])
            args += reuse
        stage_name = {'brd':'BRD','srs':'SRS','basic':'BASIC_DESIGN','detail':'DETAIL_DESIGN'}[stage]
        paths = sorted((root/'projects/PRJ-001/runs').glob('*/team-summary.json'))
        prior = [(p,json.loads(p.read_text())) for p in paths if json.loads(p.read_text())['stage']==stage_name]
        if key=='algorand-sdk--v2indexerclient_paths' and stage=='brd':
            from qa_recovery import is_pending, original
            if is_pending():
                if not reuse:
                    raise RuntimeError('Approved QA recovery requires identical existing intake')
                original()
                args += ['--resume','RUN-0001','--rounds','1']
                rc=command(stage,args)
                if rc:
                    return rc
                matching=sorted((root/'projects/PRJ-001/runs').glob('*/team-summary.json'))
                if not matching or json.loads(matching[-1].read_text())['status']!='done':
                    raise RuntimeError('Corrected BRD has no native done receipt')
                (logs/(stage+'.ok')).write_text(datetime.now(timezone.utc).isoformat()+'\n')
                continue
        if prior:
            path, summary = prior[-1]
            if summary['status']=='done':
                (logs/(stage+'.ok')).write_text('Recovered completed '+summary['run_id']+'; no model call\n')
                continue
            if summary['status']!='escalated' or not any('model request failed' in str(e) for e in summary.get('escalations',[])):
                print('BLOCK: BA business/QA checkpoint needs human decision',flush=True)
                return 1
            if (path.parent/'checkpoint.json').exists():
                cp=json.loads((path.parent/'checkpoint.json').read_text())
                if stage=='brd' and cp.get('drafts',{}).get('draft') and not cp.get('feedback',{}).get('writer'):
                    raise RuntimeError('Pending BRD QA or missing rejection reasons: do not resume into writer')
                remaining = 3-summary['rounds']
                if remaining<1:
                    print('BLOCK: cannot expand the original BA round limit',flush=True)
                    return 1
                args += ['--resume',summary['run_id'],'--rounds',str(remaining)]
            elif stage=='brd':
                # Same frozen intake, no native checkpoint: existing stage-resume policy.
                if not reuse:
                    raise RuntimeError('Prior BRD run has no stored intake')
        elif stage=='brd' and reuse:
            # No generic replay of an orphan with empty feedback; exact approved
            # QA2 recovery above is the only automatic correction.
            raise RuntimeError('Unrecognized pending BRD checkpoint; do not start writer')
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
