"""Use the unchanged BA adapter/prompt with a persistent 20-call feature cap.

One serial CLI invocation at a time. All attempts, including failures, count.
Model errors halt the feature; this wrapper never resets quota or retries calls.
"""
import hashlib
import importlib.util
import json
import os
import shutil
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from operations import before_call, DEADLINE

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parents[2]
FEATURE = os.environ['BG09_FEATURE']
STAGE = os.environ.get('BG09_STAGE','setup')
CALL_DIR = HERE/'logs/ba'/FEATURE
CALL_DIR.mkdir(parents=True,exist_ok=True)
LEDGER = CALL_DIR/'attempts.jsonl'
HALT = CALL_DIR/'halt.json'
os.environ.update(APLUS_MODEL='gpt-6.1-sol', APLUS_EFFORT='medium',
                  APLUS_CALLS=str(HERE/'logs/llm_calls.tsv'), APLUS_LABEL=FEATURE+'/'+STAGE,
                  APLUS_TIMEOUT='1800', PYTHONDONTWRITEBYTECODE='1')
spec = importlib.util.spec_from_file_location('frozen_ba_adapter', ROOT/'tools/aplus/masterba_codex.py')
adapter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapter)
GUARD_SHA256 = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
ADAPTER_SHA256 = hashlib.sha256(Path(spec.origin).read_bytes()).hexdigest()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def append(record):
    with LEDGER.open('a') as f:
        f.write(json.dumps(record,ensure_ascii=False)+'\n')


class GuardedLLM(adapter.CodexLLM):
    def generate(self, *, system, user, output, tool_name):
        try:
            before_call()
        except RuntimeError as exc:
            # Native writer/QA loops finalize an escalated run for LLMError.
            # A STOP before the next actual call does not consume a ledger slot.
            if str(exc).startswith(('Operator STOP','Frozen generation cutoff','Quota availability falls after')):
                raise adapter.LLMError(str(exc)) from exc
            raise
        if time.time() > datetime.fromisoformat('2026-12-16T23:59:00+07:00').timestamp():
            raise adapter.LLMError('BG09 generation cutoff reached; do not extend without Hoàng')
        if HALT.exists():
            raise adapter.LLMError('BG09 feature halted; inspect halt.json before resume')
        previous = [json.loads(line) for line in LEDGER.read_text().splitlines()] if LEDGER.exists() else []
        starts = {r['attempt'] for r in previous if r['event']=='start'}
        ends = {r['attempt'] for r in previous if r['event']=='end'}
        if starts-ends:
            raise adapter.LLMError('Incomplete prior BA call needs reconciliation; no new model call')
        count = len(starts)
        if count >= 20:
            from detail_qa_resume import authorized_qa
            allowed=(FEATURE=='algorand-sdk--v2indexerclient_paths' and STAGE=='detail'
                     and authorized_qa(previous,tool_name))
            if not allowed:
                HALT.write_text(json.dumps(dict(reason='BA feature cap reached',attempts=count,stage=STAGE),indent=2)+'\n')
                raise adapter.LLMError('BG09 frozen BA cap; stop and report Hoàng')
        call = count+1
        target = CALL_DIR/f'call-{call:02d}'
        target.mkdir(exist_ok=False)
        prompt = adapter.INSTRUCTIONS.format(tool=tool_name,name=output.__name__,
                 schema=json.dumps(output.model_json_schema(),ensure_ascii=False),system=system,user=user)
        (target/'prompt.txt').write_text(prompt)
        started = time.time()
        base = dict(feature=FEATURE,stage=STAGE,attempt=call,timestamp=datetime.now(timezone.utc).isoformat(),
                    model='gpt-6.1-sol',reasoning='medium',task_sha256=sha(prompt.encode()),
                    guard_sha256=GUARD_SHA256,adapter_sha256=ADAPTER_SHA256)
        append(dict(base,event='start'))
        result = None
        failure = None
        original_run = adapter.subprocess.run

        def capture(argv, *args, **kwargs):
            if argv[0] == adapter.CX:
                if '--dangerously-bypass-approvals-and-sandbox' in argv or argv[argv.index('--sandbox')+1]!='read-only':
                    raise RuntimeError('BA requires the existing read-only sandbox')
                kwargs['timeout'] = min(kwargs.get('timeout',1800),max(1,DEADLINE-time.time()))
            try:
                p = original_run(argv,*args,**kwargs)
            except adapter.subprocess.TimeoutExpired as exc:
                for name,value in [('codex.stdout.partial',exc.stdout),('codex.stderr.partial',exc.stderr)]:
                    (target/name).write_bytes(value if isinstance(value,bytes) else (value or '').encode())
                raise
            if argv[0] == adapter.CX and 'exec' in argv:
                (target/'codex.stdout.jsonl').write_text(p.stdout or '')
                (target/'codex.stderr.log').write_text(p.stderr or '')
                (target/'command.json').write_text(json.dumps(dict(argv=argv,rc=p.returncode),indent=2)+'\n')
                last = Path(argv[argv.index('--output-last-message')+1])
                if last.exists():
                    shutil.copyfile(last,target/'last.txt')
            return p

        adapter.subprocess.run = capture
        try:
            result = super().generate(system=system,user=user,output=output,tool_name=tool_name)
            return result
        except Exception as exc:
            failure = dict(type=type(exc).__name__,message=str(exc))
            # A schema-validation response is a real BA gate response; pipeline
            # may continue within the same 20-call cap. Infrastructure/quota stop.
            if not isinstance(exc,adapter.LLMOutputError):
                HALT.write_text(json.dumps(dict(base,reason='model_call_failed',error=failure),indent=2)+'\n')
            raise
        finally:
            adapter.subprocess.run = original_run
            sessions = []
            session_root = ROOT/'codex-home/sessions'
            for p in session_root.rglob('*.jsonl'):
                if p.stat().st_mtime < started-2:
                    continue
                with p.open() as f:
                    first = json.loads(next(f))
                meta = first.get('payload') or {}
                if first.get('type') != 'session_meta' or '/mbcx-' not in meta.get('cwd',''):
                    continue
                data = p.read_bytes()
                events = []
                for line in data.decode().splitlines():
                    try:
                        events.append(json.loads(line))
                    except ValueError:
                        pass  # Keep the raw incomplete session; never fabricate its missing event.
                if not any(e.get('type') == 'response_item' and e.get('payload',{}).get('role') == 'user'
                           and any(c.get('text') == prompt for c in e['payload'].get('content',[])) for e in events):
                    continue
                dst = target/p.name
                shutil.copyfile(p,dst)
                sessions.append(dict(session_id=meta.get('id'),source=str(p.relative_to(ROOT)),
                                     path=str(dst.relative_to(ROOT)),sha256=sha(data)))
            doc = result.value.model_dump(mode='json') if result is not None else None
            if doc is not None:
                (target/'response.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
            end = dict(base,event='end',seconds=time.time()-started,error=failure,sessions=sessions,
                       prediction_sha256=sha((target/'response.json').read_bytes()) if doc is not None else None)
            (target/'receipt.json').write_text(json.dumps(end,ensure_ascii=False,indent=2)+'\n')
            append(end)


if __name__ == '__main__':
    from qa_recovery import run_cli
    if FEATURE=='algorand-sdk--v2indexerclient_paths' and STAGE=='detail':
        from detail_qa_resume import run_cli as resume_detail, pending
        if not pending():
            raise RuntimeError('Detail continuation not at the authorized exact 20-call boundary')
        raise SystemExit(resume_detail(adapter.cli.main,sys.argv[1:],lambda model:GuardedLLM(model)))
    raise SystemExit(run_cli(adapter.cli.main,sys.argv[1:],lambda model:GuardedLLM(model),FEATURE,STAGE))
