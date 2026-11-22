#!/bin/bash
# A+ mẫu vừa (Aplus2), chạy trên máy thành viên: master-ba -> task A+ -> sinh test -> commit + push.
#   MEMBER=<tên-không-dấu> bash ~/work/tools/aplus/batch_run.sh      (chạy lại = tiếp tục chỗ dừng)
#   DRY=1 ...  : chỉ in các bước, không gọi Codex, không push.
# Không đánh giá mutation: phần đó chạy trên máy điều phối để đồng nhất với E1.
set -u
: "${MEMBER:?đặt MEMBER=<tên>, vd. MEMBER=lan}"
[[ $MEMBER =~ ^[a-z0-9_-]+$ ]] || { echo "MEMBER chỉ gồm a-z 0-9 _ -"; exit 1; }
source ~/work/env.sh; export CODEX_HOME=$HOME/work/codex-home
export APLUS_OUT=$HOME/work/results/Aplus2 APLUS_WORK=$HOME/r2t-work/Aplus2
export APLUS_CALLS=$APLUS_OUT/llm_calls.tsv
O=$APLUS_OUT; W=$APLUS_WORK; A=$HOME/work/tools/aplus; T=$HOME/work/tools/overnight
# Lô đã commit kết quả thì không "chạy lại": các file .ok làm mọi bước bị bỏ qua, chỉ còn sửa RUNINFO và push đè.
if git -C $HOME/work show HEAD:results/Aplus2/RUNINFO.md 2>/dev/null | grep -- '^- kết thúc:' >/dev/null; then
  echo "DỪNG: Aplus2 đã chạy xong và đã commit, script không ghi hay push gì."
  echo "  Push lần trước lỗi: git push -u origin aplus2-<tên>"
  echo "  Tái lập: HOME mới, clone rồi checkout 72eb62a, chặn push (git remote set-url --push origin DISABLED)."
  exit 1
fi
mkdir -p $O/logs $W; DRY=${DRY:-0}
run() { if [ $DRY = 1 ]; then echo "DRY: $*"; else "$@"; fi; }
log() { echo "$(date '+%F %T') $*" | tee -a $O/logs/batch.log; }

cx=$($HOME/work/tools/codex/bin/codex --version 2>/dev/null | awk '{print $NF}')
[ "$cx" = 0.161.0 ] || { echo "Cần Codex 0.161.0 ở ~/work/tools/codex (đang có: '$cx')"; exit 1; }
if [ ! -f $O/RUNINFO.md ] && [ $DRY = 0 ]; then
  { echo "# Aplus2 — thông tin lượt chạy"; echo "- member: $MEMBER"; echo "- bắt đầu: $(date -Is)"
    echo "- máy: $(uname -srm), $(nproc) luồng"; echo "- codex: $cx; model sinh test gpt-6.1-sol high; master-ba gpt-6.1-sol medium"
    echo "- Req2Test-Bench: $(git -C ~/work/Req2Test-Bench rev-parse --short HEAD); master-ba: $(git -C ~/work/master-ba rev-parse --short HEAD)"
    echo "- repo: $(git -C ~/work rev-parse --short HEAD)"; } > $O/RUNINFO.md
fi

# 1. master-ba cho từng feature (pipeline.sh bỏ qua stage đã xong)
specs=()
while IFS=$'\t' read -r feat proj n_inst stratum name; do
  [ "$feat" = feature ] && continue
  specs+=("$feat=$W/mb-$name/projects/PRJ-001:4")
  [ -f $O/logs/$name.detail.ok ] && continue
  for try in 1 2 3 4; do
    run python3 $A/quota_wait.py Aplus2-$MEMBER-masterba $O/quota_events.tsv
    log "master-ba $name (lần $try)"
    if APLUS_LABEL=$name run bash $A/pipeline.sh $name PRJ-001 $O/intake/$name.md >> $O/logs/batch.log 2>&1; then break; fi
    log "master-ba $name lỗi (lần $try), xem $O/logs/$name.*.log"
    [ $try = 4 ] && { log "DỪNG: master-ba $name lỗi 4 lần"; exit 1; }
    run python3 $A/quota_wait.py Aplus2-$MEMBER-masterba $O/quota_events.tsv --after-fail
  done
done < $O/inputs/features.tsv

# 2. Task A+ (thêm đặc tả UT đã truy vết theo scenario vào task A)
if [ ! -s $O/Aplus.tasks.jsonl ] || [ $DRY = 1 ]; then
  run python3 $A/aplus_tasks.py $O/inputs/A.tasks.jsonl $O/Aplus.tasks.jsonl "${specs[@]}" || exit 1
fi

# 3. Sinh test (gen.py tự chờ hạn mức, cách ly lượt bị chặn và sinh lại)
cd $HOME/r2t-work
for p in python-docx algorand-sdk; do
  [ -f $O/gen-$p.ok ] && continue
  [ $DRY = 1 ] || grep "\"instance_id\": \"$p/" $O/Aplus.tasks.jsonl > $O/Aplus.$p.tasks.jsonl
  log "sinh test $p"
  run python3 $T/gen.py --branch Aplus --tasks $O/Aplus.$p.tasks.jsonl --out $W/gen/$p --workers 3 \
      --label Aplus2-$MEMBER-$p --logdir $O --max-resets 3 >> $O/logs/gen-$p.log 2>&1 \
    && { [ $DRY = 1 ] || touch $O/gen-$p.ok; } || { log "DỪNG: sinh test $p lỗi, xem $O/logs/gen-$p.log"; exit 1; }
done

# 4. Gom kết quả vào results/Aplus2 và đẩy lên nhánh aplus2-$MEMBER
[ $DRY = 1 ] && { echo "DRY: gom kết quả, commit, push origin aplus2-$MEMBER"; exit 0; }
mkdir -p $O/predictions $O/masterba
for p in python-docx algorand-sdk; do cp $W/gen/$p/predictions.jsonl $O/predictions/$p.jsonl; done
while IFS=$'\t' read -r feat proj n_inst stratum name; do
  [ "$feat" = feature ] && continue
  mkdir -p $O/masterba/$name; cp -r $W/mb-$name/projects/PRJ-001/{json,requirements,traceability} $O/masterba/$name/
done < $O/inputs/features.tsv
echo "- kết thúc: $(date -Is); prediction: $(cat $O/predictions/*.jsonl | wc -l)/$(wc -l < $O/inputs/A.tasks.jsonl)" >> $O/RUNINFO.md
cd ~/work
if git rev-parse --verify -q aplus2-$MEMBER >/dev/null; then git checkout -q aplus2-$MEMBER; else git checkout -q -b aplus2-$MEMBER; fi || exit 1
git add results/Aplus2
if git ls-files --cached | grep -E 'codex-home|auth\.json' ; then echo "Có file đăng nhập trong index, KHÔNG push"; exit 1; fi
git commit -q -m "Aplus2: kết quả sinh test A+ của $MEMBER ($(cat $O/predictions/*.jsonl | wc -l) instance)" || true
git push -u origin aplus2-$MEMBER && log "pushed aplus2-$MEMBER — nhắn người điều phối"
