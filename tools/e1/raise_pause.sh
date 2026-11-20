#!/bin/bash
# Chờ một chunk sinh xong rồi khởi động lại e1r2:gen với PAUSE_WEEK=97 (quyết định 19/11).
cd ~/work/results/E1r2; n0=9
until [ $(ls gen-*.done | wc -l) -gt $n0 ] || [ -f GEN.finished ]; do sleep 5; done
tmux kill-window -t e1r2:gen
tmux new-window -d -t e1r2 -n gen "bash -c 'EXP=E1r2 INPUTS=$HOME/work/results/E1/inputs PAUSE_WEEK=97 bash ~/work/tools/e1/gen.sh; exec bash'"
printf '%s\tE1r2\t*\tpause_week 75 -> 97 (quyết định 19/11)\t\t\t\n' "$(date +%Y-%m-%dT%H:%M:%S%z)" >> quota_events.tsv
echo restarted
