"""Scoped owner-approved QA-only continuation, physical calls 21/22.

No designer/tester calls. Native reopen, QA, gates already passed at the
checkpoint, artifact finalization and original model configuration retained.
"""
import argparse
import csv
import hashlib
import json
import os
import subprocess
from pathlib import Path
from unittest.mock import patch
from operations import HERE, ROOT, write_json, event

FEATURE='algorand-sdk--v2indexerclient_paths'
LOGS=HERE/'logs/ba'/FEATURE
PROJECT=HERE/'specs'/FEATURE/'projects/PRJ-001'
AUDIT=HERE/'receipts/ba-recovery'/FEATURE
PROOF=HERE/'receipts/owner_detail_qa_decision_20261212.json'
OWNER_URL='https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7622784995'
PIN='4d85128cc096cacedc4829af1295bdd840d38504'
LEDGER_SHA='d10abe95d64a303507c194710cf70f165586532b13be10971083f085287b8398'
HALT_SHA='fd5849b90a9b806b2982fb31a3cf561ae5c04227c594dcb709e9e619225d2098'
RESPONSES={19:'ff724ff9b4863715f187f7726a687deaa3b91f85a0fae625e34d131d55119cfd',20:'e2f5cac0185393ce621342bd87926c8473bd63225c30f2711eebce3ec67c2fd2'}
STAGE_LOG_SHA='dd35f4b797cb6d3ff9f9eb19b53ed3c0b2b440f3e813a3abf86fdb0a7f9a228c'
ACTIVE=False
NATIVE_RUN='RUN-0004'
NATIVE_ROUND=1
NATIVE_MAX_ROUNDS=3
NATIVE_RESUME_ROUNDS=NATIVE_MAX_ROUNDS-NATIVE_ROUND

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def read(p):
    return json.loads(p.read_text())

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def owner():
    p=read(PROOF)
    require(p['id']==7622784995 and p['html_url']==OWNER_URL and p['user']['login']=='hoangdv2429' and all(x in p['body'] for x in ('không tính vào trần 20','call vật lý 21 và 22','không chạy lại writer hay sinh UT','call thứ 23','83.456 token')), 'Missing exact new owner approval')
    return p

def pending():
    p=LOGS/'attempts.jsonl'
    return p.is_file() and sha(p)==LEDGER_SHA

def old_halt():
    p=LOGS/'halt.json'
    q=LOGS/'halt.owner-cap-resumed-7622784995.json'
    require(not(p.exists() and q.exists()), 'Ambiguous halt state')
    target=p if p.exists() else q
    require(target.is_file() and sha(target)==HALT_SHA, 'Original cap halt missing or changed')
    return target

def paired(rows, n):
    return [(r.get('event'),r.get('attempt')) for r in rows]==[(e,i) for i in range(1,n+1) for e in ('start','end')]

def authorized_qa(previous, tool):
    """Independent guard: exact historic prefix, paired prior attempts, QA only."""
    if not ACTIVE or tool!='submit_qa_report':
        return False
    owner()
    raw=(LOGS/'attempts.jsonl').read_bytes().splitlines(keepends=True)
    n=len(previous)//2
    return (n in (20,21) and paired(previous,n)
            and hashlib.sha256(b''.join(raw[:40])).hexdigest()==LEDGER_SHA
            and all(r.get('feature')==FEATURE and r.get('stage')=='detail' for r in previous[40:]))

def validate():
    owner()
    require(pending(),'Expected exact 20-call ledger; do not replay a started continuation')
    pinned=ROOT/'master-ba'
    require(subprocess.check_output(['git','-C',str(pinned),'rev-parse','HEAD'],text=True).strip()==PIN and not subprocess.check_output(['git','-C',str(pinned),'status','--porcelain'],text=True).strip(),'Pinned master-ba mismatch or dirty source')
    halt=old_halt()
    rows=[json.loads(l) for l in (LOGS/'attempts.jsonl').read_text().splitlines()]
    require(paired(rows,20) and all(r['feature']==FEATURE and not r.get('error') for r in rows),'Unreconciled physical calls')
    for n,digest in RESPONSES.items():
        p=LOGS/f'call-{n:02d}/response.json'
        require(sha(p)==digest and rows[2*n-1]['prediction_sha256']==digest,'Draft hash mismatch at call '+str(n))
    with (HERE/'logs/llm_calls.tsv').open(newline='') as stream:
        calls=[r for r in csv.DictReader(stream,delimiter='\t') if r['label'].startswith(FEATURE+'/')]
    require(len(calls)==20 and all(r['status']=='ok' for r in calls),'TSV call ledger mismatch')
    require([r['tool'] for r in calls[-4:]]==['submit_detail_design','submit_unit_tests','submit_detail_design','submit_unit_tests'] and all(r['label']==FEATURE+'/detail' for r in calls[-4:]),'Detail writer/test order changed')
    tokens=[int(r['in_tokens'])+int(r['out_tokens']) for r in calls]
    require(sum(tokens)==696055 and sum(tokens[3:5])==83456,'Historical token accounting mismatch')
    q=read(AUDIT/'qa2-quarantine.json')
    require(q['status']=='prepared' and q['quarantined_calls']==[4,5] and q['quarantined_tokens']==83456,'Missing BRD quarantine evidence')
    require(all((LOGS/(s+'.ok')).is_file() for s in ('brd','srs','basic')) and not (LOGS/'detail.ok').exists(),'Unexpected completed stage markers')
    config=read(PROJECT/'project.json')
    require(config.get('team_max_rounds')==3 and not config.get('team_max_rounds_by_stage') and config.get('team_token_budget') is None,'Native limits changed')
    slog=LOGS/'20261211T045720Z-detail.log'
    require(sha(slog)==STAGE_LOG_SHA,'Original stage log hash mismatch')
    # Native summary and checkpoint are local and must identify exactly one stopped Detail run.
    runs=[p.parent for p in (PROJECT/'runs').glob('*/team-summary.json') if read(p).get('stage')=='DETAIL_DESIGN']
    require(len(runs)==1,'Expected exactly one native Detail run')
    run=runs[0]
    summary=read(run/'team-summary.json')
    cp=read(run/'checkpoint.json')
    require(run.name==summary.get('run_id')==NATIVE_RUN and summary.get('status')=='escalated' and summary.get('rounds')==cp.get('round')==NATIVE_ROUND and cp.get('stage')=='DETAIL_DESIGN','Unexpected native run, round or status')
    require(any('qa' in str(e).lower() and 'BG09 frozen BA cap' in str(e) for e in summary.get('escalations',[])),'Native summary does not confirm pending QA at cap')
    require(cp['drafts']['design']==read(LOGS/'call-19/response.json') and cp['drafts']['tests']==read(LOGS/'call-20/response.json'),'Native checkpoint not identical to calls 19/20')
    require(cp['feedback'].get('designer')==[] and cp['feedback'].get('tester')==[],'Drafts not at pre-QA boundary')
    require(cp['tokens_used']==summary['tokens_used']==sum(tokens[-4:])==139706,'Native Detail token count mismatch')
    require(not cp.get('blocking_seen'),'Unexpected earlier QA review in Detail checkpoint')
    # The original QA request is recorded before the old guard refuses the call.
    transcripts=sorted((run/'transcripts').glob('*.txt'))
    require([p.name for p in transcripts]==[f'{i:03d}-round-1-{name}.txt' for i,name in enumerate((
        'submit_detail_design-request','submit_detail_design-response','design-draft',
        'submit_unit_tests-request','submit_unit_tests-response','test-draft',
        'submit_detail_design-request','submit_detail_design-response','design-draft',
        'submit_unit_tests-request','submit_unit_tests-response','test-draft',
        'submit_qa_report-request'),1)],'Unexpected original Detail transcript sequence')
    original_request=transcripts[-1].read_text()
    require('\n\n--- user ---\n\n' in original_request,'Unrecognized QA transcript')
    for path in ('team-tasks.json','mailbox.json'):
        require(isinstance(read(run/path),list),'Missing native task/mailbox history')
    from masterba.team.models import RunCheckpoint
    from masterba.pipeline.detail import DetailDesignDraft,UnitTestDraft
    validated=RunCheckpoint.model_validate(cp)
    require(DetailDesignDraft.model_validate(validated.drafts['design']).model_dump(mode='json')==cp['drafts']['design'] and UnitTestDraft.model_validate(validated.drafts['tests']).model_dump(mode='json')==cp['drafts']['tests'],'Native schema normalization changed draft')
    return run,cp,summary,halt,original_request

def qa_only(team,hooks,start,cp,expected_run):
    """Use native review in the SAME round; never enter the writer cycle."""
    from masterba.team.design_test_loop import _Loop,_Next,DesignTestResult
    require(team.run_id==expected_run==NATIVE_RUN and team.rounds==cp['round']==NATIVE_ROUND and team.max_rounds==NATIVE_MAX_ROUNDS,'Unexpected native resumed round')
    require(start is not None and start.design is not None and start.tests is not None,'Missing start drafts')
    require(start.design.model_dump(mode='json')==cp['drafts']['design'] and start.tests.model_dump(mode='json')==cp['drafts']['tests'] and not start.to_designer and not start.to_tester,'Native start differs from exact pending QA drafts')
    loop=_Loop(team,hooks,start)
    # The original checkpoint is saved by native run() only after gates pass and
    # before _review(). Resume directly there, preserving the original round.
    verdict=loop._review()
    if verdict is None:
        return DesignTestResult(loop.design,loop.tests,tuple(loop.unresolved))
    if verdict is _Next.END_CYCLE:
        # Both QAs consumed the two authorized calls. Any revision needs call 23.
        loop._stop(['Owner-approved QA-only budget exhausted; another model call would be required'])
        write_json(LOGS/'halt.json',dict(reason='BA feature cap reached',attempts=22,stage='detail',owner=OWNER_URL))
        event('detail_qa_requires_call23',feature=FEATURE,owner=OWNER_URL)
    return None

def run_cli(cli_main,argv,llm_factory):
    global ACTIVE
    import masterba.pipeline.detail as detail
    run,cp,summary,halt,original_request=validate()
    require('--resume' in argv and argv[argv.index('--resume')+1]==run.name and '--rounds' in argv and argv[argv.index('--rounds')+1]==str(NATIVE_RESUME_ROUNDS),'Unexpected resume arguments')
    audit=AUDIT/'detail-qa-preflight.json'
    require(not audit.exists(),'Prior Detail continuation already prepared; inspect before retry')
    # Preserve the native checkpoint/summary/mailbox/tasks and exact pending QA prompt.
    import zipfile
    archive=AUDIT/'detail-qa-original-native.zip'
    require(not archive.exists(),'Prior Detail native backup exists')
    files=[run/'checkpoint.json',run/'team-summary.json',run/'team-tasks.json',run/'mailbox.json',*sorted((run/'transcripts').glob('*.txt'))]
    require(not any(p.is_symlink() for p in files),'Unsafe native evidence path')
    with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for p in files:z.write(p,str(p.relative_to(run)))
    with zipfile.ZipFile(archive) as z:
        require(all(hashlib.sha256(z.read(str(p.relative_to(run)))).hexdigest()==sha(p) for p in files),'Native backup verification failed')
    write_json(audit,dict(owner=OWNER_URL,run=run.name,round=cp['round'],checkpoint_sha256=sha(run/'checkpoint.json'),draft_hashes=RESPONSES,archive_sha256=sha(archive),physical_calls_before=20,valid_calls_before=18,quarantined_calls=[4,5],quarantined_tokens=83456,next_tools=['submit_qa_report','submit_qa_report'],note='Native checkpoint after gates, before QA; continue same round; no writers. Physical costs include every call.'))
    if halt.name=='halt.json':
        halt.rename(LOGS/'halt.owner-cap-resumed-7622784995.json')
    def factory(model):
        llm=llm_factory(model)
        generate=llm.generate
        def guarded_generate(**kw):
            previous=[json.loads(l) for l in (LOGS/'attempts.jsonl').read_text().splitlines()]
            require(authorized_qa(previous,kw.get('tool_name')),'Only physical QA calls 21/22 authorized')
            if len(previous)==40:
                require(kw['system']+'\n\n--- user ---\n\n'+kw['user']+'\n'==original_request,'First QA prompt differs from exact original pending request; stop before model')
            event('detail_qa_live_call',feature=FEATURE,physical_call=len(previous)//2+1,owner=OWNER_URL,round=NATIVE_ROUND)
            return generate(**kw)
        llm.generate=guarded_generate
        return llm
    ACTIVE=True
    try:
        with patch.object(detail,'run_design_test_team',lambda team,hooks,start=None:qa_only(team,hooks,start,cp,run.name)):
            return cli_main(argv,llm_factory=factory)
    finally:
        ACTIVE=False

def check():
    from masterba.team.design_test_loop import _Loop
    import inspect
    run,cp,summary,halt,request=validate()
    require(list(inspect.signature(_Loop._review).parameters)==['self'],'Native QA loop signature changed')
    require(not (AUDIT/'detail-qa-preflight.json').exists() and not (AUDIT/'detail-qa-original-native.zip').exists(),'Prior continuation exists; inspect')
    print('PASS exact 20 physical / 18 valid calls, pinned source, owner decision')
    print('PASS '+run.name+' round '+str(cp['round'])+', exact call19/20 drafts, native pre-QA checkpoint')
    print('PASS original pending QA transcript; first live prompt must match byte-for-byte')
    print('PASS QA-only native path, no writer or UT regeneration; max physical call 22')
    return run

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true',required=True);p.parse_args()
    check()
