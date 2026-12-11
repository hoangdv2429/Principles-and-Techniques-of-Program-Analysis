"""Read-only calculations and WS6 receipts for the 10/12 resume handoff; no model calls."""
import base64
import hashlib
import json
import re
import subprocess
from pathlib import Path
from continuous import report
from operations import HERE,ROOT,now,write_json
from publish import sha


def main():
    cp=json.loads((HERE/'runs/continuous_checkpoint.json').read_text())
    status=report(cp.get('batches',{}))
    changed=subprocess.check_output(['git','diff','--name-only','origin/main...HEAD'],cwd=ROOT,text=True).splitlines()
    if any(not p.startswith('work/WS6-viet/') for p in changed):raise RuntimeError('Non-WS6 branch change')
    prompt=HERE/'logs/ba/algorand-sdk--v2indexerclient_paths/call-03/prompt.txt'
    line=prompt.read_text().splitlines()[242]
    values=set(re.findall(r'[A-Z2-7]{58}',line))
    if len(values)!=1:raise RuntimeError('Unexpected scanner finding; manual review needed')
    value=next(iter(values));decoded=base64.b32decode(value+'======')
    valid=len(decoded)==36 and hashlib.new('sha512_256',decoded[:32]).digest()[-4:]==decoded[32:]
    original=HERE/'inputs/features/algorand-sdk--v2indexerclient_paths.feature'
    old=json.loads((HERE/'receipts/gitguardian_fixture_review.json').read_text())
    main_fixture=subprocess.check_output(['git','show','origin/main:results/Aplus/intake/v2indexerclient_paths.md'],cwd=ROOT,text=True)
    if not valid or value not in original.read_text() or value not in main_fixture or sha(original)!=old['local_sha256']:
        raise RuntimeError('Scanner finding did not match approved public fixture')
    write_json(HERE/'receipts/gitguardian_fixture_review_resume.json',dict(checked_at=now(),incident=42956921,
        occurrence=323287967,bot_comment=7579766919,prompt_path=str(prompt.relative_to(ROOT)),line=243,
        value_sha256=hashlib.sha256(value.encode()).hexdigest(),public_address_checksum_valid=valid,
        unchanged_source_feature_sha256=sha(original),already_present_on_main=True,
        original_review_sha256=sha(HERE/'receipts/gitguardian_fixture_review.json'),
        owner_decision='PR35 comment 7578243997 section 3: public Algorand address fixture, false positive',
        action='Preserve fixture/log/history; maintainer handles finding; no check bypass'))
    waits=[v for v in [json.loads(l) for l in (HERE/'logs/unattended/events.jsonl').read_text().splitlines()] if v['kind']=='quota_wait_start']
    write_json(HERE/'receipts/session_20261210_resume.json',dict(schema='bg09-session-checkpoint/1',recorded_at=now(),
        experiment_complete=False,model='gpt-6.1-sol',BA_reasoning='medium',generation_reasoning='high',manual_resets=0,
        BA_complete=status['BA_complete'],BA_total=14,initial_complete=status['initial_complete'],initial_total=80,
        batches=status['batches'],features=status['features'],repairs=status['repairs'],quota=status['quota'],
        natural_wait=waits[-1] if waits else None,worker=cp,
        main_commit=subprocess.check_output(['git','rev-parse','origin/main'],cwd=ROOT,text=True).strip(),
        artifact_parent_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        changed_paths=len(changed),all_paths_within_WS6=True,pr=38,
        G2='python-docx-b01: verified 5/5; PR37 open; no G2 repair',
        G4='python-docx-b01: delivered PR38; awaiting receipt; not duplicated',
        owner_blocker='v2algodclient_responses detail QA: 20-call cap, no call21; reported comment7579526616',
        resume_command='cd /home/recollector/work && python3 -B work/WS6-viet/xac_nhan/bg09/continuous.py --detach'))
    print(json.dumps(dict(BA=status['BA_complete'],initial=status['initial_complete'],repairs=status['repairs'],
        branch_scope_paths=len(changed),scope_ok=True,fixture_false_positive_verified=True)))


if __name__=='__main__':main()
