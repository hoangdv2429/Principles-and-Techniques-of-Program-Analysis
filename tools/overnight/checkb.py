"""Kiểm tra nhánh B trước khi gọi model: chạy test ground-truth (gt_tests) của từng instance
trong runtime pack + sandbox bubblewrap như preflight, trên 3 view:
  TH   (benchmark, thân hàm bị che)   -> kỳ vọng KHÔNG đạt
  B    (TH + khôi phục file từ base)  -> phải đạt
  BASE (base.tar.zst nguyên vẹn)      -> mã gốc, phải đạt
B đạt khi exit 0 và kết quả trùng BASE.  python3 checkb.py IDS.txt WORKROOT OUT.json [TASKS.jsonl]"""
import json, os, shutil, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import viewb
from req2test import views, packs, predictions

def test_cmd(project, repo, feat, line, gt_paths=()):
    """Lệnh chạy đúng một scenario của gt_tests trong runtime pack (như agent tự chạy)."""
    if project == "python-docx":
        return f"cd repo && behave --no-capture -f plain {feat}:{line}"
    if project == "algorand-sdk":
        # Feature của instance được ghép từ requirement (số dòng không khớp file trong base):
        # dựng lại Feature + Background + scenario từ task rồi chạy đúng file đó.
        req = TASKS[f"{project}/{feat}:{line}"]["requirement"]
        f, sc = req["feature"], req["scenario"]
        tags = " ".join(sc.get("tags") or [])
        text = f"Feature: {f.get('title') or 'check'}\n\n{f.get('background') or ''}\n\n  {tags}\n{sc['gherkin']}\n"
        rel = "src/test/resources/r2tcheck/check.feature"
        # glue = đúng các package chứa step của gt_tests (+ shared). Quét thêm package khác gây
        # DuplicateStepDefinitionException vì mã gốc còn integration/Stepdefs.java.
        pk = sorted({".".join(p.split("src/test/java/", 1)[1].split("/")[:-1])
                     for p in gt_paths if p.startswith("src/test/java/") and p.endswith(".java")})
        # Như runner mặc định: package unit (+ shared); integration chỉ nằm trên classpath làm lớp hỗ trợ.
        # Chỉ khi gt_tests không có file nào trong unit (vd. offline.feature) mới glue đúng package của gt.
        if "com.algorand.algosdk.unit" in pk:
            pk = ["com.algorand.algosdk.unit"]
        glue = ",".join([x for x in pk if x != "com.algorand.algosdk.cucumber.shared"]
                        + ["com.algorand.algosdk.cucumber.shared"])
        # runner mặc định lọc tag @disabled.by.default; lọc theo dòng (feature:dòng) mới chạy được scenario
        sline = next(i for i, l in enumerate(text.splitlines(), 1)
                     if l.strip().startswith(("Scenario", "Example:")))
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text(text)
        return (f"cd repo && mvn -o -q -B test -Dtest=com.algorand.algosdk.unit.RunCucumberUnitTest "
                f"-Dsurefire.failIfNoSpecifiedTests=false -Dcucumber.filter.tags= "
                f"-Dcucumber.glue={glue} "
                f"-Dcucumber.features={rel}:{sline} > ../mvn.out 2>&1; rc=$?; tail -60 ../mvn.out; exit $rc")
    raise SystemExit(f"checkb: chưa hỗ trợ {project}")


ids_file, root, out_json = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
# tùy chọn: TASKS.jsonl (bắt buộc với algorand-sdk)
TASKS = {json.loads(l)["instance_id"]: json.loads(l) for l in open(sys.argv[4])} if len(sys.argv) > 4 else {}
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
            gt_paths = []
            for f in gt[iid].files if hasattr(gt[iid], "files") else gt[iid]["files"]:
                p, c = (f["path"], f["content"]) if isinstance(f, dict) else (f.path, f.content)
                gt_paths.append(p)
                dst = repo / p
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_text(c)
            cmd = test_cmd(project, repo, feat, line, gt_paths)
            argv = packs._preflight_argv(setup, cmd)
            r = subprocess.run(argv, capture_output=True, text=True, timeout=900)
            rec.update(exit=r.returncode, tail=(r.stdout + r.stderr)[-1500:],
                       passed_line=[l for l in (r.stdout + r.stderr).splitlines()
                                    if "scenario" in l and ("passed" in l or "failed" in l)][-1:])
        except Exception as e:
            rec.update(exit=None, error=repr(e))
        if (ws / "repo/target/surefire-reports").is_dir():  # số scenario thật sự chạy (algorand)
            import re as _re
            xs = " ".join(p.read_text(errors="replace")[:600] for p in (ws / "repo/target/surefire-reports").glob("*.xml"))
            m = _re.search(r'tests="(\d+)"', xs)
            rec["tests_run"] = int(m.group(1)) if m else 0
        rec["seconds"] = round(time.time() - t0, 1)
        if os.environ.get("CHECKB_KEEP") != "1":
            shutil.rmtree(ws, ignore_errors=True); shutil.rmtree(f"{ws}.rt", ignore_errors=True)
        results.append(rec)
        print(json.dumps({k: v for k, v in rec.items() if k != "tail"}, ensure_ascii=False), flush=True)

summary = []
for iid in ids:
    by = {r["view"]: r for r in results if r["instance_id"] == iid}
    ok = by["B"].get("exit") == 0 and by["BASE"].get("exit") == 0 \
        and all(by[v].get("tests_run", 1) > 0 for v in ("B", "BASE"))
    summary.append({"instance_id": iid, "TH_exit": by["TH"].get("exit"),
                    "B_exit": by["B"].get("exit"), "BASE_exit": by["BASE"].get("exit"),
                    "tests_run": [by[v].get("tests_run") for v in ("TH", "B", "BASE")], "B_ok": ok})
all_ok = all(s["B_ok"] for s in summary)
out_json.write_text(json.dumps({"all_ok": all_ok, "summary": summary, "results": results},
                               indent=1, ensure_ascii=False))
print(json.dumps({"all_ok": all_ok, "summary": summary}, ensure_ascii=False, indent=1))
sys.exit(0 if all_ok else 1)
