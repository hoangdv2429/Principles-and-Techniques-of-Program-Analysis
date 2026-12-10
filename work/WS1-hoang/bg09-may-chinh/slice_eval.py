"""BG-09 máy chính: chấm cổng 4 trên đúng tập mutant mẫu S_i (không chạy toàn bộ G_i).

Chạy `req2test evaluate --metrics all` như bình thường, nhưng trong tiến trình này
thu hẹp G_i của mỗi instance về G_i ∩ S_i (S_i = mẫu đã khoá, ví dụ
work/WS6-viet/xac_nhan/mutant_sample.json). Không sửa harness, kit hay pool:
chỉ thay hai hàm đọc G_i trong bộ nhớ (`mutate.kill_sets`, `score.reference`).

Đầu ra:
- run dir của harness như mọi lượt (`~/.req2test/runs/<run-id>/...`), với
  KC trong `instances.jsonl` mang nghĩa "diệt hết S_i" (KHÔNG phải KC chính thức);
- `--receipt`: JSON ghi hash đầu vào, lệnh, thời gian, và verdict từng cặp
  (instance, mutant): kill / survived / dropped / missing; `warning` = có mutant
  sống; `status` = complete / incomplete / not_passed.

Dùng:
  .venv/bin/python -I work/WS1-hoang/bg09-may-chinh/slice_eval.py \
      --predictions P.jsonl --project python-docx --instances ids.txt \
      --sample mutant_sample.json --run-id BG09-... --receipt receipt.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "Req2Test-Bench"))

from req2test import cli, mutate, score as S  # noqa: E402
from req2test.kits import load_kit  # noqa: E402
from req2test.layout import run_root  # noqa: E402


def sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_sample(path: Path) -> dict:
    """{instance_id: [mutant_id,...]} từ JSON {"rows":[...]} hoặc JSONL."""
    text = Path(path).read_text(encoding="utf-8")
    try:
        doc = json.loads(text)
        rows = doc["rows"] if isinstance(doc, dict) else doc
    except json.JSONDecodeError:
        rows = [json.loads(line) for line in text.splitlines() if line.strip()]
    out = {}
    for r in rows:
        mids = r["mutant_ids"]
        if r["instance_id"] in out or len(mids) != len(set(mids)) or not mids:
            raise SystemExit(f"mẫu lỗi ở {r['instance_id']}")
        out[r["instance_id"]] = list(mids)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--predictions", required=True, type=Path)
    ap.add_argument("--project", required=True)
    ap.add_argument("--instances", required=True, type=Path)
    ap.add_argument("--sample", required=True, type=Path)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--receipt", required=True, type=Path)
    ap.add_argument("--workers", type=int, default=None)
    a = ap.parse_args()

    ids = [l.strip() for l in a.instances.read_text().splitlines() if l.strip()]
    sample = read_sample(a.sample)
    kit = load_kit(a.project)
    ref = S.reference(kit)

    # Kiểm mẫu trước khi chạy: mỗi instance có mẫu, mẫu nằm trong G_i.
    restrict = {}
    for iid in ids:
        if iid not in sample:
            raise SystemExit(f"{iid}: không có trong mẫu")
        g = ref.gold_set(iid)
        outside = [m for m in sample[iid] if m not in g]
        if outside:
            raise SystemExit(f"{iid}: {len(outside)} mutant mẫu không thuộc G_i, vd {outside[:2]}")
        restrict[iid] = frozenset(sample[iid])

    # Thu hẹp G_i trong tiến trình này.
    orig_kill_sets, orig_reference = mutate.kill_sets, S.reference

    def kill_sets(kit_, ids_=None):
        full = orig_kill_sets(kit_, ids_)
        return {i: sorted(set(m) & restrict[i]) for i, m in full.items() if i in restrict}

    restricted_ref = S.Reference(
        ref.project, ref.rules,
        {i: frozenset(ref.gold_set(i) & restrict[i]) for i in restrict},
        ref.n_pool_pairs, ref.n_reference_excluded, ref.nondeterministic)

    mutate.kill_sets = kill_sets
    S.reference = lambda kit_: restricted_ref if kit_.project == a.project else orig_reference(kit_)

    argv = ["evaluate", "--predictions", str(a.predictions), "--project", a.project,
            "--instances", str(a.instances), "--run-id", a.run_id, "--metrics", "all"]
    if a.workers:
        argv += ["--workers", str(a.workers)]
    t0 = time.time()
    rc = cli.main(argv)
    secs = round(time.time() - t0, 1)

    rdir = run_root(a.run_id) / a.project / "th"
    rows = {}
    for f in sorted((rdir / "mutation").glob("w*.jsonl")):
        for line in f.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                rows[(r["instance_id"], r["mutant_id"])] = r
    # exec.jsonl dùng khoá item_id; đọc bằng hàm của harness.
    execs = ({i: r.get("outcome") for i, r in mutate._read_exec(rdir).items()}
             if (rdir / "exec.jsonl").exists() else {})

    per = []
    for iid in ids:
        if execs.get(iid) != "passed":
            per.append({"instance_id": iid, "exec_outcome": execs.get(iid),
                        "status": "not_passed", "warning": None, "pairs": []})
            continue
        pairs = []
        for m in sample[iid]:
            r = rows.get((iid, m))
            v = "missing" if r is None else S.classify(r, ref.rules)
            pairs.append({"mutant_id": m, "verdict": v,
                          "outcome": None if r is None else r.get("outcome")})
        vs = [p["verdict"] for p in pairs]
        incomplete = any(v in ("missing", "dropped") for v in vs)
        per.append({"instance_id": iid, "exec_outcome": "passed",
                    "status": "incomplete" if incomplete else "complete",
                    # có mutant sống → cảnh báo; không sống nhưng thiếu kết quả → chưa xác định
                    "warning": True if "survived" in vs else (None if incomplete else False),
                    "killed": vs.count("kill"), "survived": vs.count("survived"),
                    "dropped": vs.count("dropped"), "missing": vs.count("missing"),
                    "pairs": pairs})

    receipt = {
        "schema": "bg09-slice-receipt/1",
        "run_id": a.run_id, "project": a.project, "rc": rc, "seconds": secs,
        "command": "slice_eval.py " + " ".join(sys.argv[1:]),
        "harness_argv": argv,
        "sha256": {"predictions": sha256(a.predictions), "instances": sha256(a.instances),
                   "sample": sha256(a.sample), "slice_eval.py": sha256(Path(__file__))},
        "note": "KC trong instances.jsonl của run này là 'diệt hết S_i', không phải KC chính thức.",
        "instances": per,
    }
    a.receipt.parent.mkdir(parents=True, exist_ok=True)
    a.receipt.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: receipt[k] for k in ("run_id", "rc", "seconds")}, ensure_ascii=False))
    for p in per:
        print(p["instance_id"], p["status"], "warning=", p["warning"],
              {k: p.get(k) for k in ("killed", "survived", "dropped", "missing")})
    return rc


if __name__ == "__main__":
    sys.exit(main())
