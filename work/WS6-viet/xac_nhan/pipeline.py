"""Offline BG-08 planner, frozen mutation sampler and paired analysis. Never launches a model."""
import argparse
import hashlib
import itertools
import json
import random
from collections import defaultdict
from pathlib import Path

HERE=Path(__file__).resolve().parent
SEED=20261207

def rows(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]

def write(p, x):
    Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True)+'\n')

def plan():
    audit=json.loads((HERE/'data_audit.json').read_text())
    if not audit['ready_sample'] or audit['selected_overlap']: raise ValueError('sample not ready')
    ids=(HERE/'heldout.ids').read_text().splitlines()
    batches=[]
    for project in ('python-docx','algorand-sdk'):
        pool=[i for i in ids if i.startswith(project+'/')]
        for j in range(0,len(pool),5):
            key=f'{project}-b{j//5+1:02d}'
            arms=['control','gates'] if int(hashlib.sha256(key.encode()).hexdigest(),16)%2 else ['gates','control']
            batches.append({'batch':key,'instances':pool[j:j+5],'order':arms})
    write(HERE/'schedule.json',batches)
    print('Offline schedule written. Execution unavailable in BG-08; approval and merge required.')

def sample(src):
    # Input: JSONL {instance_id, mutant_ids:[...]} exported from effective G_i,
    # after reference exclusions, WITHOUT any candidate-test outcome.
    source=rows(src); pools={r['instance_id']:r['mutant_ids'] for r in source}
    ids=(HERE/'heldout.ids').read_text().splitlines()
    if len(pools)!=len(source) or set(pools)!=set(ids): raise ValueError('pool IDs mismatch')
    output=[]
    for i in ids:
        ms=pools[i]
        if len(ms)<15 or any(not isinstance(m,str) or not m for m in ms) or len(ms)!=len(set(ms)):
            raise ValueError(f'invalid effective pool (require >=15 mutants) {i}')
        ordered=sorted(ms,key=lambda m:hashlib.sha256(f'{SEED}|{i}|{m}'.encode()).hexdigest())
        output.append({'instance_id':i,'mutant_ids':ordered[:10],'pool_size':len(ms)})
    write(HERE/'mutant_sample.json',{'source_sha256':hashlib.sha256(Path(src).read_bytes()).hexdigest(),'rows':output})

def frozen_pools(ids):
    source=HERE/'effective_pools.jsonl'
    data=rows(source)
    sample_doc=json.loads((HERE/'mutant_sample.json').read_text())
    if sample_doc['source_sha256']!=hashlib.sha256(source.read_bytes()).hexdigest():
        raise ValueError('effective pool hash mismatch')
    samples=sample_doc['rows']
    pools={r['instance_id']:r['mutant_ids'] for r in data}
    by_id={r['instance_id']:r for r in samples}
    if len(set(ids))!=len(ids) or len(pools)!=len(data) or len(by_id)!=len(samples) or set(pools)!=set(ids) or set(by_id)!=set(ids):
        raise ValueError('pool/sample IDs mismatch')
    outside={}
    for i in ids:
        ms=pools[i]; s=by_id[i]; sm=s['mutant_ids']
        if len(ms)<15 or len(set(ms))!=len(ms) or any(not isinstance(m,str) or not m for m in ms):
            raise ValueError(f'invalid effective pool {i}')
        expected=sorted(ms,key=lambda m:hashlib.sha256(f'{SEED}|{i}|{m}'.encode()).hexdigest())[:10]
        if sm!=expected or s['pool_size']!=len(ms):
            raise ValueError(f'invalid frozen sample {i}')
        pools[i]=set(ms); outside[i]=pools[i]-set(sm)
    return pools,outside

def mutant_scores(r,pool,outside):
    outcomes=r['mutant_outcomes']
    if not isinstance(outcomes,dict): raise ValueError('mutant_outcomes: require object')
    if not r['passed']:
        if r['mutation_status']!='not_run' or outcomes or r['kill_complete']:
            raise ValueError('nonpass: require not_run, empty outcomes and KC=false')
        return False,None
    if r['mutation_status']!='scored' or set(outcomes)!=pool or any(v not in ('passed','failed') for v in outcomes.values()):
        raise ValueError('incomplete/invalid full mutant outcomes: resume scoring')
    full=all(outcomes[m]=='failed' for m in pool)
    if r['kill_complete']!=full: raise ValueError('full KC disagrees with mutant outcomes')
    killed=sum(outcomes[m]=='failed' for m in outside)
    return killed==len(outside),killed/len(outside)

def analyze(src):
    # One normalized final row per instance/arm; never silently drops a pair.
    rr=rows(src); ids=(HERE/'heldout.ids').read_text().splitlines(); pairs=defaultdict(dict)
    pools,outside=frozen_pools(ids)
    for r in rr:
        i,a=r['instance_id'],r['arm']
        if i not in ids or a not in ('control','gates') or a in pairs[i]: raise ValueError('unexpected/duplicate key')
        for k in ('passed','kill_complete'):
            if type(r[k]) is not bool: raise ValueError(f'{k}: require bool')
        if r['kill_complete'] and not r['passed']: raise ValueError('KC without pass')
        if r['passed'] and r['mutation_status']!='scored': raise ValueError('unscored pass: resume scoring')
        if r.get('infrastructure_excluded'): raise ValueError('infrastructure unresolved: no primary analysis')
        for k in ('tokens','generation_seconds','gate_seconds','scoring_seconds'):
            if r.get(k) is not None and (type(r[k]) not in (int,float) or r[k]<0): raise ValueError('invalid cost')
        kc_outside,recall_outside=mutant_scores(r,pools[i],outside[i])
        pairs[i][a]={**r,'kc_outside_sample':kc_outside,'recall_outside_sample':recall_outside}
    if set(pairs)!=set(ids) or any(set(p)!= {'control','gates'} for p in pairs.values()): raise ValueError('incomplete pairs')
    groups=defaultdict(list)
    for i in ids: groups[i.rsplit(':',1)[0]].append(int(pairs[i]['gates']['kc_outside_sample'])-int(pairs[i]['control']['kc_outside_sample']))
    sums=[sum(v) for v in groups.values()]; observed=abs(sum(sums)); rng=random.Random(SEED)
    active=[v for v in sums if v]
    if len(active)<=20:
        draws=list(itertools.product((-1,1),repeat=len(active)))
        p=sum(abs(sum(s*v for s,v in zip(d,active)))>=observed for d in draws)/len(draws)
        method='exact cluster sign permutation'
    else:
        hits=sum(abs(sum(rng.choice((-1,1))*v for v in active))>=observed for _ in range(100000))
        p=(hits+1)/100001; method='100000 cluster sign permutations +1 correction'
    strata=defaultdict(list)
    for f,v in sorted(groups.items()): strata[f.split('/')[0]].append(v)
    rng=random.Random(SEED); boot=[]
    for _ in range(10000):
        picked=[rng.choice(g) for g in strata.values() for _ in g]
        boot.append(sum(sum(v) for v in picked)/sum(len(v) for v in picked))
    boot.sort(); delta=sum(sums)/len(ids)
    out={'n':len(ids),'feature_clusters':len(groups),'primary_metric':'KC_outside_sample','delta_KC_outside_sample':delta,
         'delta_KC_full_descriptive':sum(int(pairs[i]['gates']['kill_complete'])-int(pairs[i]['control']['kill_complete']) for i in ids)/len(ids),'p_two_sided':p,'method':method,
         'ci95_cluster_bootstrap':[boot[249],boot[9749]],
         'decision':('improvement' if delta>0 else 'harm') if p<.05 else 'no_difference_detected', 'arms':{}}
    for a in ('control','gates'):
        rs=[pairs[i][a] for i in ids]
        recalls=[r['recall_outside_sample'] for r in rs if r['recall_outside_sample'] is not None]
        out['arms'][a]={'pass':sum(r['passed'] for r in rs),'KC_full':sum(r['kill_complete'] for r in rs),
                        'KC_outside_sample':sum(r['kc_outside_sample'] for r in rs),
                        'mean_recall_outside_sample_among_passed':sum(recalls)/len(recalls) if recalls else None,
                        'recall_outside_sample_denominator':len(recalls)}
        for k in ('tokens','generation_seconds','gate_seconds','scoring_seconds'):
            vals=[r.get(k) for r in rs]
            out['arms'][a][k]={'total':sum(vals) if all(v is not None for v in vals) else None,
                             'missing':sum(v is None for v in vals)}
    write(HERE/'analysis.json',out)
    print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__=='__main__':
    ap=argparse.ArgumentParser(); sub=ap.add_subparsers(dest='cmd',required=True)
    sub.add_parser('plan'); s=sub.add_parser('sample'); s.add_argument('pools')
    a=sub.add_parser('analyze'); a.add_argument('final_rows')
    args=ap.parse_args()
    if args.cmd=='plan': plan()
    elif args.cmd=='sample': sample(args.pools)
    else: analyze(args.final_rows)
