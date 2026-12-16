#!/usr/bin/env bash
# Chấm full pool cho lượt sinh đầu của gates khác bản cuối (21 instance, 8 lô), tuần tự.
# Cùng lệnh req2test evaluate --metrics all như BG-09. Không gọi model.
# Chạy từ gốc repo:  bash work/WS1-hoang/bg09-best2/chay.sh
set -u
cd "$HOME/work" && source ./env.sh
D=work/WS1-hoang/bg09-best2
for lo in python-docx-b01 python-docx-b02 python-docx-b03 python-docx-b04 algorand-sdk-b01 algorand-sdk-b02 algorand-sdk-b03 algorand-sdk-b04; do
  proj=${lo%-b0*}
  rid="BG09B2-$lo-gates-initial-full-20261215"
  out="$D/runs/$rid"; mkdir -p "$out"
  [ -f "$out/rc.txt" ] && [ "$(cat "$out/rc.txt")" = 0 ] && { echo "$rid đã xong"; continue; }
  date -Is > "$out/start.txt"; t0=$(date +%s)
  .venv/bin/req2test evaluate --predictions "$D/inputs/$lo-initial-khac.jsonl" --project "$proj" \
      --instances "$D/inputs/$lo-initial-khac.ids" --run-id "$rid" --workers 3 --metrics all > "$out/evaluate.log" 2>&1
  rc=$?; echo $rc > "$out/rc.txt"; date -Is > "$out/end.txt"; echo $(( $(date +%s) - t0 )) > "$out/seconds.txt"
  th="$HOME/.req2test/runs/$rid/$proj/th"
  for f in instances.jsonl exec.jsonl mutation.baseline.jsonl; do [ -f "$th/$f" ] && cp "$th/$f" "$out/"; done
  [ -f "$HOME/.req2test/runs/$rid/summary.json" ] && cp "$HOME/.req2test/runs/$rid/summary.json" "$out/"
  cat "$th"/mutation/w*.jsonl 2>/dev/null | sort > "$out/mutation.jsonl"
  echo "$rid rc=$rc $(cat "$out/seconds.txt")s"
done
