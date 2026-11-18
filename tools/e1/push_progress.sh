#!/bin/bash
# Chèn bảng A–B vào PROGRESS.md, sao lưu prediction, commit + push.
cd ~/work; P=results/E1/PROGRESS.md
python3 tools/e1/pair_table.py > /home/linux_system/work/results/E1/.pair.md 2>/dev/null || exit 1
python3 - <<'P'
p='results/E1/PROGRESS.md'; s=open(p).read(); t=open('/home/linux_system/work/results/E1/.pair.md').read()
mark='## So sánh A và B theo cặp (cập nhật tự động)'
if mark in s: s=s[:s.index(mark)]+s[s.index('## Hạn mức'):]
s=s.replace('## Hạn mức', mark+'\n\n'+t+'\n\n## Hạn mức',1)
open(p,'w').write(s)
P
for d in ~/r2t-work/E1/gen/*/*/; do arm=$(basename $(dirname $d)); c=$(basename $d); [ -f $d/predictions.jsonl ] && cp $d/predictions.jsonl results/E1/predictions/$arm-$c.jsonl; done
git add -A && git commit -q -m "E1: cập nhật tiến độ $(date '+%d/%m %H:%M') — bảng A–B theo cặp

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Koj8BY1SFYUoQfq35CEiA4" && git push -q origin main && git log --oneline | head -1
