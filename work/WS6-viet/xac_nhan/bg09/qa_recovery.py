"""Owner-approved continuation at the pending QA2 boundary, not a new BA run.

The original draft is replayed locally into the pinned native loop (zero model
calls and zero new tokens), so that the first live call is QA2. All five prior
physical calls remain in the cap and cost ledger. Calls 04/05 are audit-only.
"""
import argparse
import csv
import hashlib
import json
import subprocess
import zipfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from operations import HERE, ROOT, write_json, event
from orphan_brd import FEATURE, RUN, PROJECT, LOGS, EXPECTED_RESPONSE, END_FILES

AUDIT=HERE/'receipts/ba-recovery'/FEATURE
PROOF=HERE/'receipts/owner_qa_recovery_decision_20261211.json'
OWNER_URL='https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7609862099'
CP_SHA='53f1fadf2510100f0e80710b9e33b7a58ff15f0ccba433d7d6b7ec48e5ba0aef'
LEDGER_SHA='d5f9ca68cd5081745b55bcf8f5db294f466f5b0f2f69fe259c7faeb0abe3ffbd'
BAD_SHA={4:'e2336580a569c743b3faeaa1f85001b3fac1c77e1789358d8b7a05cfb9b84306',
         5:'d89595ca592c9b58240c112c47051af562c269cdf1aef9ab98bff76cc109877e'}
QUESTIONS=('Q-0001','Q-0002','Q-0003')
BAD_TOKENS=83456
PINNED='4d85128cc096cacedc4829af1295bdd840d38504'


def read(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args, cwd=PROJECT, binary=False):
    return subprocess.check_output(['git','-C',str(cwd),*args],text=not binary).strip() if not binary else subprocess.check_output(['git','-C',str(cwd),*args])


def owner():
    p=read(PROOF)
    if p['id']!=7609862099 or p['html_url']!=OWNER_URL or p['user']['login']!='hoangdv2429' or not all(t in p['body'] for t in ('không loại 4 instance','Cách ly call 04–05','Resume bằng QA trên bản nháp vòng 2','5/20','83.456 token')):
        raise RuntimeError('Exact owner approval missing')
    return p


def original():
    owner()
    if git('rev-parse','HEAD',cwd=ROOT/'master-ba')!=PINNED or git('status','--short',cwd=ROOT/'master-ba'):
        raise RuntimeError('Pinned master-ba mismatch or dirty source')
    if sha(LOGS/'attempts.jsonl')!=LEDGER_SHA:
        raise RuntimeError('Expected exact five-call ledger; no repeated corrective recovery')
    rows=[json.loads(l) for l in (LOGS/'attempts.jsonl').read_text().splitlines()]
    if [(r['event'],r['attempt']) for r in rows]!=[(e,i) for i in range(1,6) for e in ('start','end')]:
        raise RuntimeError('Unreconciled calls')
    if any(r['feature']!=FEATURE or r['stage']!='brd' or r.get('error') for r in rows):
        raise RuntimeError('Unexpected attempt scope or error')
    for i,digest in {3:EXPECTED_RESPONSE,**BAD_SHA}.items():
        if sha(LOGS/f'call-{i:02d}/response.json')!=digest or rows[2*i-1]['prediction_sha256']!=digest:
            raise RuntimeError(f'Call {i} response hash mismatch')
    with (LOGS.parent.parent/'llm_calls.tsv').open(newline='') as stream:
        calls=[r for r in csv.DictReader(stream,delimiter='\t') if r['label']==FEATURE+'/brd']
    if [r['tool'] for r in calls]!=['submit_brd','submit_qa_report','submit_brd','submit_brd','submit_qa_report'] or any(r['status']!='ok' for r in calls):
        raise RuntimeError('Wrong five-call order')
    tokens=[int(r['in_tokens'])+int(r['out_tokens']) for r in calls]
    if sum(tokens[3:])!=BAD_TOKENS:
        raise RuntimeError('Quarantined token accounting mismatch')
    backup=AUDIT/'RUN-0001-original-checkpoint.json'
    if sha(backup)!=CP_SHA:
        raise RuntimeError('Original checkpoint hash mismatch')
    cp=read(backup)
    if cp.get('stage')!='BRD' or cp.get('round')!=2 or cp.get('feedback',{}).get('writer')!=[] or cp.get('drafts',{}).get('draft')!=read(LOGS/'call-03/response.json') or cp['tokens_used']!=sum(tokens[:3]):
        raise RuntimeError('Checkpoint is not the exact pre-QA2 state')
    feature=next(x for x in read(HERE/'inputs/provenance.json') if x['key']==FEATURE)
    src=ROOT/feature['intake']
    stored=PROJECT/'intake'/src.name
    if sha(src)!=feature['intake_sha256'] or sha(stored)!=feature['intake_sha256']:
        raise RuntimeError('Frozen intake mismatch')
    config=read(PROJECT/'project.json')
    if config.get('team_max_rounds')!=3 or config.get('team_max_rounds_by_stage') or config.get('team_token_budget') is not None:
        raise RuntimeError('Original round or token settings changed')
    if (LOGS/'halt.json').exists():
        raise RuntimeError('Unreconciled halt marker')
    return cp, stored


def validate_native_status(status, *, feature_root):
    """Permit the existing untracked template directory, not dirty project files."""
    allowed={'?? templates/'} if feature_root else set()
    unexpected=[line for line in status.splitlines() if line and line not in allowed]
    if unexpected:
        raise RuntimeError('Native repository has unexpected changes: '+repr(unexpected))


def quarantine_plan(stored):
    """Read-only scope validation. Never operate on the outer group repo."""
    run=PROJECT/'runs'/RUN
    summary=read(run/'team-summary.json')
    if summary.get('stage')!='BRD' or summary.get('status')!='escalated' or summary.get('rounds')!=3 or summary.get('tokens_used')!=207083 or not any('BRD-02' in s for s in summary.get('escalations',[])):
        raise RuntimeError('Unexpected failed native run; no automatic quarantine')
    qpaths=sorted((PROJECT/'questions').glob('*.json'))
    if [p.stem for p in qpaths]!=list(QUESTIONS):
        raise RuntimeError('Unexpected question files; inspect before quarantine')
    for p in qpaths:
        q=read(p)
        if q.get('run_id')!=RUN or q.get('stage')!='BRD' or q.get('answer') is not None or q.get('status')!='open':
            raise RuntimeError('Question not attributable to the stopped run: '+p.name)
    if any(p.is_file() for name in ('requirements','json','xlsx') for p in (PROJECT/name).rglob('*')):
        raise RuntimeError('Business artifacts already exist; do not overwrite them')
    root=Path(git('rev-parse','--show-toplevel')).resolve()
    feature_root=PROJECT.parents[1].resolve()
    if root!=PROJECT.resolve() and root!=feature_root:
        raise RuntimeError('Native repository root is not feature-local')
    # Porcelain v1 is repository-root-relative even when called below the root.
    # Do not stage, remove or otherwise modify local templates.
    status=git('status','--porcelain=v1','--untracked-files=normal',cwd=root)
    validate_native_status(status,feature_root=(root==feature_root))
    if status and ((root/'templates').is_symlink() or not (root/'templates').is_dir()):
        raise RuntimeError('Unexpected local template directory type')
    rel=lambda p:str(p.relative_to(root))
    baseline=git('log','-1','--format=%H','--',rel(stored),cwd=root)
    if not baseline or hashlib.sha256(git('show',baseline+':'+rel(stored),cwd=root,binary=True)).hexdigest()!=sha(stored):
        raise RuntimeError('Cannot identify intact pre-BRD intake commit')
    changed=git('diff','--name-only','--no-renames',baseline,'HEAD',cwd=root).splitlines()
    allowed={rel(p) for p in qpaths}
    prefix=rel(run)+'/'
    if any(p not in allowed and not p.startswith(prefix) for p in changed):
        raise RuntimeError('Unexpected tracked changes after intake: '+str(changed))
    bad_transcripts=sorted(p for p in (run/'transcripts').glob('*.txt') if '-round-3-' in p.name)
    if not bad_transcripts:
        raise RuntimeError('Missing quarantined round-3 transcripts')
    remove=[run/n for n in END_FILES]+qpaths+bad_transcripts
    if any(not p.is_file() or p.is_symlink() for p in remove):
        raise RuntimeError('Missing or unsafe native quarantine path')
    # Preserve all original native evidence, not just the files removed.
    snapshot=sorted(p for p in run.rglob('*') if p.is_file())+qpaths
    if any(p.is_symlink() for p in snapshot):
        raise RuntimeError('Unexpected symlink in native evidence')
    return root, baseline, remove, snapshot


def quarantine(cp, stored):
    """Archive invalid native state, then remove only its validated active files."""
    target=AUDIT/'qa2-quarantine.json'
    archive=AUDIT/'RUN-0001-invalid-recovery-native.zip'
    if target.exists():
        q=read(target)
        if q.get('status')!='prepared' or sha(archive)!=q['archive_sha256']:
            raise RuntimeError('Incomplete quarantine; inspect before retry')
        if any((PROJECT/p).exists() for p in q['removed_paths']):
            raise RuntimeError('Quarantined outputs reappeared in active project')
        if sha(PROJECT/'runs'/RUN/'checkpoint.json')!=CP_SHA:
            raise RuntimeError('Prepared original checkpoint changed')
        return q
    root,baseline,remove,snapshot=quarantine_plan(stored)
    if archive.exists():
        raise RuntimeError('Existing incomplete native quarantine; inspect')
    files=[dict(path=str(p.relative_to(PROJECT)),sha256=sha(p)) for p in snapshot]
    with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for p in snapshot:
            z.write(p,str(p.relative_to(PROJECT)))
    with zipfile.ZipFile(archive) as z:
        if any(hashlib.sha256(z.read(r['path'])).hexdigest()!=r['sha256'] for r in files):
            raise RuntimeError('Quarantine archive verification failed')
    q=dict(status='archived_before_removal',owner=OWNER_URL,feature=FEATURE,run=RUN,
           archive_sha256=sha(archive),files=files,baseline_commit=baseline,
           quarantined_calls=[4,5],quarantined_tokens=BAD_TOKENS,
           physical_calls_before_resume=5,valid_writer_rounds=2,
           original_checkpoint_sha256=CP_SHA,original_draft_sha256=EXPECTED_RESPONSE,
           removed_paths=[str(p.relative_to(PROJECT)) for p in remove],
           note='Preserved full native run and open questions before removing invalid derived state. Raw calls remain in original archive/ledger; no history reset.')
    write_json(target,q)
    for p in remove:
        p.unlink()
    # Checkpoint is gitignored; the original bytes were already preserved on Git.
    (PROJECT/'runs'/RUN/'checkpoint.json').write_bytes((AUDIT/'RUN-0001-original-checkpoint.json').read_bytes())
    paths=[str((PROJECT/'runs'/RUN).relative_to(root)),str((PROJECT/'questions').relative_to(root))]
    subprocess.run(['git','-C',str(root),'add','-A','--',*paths],check=True)
    staged=git('diff','--cached','--name-only',cwd=root).splitlines()
    allowed={str(p.relative_to(root)) for p in remove}
    if set(staged)-allowed:
        raise RuntimeError('Unexpected staged native files; no commit')
    if staged:
        subprocess.run(['git','-C',str(root),'commit','-m','Quarantine invalid BG09 recovery outputs (owner PR38 7609862099)'],check=True)
    q.update(status='prepared',native_commit=git('rev-parse','HEAD',cwd=root))
    write_json(target,q)
    return q


def pending_qa_loop(native, team, *, write, gate, review, start, start_feedback, writer_questions=None, on_event=lambda **kw:None):
    """Replay the saved writer output locally, then use the native gate/reviewer loop."""
    if team.rounds!=1 or team.max_rounds!=3 or start is None or list(start_feedback):
        raise RuntimeError('Recovery requires saved round-2 draft and empty pre-QA feedback')
    original_draft=start.model_dump(mode='json')
    replayed=False
    qa2_done=False

    def guarded_write(previous, feedback):
        nonlocal replayed
        if not replayed:
            if team.rounds!=2 or list(feedback) or previous is None or previous.model_dump(mode='json')!=original_draft:
                raise RuntimeError('Recovery did not reach the exact replay boundary')
            replayed=True
            on_event(phase='replay_call03_locally',round=2,new_model_calls=0,charged_tokens=0,draft_sha256=EXPECTED_RESPONSE)
            return SimpleNamespace(value=start,input_tokens=0,output_tokens=0)
        if not qa2_done or team.rounds!=3 or not list(feedback) or not all(str(x).strip() for x in feedback):
            raise RuntimeError('Refuse new writer call without completed QA2 and nonempty reasons')
        on_event(phase='writer_round3',round=3,feedback=list(feedback),nonempty_feedback_verified=True)
        return write(previous,feedback)

    def guarded_review(draft):
        nonlocal qa2_done
        if not qa2_done:
            if team.rounds!=2 or not replayed or draft.model_dump(mode='json')!=original_draft:
                raise RuntimeError('First live call must be QA2 on exact call03 draft')
            on_event(phase='qa_round2',round=2,draft_sha256=EXPECTED_RESPONSE,first_live_call='submit_qa_report')
            result=review(draft)
            qa2_done=True
            return result
        if team.rounds!=3:
            raise RuntimeError('Unexpected QA round')
        on_event(phase='qa_round3',round=3)
        return review(draft)

    return native(team,write=guarded_write,gate=gate,review=guarded_review,
                  start=start,start_feedback=start_feedback,writer_questions=writer_questions)


def is_pending():
    # Do not retry this one-time recovery once any subsequent physical call starts.
    return sha(LOGS/'attempts.jsonl')==LEDGER_SHA


def run_cli(cli_main, argv, llm_factory, feature, stage):
    if feature!=FEATURE or stage!='brd' or not is_pending() or '--resume' not in argv or argv[argv.index('--resume')+1]!=RUN:
        # Old unsafe orphan shim is not used for this approved correction.
        return cli_main(argv,llm_factory=llm_factory)
    from masterba.team.workspace import Team
    from masterba.team.models import RunCheckpoint
    from masterba.models.enums import DocType
    import masterba.pipeline.brd as brd
    original_reopen=Team.reopen
    native_loop=brd.run_writer_review
    cp_raw,stored=original()
    quarantine(cp_raw,stored)
    cp=RunCheckpoint.model_validate(cp_raw)
    draft=brd.BrdDraft.model_validate(cp.drafts['draft'])
    if draft.model_dump(mode='json')!=cp_raw['drafts']['draft']:
        raise RuntimeError('Native draft schema changed')
    from operations import now
    def record(**data):
        with (LOGS/'qa2-recovery-events.jsonl').open('a') as stream:
            stream.write(json.dumps(dict(timestamp=now(),owner=OWNER_URL,**data),ensure_ascii=False)+'\n')
    def reopen(cls, store, stage, run_id, more_rounds, token_budget):
        if Path(store.path).resolve()!=PROJECT.resolve() or stage is not DocType.BRD or run_id!=RUN or more_rounds!=1 or token_budget is not None:
            raise RuntimeError('Recovery attempted outside approved scope')
        team=cls(store,run_id,stage,3,token_budget,rounds=1,
                 tokens_used=cp.tokens_used,issues_raised=cp.issues_raised,
                 issues_resolved=cp.issues_resolved,customer_questions=list(cp.customer_questions),
                 tasks=[],messages=[],trigger='initial',upstream=dict(cp.upstream),
                 resumed=2,carried_tasks=0,budget_warning_emitted=False,
                 blocking_seen={a:set(pairs) for a,pairs in cp.blocking_seen.items()},
                 kb_seen_refs={r:set(refs) for r,refs in cp.kb_seen_refs.items()})
        team.log_count=len(list(team.transcripts_dir.iterdir()))
        return team,cp
    # Independent model-boundary guard: even a regression in the loop cannot
    # cause writer to be the first physical call.
    def factory(model):
        llm=llm_factory(model)
        generate=llm.generate
        def guarded_generate(**kwargs):
            count=sum(json.loads(l)['event']=='start' for l in (LOGS/'attempts.jsonl').read_text().splitlines())
            expected={5:'submit_qa_report',6:'submit_brd',7:'submit_qa_report'}.get(count)
            if kwargs.get('tool_name')!=expected:
                raise RuntimeError('Unexpected next physical recovery call: '+str(kwargs.get('tool_name')))
            return generate(**kwargs)
        llm.generate=guarded_generate
        return llm
    with patch.object(Team,'reopen',classmethod(reopen)),patch.object(brd,'run_writer_review',lambda team,**kw:pending_qa_loop(native_loop,team,on_event=record,**kw)):
        return cli_main(argv,llm_factory=factory)


def check():
    from masterba.team.models import RunCheckpoint
    from masterba.pipeline.brd import BrdDraft
    from masterba.team.loop import run_writer_review
    import inspect
    cp,stored=original()
    validated=RunCheckpoint.model_validate(cp)
    draft=BrdDraft.model_validate(validated.drafts['draft'])
    assert draft.model_dump(mode='json')==cp['drafts']['draft']
    assert {'team','write','gate','review','start','start_feedback','writer_questions'}<=set(inspect.signature(run_writer_review).parameters)
    if (AUDIT/'qa2-quarantine.json').exists():
        q=read(AUDIT/'qa2-quarantine.json')
        assert q['status']=='prepared'
        assert sha(AUDIT/'RUN-0001-invalid-recovery-native.zip')==q['archive_sha256']
        assert not any((PROJECT/p).exists() for p in q['removed_paths'])
    else:
        root,baseline,remove,snapshot=quarantine_plan(stored)
        print('PASS quarantine plan: '+str(len(remove))+' invalid derived files, '+str(len(snapshot))+' evidence files; native root '+str(root))
    print('PASS exact call03 draft, original round2 checkpoint, five calls and 83,456 quarantined tokens')
    print('PASS pinned native loop and schemas; next physical call must be QA2; no model called')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',required=True)
    parser.parse_args()
    check()
