# Bằng chứng hoàn thiện README Aplus2

Người phụ trách: Trần Tuấn Việt (`viettt`). Ngày: 22/11/2026. Sản phẩm: `results/Aplus2/README.md`. AI hỗ trợ đọc log, tính số liệu, kiểm tra máy hiện tại và soạn tài liệu. Không chạy lại lô hoặc đánh giá. Đầu vào: RUNINFO, llm_calls, timings, quota_events, features.tsv, task A/A+, metadata, gen_status và prediction đã lưu của Aplus2. Không đọc kết quả E2.

Repo chính đang ở `e2-zeki`, có log E2 sửa cục bộ và bốn file WS6 chưa tracked. Giữ nguyên tất cả. Sau fetch, worktree sạch của `ws6-viet` được fast-forward từ `55ed5d4` lên `origin/main` tại `08c1ac3`; chỉ sửa tài liệu trong worktree đó.

## Kiểm tra số liệu chỉ đọc

Từ thư mục gốc repo, chạy đoạn sau để thực thi script được nhúng trong tài liệu này, không tạo file hay sửa dữ liệu:

```sh
python3 - <<'PY'
from pathlib import Path
text = Path('work/WS6-viet/aplus2-readme-evidence.md').read_text()
code = text.split('```python\n', 1)[1].split('\n```', 1)[0]
exec(compile(code, 'aplus2-readme-evidence.md', 'exec'))
PY
```

```python
import collections
import csv
import datetime as dt
import json
import re
from pathlib import Path

r = Path('results/Aplus2')
def tsv(name, header=True):
    with (r / name).open() as fh:
        return list(csv.DictReader(fh, delimiter='\t') if header
                    else csv.reader(fh, delimiter='\t'))
def jsonl(name):
    return [json.loads(line) for line in (r / name).read_text().splitlines() if line.strip()]

calls = tsv('llm_calls.tsv')
timings = tsv('timings.tsv', False)
features = tsv('inputs/features.tsv')
print('BA calls:', len(calls), dict(collections.Counter(c['status'] for c in calls)))
print('BA model/effort:', dict(collections.Counter((c['model'], c['effort']) for c in calls)))
print('Stages:', len(timings), dict(collections.Counter(t[4] for t in timings)))
assert len({(t[1], t[2]) for t in timings}) == len(timings)
assert {t[2] for t in timings} == {'brd', 'srs', 'basic', 'detail'}
assert {t[1] for t in timings} == {f['name'] for f in features}
print('First/last stage completion:', timings[0][0], timings[-1][0])
for project in sorted({f['project'] for f in features}):
    subset = [f for f in features if f['project'] == project]
    print('Sample:', project, 'features', len(subset),
          'instances', sum(int(f['n_instances']) for f in subset),
          'strata', dict(collections.Counter(f['stratum'] for f in subset)))

base_rows = jsonl('inputs/A.tasks.jsonl')
plus_rows = jsonl('Aplus.tasks.jsonl')
base = {v['instance_id']: v for v in base_rows}
plus = {v['instance_id']: v for v in plus_rows}
assert len(base) == len(base_rows) and len(plus) == len(plus_rows)
assert base.keys() == plus.keys()
for iid, row in plus.items():
    original_facts = base[iid]['environment']['facts']
    assert len(row['environment']['facts']) == len(original_facts) + 1
    assert row['environment']['facts'][:-1] == original_facts
    reverted = json.loads(json.dumps(row))
    reverted['environment']['facts'].pop()
    assert reverted == base[iid], iid
assert collections.Counter(v['project'] for v in base_rows) == collections.Counter({
    p: sum(int(f['n_instances']) for f in features if f['project'] == p)
    for p in {f['project'] for f in features}})
print('Task A + exactly one appended fact:', len(plus), '/', len(base))

meta = json.loads((r / 'Aplus.tasks.jsonl.meta.json').read_text())
assert {v['instance_id'] for v in meta} == base.keys()
for project in ('python-docx', 'algorand-sdk'):
    status = json.loads((r / f'Aplus2-zeki-{project}.gen_status.json').read_text())
    preds = jsonl(f'predictions/{project}.jsonl')
    assert len(preds) == status['predicted'] == status['n']
    assert len({v['instance_id'] for v in preds}) == len(preds)
    assert {v['instance_id'] for v in preds} == {i for i in base if i.startswith(project + '/')}
    print('Generation:', project, {k: status[k] for k in (
        'model', 'effort', 'n', 'predicted', 'missing', 'rounds',
        'resets_waited', 'nonquota_retries')})

runinfo = (r / 'RUNINFO.md').read_text()
start = re.search(r'bắt đầu: (\S+)', runinfo).group(1)
end = re.search(r'kết thúc: (\S+?);', runinfo).group(1)
print('Run start/end:', start, end)
print('Elapsed:', dt.datetime.fromisoformat(end) - dt.datetime.fromisoformat(start))
print('Quota events:', tsv('quota_events.tsv'))
print('Batch phase timestamps:', [line for line in (r / 'logs/batch.log').read_text().splitlines()
      if 'sinh test' in line or line.startswith('2026-11-20 17:00:51')])
print('All read-only task and artifact consistency checks passed.')
```

Đã thực thi ngày 22/11/2026: 228 calls (toàn bộ ok, gpt-6.1-sol/medium); 60 stages (toàn bộ rc=0); python-docx 11 feature/24 instance, tầng fail/weak/strong=4/4/3; algorand-sdk 4 feature/21 instance, tầng 1/2/1; 45 task chỉ thêm một fact; prediction 24+21; thời gian lô 6:17:03. Sự kiện hạn mức được phân biệt với lỗi công cụ.

## Bản ghi đo máy hiện tại

Đo trên máy Linux hostname `recollector`, ngày 22/11/2026 khoảng 18:29, UTC+07:00. Lệnh chỉ đọc:

```sh
lscpu
free -h
cat /proc/meminfo
cat /etc/os-release
uname -a
hostname
uptime -s
```

Kết quả chọn lọc để làm bằng chứng (không phải bản ghi ngày chạy):

```text
lscpu:
  Architecture: x86_64
  CPU(s): 16
  Model name: 13th Gen Intel(R) Core(TM) i5-13400
  Core(s) per socket: 10
  Socket(s): 1
/proc/meminfo:
  MemTotal: 32628152 kB
free -h:
  Mem total: 31Gi
/etc/os-release:
  PRETTY_NAME="Ubuntu 22.04.5 LTS"
uname -a:
  Linux recollector 6.8.0-138-generic #138~22.04.1-Ubuntu SMP PREEMPT_DYNAMIC Fri Aug 7 13:43:15 UTC x86_64 x86_64 x86_64 GNU/Linux
uptime -s:
  2026-11-20 09:06:01
```

10 nhân được đối chiếu thêm qua cặp CORE,SOCKET của `lscpu -p=CORE,SOCKET`: có 10 cặp khác nhau và 16 dòng CPU. Không nhân đơn giản trường Threads per core với số nhân vì CPU có topology khác nhau giữa các nhân. RAM khả dụng hệ điều hành: `32628152 / 1024**2 = 31.11663055419922 GiB`, làm tròn 31.12 GiB; chưa xác minh dung lượng thanh RAM lắp đặt.

RUNINFO ngày 20/11 ghi Linux, kernel 6.8.0-138-generic, x86_64 và 16 luồng, không ghi CPU model, số nhân, RAM, hostname hay bản phân phối. Boot time và kernel hiện tại tương thích với mốc chạy nhưng không thay thế xác nhận cùng máy. Chưa có xác nhận cùng máy và CPU/RAM không thay đổi; README giữ riêng thông tin đo hiện tại, không quy về cấu hình lịch sử.

Codex hiện cài được kiểm qua trường version trong metadata package, là 0.161.0, không gọi CLI sinh test. Cấu hình lịch sử trong README lấy từ RUNINFO và log; không dùng phiên bản hiện cài để suy ngược. Các hash đầy đủ được tra từ object Git tương ứng với hash ngắn RUNINFO ghi; không chạy mã của công cụ BA hoặc benchmark.
