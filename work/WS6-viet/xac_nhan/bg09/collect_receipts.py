"""Import main-machine gate receipts, byte-for-byte, without checking out others' files."""
import hashlib
import json
import subprocess
from pathlib import Path
from operations import HERE,ROOT,now,write_json,event
from publish import git,sha


def collect():
    git('fetch','origin')
    refs=git('for-each-ref','--format=%(refname:short)','refs/remotes/origin/').stdout.splitlines()
    refs=[r for r in refs if r=='origin/main' or r.startswith('origin/ws1-hoang')]
    wanted={json.loads(p.read_text())['run_id'] for p in (HERE/'requests').glob('*.json')
            if json.loads(p.read_text()).get('stage') in ('g2','g4')}
    imported=[]
    for ref in refs:
        commit=git('rev-parse',ref).stdout.strip()
        paths=git('ls-tree','-r','--name-only',ref,'--','work/WS1-hoang/bg09-may-chinh/runs').stdout.splitlines()
        for name in paths:
            p=Path(name)
            if p.name not in ('receipt_g2.json','receipt_g4.json'):continue
            raw=subprocess.check_output(['git','show',commit+':'+name],cwd=ROOT)
            data=json.loads(raw)
            if data.get('run_id') not in wanted:continue
            digest=hashlib.sha256(raw).hexdigest()
            # Refs may contain the same receipt. Its bytes, not ref name, identify it.
            present=[q for q in (HERE/'receipts/main-machine').rglob(p.name) if sha(q)==digest]
            if present:continue
            target=HERE/'receipts/main-machine'/data['run_id']/digest[:16]/p.name
            target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
            sources=[]
            for sibling in paths:
                sp=Path(sibling)
                if sp.parent!=p.parent or sp.suffix not in ('.log','.txt','.tsv'):continue
                payload=subprocess.check_output(['git','show',commit+':'+sibling],cwd=ROOT)
                q=target.parent/sp.name;q.write_bytes(payload)
                sources.append(dict(path=sibling,sha256=sha(q)))
            write_json(target.parent/'source.json',dict(imported_at=now(),ref=ref,commit=commit,
                source_path=name,receipt_sha256=digest,auxiliary_files=sources))
            imported.append(str(target.relative_to(ROOT)))
    event('receipt_refresh',refs=refs,imported=imported)
    return imported


if __name__=='__main__':print(json.dumps(collect()))
