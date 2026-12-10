"""Publish this reviewed WS6 preparation change and start its locked tmux worker.

Fixed commands and an explicit path allowlist; never touches main or other owners.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parents[2]
FILES = ['.gitignore','operations.py','unattended_prepare.py','unattended_prepare.sh',
         'resume_session.py','ba_guard.py','run_feature.py','generate.py',
         'van_hanh_song_song_de_xuat.md','operations_order.patch','README.md','RUNINFO.md',
         'receipts/resume_20261210.json','receipts/unattended_offline_check.json','receipts/quota_current.json']


def cmd(*args,**kwargs):
    return subprocess.run(list(args),cwd=ROOT,check=True,**kwargs)


def main():
    assert subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip()=='ws6-viet'
    paths=[str((HERE/f).relative_to(ROOT)) for f in FILES if (HERE/f).exists()]
    prior=subprocess.check_output(['git','diff','--cached','--name-only'],cwd=ROOT,text=True).splitlines()
    if any(p not in paths for p in prior):
        raise RuntimeError('Unrelated staged changes exist; preserve them and stop publication')
    cmd('git','add','--',*paths)
    # The unapplied unified diff includes original blank context lines (' ').
    # Validate it as a patch; do not rewrite its context to appease text lint.
    cmd('git','apply','--check',str(HERE/'operations_order.patch'))
    cmd('git','diff','--cached','--check','--',*[p for p in paths if not p.endswith('.patch')])
    changed=subprocess.check_output(['git','diff','--cached','--name-only'],cwd=ROOT,text=True).splitlines()
    assert all(p in paths and p.startswith('work/WS6-viet/') for p in changed)
    if changed:
        cmd('git','commit','-q','-m','WS6 BG-09: prepare unattended BA resume and async proposal')
    cmd('git','push','origin','ws6-viet')
    cmd(sys.executable,'-B',str(HERE/'unattended_prepare.py'),'--detach')


if __name__=='__main__':
    main()
