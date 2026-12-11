#!/usr/bin/env bash
# Chạy các request máy chính BG-09 (theo trường command) trong worktree WT tại commit của request;
# log và receipt ghi vào thư mục máy chính. Dùng: WT=<worktree> bash run_requests.sh <tên request không .json> ...
set -u
WT=${WT:?đặt WT là worktree tại commit request}; M=${M:-$HOME/work}
cd "$WT" && source "$M/env.sh"
for n in "$@"; do
  REQ=work/WS6-viet/xac_nhan/bg09/requests/$n.json
  RID=$(python3 -c "import json;print(json.load(open('$REQ'))['run_id'])")
  R=$M/work/WS1-hoang/bg09-may-chinh/runs/$RID; mkdir -p "$R"
  mapfile -t CMD < <(python3 -c "import json;print('\n'.join(json.load(open('$REQ'))['command']))")
  date -u +%Y-%m-%dT%H:%M:%SZ > "$R/start.txt"; s=$(date +%s.%N)
  "${CMD[@]}" > "$R/evaluate.log" 2>&1; rc=$?
  echo $rc > "$R/rc.txt"; date -u +%Y-%m-%dT%H:%M:%SZ > "$R/end.txt"
  python3 -c "import time;print(f'{time.time()-$s:.2f}')" > "$R/seconds.txt"
  echo "== $RID rc=$rc $(cat $R/seconds.txt)s"
  STAGE=$(python3 -c "import json;print(json.load(open('$REQ'))['stage'])"); if [[ $STAGE == g4 ]]; then
    cp "work/WS1-hoang/bg09-may-chinh/runs/$RID/receipt_g4.json" "$R/" &&
    python3 -I "$M/work/WS1-hoang/bg09-may-chinh/g4_survivors.py" "$R/receipt_g4.json" ~/.req2test/runs/$RID/*/th "$R/survivors_g4.json"
  elif [[ $STAGE == full ]]; then
    python3 -B "$M/work/WS1-hoang/bg09-may-chinh/full_receipt.py" "$REQ" ~/.req2test/runs/$RID/*/th "$R" "$R"
    rc_cmd=$(python3 -c "import json;print(' '.join(json.load(open('$REQ'))['report_command']))"); $rc_cmd > "$R/report.txt" 2>&1
  else
    python3 -B work/WS1-hoang/bg09-may-chinh/g2_receipt.py "$REQ" ~/.req2test/runs/$RID/*/th "$R" "$R/receipt_g2.json"
  fi
done
