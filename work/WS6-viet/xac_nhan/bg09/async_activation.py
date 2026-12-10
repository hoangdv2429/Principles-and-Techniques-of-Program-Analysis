"""Verify owner approval for overlap, retaining the original configuration."""
import hashlib
import json
import subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parents[2]

def require_activation():
    a=json.loads((HERE/'async_approval.json').read_text())
    proof=ROOT/a['evidence_path']
    if hashlib.sha256(proof.read_bytes()).hexdigest()!=a['evidence_sha256']:
        raise ValueError('Owner evidence changed')
    owner=json.loads(proof.read_text())
    digest=hashlib.sha256((HERE/'van_hanh_song_song_de_xuat.md').read_bytes()).hexdigest()
    if a['decision']!='approved' or owner['user']['login']!='hoangdv2429' or a['proposal_sha256']!=digest:
        raise ValueError('Supplemental approval mismatch')
    if 'APPROVE_BG09_ASYNC '+digest not in owner['body'] or 'Không chuyển sang `workspace-write`' not in owner['body']:
        raise ValueError('Scoped schedule/configuration decision absent')
    commit=a['proposal_merge_commit']
    subprocess.run(['git','merge-base','--is-ancestor',commit,'origin/main'],cwd=ROOT,check=True)
    source=subprocess.check_output(['git','show',commit+':'+str((HERE/'van_hanh_song_song_de_xuat.md').relative_to(ROOT))],cwd=ROOT)
    if hashlib.sha256(source).hexdigest()!=digest:
        raise ValueError('Merged proposal hash mismatch')
    for name,key in [('tools/overnight/gen.py','generation_driver_sha256'),('tools/aplus/masterba_codex.py','ba_adapter_sha256')]:
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=a[key]:
            raise ValueError('Shared adapter changed')
    return a
