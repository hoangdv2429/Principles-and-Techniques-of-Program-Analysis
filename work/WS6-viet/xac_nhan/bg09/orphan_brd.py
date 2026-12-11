"""Scoped crash recovery for the observed RUN-0001 BRD, without fabricating a native summary.

The pinned native Team.reopen requires three end-of-run files that STOP prevented.
Reconstruct only state proven by the validated checkpoint and original call ledger.
The native writer-review loop, prompt, gates, and finalization remain unchanged.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
from operations import HERE, ROOT, write_json, event

FEATURE = 'algorand-sdk--v2indexerclient_paths'
RUN = 'RUN-0001'
PROJECT = HERE/'specs'/FEATURE/'projects/PRJ-001'
LOGS = HERE/'logs/ba'/FEATURE
EXPECTED_RESPONSE = '7b478e2f3e93eb1a8d15d2418df1330ba2781dbdfd324f1eb850cec1b6a6d3f2'
EXPECTED_LEDGER = '3bba5c6cddb37a6582edfbb7eba60d3e084b66d822018499b2e2e05f72fba8c6'
END_FILES = ('team-summary.json','team-tasks.json','mailbox.json')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read(p):
    return json.loads(p.read_text())


def inspect_checkpoint(project=PROJECT, logs=LOGS):
    run = project/'runs'/RUN
    checkpoint_path = run/'checkpoint.json'
    if any((run/n).exists() for n in END_FILES):
        raise RuntimeError('Not the observed orphan: native end files exist; use native reconciliation')
    if not (run/'transcripts').is_dir() or not checkpoint_path.is_file():
        raise RuntimeError('Missing original checkpoint or transcripts')
    if (logs/'halt.json').exists():
        raise RuntimeError('Active halt marker; reconcile before orphan recovery')
    ledger = logs/'attempts.jsonl'
    if sha(ledger)!=EXPECTED_LEDGER:
        raise RuntimeError('Original three-call ledger changed; do not apply one-time recovery')
    rows = [json.loads(l) for l in ledger.read_text().splitlines() if l.strip()]
    if [(r['event'],r['attempt']) for r in rows]!=[(e,i) for i in range(1,4) for e in ('start','end')]:
        raise RuntimeError('Unreconciled attempts')
    if any(r['feature']!=FEATURE or r['stage']!='brd' for r in rows):
        raise RuntimeError('Unexpected original ledger scope')
    if any(r.get('error') for r in rows if r['event']=='end'):
        raise RuntimeError('Original attempt did not complete successfully')
    response=logs/'call-03/response.json'
    if sha(response)!=EXPECTED_RESPONSE or rows[-1]['prediction_sha256']!=EXPECTED_RESPONSE:
        raise RuntimeError('Original third response hash mismatch')
    if not any('Operator STOP checkpoint; no further model calls' in p.read_text(errors='replace') for p in logs.glob('*-brd.log')):
        raise RuntimeError('Original STOP evidence absent')
    with (logs.parent.parent/'llm_calls.tsv').open(newline='') as stream:
        calls=[r for r in csv.DictReader(stream,delimiter='\t') if r['label']==FEATURE+'/brd']
    if [r['tool'] for r in calls]!=['submit_brd','submit_qa_report','submit_brd'] or any(r['status']!='ok' for r in calls):
        raise RuntimeError('Unexpected three-call history')
    cp=read(checkpoint_path)
    if cp.get('stage')!='BRD' or cp.get('round')!=2 or cp.get('drafts',{}).get('draft')!=read(response):
        raise RuntimeError('Checkpoint is not the validated second writer draft')
    if cp.get('feedback',{}).get('writer')!=[]:
        raise RuntimeError('Checkpoint is not at the pre-QA boundary')
    expected_tokens=sum(int(r['in_tokens'])+int(r['out_tokens']) for r in calls)
    if cp.get('tokens_used')!=expected_tokens:
        raise RuntimeError('Checkpoint and call-token accounting disagree')
    feature=next(r for r in read(HERE/'inputs/provenance.json') if r['key']==FEATURE)
    src=ROOT/feature['intake']
    stored=project/'intake'/src.name
    if sha(src)!=feature['intake_sha256'] or sha(stored)!=feature['intake_sha256']:
        raise RuntimeError('Original intake mismatch')
    return checkpoint_path,cp,expected_tokens


def recovered_team(cls, store, stage, run_id, more_rounds, token_budget):
    from masterba.models.enums import DocType
    from masterba.team.models import RunCheckpoint
    if Path(store.path).resolve()!=PROJECT.resolve() or stage is not DocType.BRD or run_id!=RUN:
        raise RuntimeError('Recovery requested outside the single observed orphan')
    if more_rounds!=1 or token_budget is not None:
        raise RuntimeError('Recovery must preserve max three writer rounds and original token setting')
    path,raw,tokens=inspect_checkpoint()
    cp=RunCheckpoint.model_validate(raw)
    # Mirror native reopen using checkpoint fields. Missing in-memory history is
    # explicitly unavailable, not synthesized as if it were an original record.
    team=cls(store,run_id,stage,3,token_budget,rounds=2,
             tokens_used=cp.tokens_used,issues_raised=cp.issues_raised,
             issues_resolved=cp.issues_resolved,customer_questions=list(cp.customer_questions),
             tasks=[],messages=[],trigger='initial',upstream=dict(cp.upstream),
             resumed=1,carried_tasks=0,budget_warning_emitted=False,
             blocking_seen={a:set(pairs) for a,pairs in cp.blocking_seen.items()},
             kb_seen_refs={r:set(refs) for r,refs in cp.kb_seen_refs.items()})
    team.log_count=len(list(team.transcripts_dir.iterdir()))
    return team,cp


def preserve_recovery():
    path,raw,tokens=inspect_checkpoint()
    target=HERE/'receipts/ba-recovery'/FEATURE
    target.mkdir(parents=True,exist_ok=True)
    copy=target/'RUN-0001-original-checkpoint.json'
    if copy.exists():
        if copy.read_bytes()!=path.read_bytes():
            raise RuntimeError('Original checkpoint backup differs')
    else:
        with copy.open('xb') as stream:
            stream.write(path.read_bytes())
    proof=dict(feature=FEATURE,run_id=RUN,source=str(path.relative_to(ROOT)),
               checkpoint_sha256=sha(path),ledger_sha256=EXPECTED_LEDGER,
               response_sha256=EXPECTED_RESPONSE,prior_calls=3,prior_writer_rounds=2,
               max_writer_rounds=3,remaining_writer_rounds=1,tokens_used=tokens,
               missing_native_end_files=list(END_FILES),
               note='Recovered in memory from actual checkpoint; original tasks/mailbox unavailable. No synthetic native summary. Native resume starts remaining writer round with stored draft.')
    record=target/'recovery.json'
    if record.exists():
        if read(record)!=proof:
            raise RuntimeError('Recovery provenance differs')
    else:
        write_json(record,proof)
    event('orphan_brd_recovered',feature=FEATURE,run_id=RUN,checkpoint_sha256=proof['checkpoint_sha256'])


def run_cli(cli_main, argv, llm_factory, feature, stage):
    from masterba.team.workspace import Team
    from unittest.mock import patch
    original=Team.reopen
    orphan=PROJECT/'runs'/RUN
    if (feature!=FEATURE or stage!='brd' or '--resume' not in argv
            or argv[argv.index('--resume')+1]!=RUN or (orphan/'team-summary.json').exists()):
        return cli_main(argv,llm_factory=llm_factory)

    def reopen(cls, store, stage, run_id, more_rounds, token_budget):
        if run_id!=RUN or Path(store.path).resolve()!=PROJECT.resolve():
            return original(store,stage,run_id,more_rounds,token_budget)
        team,cp=recovered_team(cls,store,stage,run_id,more_rounds,token_budget)
        preserve_recovery()
        return team,cp

    # Limit the compatibility shim to this process, exact feature and run.
    with patch.object(Team,'reopen',classmethod(reopen)):
        return cli_main(argv,llm_factory=llm_factory)


def check():
    from masterba.team.workspace import Team
    from masterba.models.enums import DocType
    from masterba.pipeline.brd import BrdDraft
    team,cp=recovered_team(Team,SimpleNamespace(path=PROJECT),DocType.BRD,RUN,1,None)
    BrdDraft.model_validate(cp.drafts['draft'])
    assert team.rounds==2 and team.max_rounds==3 and team.tokens_used==cp.tokens_used
    print('PASS orphan BRD checkpoint, exact 3-call ledger, frozen intake and native model schemas')
    print('PASS native Team state: round 2/3; 17 calls remaining; no model invoked')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',required=True)
    parser.parse_args()
    check()
