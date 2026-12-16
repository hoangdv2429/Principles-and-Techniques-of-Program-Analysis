#!/usr/bin/env python3
"""Recompute RQ2 using approved upstream analysis, without modifying other WS files."""
import importlib.util
import json
import subprocess
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
def load(path):
    spec = importlib.util.spec_from_file_location("approved_stats", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def main():
    d = load(ROOT / "work/WS7-duy/dong_gop_so.py")
    print(json.dumps({"E1":d.c1(),"y1_mo_rong":d.c3()},ensure_ascii=False,indent=2))
    cmd = [sys.executable,"-B",str(ROOT/"work/WS2-hien/e2_analysis.py"),"run",
           "--treat","results/E2","--treat-prefix","E2-","--ctrl","results/E2ctrl",
           "--ctrl-prefix","E2ctrl-","--labels","work/WS2-hien/e2_labels_final.csv"]
    subprocess.run(cmd,cwd=ROOT,check=True)
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        dst=t/"work/WS1-hoang/y-kien-1-2"
        shutil.copytree(ROOT/"work/WS1-hoang/y-kien-1-2",dst)
        shutil.copy2(ROOT/"AGENTS.md",t/"AGENTS.md")
        (t/"results").symlink_to(ROOT/"results",target_is_directory=True)
        subprocess.run([sys.executable,"-B",str(dst/"tinh_y_kien_2.py")],cwd=dst,check=True)

if __name__=="__main__":
    main()
