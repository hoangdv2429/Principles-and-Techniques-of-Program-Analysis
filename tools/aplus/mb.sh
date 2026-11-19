#!/bin/bash
# master-ba qua Codex/Plus: mb.sh <lệnh masterba...>  (chạy trong thư mục root của master-ba)
export PYTHONPATH=$HOME/work/master-ba/src CODEX_HOME=$HOME/work/codex-home
exec $HOME/work/tools/aplus/.venv/bin/python $HOME/work/tools/aplus/masterba_codex.py --root "$PWD" "$@"
