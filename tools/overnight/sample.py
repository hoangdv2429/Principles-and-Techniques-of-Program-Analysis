"""Lấy mẫu phân tầng theo feature file: xáo các feature với seed cố định, lấy lần lượt
1 instance (ngẫu nhiên, cùng seed) từ mỗi feature cho đến khi đủ N; nếu số feature < N
thì quay vòng lần 2.  python3 sample.py TASKS.jsonl N SEED OUT_TASKS.jsonl OUT_IDS.txt"""
import json, random, sys
from collections import defaultdict

tasks_path, n, seed, out_tasks, out_ids = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
rows = [json.loads(l) for l in open(tasks_path)]
by_feat = defaultdict(list)
for r in rows:
    by_feat[r["instance_id"].rsplit(":", 1)[0]].append(r)
rng = random.Random(seed)
feats = sorted(by_feat)
rng.shuffle(feats)
pools = {f: rng.sample(by_feat[f], len(by_feat[f])) for f in feats}
picked = []
while len(picked) < n and any(pools.values()):
    for f in feats:
        if pools[f] and len(picked) < n:
            picked.append(pools[f].pop())
with open(out_tasks, "w") as f:
    for r in picked:
        f.write(json.dumps(r) + "\n")
with open(out_ids, "w") as f:
    for r in picked:
        f.write(r["instance_id"] + "\n")
print(f"{len(rows)} tasks, {len(feats)} feature files, seed {seed}, picked {len(picked)}")
