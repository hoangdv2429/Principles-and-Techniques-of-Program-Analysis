#!/bin/bash
# pipeline.sh NAME PRJ INTAKE : chạy master-ba brd→srs→basic→detail cho một feature, bỏ qua stage đã xong.
n=$1; prj=$2; intake=$3
OUT=${APLUS_OUT:-$HOME/work/results/Aplus}; WRK=${APLUS_WORK:-$HOME/r2t-work/Aplus}   # Aplus2: đặt hai biến này
L=$OUT/logs; mkdir -p $L
R=${MB_ROOT:-$WRK/mb-$n}   # mỗi feature một root git riêng (commit song song không đụng nhau)
if [ ! -d $R ]; then mkdir -p $R && (cd $R && $HOME/work/tools/aplus/mb.sh doctor --init >/dev/null); fi
cd $R
[ -d projects/$prj ] || $HOME/work/tools/aplus/mb.sh init-project --project $prj --language en --no-review-gates --unlimited-token-budget
for st in brd srs basic detail; do
  [ -f $L/$n.$st.ok ] && continue
  extra=(); [ $st = brd ] && extra=(--input $intake)
  t0=$(date +%s)
  APLUS_LABEL=$n/$st $HOME/work/tools/aplus/mb.sh run $st --project $prj "${extra[@]}" > $L/$n.$st.log 2>&1; rc=$?
  printf '%s\t%s\t%s\t%ss\trc=%s\n' "$(date -Is)" $n $st $(( $(date +%s)-t0 )) $rc >> $OUT/timings.tsv
  [ $rc = 0 ] && touch $L/$n.$st.ok || { echo "$n $st rc=$rc"; exit $rc; }
done
echo "$n done"
