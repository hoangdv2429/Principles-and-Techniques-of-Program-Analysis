#!/bin/bash
# Chạy sau khi đã bấm "Use reset" trên chatgpt.com: ghi mốc, khởi động lại phần sinh test.
O=$HOME/work/results/E1
touch $HOME/work/results/QUOTA_RESET_USED
printf '%s\t%s\t*\tmanual_full_reset (ChatGPT "Use reset")\t0\t\t\n' "$(date +%Y-%m-%dT%H:%M:%S%z)" E1 >> $O/quota_events.tsv
tmux kill-window -t e1:gen 2>/dev/null; sleep 2
tmux new-window -t e1 -n gen "bash ~/work/tools/e1/gen.sh; echo gen xong; exec bash"
echo "đã khởi động lại gen lúc $(date)"
