"""Extract only frozen held-out tasks and original feature text; no models."""
import hashlib
import json
import subprocess
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = HERE.parent
ROOT = FROZEN.parents[2]


def main():
    if (HERE/'inputs/provenance.json').exists():
        raise SystemExit('Inputs already prepared; verify them instead of overwriting.')
    ids = (FROZEN/'heldout.ids').read_text().splitlines()
    evals = {r['instance_id']:r for r in map(json.loads,(FROZEN/'heldout.jsonl').read_text().splitlines())}
    tasks = {}
    provenance = []
    descriptions = {'python-docx':'python-docx, a Python library for reading and writing Word .docx files.',
                    'algorand-sdk':'the Algorand Java SDK (Maven, JDK 11), a Java client library for the Algorand blockchain (algod and indexer REST clients, transactions, accounts).'}
    for d in ['inputs/features','intake','specs','predictions/initial','predictions/g2','predictions/g4','predictions/final','logs','requests','receipts','runs/tmp']:
        (HERE/d).mkdir(parents=True,exist_ok=True)
    for project in descriptions:
        src = ROOT/'results/smoke'/('tasks-'+project+'.jsonl')
        for r in map(json.loads,src.read_text().splitlines()):
            i = r['instance_id']
            if i not in ids:
                continue
            assert i not in tasks
            e = evals[i]
            assert r['requirement'] == {'feature':e['feature'],'scenario':e['scenario']}
            assert r['source_view'] == f'req2test views materialize --project {project} --view th --instance {i} --out DIR'
            tasks[i] = r
        archive = Path.home()/'.req2test/views'/project/'base.tar.zst'
        wanted = {i.rsplit(':',1)[0].split('/',1)[1] for i in ids if i.startswith(project+'/')}
        found = set()
        proc = subprocess.Popen(['zstd','-dc',str(archive)],stdout=subprocess.PIPE)
        with tarfile.open(fileobj=proc.stdout,mode='r|') as tar:
            for member in tar:
                name = member.name.removeprefix('./')
                if project == 'algorand-sdk':
                    name = name.replace('src/test/resources/com/algorand/algosdk/', 'features/', 1)
                if name not in wanted:
                    continue
                assert member.isfile() and name not in found
                found.add(name)
                body = tar.extractfile(member).read().decode()
                feature = project+'/'+name
                for i in ids:
                    if i.rsplit(':',1)[0] == feature:
                        assert evals[i]['scenario']['gherkin'] in body
                key = project+'--'+Path(name).stem
                (HERE/'inputs/features'/(key+'.feature')).write_text(body)
                display_name = name.removeprefix('features/') if project == 'algorand-sdk' else name
                intake = 'Product: '+descriptions[project]+'\nRequirement (Gherkin feature file `'+display_name+'` of the product\'s acceptance suite):\n\n```gherkin\n'+body.rstrip()+'\n```\n'
                path = HERE/'intake'/(key+'.md')
                path.write_text(intake)
                provenance.append(dict(feature=feature,key=key,intake=str(path.relative_to(ROOT)),header_lines=4,
                    archive=str(archive),member=member.name,feature_sha256=hashlib.sha256(body.encode()).hexdigest(),
                    intake_sha256=hashlib.sha256(intake.encode()).hexdigest(),task_catalog=str(src.relative_to(ROOT)),
                    task_catalog_sha256=hashlib.sha256(src.read_bytes()).hexdigest()))
        assert proc.wait() == 0 and found == wanted, (project,wanted-found)
    assert set(tasks) == set(ids)
    def write_tasks(path, chosen):
        path.write_text(''.join(json.dumps(tasks[i],ensure_ascii=False)+'\n' for i in chosen))
    write_tasks(HERE/'inputs/common.A.tasks.jsonl',ids)
    for batch in json.loads((FROZEN/'schedule.json').read_text()):
        write_tasks(HERE/'inputs'/(batch['batch']+'.A.tasks.jsonl'),batch['instances'])
        (HERE/'inputs'/(batch['batch']+'.ids')).write_text('\n'.join(batch['instances'])+'\n')
    (HERE/'inputs/provenance.json').write_text(json.dumps(provenance,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(dict(instances=len(ids),features=len(provenance),intake_header_lines=4)))


if __name__ == '__main__':
    main()
