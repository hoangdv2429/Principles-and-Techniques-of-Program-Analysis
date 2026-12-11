#!/usr/bin/env python3
"""Trích vị trí và diff của mutant sống trong S_i từ receipt cổng 4.

Dùng: g4_survivors.py <receipt_g4.json> <run_dir_th> <out.json>
  run_dir_th: ~/.req2test/runs/<run-id>/<project>/th (có cache/manifest.json của harness)

Chỉ xuất mutant có verdict "survived" trong receipt, tức chỉ trong S_i đã khoá.
Không chấm lại, không đọc mutant ngoài mẫu. Diff lấy nguyên trường original/mutated
của manifest harness (đoạn mã bị thay ở đúng dòng/cột).
"""
import hashlib
import json
import sys
from pathlib import Path


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(receipt_path, th_dir, out_path):
    receipt = json.loads(Path(receipt_path).read_text())
    manifest_path = Path(th_dir) / "cache" / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    mutants = manifest["mutants"]
    if isinstance(mutants, list):
        mutants = {m["id"]: m for m in mutants}

    out = {
        "schema": "bg09-g4-survivors/1",
        "run_id": receipt["run_id"],
        "receipt_sha256": sha256(receipt_path),
        "manifest_digest": manifest.get("digest"),
        "note": "Chỉ mutant sống trong S_i (10 mutant đã khoá). Không có mutant ngoài mẫu.",
        "instances": [],
    }
    for inst in receipt["instances"]:
        surv = []
        for pair in inst["pairs"]:
            if pair["verdict"] != "survived":
                continue
            m = mutants[pair["mutant_id"]]
            surv.append({
                "mutant_id": pair["mutant_id"],
                "file": m["file"],
                "start": [m["start_line"], m["start_col"]],
                "end": [m["end_line"], m["end_col"]],
                "operator": m["operator"],
                "diff": f"--- a/{m['file']}:{m['start_line']}\n+++ b/{m['file']}:{m['start_line']}\n"
                        f"-{m['original']}\n+{m['mutated']}\n",
            })
        out["instances"].append({
            "instance_id": inst["instance_id"],
            "warning": inst["warning"],
            "survived": len(surv),
            "survivors": surv,
        })
    Path(out_path).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    for i in out["instances"]:
        print(i["instance_id"], "survived", i["survived"])


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
