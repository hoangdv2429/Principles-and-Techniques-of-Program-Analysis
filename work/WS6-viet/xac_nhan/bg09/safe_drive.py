"""TH driver with nested workspace-write sandbox and no approval/security bypass.

The unchanged harness still builds the outer bwrap. Only the candidate workspace
and its paired runtime state are writable to model shell commands.
"""
import hashlib
import json
import sys
from pathlib import Path


def safe_command(command, setup):
    forbidden = ('--dangerously-bypass-approvals-and-sandbox','--dangerously-bypass-hook-trust',
                 '--ignore-rules','--approve-for-me','--full-auto')
    if any(a in command for a in forbidden) or 'danger-full-access' in command:
        raise ValueError('Unsafe Codex invocation refused')
    if command[command.index('--sandbox')+1]!='workspace-write' or 'approval_policy="never"' not in command:
        raise ValueError('Require workspace-write and deny escalation')
    workspace = Path(setup['workspace'])
    state = Path(setup['state'])
    if state!=Path(str(workspace)+'.rt') or not state.is_dir():
        raise ValueError('Paired runtime state is absent')
    targets = []
    for b in setup['binds']:
        if not b['writable']:
            continue
        if Path(b['source']) not in (workspace,workspace/'repo',state):
            raise ValueError('Unrecognized writable source outside this candidate')
        if Path(b['target'])!=workspace:
            if b['target']=='/' or '..' in Path(b['target']).parts:
                raise ValueError('Unsafe writable target')
            targets += ['--add-dir',b['target']]
    result = list(command)
    result[-1:-1] = targets
    return result


def main():
    if sys.argv.pop(1)!='Aplus':
        raise ValueError('BG-09 uses the original A+ TH view only')
    from req2test.inference import run_agent
    original = run_agent.sandbox

    def sandbox(setup,args,command,net,start,hide):
        workspace = Path(setup['workspace'])
        state = Path(setup['state'])
        if not any(Path(b['source'])==state and b['writable'] for b in setup['binds']):
            raise ValueError('State is not one of the harness writable binds')
        command = safe_command(command,setup)
        out = Path(args.output_dir)
        with (out/'sandbox_commands.jsonl').open('a') as f:
            f.write(json.dumps(dict(workspace=str(workspace),argv=command,
                 driver_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                 policy='workspace-write; original outer bwrap; no escalation; rules retained'))+'\n')
        return original(setup,args,command,net,start,hide)

    run_agent.sandbox = sandbox
    return run_agent.main()


if __name__=='__main__':
    raise SystemExit(main())
