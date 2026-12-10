"""Fail-closed release gate for the proposed order and safe-generation profile."""
import hashlib
import json
import subprocess
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parents[2]


def require_activation():
    path = HERE/'async_approval.json'
    if not path.exists():
        raise RuntimeError('Async/safe-generation amendment has no recorded Hoàng approval; BA preparation may continue')
    a = json.loads(path.read_text())
    proposal = HERE/'van_hanh_song_song_de_xuat.md'
    digest = hashlib.sha256(proposal.read_bytes()).hexdigest()
    if a.get('decision')!='approved' or a.get('approved_by')!='hoangdv2429' or a.get('proposal_sha256')!=digest:
        raise ValueError('Supplemental approval identity/hash mismatch')
    commit = a['proposal_merge_commit']
    subprocess.run(['git','merge-base','--is-ancestor',commit,'origin/main'],cwd=ROOT,check=True)
    original = subprocess.check_output(['git','show',commit+':'+str(proposal.relative_to(ROOT))],cwd=ROOT)
    if original!=proposal.read_bytes():
        raise ValueError('Proposed amendment differs from the merged version')
    comment_id = int(a['approval_comment_id'])
    url = 'https://api.github.com/repos/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/issues/comments/'+str(comment_id)
    req = urllib.request.Request(url,headers={'User-Agent':'WS6-BG09-release-check','Accept':'application/vnd.github+json'})
    with urllib.request.urlopen(req,timeout=30) as response:
        comment = json.load(response)
    if comment['user']['login']!='hoangdv2429' or ('APPROVE_BG09_ASYNC '+digest) not in comment['body']:
        raise ValueError('Authoritative scoped owner approval not found; do not infer approval from a quote')
    probe = json.loads((HERE/'receipts/sandbox_boundary_probe.json').read_text())
    if not probe.get('passed') or probe.get('model_calls')!=0:
        raise ValueError('Safe sandbox boundary probe has not passed')
    for name,expected in a['execution_sha256'].items():
        if name not in ('safe_drive.py','generate.py') or hashlib.sha256((HERE/name).read_bytes()).hexdigest()!=expected:
            raise ValueError('Approved execution wrapper changed')
    if set(a['execution_sha256'])!={'safe_drive.py','generate.py'}:
        raise ValueError('Missing execution wrapper hashes')
    return a
