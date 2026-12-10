"""Offline BG-09 release checks. No model, generated test or evaluator execution.

Writes a new timestamped evidence directory; never rewrites frozen BG-08 files.
"""
import ast
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = HERE.parent
ROOT = FROZEN.parents[2]
sys.path.insert(0, str(FROZEN))
import pipeline
import preflight


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text())


def main():
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    out = HERE / 'receipts' / ('release-' + stamp)
    out.mkdir(parents=True, exist_ok=False)
    checks = []

    def record(name, ok, detail):
        checks.append(dict(name=name, ok=bool(ok), detail=detail))
        print(('PASS ' if ok else 'BLOCK ') + name, flush=True)

    def run(name, argv, env=None):
        start = datetime.now(timezone.utc)
        p = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True,
                           env=env or dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), timeout=120)
        log = out / (name + '.log')
        log.write_text(p.stdout + p.stderr)
        result = dict(argv=argv, rc=p.returncode, started_at=start.isoformat(),
                      seconds=(datetime.now(timezone.utc)-start).total_seconds(),
                      log=str(log.relative_to(ROOT)), log_sha256=sha(log))
        record(name, p.returncode == 0, result)
        return p

    evidence = read_json(HERE / 'receipts/github_approval.json')
    approval = evidence['approval']
    prs = {p['number']: p for p in evidence['pull_requests']}
    protocol = '2e0602f2355704bf9ff83ddfbaa8d83fdef13a61'
    record('external_approval', approval['user']['login'] == 'hoangdv2429'
           and approval['id'] == 7555114985
           and all(prs[n]['merged'] for n in (29, 33))
           and prs[29]['merge_commit_sha'] == protocol, evidence['checked_at'])
    a = read_json(FROZEN / 'approval.json')
    record('approval_evidence_match', a['approved_at'] == approval['created_at']
           and a['approval_evidence'] == approval['html_url']
           and a['protocol_commit'] == protocol, sha(FROZEN / 'approval.json'))
    run('test_pipeline', [sys.executable, '-B', str(FROZEN / 'test_pipeline.py')])
    run('preflight', [sys.executable, '-B', str(FROZEN / 'preflight.py'), str(FROZEN / 'approval.json')])
    for n in (29, 33):
        run('merged_pr_' + str(n), ['git', 'merge-base', '--is-ancestor', prs[n]['merge_commit_sha'], 'main'])

    # Read every frozen file and record a manifest, including the full large JSONs.
    manifest = []
    for p in sorted(FROZEN.iterdir()):
        if not p.is_file() or p.name == 'approval.json':
            continue
        raw = p.read_text()
        if p.suffix == '.json':
            obj = json.loads(raw)
            shape = dict(type=type(obj).__name__, count=len(obj))
        elif p.suffix == '.jsonl':
            obj = [json.loads(line) for line in raw.splitlines() if line.strip()]
            shape = dict(type='jsonl', count=len(obj), keys=sorted(set().union(*(r.keys() for r in obj))))
        elif p.suffix == '.py':
            ast.parse(raw)
            shape = dict(type='python', lines=len(raw.splitlines()))
        else:
            shape = dict(type='text', lines=len(raw.splitlines()))
        committed = subprocess.check_output(['git', 'show', protocol + ':' + str(p.relative_to(ROOT))], cwd=ROOT)
        record('frozen_' + p.name, committed == p.read_bytes(), shape)
        manifest.append(dict(path=str(p.relative_to(ROOT)), sha256=sha(p), **shape))
    (out/'frozen_manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')

    ids = (FROZEN/'heldout.ids').read_text().splitlines()
    used = set((FROZEN/'used.ids').read_text().splitlines())
    selected = [json.loads(l) for l in (FROZEN/'heldout.jsonl').read_text().splitlines()]
    pools, outside = pipeline.frozen_pools(ids)
    record('sample', len(ids) == len(set(ids)) == 40 and not set(ids)&used
           and [r['instance_id'] for r in selected] == ids
           and Counter(i.split('/')[0] for i in ids) == {'python-docx':20, 'algorand-sdk':20},
           dict(n=len(ids), features=len({i.rsplit(':',1)[0] for i in ids}),
                pool_pairs=sum(map(len,pools.values())), min_pool=min(map(len,pools.values())),
                min_outside=min(map(len,outside.values()))))
    schedule = read_json(FROZEN/'schedule.json')
    record('schedule', [i for b in schedule for i in b['instances']] == ids
           and all(len(b['instances']) == 5 and sorted(b['order']) == ['control','gates'] for b in schedule), schedule)
    marker = subprocess.check_output(['git','ls-tree','--name-only','main','--','work/WS2-hien/e2_labels_agreed.csv'], cwd=ROOT, text=True)
    if not marker.strip():
        raise RuntimeError('E2 locked: do not open historical sources')
    inventory = read_json(FROZEN/'source_inventory.json')
    mismatches = [r['path'] for r in inventory if not (ROOT/r['path']).is_file() or sha(ROOT/r['path']) != r['sha256']]
    record('source_inventory', not mismatches, dict(files=len(inventory), mismatches=mismatches))
    evaluation = Path('/home/recollector/.req2test/data/dataset-v1.1/eval.jsonl')
    record('eval_hash', sha(evaluation) == read_json(FROZEN/'data_audit.json')['eval_sha256'], sha(evaluation))
    eval_rows = {r['instance_id']:r for r in map(json.loads,evaluation.read_text().splitlines())}
    record('heldout_eval_rows', all(eval_rows[r['instance_id']] == r for r in selected), 'Exact JSON equality')

    # Decompress pool metadata only; never open gold test bodies or execute tests.
    for source in read_json(FROZEN/'pool_sources.json')['sources']:
        project = source['project']
        kit = Path.home()/'.req2test/kits'/project/'1.1'
        mutation = kit/'mutation'
        source_files = {'pool':mutation/'pools.jsonl.zst', 'reference_excluded':mutation/'reference_excluded.jsonl',
                        'manifest':mutation/'manifest.json.zst', 'rules':mutation/'rules.json'}
        hashes = {k:sha(p) for k,p in source_files.items()}
        record('kit_hashes_' + project, all(source[k+'_sha256'] == v for k,v in hashes.items()), hashes)
        drops = {(r['item_id'],r['mutant_id']) for r in map(json.loads,source_files['reference_excluded'].read_text().splitlines()) if r}
        pool_rows = subprocess.check_output(['zstd','-dc',str(source_files['pool'])],text=True)
        actual = {i:set() for i in ids if i.startswith(project+'/')}
        for r in map(json.loads,pool_rows.splitlines()):
            i,m = r['item_id'],r['mutant_id']
            if i in actual and r.get('gold_outcome') == 'killed' and (i,m) not in drops:
                actual[i].add(m)
        record('effective_pool_' + project, all(ms == pools[i] for i,ms in actual.items()), dict(instances=len(actual)))
        runtime_files = [kit/'kit.json', kit/'SHA256SUMS', *sorted((Path.home()/'.req2test/views'/project).glob('*'))]
        (out/('runtime_hashes_'+project+'.json')).write_text(json.dumps(
            [dict(path=str(p),sha256=sha(p)) for p in runtime_files if p.is_file()],indent=2)+'\n')

    for project, suffix in [('python-docx',''),('algorand-sdk','algorand/')]:
        src = ROOT/'work/WS1-hoang/bg09-may-chinh/dryrun'/suffix
        receipt = read_json(src/'receipt_g4.json')
        expected = read_json(src/'expected_E1.json')
        hashes = {k:sha(src/f) for k,f in [('predictions','predictions.jsonl'),('instances','instances.ids'),('sample','sample.json')]}
        hashes['slice_eval.py'] = sha(ROOT/'work/WS1-hoang/bg09-may-chinh/slice_eval.py')
        record('dryrun_hashes_'+project, hashes == receipt['sha256'], hashes)
        record('dryrun_complete_'+project, receipt['rc'] == 0 and all(
            r['exec_outcome'] == 'passed' and r['status'] == 'complete' and len(r['pairs']) == 10
            and not r['dropped'] and not r['missing'] for r in receipt['instances']), receipt)
        dst = out/'dryrun'/project
        dst.mkdir(parents=True)
        for p in src.iterdir():
            if p.is_file():
                shutil.copyfile(p,dst/p.name)
        (dst/'source.json').write_text(json.dumps(dict(path=str(src.relative_to(ROOT)),
            expected=expected),indent=2)+'\n')

    cx = ROOT/'tools/codex/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex'
    version = run('codex_version', [str(cx),'--version'])
    record('pinned_codex_version', 'codex-cli 0.161.0' in version.stdout, dict(path=str(cx),sha256=sha(cx)))
    for folder, expected_commit in [('Req2Test-Bench','c0d7138f408bb7935d2c82e0fed82884f519b199'),('master-ba','4d85128cc096cacedc4829af1295bdd840d38504')]:
        commit = run(folder+'_commit',['git','-C',folder,'rev-parse','HEAD'])
        status = run(folder+'_status',['git','-C',folder,'status','--short'])
        record(folder+'_pinned_clean', commit.stdout.strip() == expected_commit and not status.stdout.strip(), commit.stdout.strip())
    auth_env = dict(os.environ, CODEX_HOME=str(ROOT/'codex-home'), PYTHONDONTWRITEBYTECODE='1')
    run('login_status', [str(ROOT/'tools/codex/bin/codex'),'login','status'], auth_env)
    run('python_import',['.venv/bin/python','-B','-c','import sys; import req2test.inference.run_agent; print(sys.version); assert sys.version_info[:2] == (3,12)'])
    ba_env = dict(os.environ,PYTHONPATH=str(ROOT/'master-ba/src'),PYTHONDONTWRITEBYTECODE='1')
    run('ba_import',['tools/aplus/.venv/bin/python','-B','-c','import masterba.cli, masterba.pipeline.detail; print("BA imports OK")'],ba_env)
    run('bwrap',['bwrap','--ro-bind','/','/','--unshare-user','--unshare-pid','true'])
    host = dict(uname=list(platform.uname()), cpu_count=os.cpu_count(),
                meminfo=Path('/proc/meminfo').read_text(),disk=shutil.disk_usage(ROOT)._asdict())
    (out/'host.json').write_text(json.dumps(host,indent=2)+'\n')
    summary = dict(schema='bg09-release-check/1',checked_at=stamp, branch=subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip(),
                   checks=checks, all_checks_passed=all(c['ok'] for c in checks),
                   note='Offline/runtime availability only. No BA, generation, repair or scoring launched.')
    (out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(str(out.relative_to(ROOT)))
    return 0 if summary['all_checks_passed'] else 1


if __name__ == '__main__':
    sys.exit(main())
