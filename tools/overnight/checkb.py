"""Kiểm tra nhánh B trước khi gọi model: chạy test ground-truth (gt_tests) của từng instance
trong runtime pack + sandbox bubblewrap như preflight, trên 3 view:
  TH   (benchmark, thân hàm bị che)   -> kỳ vọng KHÔNG đạt
  B    (TH + khôi phục file từ base)  -> phải đạt
  BASE (base.tar.zst nguyên vẹn)      -> mã gốc, phải đạt
B đạt khi exit 0 và kết quả trùng BASE.  python3 checkb.py IDS.txt WORKROOT OUT.json"""
import json, os, shutil, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import viewb
from req2test import views, packs, predictions

ids_file, root, out_json = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
ids = [l.strip() for l in open(ids_file) if l.strip()]
project = ids[0].split("/")[0]
gt = predictions.from_gt(project, ids)
results = []
for n, iid in enumerate(ids):
    feat, line = iid.split("/", 1)[1].rsplit(":", 1)
    for kind in ("TH", "B", "BASE"):
        ws = root / kind / f"{n:04d}"
        shutil.rmtree(ws, ignore_errors=True)
        shutil.rmtree(f"{ws}.rt", ignore_errors=True)
        repo = ws / "repo"
        rec = {"instance_id": iid, "view": kind}
        t0 = time.time()
        try:
            if kind == "BASE":
                repo.mkdir(parents=True)
                views.extract_archive(views._project_dir(project, None) / "base.tar.zst", repo)
            else:
                views.materialize(project, "th", iid, repo)
                if kind == "B":
                    restored, not_in_base = viewb.restore_from_base(project, iid, repo)
                    rec["restored_files"], rec["overlay_files_not_in_base"] = restored, not_in_base
            setup = packs.setup_attempt(project, iid, ws)
            for f in gt[iid].files if hasattr(gt[iid], "files") else gt[iid]["files"]:
                p, c = (f["path"], f["content"]) if isinstance(f, dict) else (f.path, f.content)
                dst = repo / p
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_text(c)
            cmd = f"cd repo && behave --no-capture -f plain {feat}:{line}"
            argv = packs._preflight_argv(setup, cmd)
            r = subprocess.run(argv, capture_output=True, text=True, timeout=900)
            rec.update(exit=r.returncode, tail=(r.stdout + r.stderr)[-1500:],
                       passed_line=[l for l in (r.stdout + r.stderr).splitlines()
                                    if "scenario" in l and ("passed" in l or "failed" in l)][-1:])
        except Exception as e:
            rec.update(exit=None, error=repr(e))
        rec["seconds"] = round(time.time() - t0, 1)
        results.append(rec)
        print(json.dumps({k: v for k, v in rec.items() if k != "tail"}, ensure_ascii=False), flush=True)

summary = []
for iid in ids:
    by = {r["view"]: r for r in results if r["instance_id"] == iid}
    ok = by["B"].get("exit") == 0 and by["BASE"].get("exit") == 0
    summary.append({"instance_id": iid, "TH_exit": by["TH"].get("exit"),
                    "B_exit": by["B"].get("exit"), "BASE_exit": by["BASE"].get("exit"), "B_ok": ok})
all_ok = all(s["B_ok"] for s in summary)
out_json.write_text(json.dumps({"all_ok": all_ok, "summary": summary, "results": results},
                               indent=1, ensure_ascii=False))
print(json.dumps({"all_ok": all_ok, "summary": summary}, ensure_ascii=False, indent=1))
sys.exit(0 if all_ok else 1)
