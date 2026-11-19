# Dùng chung cho E1. source common.sh
source ~/work/env.sh
export CODEX_HOME=$HOME/work/codex-home
EXP=${EXP:-E1}   # tên thí nghiệm: E1, E1r2 (lượt lặp 2), ...
O=$HOME/work/results/$EXP; T=$HOME/work/tools/overnight; W=$HOME/r2t-work/$EXP
I=${INPUTS:-$O/inputs}; C=$I/chunks; mkdir -p $O $W; cd $HOME/r2t-work
step() {  # step NAME CMD... : chạy, ghi log + thời gian; bỏ qua nếu đã xong (chạy lại = tiếp tục)
  local n=$1; shift
  if [ -f $O/$n.done ]; then return 0; fi
  echo "# $(date -Is) \$ $*" >> $O/logs/$n.log
  local t0=$(date +%s); "$@" >> $O/logs/$n.log 2>&1; local rc=$?
  local dt=$(( $(date +%s) - t0 )); local hms=$(printf '%d:%02d:%02d' $((dt/3600)) $((dt%3600/60)) $((dt%60)))
  printf '%s\t%s\t%s\trc=%s\n' "$(date -Is)" "$n" "$hms" "$rc" >> $O/timings.tsv
  [ $rc = 0 ] && touch $O/$n.done
  return $rc
}
mkdir -p $O/logs
workers() { case $1 in algorand-sdk*) echo 3;; *) echo 4;; esac; }
