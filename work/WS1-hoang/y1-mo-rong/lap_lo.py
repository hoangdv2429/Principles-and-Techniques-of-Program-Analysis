"""Chia instance thành lô và xếp thứ tự nhánh trong từng lô (giao_thuc.md mục 5). Chạy một lần, trước khi sinh.

Ba đợt:
  thu    20 instance của pilot.ids, mutant_1
  chinh  153 instance còn lại, mutant_1
  m2     instance có mutant_2 (chỉ chạy nếu quy tắc mục 4 cho phép), mutant_2
Mỗi đợt, mỗi project: xáo instance (seed), chia lô tối đa 10 instance; mỗi lô chạy cả E2o và E2p, thứ tự hai
nhánh rút ngẫu nhiên, để hai nhánh xen nhau theo thời gian. Ghi lo/<đợt>/<project>-bNN.tasks.jsonl và lo/ORDER
(mỗi dòng: đợt, project, lô, nhánh chạy trước, nhánh chạy sau).
Dùng: python3 -B lap_lo.py
"""
import json
import random
from pathlib import Path

SEED = 20261128
SIZE = 10
HERE = Path(__file__).resolve().parent


def main():
    rng = random.Random(SEED + 1)
    pilot = set((HERE / "pilot.ids").read_text().split())
    m1 = json.load(open(HERE / "mutants_1.json"))
    m2 = json.load(open(HERE / "mutants_2.json"))
    stages = {"thu": lambda i: i in pilot and i in m1, "chinh": lambda i: i not in pilot and i in m1,
              "m2": lambda i: i in m2}
    order = []
    for stage, keep in stages.items():
        for proj in ("python-docx", "algorand-sdk"):
            rows = {json.loads(l)["instance_id"]: l for l in open(HERE / f"tasks/{proj}.tasks.jsonl")}
            ids = sorted(i for i in rows if keep(i))
            rng.shuffle(ids)
            d = HERE / "lo" / stage
            d.mkdir(parents=True, exist_ok=True)
            for k in range(0, len(ids), SIZE):
                b = f"{proj}-b{k // SIZE + 1:02d}"
                (d / f"{b}.tasks.jsonl").write_text("".join(rows[i] for i in ids[k:k + SIZE]))
                arms = ["E2o", "E2p"]
                rng.shuffle(arms)
                order.append((stage, proj, b, *arms))
    (HERE / "lo/ORDER").write_text("".join("\t".join(r) + "\n" for r in order))
    for stage in stages:
        n = sum(len((HERE / "lo" / stage / f"{b}.tasks.jsonl").read_text().splitlines())
                for s, _, b, _, _ in order if s == stage)
        print(f"{stage}: {sum(s == stage for s, *_ in order)} lô, {n} instance, {2 * n} phiên")


if __name__ == "__main__":
    main()
