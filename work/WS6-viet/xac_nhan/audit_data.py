"""Offline inventory and deterministic held-out selection. No model/benchmark imports."""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
PROJECTS = ('python-docx', 'algorand-sdk')
SCOPES = [*(f'results/{s}' for s in ('E1','E1r2','E1rep','Aplus','Aplus2','Aplus2r2','E2','E2ctrl','smoke','overnight')),
          'work/WS1-hoang/y-kien-1-2', 'work/WS1-hoang/y1-mo-rong',
          'work/WS1-hoang/quan_sat', 'work/WS6-viet/y1mr-m2']
IID = re.compile(r'(?:python-docx|algorand-sdk)/[^\s"\x27<>|,;]+?\.feature:\d+')

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def dump(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True)+'\n')

def audit(data):
    # Require the unlock marker on main before opening any E2 artefact.
    import subprocess
    marker = subprocess.check_output(['git','ls-tree','--name-only','main','--',
                                     'work/WS2-hien/e2_labels_agreed.csv'], cwd=ROOT, text=True)
    if not marker.strip():
        raise ValueError('E2 locked on main: stop audit')
    rows = [json.loads(l) for l in data.read_text().splitlines() if l.strip()]
    ids = [r['instance_id'] for r in rows]
    if len(ids) != len(set(ids)):
        raise ValueError('duplicate eval IDs')
    eligible = {r['instance_id']:r for r in rows if r['project'] in PROJECTS}
    seen, inventory, counts = set(), [], {}
    for scope in SCOPES:
        base = ROOT/scope
        if not base.is_dir():
            raise ValueError(f'missing historical scope: {scope}')
        local = set()
        for p in sorted(base.rglob('*')):
            if not p.is_file() or p.is_symlink() or not (p.suffix in ('.jsonl','.json','.tsv','.txt','.ids') or p.name.endswith('.ids.txt')):
                continue
            # Outcome-independent exclusion: any occurrence, even failed/quota attempts.
            raw = p.read_text(encoding='utf-8')
            found = set(IID.findall(raw))
            if p.suffix == '.jsonl':
                for n,l in enumerate(raw.splitlines(),1):
                    if l.strip():
                        try: json.loads(l)
                        except ValueError as e: raise ValueError(f'{p}:{n}: invalid JSONL') from e
            elif p.suffix == '.json':
                json.loads(raw)
            reference = p.name == 'gold_run.jsonl' or str(p.relative_to(ROOT)) in ('results/smoke/tasks-python-docx.jsonl', 'results/smoke/tasks-algorand-sdk.jsonl')
            if not reference: local.update(found)
            inventory.append({'path':str(p.relative_to(ROOT)), 'sha256':digest(p), 'ids':len(found), 'reference_only':reference})
        seen.update(local)
        counts[scope] = {'files':sum(x['path'].startswith(scope+'/') for x in inventory),
                         'unique_ids':len(local), 'eval_ids':len(local & eligible.keys())}
    available = sorted(eligible.keys()-seen)
    # No outcome-dependent sampling. Rank by SHA256; fixed project quotas.
    chosen = []
    for project in PROJECTS:
        pool = [i for i in available if i.startswith(project+'/')]
        pool.sort(key=lambda i:hashlib.sha256(('BG08-20261207|'+i).encode()).hexdigest())
        chosen.extend(pool[:20])
    used_features = {i.rsplit(':',1)[0] for i in seen}
    report = {'eval_sha256':digest(data), 'eval_rows_all':len(rows),
              'eval_by_project':dict(Counter(r['project'] for r in eligible.values())),
              'historical_scopes':counts, 'historical_unique_ids':len(seen),
              'historical_eval_ids':len(seen & eligible.keys()),
              'remaining_by_project':dict(Counter(eligible[i]['project'] for i in available)),
              'remaining_feature_disjoint_by_project':dict(Counter(eligible[i]['project'] for i in available if i.rsplit(':',1)[0] not in used_features)),
              'selected_by_project':dict(Counter(eligible[i]['project'] for i in chosen)),
              'selected_overlap':sorted(set(chosen)&seen),
              'ready_sample':len(chosen)==40 and all(sum(i.startswith(p+'/') for i in chosen)==20 for p in PROJECTS),
              'note':'ID held-out only; source/feature exposure is possible. No new outcomes examined.'}
    dump(HERE/'data_audit.json', report)
    dump(HERE/'source_inventory.json', inventory)
    (HERE/'used.ids').write_text('\n'.join(sorted(seen))+'\n')
    (HERE/'remaining.ids').write_text('\n'.join(available)+'\n')
    (HERE/'heldout.ids').write_text('\n'.join(chosen)+'\n')
    with (HERE/'heldout.jsonl').open('w') as f:
        for i in chosen: f.write(json.dumps(eligible[i],ensure_ascii=False)+'\n')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--eval',type=Path,default=Path('/home/recollector/.req2test/data/dataset-v1.1/eval.jsonl'))
    audit(ap.parse_args().eval)
