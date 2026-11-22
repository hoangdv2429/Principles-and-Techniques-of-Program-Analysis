#!/bin/bash
# Chạy trên máy thành viên: CHỈ sinh test cho một lô task đã làm sẵn (không master-ba), rồi commit + push.
#   JOB=<tên-lô> MEMBER=<tên> bash ~/work/tools/aplus/gen_only.sh      (chạy lại = tiếp tục chỗ dừng)
#   DRY=1 ...  : chỉ in các bước, không gọi Codex, không push.
# Mỗi lô khai báo trong tools/aplus/jobs/<JOB>.env:
#   EXP   = thư mục kết quả results/$EXP, tiền tố nhãn và tên nhánh
#   ARM   = nhánh của gen.py/drive.py (A, Aplus, B, ...)
#   TASKS = file task (đường dẫn tính từ ~/work), đã commit sẵn
set -u
: "${JOB:?đặt JOB=<tên-lô>, xem tools/aplus/jobs/}" "${MEMBER:?đặt MEMBER=<tên>, vd. MEMBER=lan}"
[[ $MEMBER =~ ^[a-z0-9_-]+$ ]] || { echo "MEMBER chỉ gồm a-z 0-9 _ -"; exit 1; }
J=$HOME/work/tools/aplus/jobs/$JOB.env; [ -f $J ] || { echo "Không có lô $J"; exit 1; }
source $J; source ~/work/env.sh; export CODEX_HOME=$HOME/work/codex-home
O=$HOME/work/results/$EXP; W=$HOME/r2t-work/$EXP; T=$HOME/work/tools/overnight
BR=$(echo "$EXP" | tr A-Z a-z)-$MEMBER; DRY=${DRY:-0}
# Lô đã xong thì không "chạy lại": các file .ok làm mọi bước bị bỏ qua, chỉ còn sửa RUNINFO và push đè.
for ref in HEAD $BR; do
  if git -C $HOME/work show "$ref:results/$EXP/RUNINFO.md" 2>/dev/null | grep -- '^- kết thúc:' >/dev/null; then
    echo "DỪNG: lô $EXP đã chạy xong và đã commit (ở $ref), script không ghi hay push gì."
    echo "  Push lần trước lỗi: git push -u origin $BR && git checkout main"
    exit 1
  fi
done
if git -C $HOME/work ls-remote --exit-code --heads origin $BR >/dev/null 2>&1; then
  echo "DỪNG: nhánh $BR đã có trên origin (lô $EXP đã nộp), script không ghi hay push gì."
  exit 1
fi
mkdir -p $O/logs $W
run() { if [ $DRY = 1 ]; then echo "DRY: $*"; else "$@"; fi; }
log() { echo "$(date '+%F %T') $*" | tee -a $O/logs/batch.log; }

cx=$($HOME/work/tools/codex/bin/codex --version 2>/dev/null | awk '{print $NF}')
[ "$cx" = 0.161.0 ] || { echo "Cần Codex 0.161.0 ở ~/work/tools/codex (đang có: '$cx')"; exit 1; }
[ -s $HOME/work/$TASKS ] || { echo "Thiếu file task $TASKS (đã git pull chưa?)"; exit 1; }
cur=$(git -C ~/work rev-parse --abbrev-ref HEAD)
[ "$cur" = main ] || [ "$cur" = "$BR" ] || { echo "Repo đang ở nhánh '$cur'. Chạy: cd ~/work && git checkout main && git pull"; exit 1; }
if [ ! -f $O/RUNINFO.md ] && [ $DRY = 0 ]; then
  { echo "# $EXP — thông tin lượt chạy"; echo "- lô: $JOB (nhánh $ARM, task $TASKS)"; echo "- member: $MEMBER"
    echo "- bắt đầu: $(date -Is)"; echo "- máy: $(uname -srm), $(nproc) luồng"
    echo "- codex: $cx; model gpt-6.1-sol high (ghim trong tools/overnight/gen.py)"
    echo "- Req2Test-Bench: $(git -C ~/work/Req2Test-Bench rev-parse --short HEAD); repo: $(git -C ~/work rev-parse --short HEAD)"
  } > $O/RUNINFO.md
fi

cd $HOME/r2t-work
for p in python-docx algorand-sdk; do
  [ -f $O/gen-$p.ok ] && continue
  grep -q "\"instance_id\": \"$p/" $HOME/work/$TASKS || continue
  [ $DRY = 1 ] || grep "\"instance_id\": \"$p/" $HOME/work/$TASKS > $O/$EXP.$p.tasks.jsonl
  log "sinh test $p ($(grep -c "\"instance_id\": \"$p/" $HOME/work/$TASKS) instance)"
  run python3 $T/gen.py --branch $ARM --tasks $O/$EXP.$p.tasks.jsonl --out $W/gen/$p --workers 3 \
      --label $EXP-$MEMBER-$p --logdir $O --max-resets 3 >> $O/logs/gen-$p.log 2>&1 \
    && { [ $DRY = 1 ] || touch $O/gen-$p.ok; } || { log "DỪNG: sinh test $p lỗi, xem $O/logs/gen-$p.log"; exit 1; }
done

[ $DRY = 1 ] && { echo "DRY: gom prediction, commit, push origin $BR"; exit 0; }
mkdir -p $O/predictions
for p in python-docx algorand-sdk; do
  [ -f $W/gen/$p/predictions.jsonl ] && cp $W/gen/$p/predictions.jsonl $O/predictions/$p.jsonl
done
echo "- kết thúc: $(date -Is); prediction: $(cat $O/predictions/*.jsonl | wc -l)/$(wc -l < $HOME/work/$TASKS)" >> $O/RUNINFO.md
cd ~/work
if git rev-parse --verify -q $BR >/dev/null; then git checkout -q $BR; else git checkout -q -b $BR; fi || exit 1
git add results/$EXP
if git ls-files --cached | grep -E 'codex-home|auth\.json' ; then echo "Có file đăng nhập trong index, KHÔNG push"; exit 1; fi
git commit -q -m "$EXP: kết quả sinh test của $MEMBER ($(cat $O/predictions/*.jsonl | wc -l) instance)" || true
# Push lỗi: chỉ in ra terminal, vì ghi vào batch.log (đã commit) sẽ chặn việc quay về main
git push -u origin $BR || { echo "DỪNG: push $BR lỗi. Chạy: git push -u origin $BR && git checkout main"; exit 1; }
# batch.log đã được commit: ghi dòng "pushed" rồi commit + push thêm, để quay về main không bị chặn
log "pushed $BR — nhắn người điều phối"
git commit -q -m "$EXP: ghi dòng pushed vào batch.log" results/$EXP/logs/batch.log && git push -q origin $BR
git checkout -q main
