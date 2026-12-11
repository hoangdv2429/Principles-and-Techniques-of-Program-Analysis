"""Receipt cổng 2 (sandbox trên code đúng) cho một lô BG-09, từ exec.jsonl của harness.

  python3 -B work/WS1-hoang/bg09-may-chinh/g2_receipt.py <request.json> <run_dir> <log_dir> <out.json>

<run_dir>: ~/.req2test/runs/<run-id>/<project>/th ; <log_dir>: thư mục chứa start.txt, end.txt, seconds.txt, rc.txt, evaluate.log.
Không chấm lại, không sửa kết quả: chỉ đọc exec.jsonl và ghi lại theo các trường Việt yêu cầu trong request.
"""
import hashlib, json, sys
from pathlib import Path

req_path, run_dir, log_dir, out = map(Path, sys.argv[1:5])
REPO = Path(__file__).resolve().parents[3]
req = json.loads(req_path.read_text())
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
rd = lambda name: (log_dir / name).read_text().strip()

rows = {}
for line in (run_dir / "exec.jsonl").read_text().splitlines():
    if line.strip():
        r = json.loads(line)
        rows[r["item_id"]] = r


def failing_steps(r):
    return [{"text": s.get("text"), "result": s.get("result"), "error": (s.get("error") or "")[-1500:]}
            for s in r.get("per_step") or [] if s.get("result") != "passed"]


def kind(r):
    if r is None:
        return "missing"
    if r.get("substrate_violation") or r.get("timeout_cleanup") or r.get("index_errors"):
        return "infrastructure"
    o = r.get("outcome")
    if o == "passed":
        return "pass"
    if o in ("timeout", "infra", "infrastructure", "error_infra"):
        return "infrastructure" if o != "timeout" else "timeout_undetermined"
    return "test_failure"


inst = []
for iid in req["instances"]:
    r = rows.get(iid)
    inst.append({
        "instance_id": iid,
        "outcome": None if r is None else r.get("outcome"),
        "outcomes_all_runs": None if r is None else r.get("outcomes_all_runs"),
        "classification": kind(r),
        "execution_seconds": None if r is None else r.get("execution_seconds"),
        "exit_codes": None if r is None else r.get("exit_codes"),
        "written_files": None if r is None else r.get("written_files"),
        "rejected_files": None if r is None else r.get("rejected_files"),
        "failing_steps": [] if r is None else failing_steps(r),
        "stdout_tail": None if r is None else (r.get("stdout_tail") or "")[-3000:],
    })

receipt = {
    "schema": "bg09-machine-receipt-g2/1",
    "request": {"path": str(req_path), "sha256": sha(req_path)},
    "run_id": req["run_id"], "project": req["project"], "batch": req["batch"], "arm": req["arm"],
    "command": [".venv/bin/req2test", "evaluate", "--predictions", req["predictions"]["path"],
                "--project", req["project"], "--instances", req["ids"]["path"],
                "--run-id", req["run_id"], "--metrics", "exec"],
    "inputs_sha256_checked": {k: {"expected": req[k]["sha256"], "actual": sha(REPO / req[k]["path"])}
                              for k in ("predictions", "ids", "sample", "pools", "pool_sources",
                                        "static_input", "static_output")},
    "start_utc": rd("start.txt"), "end_utc": rd("end.txt"),
    "seconds": float(rd("seconds.txt")), "rc": int(rd("rc.txt")),
    "harness_commit": next((r.get("harness_commit") for r in rows.values()), None),
    "summary": {k: sum(i["classification"] == k for i in inst)
                for k in ("pass", "test_failure", "infrastructure", "timeout_undetermined", "missing")},
    "instances": inst,
    "note": "Chỉ cổng 2 (sandbox, --metrics exec). Không chấm mutation; không gửi feedback cho nhánh control.",
}
out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(receipt["summary"]), receipt["rc"], receipt["seconds"])
for i in inst:
    print(i["classification"], i["outcome"], i["instance_id"])
