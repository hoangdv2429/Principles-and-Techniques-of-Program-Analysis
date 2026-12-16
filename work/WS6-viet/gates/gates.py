#!/usr/bin/env python3
"""Review-only prototype; no model calls, no production-code edits.
External command adapters must be trusted, isolated and restore pristine sources.
"""
import argparse, ast, hashlib, json, re, subprocess, sys, math
from pathlib import Path


def static_check(files, rules):
    findings=[]
    for p in files:
        code=p.read_text(encoding='utf-8')
        if p.suffix == '.py':
            try: tree=ast.parse(code)
            except SyntaxError as e:
                findings.append((str(p), 'python_syntax', str(e))); continue
            if 'reserved_context_attribute' in rules:
                for n in ast.walk(tree):
                    if isinstance(n,ast.Attribute) and isinstance(n.ctx,ast.Store) and isinstance(n.value,ast.Name) and n.value.id=='context' and n.attr in ('table','text','feature','scenario'):
                        findings.append((str(p),'reserved_context_attribute',f'line {n.lineno}: context.{n.attr}'))
        if p.suffix=='.java' and 'algorand_R1' in rules:
            if re.search(r'new\s+(Algod|Indexer)Client\(\s*"[^"]*/v2',code) or 0<=code.find('getRequestUrl(')<code.rfind('.execute('):
                findings.append((str(p),'algorand_R1','Potential duplicate API path; SDK-specific heuristic'))
    return findings


def sample_mutants(pool,k,seed):
    if not isinstance(pool,list) or any(not isinstance(x,str) or not x for x in pool) or len(set(pool))!=len(pool):
        raise ValueError('mutant pool must be a list of unique nonempty string IDs')
    return sorted(pool,key=lambda x:(hashlib.sha256(f'{seed}|{x}'.encode()).hexdigest(),x))[:k]


def execute(argv,project,tests,timeout,mutant=None):
    if not argv: return 'not_configured',None
    args=[x.replace('{project}',str(project)).replace('{tests}',str(tests)).replace('{mutant}',mutant or '') for x in argv]
    try:
        p=subprocess.run(args,cwd=project,timeout=timeout,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=False)
        return 'completed',p.returncode
    except (OSError,subprocess.TimeoutExpired): return 'unknown',None


def fingerprint(files, root):
    """Bind evidence to the inspected test file names and bytes, not to a Git checkout."""
    records = [(p.relative_to(root).as_posix(), hashlib.sha256(p.read_bytes()).hexdigest()) for p in files]
    return hashlib.sha256(json.dumps(records, ensure_ascii=False, separators=(',', ':')).encode('utf-8')).hexdigest()


def read_receipt(receipt, identity, selected):
    if not isinstance(receipt, dict) or receipt.get('schema') != 'gates-review-receipt/1':
        raise ValueError('unsupported receipt schema')
    if receipt.get('identity') != identity or receipt.get('sample') != selected:
        raise ValueError('receipt identity/sample mismatch')
    baseline = receipt.get('baseline')
    outcomes = receipt.get('outcomes')
    if baseline not in ('pass','fail','unknown') or not isinstance(outcomes, dict):
        raise ValueError('invalid receipt baseline/outcomes')
    if baseline != 'pass' and outcomes:
        raise ValueError('mutation evidence requires passing baseline')
    if not set(outcomes) <= set(selected) or any(v not in ('killed','survived','unknown') for v in outcomes.values()):
        raise ValueError('invalid mutant outcomes')
    return baseline, {m:outcomes.get(m,'unknown') for m in selected} if baseline=='pass' else {}


def review(project,tests,cfg,run=False,receipt=None):
    if not project.is_dir() or not tests.is_dir(): raise ValueError('project and tests must be directories')
    if not isinstance(cfg,dict): raise ValueError('config must be an object')
    if run and receipt is not None: raise ValueError('choose --run or --receipt, not both')
    framework=cfg.get('framework','auto')
    if framework not in ('behave','cucumber','auto'): raise ValueError('unknown framework')
    raw_rules=cfg.get('static_rules',[])
    if not isinstance(raw_rules,list) or any(not isinstance(x,str) for x in raw_rules): raise ValueError('static_rules must be a list of strings')
    rules=set(raw_rules); known={'reserved_context_attribute','algorand_R1'}
    if rules-known: raise ValueError('unsupported rules: '+str(rules-known))
    if framework=='behave' and 'algorand_R1' in rules or framework=='cucumber' and 'reserved_context_attribute' in rules:
        raise ValueError('rule incompatible with framework')
    k=cfg.get('k',10); timeout=cfg.get('timeout_seconds',60); threshold=cfg.get('survivor_warning_fraction',0)
    static_threshold=cfg.get('static_warning_count',1)
    if type(static_threshold) is not int or static_threshold<1: raise ValueError('invalid static_warning_count')
    if type(cfg.get('seed',20261207)) is not int: raise ValueError('seed must be an integer')
    revision=cfg.get('project_revision')
    if revision is not None and (not isinstance(revision,str) or not revision.strip()): raise ValueError('invalid project_revision')
    if type(k) is not int or k<1 or type(timeout) not in (int,float) or not math.isfinite(timeout) or timeout<=0 or type(threshold) not in (int,float) or not 0<=threshold<=1: raise ValueError('invalid k/timeout/threshold')
    for field in ('baseline_command','mutant_command'):
        cmd=cfg.get(field)
        if cmd is not None and (not isinstance(cmd,list) or not cmd or any(not isinstance(x,str) or not x for x in cmd)):
            raise ValueError(field+' must be a nonempty argv array')
    pool=cfg.get('mutant_pool',[])
    selected_pool=sample_mutants(pool,k,cfg.get('seed',20261207))
    if cfg.get('mutant_command') and not selected_pool: raise ValueError('mutant command requires nonempty mutant pool')
    if cfg.get('mutant_command') and not cfg.get('baseline_command'): raise ValueError('mutant command requires baseline command')
    suffixes={'behave':('.py',),'cucumber':('.java',),'auto':('.py','.java')}[framework]
    files=sorted(p for p in tests.rglob('*') if p.is_file() and not p.is_symlink() and p.suffix in suffixes and p.resolve().is_relative_to(tests))
    if not files: raise ValueError('no Python or Java test files found')
    findings=[(str(Path(f).relative_to(tests)),rule,detail) for f,rule,detail in static_check(files,rules)]
    identity={'framework':framework,'test_sha256':fingerprint(files,tests),'project_revision':revision}
    g2='not_run'; g4='not_run'; outcomes={}; selected=[]
    if receipt is not None:
        if not revision: raise ValueError('receipt mode requires operator-declared project_revision')
        g2,outcomes=read_receipt(receipt,identity,selected_pool)
        selected=selected_pool if g2=='pass' else []
        g4='blocked_by_baseline' if g2!='pass' else 'not_configured' if not selected else 'inconclusive' if 'unknown' in outcomes.values() else 'warning' if sum(v=='survived' for v in outcomes.values())/len(selected)>threshold else 'no_warning'
    elif run:
        status,rc=execute(cfg.get('baseline_command'),project,tests,timeout)
        g2=('pass' if status=='completed' and rc==0 else 'fail' if status=='completed' and rc==10 else 'not_configured' if status=='not_configured' else 'unknown')
        # Only a passing pristine baseline can support mutation interpretation.
        if g2=='pass' and cfg.get('mutant_command') and cfg.get('mutant_pool'):
            selected=selected_pool
            for m in selected:
                s,r=execute(cfg['mutant_command'],project,tests,timeout,m)
                # Adapter protocol: 0 survived, 10 assertion-killed; every other code is unknown.
                outcomes[m]='survived' if s=='completed' and r==0 else 'killed' if s=='completed' and r==10 else 'unknown'
            g4='inconclusive' if 'unknown' in outcomes.values() else ('warning' if sum(v=='survived' for v in outcomes.values())/len(selected)>threshold else 'no_warning')
        elif g2!='pass': g4='blocked_by_baseline'
        else: g4='not_configured'
    return {'files':len(files),'static_findings':findings,'baseline':g2,'mutation':g4,'requested_k':k,'sample':selected,'planned_sample':selected_pool,'outcomes':outcomes,'threshold':threshold,'static_threshold':static_threshold,'static_status':'not_configured' if framework=='cucumber' and not rules else 'warning' if len(findings)>=static_threshold else 'no_warning','identity':identity,'evidence':'imported operator receipt (not independently authenticated)' if receipt is not None else 'trusted adapter execution' if run else 'static-only'}


def markdown(r):
    def safe(s): return str(s).replace('\n',' ').replace('|','\\|').replace('<','&lt;').replace('>','&gt;')
    lines=['# Verification review','', 'Prototype; warnings are not proof of correctness.','',f"- Test files inspected: {r['files']}",'- G1: not evaluated (UT specification review is separate).',f"- G2 static findings: {len(r['static_findings'])}; status: {r['static_status']} (threshold {r['static_threshold']})",f"- G2 baseline execution: {r['baseline']}",'- G3: manual oracle review required; no automatic semantic verdict.',f"- G4 sample mutation: {r['mutation']}",f"- Requested k: {r['requested_k']}; evaluated sample: {len(r['sample'])}; warning if surviving fraction > {r['threshold']}",f"- Evidence: {r['evidence']}",f"- Framework: {r['identity']['framework']}",f"- Test SHA-256: {r['identity']['test_sha256']}",f"- Declared project revision: {safe(r['identity']['project_revision'])}",f"- Planned sample IDs: {safe(json.dumps(r['planned_sample'],ensure_ascii=False))}",'','## Static findings','','| File | Rule | Detail |','|---|---|---|']
    lines += ['| '+' | '.join(map(safe,x))+' |' for x in r['static_findings']]
    lines += ['', '## Sample outcomes','','| Mutant | Outcome |','|---|---|']
    lines += [f'| {safe(m)} | {v} |' for m,v in r['outcomes'].items()]
    lines += ['', 'Unknown outcomes are not kills. No benchmark KillComplete or independent oracle validity is inferred from a project-local pool.','']
    return '\n'.join(lines)


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--project',type=Path,required=True); p.add_argument('--tests',type=Path,required=True); p.add_argument('--config',type=Path,required=True); p.add_argument('--out',type=Path,required=True); p.add_argument('--run',action='store_true',help='Opt in to executing trusted adapter commands in an isolated disposable checkout')
    p.add_argument('--receipt',type=Path,help='Import results from an external isolated adapter'); p.add_argument('--plan',action='store_true',help='Write JSON evidence template instead of Markdown; no execution')
    a=p.parse_args()
    if a.plan and (a.run or a.receipt): p.error('--plan is offline only')
    if a.out.exists() or a.out.is_symlink(): p.error('output already exists; choose a new report path')
    cfg=json.loads(a.config.read_text(encoding='utf-8')); result=review(a.project.resolve(),a.tests.resolve(),cfg,a.run,json.loads(a.receipt.read_text(encoding='utf-8')) if a.receipt else None)
    with a.out.open('x',encoding='utf-8') as f:
        if a.plan: json.dump({'schema':'gates-review-receipt/1','identity':result['identity'],'sample':result['planned_sample'],'baseline':'unknown','outcomes':{}},f,ensure_ascii=False,indent=2)
        else: f.write(markdown(result))
    print(a.out)
if __name__=='__main__': main()
