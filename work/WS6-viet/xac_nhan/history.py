"""Recount all historical instance rows; no harness, model or existing analysis import."""
import json
from collections import Counter
from audit_data import ROOT,HERE,SCOPES,digest,dump

def main():
    result=[]
    for scope in SCOPES:
        for p in sorted((ROOT/scope).rglob('instances.jsonl')):
            rr=[json.loads(l) for l in p.read_text().splitlines() if l.strip()]
            ids=[r['instance_id'] for r in rr]
            if len(ids)!=len(set(ids)): raise ValueError(f'duplicate rows: {p}')
            result.append({'path':str(p.relative_to(ROOT)), 'sha256':digest(p),'n':len(rr),
                           'outcomes':dict(Counter(r.get('outcome') for r in rr)),
                           'pass':sum(r.get('passed') is True for r in rr),
                           'KC':sum(r.get('kill_complete') is True for r in rr),
                           'unscored_pass':sum(r.get('passed') is True and r.get('mutation_status')!='scored' for r in rr)})
    dump(HERE/'history_counts.json',result)
    print(f'{len(result)} instance files validated; counts in history_counts.json')

if __name__=='__main__': main()
