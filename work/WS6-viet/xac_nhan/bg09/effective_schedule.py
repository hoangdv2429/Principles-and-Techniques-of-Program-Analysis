"""Apply Hoang's explicit paired BA-cap decision, without changing frozen inputs."""
import json
from operations import HERE
FEATURE = 'algorand-sdk--v2algodclient_responses'
EXCLUDED = {
    'algorand-sdk/features/unit/v2algodclient_responses.feature:55': 'algorand-sdk-b01',
    'algorand-sdk/features/unit/v2algodclient_responses.feature:95': 'algorand-sdk-b03',
}
def schedule():
    proof = json.loads((HERE/'receipts/owner_ba_cap_decision_20261210.json').read_text())
    if (proof['id'] != 7582074200 or proof['user']['login'] != 'hoangdv2429'
            or proof['html_url'] != 'https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/38#issuecomment-7582074200'
            or any(s not in proof['body'] for s in ('Không gọi lượt 21', ':55', ':95', 'cả hai nhánh', 'Tổng còn 38 instance'))):
        raise RuntimeError('Missing exact owner decision')
    original = json.loads((HERE.parent/'schedule.json').read_text())
    seen = {}
    result = []
    for b in original:
        ids = []
        for i in b['instances']:
            if i in EXCLUDED:
                seen[i] = b['batch']
            else:
                ids.append(i)
        result.append(dict(b, instances=ids))
    if seen != EXCLUDED or sum(len(b['instances']) for b in original) != 40 or [len(b['instances']) for b in result] != [5,5,5,5,4,5,4,5]:
        raise RuntimeError('Unexpected frozen schedule / exclusion scope')
    return result

def active_features(features):
    schedule()
    return [f for f in features if f['key'] != FEATURE]

def input_path(batch, suffix):
    name = batch['batch']
    original = next(b for b in json.loads((HERE.parent/'schedule.json').read_text()) if b['batch']==name)
    path = HERE/'inputs'/(name+suffix)
    if batch['instances'] == original['instances']:
        return path
    if suffix not in ('.ids','.A.tasks.jsonl'):
        raise RuntimeError('Unexpected effective input kind')
    target = HERE/'inputs'/(name+'.effective'+suffix)
    if suffix == '.ids':
        raw = '\n'.join(batch['instances'])+'\n'
    else:
        rows = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
        if [r['instance_id'] for r in rows] != original['instances']:
            raise RuntimeError('Frozen input IDs changed')
        keep = set(batch['instances'])
        raw = ''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows if r['instance_id'] in keep)
        if [json.loads(l)['instance_id'] for l in raw.splitlines()] != batch['instances']:
            raise RuntimeError('Effective input order changed')
    if target.exists() and target.read_text()!=raw:
        raise RuntimeError('Effective input changed')
    if not target.exists():
        target.write_text(raw)
    return target
