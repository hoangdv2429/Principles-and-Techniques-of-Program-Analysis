"""Chuẩn bị task cho ý kiến 1 và 2 (chạy trước khi sinh test, kết quả ghi vào giao_thuc.md).

- E2p, E2pctrl: đúng 30 task của E2 (results/E2/inputs/Bbuggy.tasks.jsonl), tách theo project.
- Bnorun: 45 trong các instance python-docx của E1, phân tầng theo file feature
  (chia theo tỷ lệ, làm tròn theo phần dư lớn nhất), seed 20261126; task lấy từ
  results/E1/inputs/B-python-docx.tasks.jsonl (task B gốc, không đổi prompt).
Dùng: python3 chon_mau.py   -> tasks/*.tasks.jsonl, tasks/Bnorun.ids.txt
"""
import collections
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "AGENTS.md").exists())
OUT = HERE / "tasks"
N, SEED = 45, 20261126


def rows(path):
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def main():
    OUT.mkdir(exist_ok=True)
    e2 = rows(ROOT / "results/E2/inputs/Bbuggy.tasks.jsonl")
    for proj in ("python-docx", "algorand-sdk"):
        sel = [r for r in e2 if r["instance_id"].startswith(proj + "/")]
        (OUT / f"E2.{proj}.tasks.jsonl").write_text(
            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in sel), encoding="utf-8")
        print(f"E2 {proj}: {len(sel)} task")

    b = rows(ROOT / "results/E1/inputs/B-python-docx.tasks.jsonl")
    ids = sorted(r["instance_id"] for r in b)
    groups = collections.defaultdict(list)
    for i in ids:
        groups[i.rsplit(":", 1)[0]].append(i)
    total = len(ids)
    quota = {f: N * len(v) / total for f, v in groups.items()}
    alloc = {f: int(q) for f, q in quota.items()}
    for f in sorted(groups, key=lambda f: (-(quota[f] - alloc[f]), f))[: N - sum(alloc.values())]:
        alloc[f] += 1
    rng = random.Random(SEED)
    chosen = []
    for f in sorted(groups):
        chosen += rng.sample(sorted(groups[f]), alloc[f])
    chosen = sorted(chosen)
    assert len(chosen) == N
    keep = set(chosen)
    (OUT / "Bnorun.python-docx.tasks.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in b if r["instance_id"] in keep), encoding="utf-8")
    (OUT / "Bnorun.ids.txt").write_text("\n".join(chosen) + "\n", encoding="utf-8")
    print(f"Bnorun: {N}/{total} instance python-docx, {sum(1 for f in alloc if alloc[f])}/{len(groups)} feature có mẫu")


if __name__ == "__main__":
    main()
