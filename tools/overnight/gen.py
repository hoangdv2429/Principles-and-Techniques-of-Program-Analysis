"""Vòng sinh test có xử lý hạn mức ChatGPT Plus.
python3 gen.py --branch A|B --tasks T.jsonl --out DIR --workers K --label NAME --logdir LOGDIR

- Chạy drive.py (run_agent) cho đến khi mọi instance có prediction.
- Instance thiếu prediction hoặc có log chứa lỗi hạn mức -> ghi quota_events.tsv, prediction
  (nếu có) chuyển sang quarantine.jsonl, KHÔNG để thành generation failure; chờ đến giờ reset
  (lấy từ rate_limits của phiên Codex mới nhất) rồi chạy lại. Tối đa chờ 2 lần reset.
- Lỗi không phải hạn mức: chạy lại 1 lần; còn thiếu thì dừng và ghi lý do.
- Sau mỗi lượt: ghi quota.tsv (mỗi phiên Codex: model, effort, % khung 5h, % tuần, token, số lượt gọi)."""
import argparse, glob, json, os, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODEX_HOME = Path(os.environ.get("CODEX_HOME", Path.home() / "work/codex-home"))
CX = str(Path.home() / "work/tools/codex/lib/node_modules/@openai/codex/node_modules/@openai/"
         "codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex")
MODEL, EFFORT = "gpt-6.1-sol", "high"
CODEX_ARGS = [CX, "exec", "--ignore-user-config", "--ignore-rules", "--model", MODEL,
              "-c", f"model_reasoning_effort={EFFORT}", "-c", "web_search=disabled",
              "-c", "features.multi_agent=false", "-c", "features.apps=false",
              "-c", "features.memories=false", "-c", "features.hooks=false",
              "--dangerously-bypass-approvals-and-sandbox", "--skip-git-repo-check", "-"]
QUOTA_RE = re.compile(r"usage_limit_reached|usage limit|hit your usage|quota_exceeded|"
                      r"rate_limit_reached_type\":\"[a-z]|429 Too Many Requests|"
                      r"credits_depleted|usage_not_included", re.I)
MAX_RESETS, MAX_NONQUOTA_RETRIES = 2, 1


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def tsv(path, row, header):
    new = not Path(path).exists()
    with open(path, "a") as f:
        if new:
            f.write("\t".join(header) + "\n")
        f.write("\t".join(str(x) for x in row) + "\n")


def load_ids(tasks):
    return [json.loads(l)["instance_id"] for l in open(tasks)]


def predicted(out):
    p = Path(out) / "predictions.jsonl"
    return {json.loads(l)["instance_id"]: l for l in open(p)} if p.exists() else {}


def ws_map(runlog):
    """n -> instance_id, từ các dòng '[n] iid' trong log run_agent."""
    m = {}
    if Path(runlog).exists():
        for line in open(runlog, errors="replace"):
            g = re.match(r"\[(\d+)\] (\S+/\S+:\d+)\s*$", line.strip())
            if g:
                m[int(g.group(1))] = g.group(2)
    return m


def ws_log(out, n):
    return Path(out) / "workspaces" / f"{n:04d}.log"


def sessions_since(t0):
    return sorted(f for f in glob.glob(str(CODEX_HOME / "sessions/**/*.jsonl"), recursive=True)
                  if os.path.getmtime(f) >= t0)


def session_info(f):
    info = {"file": f, "cwd": None, "model": None, "effort": None, "rl": None,
            "tokens": None, "calls": 0}
    for line in open(f, errors="replace"):
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        p = ev.get("payload") or {}
        if ev.get("type") == "session_meta":
            info["cwd"] = p.get("cwd")
        if ev.get("type") == "turn_context":
            info["model"] = p.get("model") or info["model"]
            info["effort"] = p.get("effort") or p.get("reasoning_effort") or info["effort"]
        if p.get("type") == "token_count":
            info["calls"] += 1
            rl = p.get("rate_limits")
            # phiên bị chặn hạn mức trả rate_limits rỗng (primary/secondary = null): bỏ qua
            if rl and (rl.get("primary") or rl.get("secondary")):
                info["rl"] = rl
            ti = (p.get("info") or {}).get("total_token_usage") or {}
            if ti.get("total_tokens"):
                info["tokens"] = ti["total_tokens"]
    return info


def record_quota(sessions, label, out, mapping, quota_tsv):
    rev = {}
    for n, iid in mapping.items():
        rev[str((Path(out) / "workspaces" / f"{n:04d}").resolve())] = iid
    latest = None
    for f in sessions:
        s = session_info(f)
        rl = s["rl"] or {}
        pr, se = rl.get("primary") or {}, rl.get("secondary") or {}
        iid = rev.get(str(Path(s["cwd"] or "/").resolve()), "")
        tsv(quota_tsv, [now(), label, iid, s["model"], s["effort"], s["tokens"], s["calls"],
                        pr.get("used_percent"), se.get("used_percent"), pr.get("resets_at"),
                        se.get("resets_at"), rl.get("plan_type"), rl.get("rate_limit_reached_type"),
                        os.path.basename(f)],
            ["time", "label", "instance_id", "model", "effort", "total_tokens", "calls_est",
             "primary_5h_used_pct", "secondary_week_used_pct", "primary_resets_at",
             "secondary_resets_at", "plan", "limit_reached_type", "session_file"])
        if s["rl"]:
            latest = s["rl"]
    return latest


def latest_rl():
    """rate_limits mới nhất trong mọi phiên Codex (theo mtime)."""
    fs = sorted(glob.glob(str(CODEX_HOME / "sessions/**/*.jsonl"), recursive=True),
                key=os.path.getmtime)
    # Sau khi anh dùng "Full reset" trên chatgpt.com: touch RESET_MARKER -> bỏ qua số liệu cũ hơn mốc đó
    mk = Path(os.environ.get("QUOTA_RESET_MARKER", Path.home() / "work/results/QUOTA_RESET_USED"))
    since = os.path.getmtime(mk) if mk.exists() else 0
    for f in reversed(fs[-20:]):
        if os.path.getmtime(f) < since:
            return None
        rl = session_info(f)["rl"]
        if rl:
            return rl
    return None


def throttle(label, qev, pause5, pauseweek):
    """Chủ động chờ reset nếu khung 5h/tuần sắp cạn, để không chạm hạn mức giữa lượt."""
    rl = latest_rl() or {}
    for key, lim in (("primary", pause5), ("secondary", pauseweek)):
        w = rl.get(key) or {}
        until = (w.get("resets_at") or 0) + 120
        if (w.get("used_percent") or 0) >= lim and until > time.time():
            tsv(qev, [now(), label, "*", f"throttle {key} {w.get('used_percent')}% -> wait_until "
                      f"{time.strftime('%Y-%m-%d %H:%M', time.localtime(until))}", 0, "", ""],
                ["time", "label", "instance_id", "kind", "round", "primary", "secondary"])
            print(f"throttle: {key} {w.get('used_percent')}%, chờ đến {time.ctime(until)}", flush=True)
            while time.time() < until:
                time.sleep(60)


def reset_wait_until(rl):
    t = time.time()
    if not rl:
        return t + 1800
    cands = [w.get("resets_at") for w in (rl.get("primary"), rl.get("secondary"))
             if w and (w.get("used_percent") or 0) >= 99 and w.get("resets_at")]
    if not cands:
        cands = [(rl.get("primary") or {}).get("resets_at") or t + 1800]
    return max(cands) + 120


def main():
    ap = argparse.ArgumentParser()
    for a in ("--branch", "--tasks", "--out", "--label", "--logdir"):
        ap.add_argument(a, required=True)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--max-resets", type=int, default=MAX_RESETS)
    ap.add_argument("--pause-5h", type=float, default=90)
    ap.add_argument("--pause-week", type=float, default=97)
    a = ap.parse_args()
    logdir = Path(a.logdir); logdir.mkdir(parents=True, exist_ok=True)
    ids = load_ids(a.tasks)
    runlog = logdir / f"{a.label}.run_agent.log"
    qtsv, qev = logdir / "quota.tsv", logdir / "quota_events.tsv"
    status = logdir / f"{a.label}.gen_status.json"
    resets, nonquota, rnd = 0, 0, 0
    env = dict(os.environ, CODEX_HOME=str(CODEX_HOME))
    while True:
        rnd += 1
        missing0 = [i for i in ids if i not in predicted(a.out)]
        if not missing0:
            break
        throttle(a.label, qev, a.pause_5h, a.pause_week)
        t0 = time.time()
        with open(runlog, "a") as lf:
            lf.write(f"# {now()} round {rnd} branch {a.branch} model {MODEL} effort {EFFORT}; "
                     f"{len(missing0)} instance(s) to generate\n"); lf.flush()
            cmd = [sys.executable, str(HERE / "drive.py"), a.branch, "--tasks", a.tasks,
                   "-o", a.out, "--workers", str(a.workers),
                   "--model-name", f"codex-0.161.0_{MODEL}_{EFFORT}_plus_{a.branch}",
                   "--env", "CODEX_HOME", "--bind", str(CODEX_HOME),
                   "--allow", "chatgpt.com", "--allow", "auth.openai.com",
                   "--allow", "api.openai.com", "--"] + CODEX_ARGS
            rc = subprocess.call(cmd, stdout=lf, stderr=subprocess.STDOUT, env=env,
                                 cwd=str(Path.home() / "r2t-work"))
            lf.write(f"# {now()} round {rnd} rc={rc} elapsed={time.time()-t0:.0f}s\n")
        mapping = ws_map(runlog)
        latest = record_quota(sessions_since(t0 - 5), a.label, a.out, mapping, qtsv)
        # Prediction có dấu hạn mức trong log -> cách ly, chạy lại sau
        preds = predicted(a.out)
        quota_ids = []
        for n, iid in mapping.items():
            lg = ws_log(a.out, n)
            if iid in ids and lg.exists() and os.path.getmtime(lg) >= t0 - 5 \
                    and QUOTA_RE.search(lg.read_text(errors="replace")):
                quota_ids.append(iid)
        quarantined = [i for i in quota_ids if i in preds]
        if quarantined:
            keep = [l for i, l in preds.items() if i not in quarantined]
            with open(Path(a.out) / "quarantine.jsonl", "a") as q:
                for i in quarantined:
                    q.write(preds[i])
            with open(Path(a.out) / "predictions.jsonl", "w") as p:
                p.writelines(keep)
        missing = [i for i in ids if i not in predicted(a.out)]
        for i in sorted(set(quota_ids) & set(missing)):
            tsv(qev, [now(), a.label, i, "quota", rnd, json.dumps((latest or {}).get("primary")),
                      json.dumps((latest or {}).get("secondary"))],
                ["time", "label", "instance_id", "kind", "round", "primary", "secondary"])
        if not missing:
            break
        if set(missing) & set(quota_ids):
            if resets >= a.max_resets:
                reason = f"hạn mức Plus: đã chờ {resets} lần reset, vẫn thiếu {len(missing)} instance"
                break
            until = reset_wait_until(latest)
            resets += 1
            tsv(qev, [now(), a.label, "*", f"wait_until {time.strftime('%Y-%m-%d %H:%M', time.localtime(until))}",
                      rnd, "", ""], ["time", "label", "instance_id", "kind", "round", "primary", "secondary"])
            while time.time() < until:
                time.sleep(60)
            continue
        nonquota += 1
        if nonquota > MAX_NONQUOTA_RETRIES:
            reason = f"lỗi không do hạn mức, còn thiếu {len(missing)} instance sau {nonquota} lượt chạy lại"
            break
    else:
        pass
    missing = [i for i in ids if i not in predicted(a.out)]
    res = {"label": a.label, "branch": a.branch, "model": MODEL, "effort": EFFORT,
           "n": len(ids), "predicted": len(ids) - len(missing), "missing": missing,
           "rounds": rnd, "resets_waited": resets, "nonquota_retries": nonquota,
           "stopped_reason": None if not missing else locals().get("reason", "unknown")}
    status.write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print(json.dumps(res, ensure_ascii=False))
    return 0 if not missing else 3


if __name__ == "__main__":
    sys.exit(main())
