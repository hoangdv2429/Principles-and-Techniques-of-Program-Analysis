#!/usr/bin/env python3
"""Read-only independent E2 input audit; never opens E2 grading/generation outputs.

Stdlib + installed zstd decoder. Run from any directory; prints JSON to stdout.
Written before reading tools/e2/select.py or tools/overnight/viewb.py.
"""
import collections
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[2]
DATA = Path('/home/recollector/.req2test')


def rows(path):
    path = Path(path)
    if path.suffix == '.zst':
        content = subprocess.check_output(['zstd', '-dc', str(path)]).decode()
    else:
        content = path.read_text()
    for n, line in enumerate(content.splitlines(), 1):
        if line.strip():
            yield n, json.loads(line)


def ref(path, line):
    try:
        path = Path(path).relative_to(ROOT)
    except ValueError:
        pass
    return f'{path}:{line}'


def main():
    selected = json.loads((ROOT / 'results/E2/inputs/mutants.json').read_text())
    tasks = {v['instance_id']: (n, v) for n, v in rows(ROOT / 'results/E2/inputs/Bbuggy.tasks.jsonl')}
    original_tasks = {}
    for f in sorted((ROOT / 'results/E1/inputs/chunks').glob('*.B.tasks.jsonl')):
        for n, v in rows(f):
            original_tasks[v['instance_id']] = (v, ref(f, n))
    with (ROOT / 'results/E2/inputs/sample.tsv').open() as fh:
        sample = {v['instance_id']: v for v in csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE)}
    records = []
    eligible = collections.Counter()
    pass_b = {}
    kills_b = {}
    for exp in ('E1', 'E1r2'):
        pass_b[exp], kills_b[exp] = {}, collections.defaultdict(list)
        for f in sorted((ROOT / f'results/{exp}/runs').glob(f'{exp}-B-*/*/th/instances.jsonl')):
            for n, v in rows(f):
                pass_b[exp][v['instance_id']] = (v['passed'], ref(f, n))
            for m in sorted((f.parent / 'mutation').glob('w*.jsonl')):
                for n, v in rows(m):
                    kills_b[exp][v['instance_id'], v['mutant_id']].append((v['outcome'], ref(m, n)))
    for project in ('python-docx', 'algorand-sdk'):
        vr = DATA / 'views' / project
        views = {v['instance_id']: (n, v) for n, v in rows(vr / 'manifests.jsonl')}
        manifest_path = DATA / 'kits' / project / '1.1/mutation/manifest.json.zst'
        manifest = json.loads(subprocess.check_output(['zstd', '-dc', str(manifest_path)]))
        mutants = {v['id']: v for v in manifest['mutants']}
        pool_path = DATA / 'kits' / project / '1.1/mutation/pools.jsonl.zst'
        pools = {(v['item_id'], v['mutant_id']): (n, v) for n, v in rows(pool_path)}
        archive = tarfile.open(fileobj=io.BytesIO(subprocess.check_output(['zstd', '-dc', str(vr / 'base.tar.zst')])))
        overlay_archive = tarfile.open(fileobj=io.BytesIO(subprocess.check_output(['zstd', '-dc', str(vr / 'th_overlays.tar.zst')])))

        def location(iid, m):
            raw = archive.extractfile(m['file']).read()
            lines = raw.splitlines(keepends=True)
            # Benchmark columns are 1-based inclusive; convert independently.
            a = sum(map(len, lines[:m['start_line'] - 1])) + m['start_col'] - 1
            b = sum(map(len, lines[:m['end_line'] - 1])) + m['end_col']
            hidden = [h for h in views[iid][1]['hidden_bodies']
                      if h['path'] == m['file'] and h['start_byte'] <= a and b <= h['end_byte']]
            return raw, a, b, hidden

        # Eligible alternatives for selected instances, without importing selector.
        alternatives = collections.defaultdict(collections.Counter)
        for (iid, mid), (_, p) in pools.items():
            if iid not in selected or p['gold_outcome'] != 'killed':
                continue
            if not all(pass_b[e].get(iid, (False,))[0] and
                       any(v == 'failed' for v, _ in kills_b[e].get((iid, mid), []))
                       for e in ('E1', 'E1r2')):
                continue
            m = mutants[mid]
            raw, a, b, hidden = location(iid, m)
            if hidden:
                eligible[m['operator']] += 1
                alternatives[iid][m['operator']] += 1
        for iid, m in selected.items():
            if not iid.startswith(project + '/'):
                continue
            raw, a, b, hidden = location(iid, m)
            pn, pool = pools[iid, m['id']]
            ov = json.load(overlay_archive.extractfile('overlays/' + views[iid][1]['overlay'] + '.json'))
            overlay_files = dict(ov['files'])
            blob = overlay_files.get(m['file'])
            th = overlay_archive.extractfile('blobs/' + blob).read() if blob else b''
            mutated = raw[:a] + m['mutated'].encode() + raw[b:]
            original_task, original_ref = original_tasks[iid]
            sam = sample[iid]
            records.append(dict(
                instance=iid, mutant=m['id'], operator=m['operator'], file=m['file'],
                line=m['start_line'], original=m['original'], mutated=m['mutated'],
                gold=pool['gold_outcome'], pool_ref=ref(pool_path, pn),
                pass_refs={e: pass_b[e][iid] for e in pass_b},
                kill_refs={e: kills_b[e][iid, m['id']] for e in kills_b},
                manifest_equal=mutants[m['id']] == m,
                original_bytes_match=raw[a:b] == m['original'].encode(),
                byte_range=[a, b], hidden=hidden,
                view_ref=ref(vr / 'manifests.jsonl', views[iid][0]),
                source_sha256=hashlib.sha256(raw).hexdigest(),
                task_ref=f'results/E2/inputs/Bbuggy.tasks.jsonl:{tasks[iid][0]}',
                task_equal_original=tasks[iid][1] == original_task,
                original_task_ref=original_ref,
                sample_matches=all((sam['mutant_id'] == m['id'], sam['file'] == m['file'],
                                    sam['operator'] == m['operator'], int(sam['line']) == m['start_line'],
                                    json.loads(sam['original']) == m['original'],
                                    json.loads(sam['mutated']) == m['mutated'])),
                sample_n_valid=int(sam['n_valid_mutants']),
                overlay_has_target=m['file'] in overlay_files,
                th_contains_mutated_span_original=m['original'].encode() in th,
                reconstructed_line=mutated.splitlines()[m['start_line'] - 1].decode(),
                reconstructed_sha256=hashlib.sha256(mutated).hexdigest(),
                alternatives=dict(alternatives[iid]),
            ))
    print(json.dumps(dict(
        selected=len(records), projects=dict(collections.Counter(r['instance'].split('/')[0] for r in records)),
        feature_files=len({r['instance'].rsplit(':', 1)[0] for r in records}),
        all_input_checks=all(r['gold'] == 'killed' and r['manifest_equal'] and r['original_bytes_match']
                             and r['hidden'] and r['overlay_has_target'] and r['task_equal_original']
                             and r['sample_matches'] and sum(r['alternatives'].values()) == r['sample_n_valid']
                             and all(v[0] for v in r['pass_refs'].values())
                             and all(len(v) == 1 and v[0][0] == 'failed' for v in r['kill_refs'].values())
                             for r in records),
        return_only_instances=[r['instance'] for r in records if set(r['alternatives']) == {'ReturnValue'}],
        mean_return_share_per_instance=sum(r['alternatives'].get('ReturnValue', 0) /
                                           sum(r['alternatives'].values()) for r in records) / len(records),
        operators=dict(collections.Counter(r['operator'] for r in records)),
        return_values=dict(collections.Counter(r['mutated'] for r in records if r['operator'] == 'ReturnValue')),
        eligible_operators_on_selected_instances=dict(eligible), records=records,
    ), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
