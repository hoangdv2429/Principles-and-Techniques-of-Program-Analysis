"""Snapshot a stopped/completed BA feature and link sessions by exact prompt."""
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parents[2]


def main(key):
    src = HERE/'specs'/key/'projects/PRJ-001'
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    dst = HERE/'specs/export'/key/stamp
    shutil.copytree(src,dst)
    manifest = [{'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
                for p in sorted(dst.rglob('*')) if p.is_file()]
    links = []
    for call in sorted((HERE/'logs/ba'/key).glob('call-*')):
        if not (call/'receipt.json').exists():
            raise RuntimeError('An active call has no completed receipt; wait before export.')
        prompt = (call/'prompt.txt').read_text()
        matches = []
        for p in call.glob('*.jsonl'):
            events = [json.loads(l) for l in p.read_text().splitlines() if l.strip()]
            if not any(e.get('type')=='response_item' and e.get('payload',{}).get('role')=='user'
                       and any(c.get('text')==prompt for c in e['payload'].get('content',[])) for e in events):
                continue
            contexts = [e['payload'] for e in events if e.get('type')=='turn_context']
            counts = [e['payload'] for e in events if e.get('payload',{}).get('type')=='token_count']
            meta = events[0]['payload']
            matches.append(dict(session_id=meta.get('id'),path=str(p.relative_to(ROOT)),
                sha256=hashlib.sha256(p.read_bytes()).hexdigest(),model=contexts[-1].get('model') if contexts else None,
                effort=contexts[-1].get('effort') if contexts else None,
                last_token_count=counts[-1] if counts else None))
        assert len(matches)==1, (key,call.name,len(matches))
        assert matches[0]['model']=='gpt-6.1-sol' and matches[0]['effort']=='medium'
        links.append(dict(call=call.name,task_sha256=hashlib.sha256(prompt.encode()).hexdigest(),**matches[0]))
    ids = [r['session_id'] for r in links]
    assert len(ids)==len(set(ids))
    record = dict(timestamp=stamp,feature=key,export=str(dst.relative_to(ROOT)),files=manifest,sessions=links,
                  note='Exact prompt links select one session per call. Raw earlier receipts/copies retained; nearby-session copies are not extra calls.')
    if key=='algorand-sdk--v2indexerclient_paths':
        q=HERE/'receipts/ba-recovery'/key/'qa2-quarantine.json'
        if not q.exists():
            raise RuntimeError('Missing approved quarantine receipt')
        proof=json.loads(q.read_text())
        assert proof['status']=='prepared' and proof['quarantined_calls']==[4,5]
        record['quarantined_attempts']=[4,5]
        record['quarantined_tokens']=83456
        record['owner_decision']=proof['owner']
        for item in record['sessions']:
            item['quarantined']=item['call'] in ('call-04','call-05')
        from detail_qa_resume import owner,OWNER_URL
        owner()
        record['physical_calls']=len(links)
        record['valid_calls']=len(links)-2
        record['cap_decision']=OWNER_URL
        assert len(links)<=22
        record['note']+=' Quarantined calls count toward physical cost but not the valid-call cap per owner decision 7622784995; their outputs are not used as BA artifacts.'
    p = HERE/'receipts'/(key+'-'+stamp+'-export.json')
    p.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print(str(p.relative_to(ROOT)))


if __name__=='__main__':
    main(sys.argv[1])
