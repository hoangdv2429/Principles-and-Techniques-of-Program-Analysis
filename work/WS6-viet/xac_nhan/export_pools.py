"""Read existing compressed kit metadata only. zstd decompression is not benchmark execution."""
import argparse
import json
import subprocess
from collections import defaultdict
from pathlib import Path
from audit_data import HERE,PROJECTS,digest,dump

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--kits',type=Path,default=Path('/home/recollector/.req2test/kits'))
    args=ap.parse_args(); ids=set((HERE/'heldout.ids').read_text().splitlines()); pools=defaultdict(set); sources=[]
    for project in PROJECTS:
        root=args.kits/project/'1.1/mutation'
        pool=root/'pools.jsonl.zst'; excluded=root/'reference_excluded.jsonl'
        drops={(r['item_id'],r['mutant_id']) for r in (json.loads(l) for l in excluded.read_text().splitlines() if l.strip())}
        raw=subprocess.check_output(['zstd','-dc',str(pool)],text=True)
        for line in raw.splitlines():
            r=json.loads(line); i=r['item_id']; m=r['mutant_id']
            if i in ids and r.get('gold_outcome')=='killed' and (i,m) not in drops: pools[i].add(m)
        sources.append({'project':project,'pool_sha256':digest(pool),'reference_excluded_sha256':digest(excluded),
                        'manifest_sha256':digest(root/'manifest.json.zst'),'rules_sha256':digest(root/'rules.json')})
    if set(pools)!=ids: raise ValueError('missing or empty pool: stop before generation')
    with (HERE/'effective_pools.jsonl').open('w') as f:
        for i in sorted(ids): f.write(json.dumps({'instance_id':i,'mutant_ids':sorted(pools[i])})+'\n')
    dump(HERE/'pool_sources.json',{'sources':sources,'nondeterministic_exclusions':'none for these two projects (benchmark metrics.md)',
                                  'instances':len(ids),'pairs':sum(map(len,pools.values()))})
    print('Effective pools exported from existing kit metadata; no test executed.')
