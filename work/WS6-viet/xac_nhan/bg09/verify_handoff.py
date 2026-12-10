"""Check the actual G2 handoff, candidate lineage and publication file scope."""
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parents[2]


def read(path):
    return json.loads(Path(path).read_text())


def rows(path):
    return [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    preflight = subprocess.run(['python3','-B',str(HERE.parent/'preflight.py'),str(HERE.parent/'approval.json')],
                               cwd=ROOT,text=True,capture_output=True,check=True)
    (HERE/'receipts/handoff_preflight.log').write_text(preflight.stdout+preflight.stderr)
    req_path = HERE/'requests/python-docx-b01-g2.json'
    req = read(req_path)
    for name in ('predictions','ids','sample','pools','pool_sources','static_input','static_output'):
        r = req[name]
        assert sha(ROOT/r['path'])==r['sha256'], name
    current = rows(ROOT/req['predictions']['path'])
    assert [r['instance_id'] for r in current]==req['instances']
    assert len({r['instance_id'] for r in current})==len(current)==5
    assert all(r['view']=='th' and all(f['path'].startswith('features/steps/') and f['path'].endswith('.py') for f in r['files']) for r in current)
    by_id = {r['instance_id']:r for r in current}
    base = HERE/'predictions/initial/python-docx-b01/gates'
    original = rows(base/'predictions.jsonl')
    retry = HERE/'predictions/initial/python-docx-b01/gates-infra-retry01'
    retried = rows(retry/'predictions.jsonl')
    assert len(original)==4 and len(retried)==1
    assert all(by_id[r['instance_id']]==r for r in original+retried)
    assert sha(base/'resolved.predictions.jsonl')==read(base/'resolved.provenance.json')['prediction_sha256']
    provenance = [read(p/'provenance.json') for p in (base,retry)]
    for p in provenance:
        assert len(p['launches'])==1
        argv = p['launches'][0]['argv']
        assert argv[argv.index('--timeout')+1]=='1800'
        assert argv[argv.index('--workers')+1]=='1'
        assert argv[argv.index('--model')+1]=='gpt-6.1-sol'
        assert 'model_reasoning_effort=high' in argv
        assert all(s['model']=='gpt-6.1-sol' and s['effort']=='high' for s in p['sessions'])
        for s in p['sessions']:
            assert sha(ROOT/s['path'])==s['sha256']
    assert provenance[0]['rc']==3 and provenance[1]['rc']==0
    assert provenance[1]['retry_parent']['original_predictions_sha256']==sha(base/'predictions.jsonl')
    static = rows(ROOT/req['static_output']['path'])
    assert [r['instance_id'] for r in static]==req['instances']
    session_ids = [s['session_id'] for p in provenance for s in p['sessions']]
    assert len(session_ids)==len(set(session_ids))==6
    files = sorted({Path(p) for p in subprocess.check_output(
        ['git','ls-files','--cached','--others','--exclude-standard','-z','--','work/WS6-viet/xac_nhan'],cwd=ROOT).decode().split('\0') if p})
    patterns = [re.compile(rb'\bsk-[A-Za-z0-9_-]{30,}'),
                re.compile(rb'\beyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}'),
                re.compile(rb'-----BEGIN (?:OPENSSH |RSA |EC )?PRIVATE KEY-----')]
    flagged = []
    for path in files:
        assert path.is_relative_to('work/WS6-viet')
        if any(s in ('codex-home','.masterba','.git','auth.json','.env') for s in path.parts):
            flagged.append(str(path))
        if any(p.search((ROOT/path).read_bytes()) for p in patterns):
            flagged.append(str(path))
    assert not flagged, 'Credential check flagged paths; do not print values or publish'
    result = dict(timestamp=datetime.now(timezone.utc).isoformat(),request_sha256=sha(req_path),
        batch=req['batch'],instances=len(current),original_preserved=len(original),infrastructure_retries=len(retried),
        generation_sessions=len(session_ids),static_warnings=sum(bool(r['warnings']) for r in static),
        publication_files_checked=len(files),credential_pattern_flags=flagged,
        frozen_protocol_unchanged=True,status='waiting_for_main_machine_G2',
        note='No sandbox/Pass/KC claim. Regex scan is a check, not a guarantee that no possible secret exists.')
    (HERE/'receipts/handoff_check.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
