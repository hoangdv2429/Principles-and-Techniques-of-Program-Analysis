#!/bin/bash
# run_codex_plus.sh TASKS OUTDIR : run_agent với Codex đăng nhập ChatGPT Plus (chỉ dùng cho smoke test)
source ~/work/env.sh; cd ~/work/Req2Test-Bench
export CODEX_HOME=$HOME/work/codex-home
CX=$HOME/work/tools/codex/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex
exec python3 -m req2test.inference.run_agent --tasks "$1" -o "$2" --workers 1 \
  --model-name codex-0.161.0-chatgpt-plus \
  --env CODEX_HOME --bind "$CODEX_HOME" --allow chatgpt.com --allow auth.openai.com --allow api.openai.com \
  -- "$CX" exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox
