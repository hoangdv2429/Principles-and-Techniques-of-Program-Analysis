"""Verify documentary release gate only; never launches generation/scoring."""
import argparse
import json
import subprocess
from pathlib import Path
from audit_data import HERE,ROOT,digest

FILES=('giao_thuc.md','audit_data.py','pipeline.py','gates.py','heldout.ids','heldout.jsonl','schedule.json','export_pools.py','effective_pools.jsonl','mutant_sample.json','pool_sources.json','HUONG_DAN.md','preflight.py','secondary.py','history.py','README.md','test_pipeline.py')

def git(*args): return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()

def check(approval):
    a=json.loads(Path(approval).read_text())
    if a.get('approved_by')!='Đỗ Việt Hoàng' or not a.get('approved_at') or not a.get('approval_evidence') or a.get('decision')!='approved': raise ValueError('Hoàng approval missing')
    c=a['protocol_commit']
    if len(c)!=40 or any(v not in '0123456789abcdef' for v in c): raise ValueError('require full commit hash')
    subprocess.run(['git','merge-base','--is-ancestor',c,'main'],cwd=ROOT,check=True)
    for name in FILES:
        p=HERE/name
        expected=subprocess.check_output(['git','show',f'{c}:{p.relative_to(ROOT)}'],cwd=ROOT)
        if p.read_bytes()!=expected: raise ValueError(f'changed/unmerged {name}')
        if a['sha256'].get(name)!=digest(p): raise ValueError(f'approval hash mismatch {name}')
    if a.get('model')!='gpt-6.1-sol' or a.get('reasoning')!='high' or a.get('codex')!='0.161.0' or a.get('account')!='Plus của Việt' or a.get('max_resets')!=0: raise ValueError('configuration mismatch')
    print('Documentary gate passed. Operator must verify runtime, pool freeze and successful one-instance sandbox + 10-mutant receipt before BG-09.')

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('approval'); check(ap.parse_args().approval)
