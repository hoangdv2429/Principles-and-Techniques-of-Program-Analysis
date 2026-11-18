#!/bin/bash
# step.sh NAME CMD... : chạy lệnh, ghi log + thời gian vào ~/work/results/smoke
source ~/work/env.sh; cd ~/work/Req2Test-Bench
N=$1; shift; L=~/work/results/smoke/$N.log
echo "# $(date -Is) \$ $*" > $L
/usr/bin/time -v -o ~/work/results/smoke/$N.time "$@" >> $L 2>&1; rc=$?
echo "# $(date -Is) rc=$rc" >> $L
printf '%s\t%s\trc=%s\t%s\n' "$N" "$(grep 'Elapsed' ~/work/results/smoke/$N.time | awk '{print $NF}')" $rc "$*" >> ~/work/results/smoke/timings.tsv
touch ~/work/results/smoke/$N.done
