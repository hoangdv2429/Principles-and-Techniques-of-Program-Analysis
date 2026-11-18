"""Tạo bản nháp REPORT.md tự động từ kết quả đêm (chạy cuối overnight.sh).
python3 report.py OVERNIGHT_DIR"""
import csv, json, os, statistics, sys, time
from collections import Counter
from pathlib import Path

O = Path(sys.argv[1])
RUNS = Path.home() / ".req2test/runs"
LADDER = ["generation_failure", "compilation_failure", "binding_failure", "execution_failure",
          "assertion_failure", "pass", "infrastructure_excluded"]
SHORT = {"generation_failure": "gen", "compilation_failure": "comp", "binding_failure": "bind",
         "execution_failure": "exec", "assertion_failure": "assert", "pass": "pass",
         "infrastructure_excluded": "infra"}


def rows(run, project):
    p = RUNS / run / project / "th/instances.jsonl"
    return [json.loads(l) for l in open(p)] if p.exists() else []


def pct(xs):
    return f"{100*sum(xs)/len(xs):.1f}" if xs else "–"


def mean(xs):
    xs = [x for x in xs if x is not None]
    return f"{100*statistics.mean(xs):.1f}" if xs else "–"


def metrics(rs):
    passed = [r for r in rs if r.get("passed")]
    lad = Counter(r["outcome"] for r in rs)
    return {"n": len(rs), "pass": pct([bool(r.get("passed")) for r in rs]),
            "kc": pct([bool(r.get("kill_complete")) for r in rs]),
            "recall": mean([r.get("recall") for r in passed]),
            "cov": mean([r.get("coverage_j") for r in passed]),
            "f1": mean([r.get("api_f1") for r in passed]),
            "ladder": " / ".join(f"{SHORT[k]} {lad.get(k,0)}" for k in LADDER if k != "infrastructure_excluded" or lad.get(k))}


def status(label):
    p = O / f"{label}.gen_status.json"
    return json.loads(p.read_text()) if p.exists() else None


L = []
w = L.append
w(f"# Báo cáo chạy đêm 18/11 — PILOT, không dùng cho kết quả chính\n")
w(f"_Bản tự sinh lúc {time.strftime('%Y-%m-%d %H:%M')} bởi tools/overnight/report.py._\n")
w("## Trạng thái các bước\n")
for line in (O / "steps.tsv").read_text().splitlines() if (O / "steps.tsv").exists() else []:
    w(f"- {line}")
w("")
w("## Nhánh A (view TH chuẩn) — Codex 0.161.0 + gpt-6.1-sol, reasoning high, ChatGPT Plus\n")
w("| Project | n | Pass@1 | KillComplete@1 | Mutation recall* | Coverage J* | API F1* | Thang kết quả |")
w("|---|---|---|---|---|---|---|---|")
for run, proj, lab in (("overnight-A-pydocx-20", "python-docx", "A-python-docx-20"),
                       ("overnight-A-algo-5", "algorand-sdk", "A-algorand-sdk-5")):
    rs = rows(run, proj)
    st = status(lab)
    if rs:
        m = metrics(rs)
        w(f"| {proj} | {m['n']} | {m['pass']} | {m['kc']} | {m['recall']} | {m['cov']} | {m['f1']} | {m['ladder']} |")
    else:
        w(f"| {proj} | – | chưa có | | | | | |")
    if st and st.get("missing"):
        w(f"\n> {proj}: {len(st['missing'])} instance không sinh được (ngoài bảng): {st.get('stopped_reason')}\n")
w("\n*trung bình trên các instance đạt (Pass). Mẫu nhỏ, chỉ để kiểm tra hệ thống.\n")

chk = O / "checkB.json"
w("## Nhánh B (view không che) — python-docx, 5 instance\n")
if chk.exists():
    c = json.loads(chk.read_text())
    w(f"Kiểm tra gt_tests trên view B: {'ĐẠT' if c['all_ok'] else 'KHÔNG ĐẠT'} "
      f"(TH exit / B exit / mã gốc exit theo instance: "
      + "; ".join(f"{s['instance_id'].split('/')[-1]} {s['TH_exit']}/{s['B_exit']}/{s['BASE_exit']}" for s in c["summary"]) + ")\n")
a = {r["instance_id"]: r for r in rows("overnight-A-pydocx-20", "python-docx")}
b = {r["instance_id"]: r for r in rows("overnight-B-pydocx-5", "python-docx")}
if b:
    w("| Instance | A: outcome / KC / recall | B: outcome / KC / recall |")
    w("|---|---|---|")
    for iid in b:
        ra, rb = a.get(iid, {}), b[iid]
        f = lambda r: f"{r.get('outcome','–')} / {r.get('kill_complete','–')} / {r.get('recall','–') if r.get('recall') is None else round(r['recall'],3)}"
        w(f"| {iid.split('/')[-1]} | {f(ra)} | {f(rb)} |")
    ma = metrics([a[i] for i in b if i in a]); mb = metrics(list(b.values()))
    w(f"\nTổng 5 instance: A Pass {ma['pass']} KC {ma['kc']} | B Pass {mb['pass']} KC {mb['kc']}. **n=5: chỉ kiểm tra hệ thống, không suy luận.**\n")
else:
    w("Chưa có kết quả nhánh B.\n")

w("## Thời gian thực\n")
if (O / "timings.tsv").exists():
    w("| Bước | Thời gian | rc |\n|---|---|---|")
    for r in csv.reader(open(O / "timings.tsv"), delimiter="\t"):
        w(f"| {r[0]} | {r[1]} | {r[2]} |")
w("")
w("## Hạn mức ChatGPT Plus\n")
q = O / "quota.tsv"
if q.exists():
    qs = list(csv.DictReader(open(q), delimiter="\t"))
    gen = [r for r in qs if r["instance_id"]]
    models = Counter((r["model"], r["effort"]) for r in gen)
    w(f"- Phiên Codex sinh test: {len(gen)}; model/effort thật: {dict(models)}")
    toks = [int(r["total_tokens"]) for r in gen if r["total_tokens"] not in ("", "None")]
    calls = [int(r["calls_est"]) for r in gen if r["calls_est"] not in ("", "None")]
    if toks:
        w(f"- Token mỗi lượt: trung vị {int(statistics.median(toks)):,}, max {max(toks):,}; lượt gọi LLM ước tính: trung vị {statistics.median(calls)}, max {max(calls)} (giao thức leaderboard: ≤200)")
    def f(x):
        try: return float(x)
        except: return None
    p5 = [f(r["primary_5h_used_pct"]) for r in qs]; wk = [f(r["secondary_week_used_pct"]) for r in qs]
    p5 = [x for x in p5 if x is not None]; wk = [x for x in wk if x is not None]
    if p5:
        w(f"- Khung 5 giờ: % đã dùng quan sát từ {min(p5)} đến {max(p5)}; khung tuần: từ {min(wk)} đến {max(wk)} (xem quota.tsv để tính theo từng lượt)")
ev = O / "quota_events.tsv"
w(f"- Sự kiện chạm hạn mức: {max(0, len(ev.read_text().splitlines())-1) if ev.exists() else 0} (quota_events.tsv)\n")
w("## Ước lượng và việc cần anh quyết\n_(Claude bổ sung khi tổng hợp.)_\n")
(O / "REPORT.md").write_text("\n".join(L))
print("wrote", O / "REPORT.md")
