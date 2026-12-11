"""Local operational state and natural-quota waits. No account mutation."""
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parents[2]
DEADLINE = datetime.fromisoformat('2026-12-16T23:59:00+07:00').timestamp()


def now():
    return datetime.now(timezone.utc).isoformat()


def write_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name+'.tmp')
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')
    os.replace(tmp, path)


def event(kind, **data):
    p = HERE/'logs/unattended/events.jsonl'
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('a') as f:
        f.write(json.dumps(dict(timestamp=now(), kind=kind, **data), ensure_ascii=False)+'\n')


def quota():
    files = sorted((ROOT/'codex-home/sessions').rglob('*.jsonl'), key=lambda p:p.stat().st_mtime, reverse=True)
    for p in files[:40]:
        last = None
        for line in p.read_text().splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            value = r.get('payload') or {}
            rl = value.get('rate_limits')
            if value.get('type')=='token_count' and rl and (rl.get('primary') or rl.get('secondary')):
                last = dict(timestamp=r.get('timestamp'), source=str(p.relative_to(ROOT)), rate_limits=rl)
        if last:
            write_json(HERE/'receipts/quota_current.json', dict(observed_at=now(), **last))
            return last
    return None


def natural_wait_until(snapshot):
    rl = (snapshot or {}).get('rate_limits', {})
    eligible = []
    for name, threshold in (('primary',90),('secondary',97)):
        w = rl.get(name) or {}
        reset = w.get('resets_at')
        if (w.get('used_percent') or 0)>=threshold and reset and reset+120>time.time():
            eligible.append(reset+120)
    return max(eligible) if eligible else None


def quota_failure_resume_at(snapshot, failure_started_at):
    """Allow an actual quota failure to resume after its known window; reject stale resets."""
    rl = (snapshot or {}).get('rate_limits', {})
    try:
        started = datetime.fromisoformat(failure_started_at.replace('Z','+00:00')).timestamp()
    except (TypeError, ValueError, AttributeError):
        return None
    candidates = []
    for name, threshold in (('primary',90),('secondary',97)):
        w = rl.get(name) or {}
        reset = w.get('resets_at')
        if isinstance(reset,(int,float)) and reset > started and (w.get('used_percent') or 0)>=threshold:
            candidates.append(reset+120)
    return max(candidates) if candidates else None

def wait_naturally(until, reason):
    if until>=DEADLINE:
        raise RuntimeError('Quota availability falls after the frozen cutoff')
    marker = HERE/'runs/quota_wait.json'
    if (HERE/'runs/STOP').exists():
        raise RuntimeError('Operator STOP checkpoint; no further model calls')
    if until<=time.time():
        event('quota_window_elapsed', until=until, reason=reason, manual_resets=0)
        return
    write_json(marker, dict(status='waiting_quota', since=now(), until=until, reason=reason, manual_resets=0))
    event('quota_wait_start', until=until, reason=reason, manual_resets=0)
    try:
        while time.time()<until:
            if (HERE/'runs/STOP').exists():
                raise RuntimeError('Operator STOP checkpoint; no further model calls')
            time.sleep(min(30, until-time.time()))
        event('quota_wait_end', reason=reason, manual_resets=0)
        write_json(marker, dict(status='elapsed', until=until, ended_at=now(), reason=reason, manual_resets=0))
    except BaseException:
        write_json(marker, dict(status='interrupted', until=until, ended_at=now(), reason=reason, manual_resets=0))
        raise


def before_call():
    if time.time()>=DEADLINE:
        raise RuntimeError('Frozen generation cutoff reached')
    if (HERE/'runs/STOP').exists():
        raise RuntimeError('Operator STOP checkpoint; no further model calls')
    snapshot = quota()
    until = natural_wait_until(snapshot)
    if until:
        wait_naturally(until, 'existing 90%/97% throttle; natural window only')
