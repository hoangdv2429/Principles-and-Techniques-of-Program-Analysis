"""Build a single frozen batch's A+ tasks using the existing traceability code."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from effective_schedule import schedule, input_path

HERE = Path(__file__).resolve().parent
FROZEN = HERE.parent
ROOT = FROZEN.parents[2]


def main(name):
    batch = next(b for b in schedule() if b['batch']==name)
    features = list(dict.fromkeys(i.rsplit(':',1)[0] for i in batch['instances']))
    info = {r['feature']:r for r in json.loads((HERE/'inputs/provenance.json').read_text())}
    out = HERE/'inputs'/(name+'.Aplus.tasks.jsonl')
    assert not out.exists(), 'Never overwrite built common tasks'
    specs = []
    sources = []
    for f in features:
        key = info[f]['key']
        assert all((HERE/'logs/ba'/key/(s+'.ok')).exists() for s in ('brd','srs','basic','detail'))
        receipt = sorted((HERE/'receipts').glob(key+'-*-export.json'))[-1]
        export = json.loads(receipt.read_text())
        for r in export['files']:
            assert hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()==r['sha256']
        project = ROOT/export['export']
        specs.append(f'{f}={project}:4')
        sources.append(dict(feature=f,receipt=str(receipt.relative_to(ROOT)),sha256=hashlib.sha256(receipt.read_bytes()).hexdigest()))
    args = [sys.executable,'-B',str(ROOT/'tools/aplus/aplus_tasks.py'),str(input_path(batch,'.A.tasks.jsonl')),str(out),*specs]
    p = subprocess.run(args,cwd=ROOT,text=True,capture_output=True)
    (HERE/'logs'/(name+'-build-tasks.log')).write_text(p.stdout+p.stderr)
    p.check_returncode()
    rr = [json.loads(l) for l in out.read_text().splitlines()]
    assert [r['instance_id'] for r in rr]==batch['instances']
    (HERE/'inputs'/(name+'.Aplus.provenance.json')).write_text(json.dumps(dict(argv=args,sources=sources,
        task_sha256=hashlib.sha256(out.read_bytes()).hexdigest(),shared_between_arms=True),indent=2)+'\n')
    print(p.stdout)


if __name__=='__main__':
    main(sys.argv[1])
