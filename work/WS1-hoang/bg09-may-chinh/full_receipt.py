#!/usr/bin/env python3
"""Receipt chấm full pool (KC chính thức) cho một nhánh của một lô BG-09.

  python3 -B work/WS1-hoang/bg09-may-chinh/full_receipt.py <request.json> <run_dir_th> <log_dir> <out_dir>

<run_dir_th>: ~/.req2test/runs/<run-id>/<project>/th ; <log_dir>: thư mục có start/end/seconds/rc/evaluate.log.
Chạy với thư mục hiện tại là gốc repo (hoặc worktree) chứa các đường dẫn trong request.

Ghi vào <out_dir>:
  receipt_full.json   lệnh, rc, thời gian, hash đầu vào kiểm lại, tóm tắt từng instance, chi phí máy
                      của các lượt cổng (G2/G4) cùng lô và nhánh, tách khỏi lượt full.
  instances.jsonl     bản chép nguyên của harness.
  exec.jsonl          bản chép nguyên của harness.
  mutation.jsonl      outcome từng cặp (instance, mutant) gộp từ mutation/w*.jsonl, sắp theo ID.
  mutation.baseline.jsonl, summary.json  bản chép nguyên.
Không chấm lại, không tính chỉ số chính (ngoài mẫu S_i): việc đó của Việt và Duy.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

req_path, th, log_dir, out = map(Path, sys.argv[1:5])
out.mkdir(parents=True, exist_ok=True)
req = json.loads(req_path.read_text())
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
rd = lambda name: (log_dir / name).read_text().strip()

for name in ("instances.jsonl", "exec.jsonl", "mutation.baseline.jsonl"):
    if (th / name).exists():
        shutil.copyfile(th / name, out / name)
summary_src = th.parent.parent / "summary.json"
if summary_src.exists():
    shutil.copyfile(summary_src, out / "summary.json")

pairs = []
for f in sorted((th / "mutation").glob("w*.jsonl")):
    for line in f.read_text().splitlines():
        if line.strip():
            pairs.append(json.loads(line))
pairs.sort(key=lambda r: (r["instance_id"], r["mutant_id"]))
(out / "mutation.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in pairs))

sample = json.loads(Path(req["sample"]["path"]).read_text())
rows = sample["rows"] if isinstance(sample, dict) and "rows" in sample else sample
s_i = {}
for r in rows:
    s_i[r["instance_id"]] = set(r.get("mutant_ids") or r.get("sample") or r.get("mutants") or [])

inst = {}
for line in (th / "instances.jsonl").read_text().splitlines():
    if line.strip():
        r = json.loads(line)
        inst[r["instance_id"]] = r

per = []
for iid in req["instances"]:
    ps = [p for p in pairs if p["instance_id"] == iid]
    cnt = {}
    for p in ps:
        cnt[p["outcome"]] = cnt.get(p["outcome"], 0) + 1
    r = inst.get(iid, {})
    per.append({
        "instance_id": iid,
        "outcome": r.get("outcome"),
        "passed": r.get("passed"),
        "kill_complete_full_pool": r.get("kill_complete"),
        "mutation_pairs": len(ps),
        "mutation_outcomes": cnt,
        "pairs_in_S_i": sum(p["mutant_id"] in s_i.get(iid, set()) for p in ps),
        "S_i_size": len(s_i.get(iid, set())),
    })

# Chi phí máy các lượt cổng cùng lô, cùng nhánh (đọc seconds.txt các run đã có ở máy chính).
runs_root = Path(__file__).resolve().parent / "runs"
batch, arm = req["batch"], req["arm"]
gate_runs = []
for d in sorted(runs_root.glob(f"BG09-{batch}-{arm}-*")):
    if d.name == req["run_id"] or not (d / "seconds.txt").exists():
        continue
    gate_runs.append({"run_id": d.name, "seconds": float((d / "seconds.txt").read_text())})

receipt = {
    "schema": "bg09-full-receipt/1",
    "request": {"path": str(req_path), "sha256": sha(req_path)},
    "run_id": req["run_id"],
    "batch": batch,
    "arm": arm,
    "project": req["project"],
    "command": req["command"],
    "start_utc": rd("start.txt"),
    "end_utc": rd("end.txt"),
    "seconds": float(rd("seconds.txt")),
    "rc": int(rd("rc.txt")),
    "inputs_sha256_checked": {k: {"expected": v["sha256"], "actual": sha(v["path"])}
                              for k, v in req.items() if isinstance(v, dict) and "sha256" in v and "path" in v},
    "runtime_sha256": {"predictions.norm.jsonl": sha(th / "predictions.norm.jsonl")
                       if (th / "predictions.norm.jsonl").exists() else None,
                       "full_receipt.py": sha(__file__)},
    "instances": per,
    "mutation_pairs_total": len(pairs),
    "cost_machine_seconds": {"gates_runs": gate_runs,
                             "gates_total": round(sum(g["seconds"] for g in gate_runs), 2),
                             "full": float(rd("seconds.txt"))},
    "note": "KC trong instances.jsonl là trên toàn bộ G_i. Chỉ số chính của giao thức dùng G_i trừ S_i; "
            "mutation.jsonl có outcome từng cặp để tính. Máy chính không tính chỉ số chính.",
}
(out / "receipt_full.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"rc": receipt["rc"], "seconds": receipt["seconds"], "pairs": len(pairs),
                  "hash_ok": all(v["expected"] == v["actual"] for v in receipt["inputs_sha256_checked"].values())}))
for p in per:
    print(p["instance_id"], p["outcome"], p["kill_complete_full_pool"], p["mutation_pairs"], p["mutation_outcomes"], f"S_i {p['pairs_in_S_i']}/{p['S_i_size']}")
