#!/bin/bash
# DevBench (WS6 Việc 5): chạy công cụ BA trên intake của WS4 ở máy thành viên, rồi commit + push.
#   MEMBER=<tên> bash ~/work/tools/aplus/devbench_run.sh      (chạy lại = tiếp tục chỗ dừng)
#   DRY=1 ...  : chỉ kiểm tra và in kế hoạch, không gọi Codex, không ghi gì.
# Cùng pipeline và cấu hình với A+, nhưng mọi đầu ra nằm ở results/DevBench (không đụng results/Aplus).
set -u
: "${MEMBER:?đặt MEMBER=<tên>, vd. MEMBER=zeki}"
[[ $MEMBER =~ ^[a-z0-9_-]+$ ]] || { echo "MEMBER chỉ gồm a-z 0-9 _ -"; exit 1; }
source ~/work/env.sh
export CODEX_HOME=$HOME/work/codex-home
export APLUS_OUT=$HOME/work/results/DevBench APLUS_WORK=$HOME/r2t-work/DevBench
export APLUS_CALLS=$APLUS_OUT/llm_calls.tsv APLUS_MODEL=gpt-6.1-sol APLUS_EFFORT=medium
unset MB_ROOT
O=$APLUS_OUT; W=$APLUS_WORK; A=$HOME/work/tools/aplus
BR=devbench-$MEMBER; LABEL=DevBench-$MEMBER; REPOS=(idcenter java_heap)
die() { echo "DỪNG: $*" >&2; exit 1; }
log() { echo "$(date '+%F %T') $*" | tee -a "$O/logs/batch.log"; }

# 1. Kiểm tra trước khi ghi bất cứ gì
cd "$HOME/work" || die "không có ~/work"
[ "$(git symbolic-ref --short HEAD)" = main ] || die "repo phải ở nhánh main (git checkout main && git pull)"
git diff --cached --quiet || die "index đang có thay đổi khác, hãy xử lý trước"
if git cat-file -e HEAD:results/DevBench/RUNINFO.md 2>/dev/null; then die "lô DevBench đã có trên main"; fi
if git show-ref --verify --quiet "refs/heads/$BR"; then die "đã có nhánh $BR. Push lần trước lỗi thì: git push -u origin $BR"; fi
git ls-remote --exit-code --heads origin "$BR" >/dev/null 2>&1; rc=$?
[ $rc = 2 ] || die "nhánh $BR đã có trên origin, hoặc không kết nối được origin (rc=$rc)"
for p in "${REPOS[@]}"; do
  f=work/WS4-hao/intake/$p.md
  git cat-file -e "HEAD:$f" 2>/dev/null || die "thiếu $f trên main (MR intake của Hào đã gộp và đã pull chưa?)"
  git diff --quiet HEAD -- "$f" || die "$f bị sửa trên máy, phải dùng đúng bản đã gộp"
done
mb=$(git -C master-ba rev-parse --short=7 HEAD 2>/dev/null)
[ "$mb" = 4d85128 ] || die "master-ba phải ở 4d85128 (đang: '$mb')"
[ -z "$(git -C master-ba status --porcelain --untracked-files=no)" ] || die "thư mục master-ba đã bị sửa"
cx=$("$HOME/work/tools/codex/bin/codex" --version 2>/dev/null | awk '{print $NF}')
[ "$cx" = 0.161.0 ] || die "cần Codex 0.161.0 ở ~/work/tools/codex (đang: '$cx')"
[ -x "$A/.venv/bin/python" ] || die "thiếu venv $A/.venv (ONBOARDING-Aplus2.md, bước 5)"
if [ "${DRY:-0}" = 1 ]; then
  for p in "${REPOS[@]}"; do echo "DRY: công cụ BA $p -> $O/masterba/$p"; done
  echo "DRY: kiểm tra đạt; sẽ commit, push origin $BR"
  exit 0
fi

mkdir -p "$O/logs" "$O/masterba" "$W" || die "không tạo được thư mục đầu ra"
if [ ! -f "$O/RUNINFO.md" ]; then
  { echo "# DevBench — thông tin lượt chạy"; echo "- member: $MEMBER"; echo "- bắt đầu: $(date -Is)"
    echo "- máy: $(uname -srm), $(nproc) luồng"; echo "- codex: $cx; công cụ BA $APLUS_MODEL $APLUS_EFFORT"
    echo "- master-ba: $mb; repo: $(git rev-parse --short HEAD)"
    for p in "${REPOS[@]}"; do echo "- intake $p sha256: $(sha256sum < "work/WS4-hao/intake/$p.md" | cut -d' ' -f1)"; done
  } > "$O/RUNINFO.md"
fi

# 2. Công cụ BA, lần lượt từng repo
for p in "${REPOS[@]}"; do
  [ -f "$O/logs/$p.detail.ok" ] && continue
  for try in 1 2 3 4; do
    # Công cụ BA không cho nạp lại intake: BRD chưa xong thì cất workspace dở sang bên và làm lại.
    if [ ! -f "$O/logs/$p.brd.ok" ] && [ -d "$W/mb-$p" ]; then
      old=$W/mb-$p.dang-do-$(date +%s%N)
      mv "$W/mb-$p" "$old" || die "không cất được $W/mb-$p"
      log "cất workspace BRD dở của $p: $old"
    fi
    python3 "$A/quota_wait.py" "$LABEL" "$O/quota_events.tsv" || die "quota_wait lỗi"
    log "công cụ BA $p (lần $try)"
    bash "$A/pipeline.sh" "$p" PRJ-001 "$HOME/work/work/WS4-hao/intake/$p.md" >> "$O/logs/batch.log" 2>&1 && break
    log "công cụ BA $p lỗi (lần $try), xem $O/logs/$p.*.log"
    [ $try = 4 ] && die "công cụ BA $p lỗi 4 lần"
    python3 "$A/quota_wait.py" "$LABEL" "$O/quota_events.tsv" --after-fail || die "quota_wait lỗi"
  done
done

# 3. Gom kết quả, commit, push
for p in "${REPOS[@]}"; do
  src=$W/mb-$p/projects/PRJ-001
  compgen -G "$src/json/test_ut/DOC-TEST_UT-*.json" >/dev/null || die "$p chưa có đặc tả UT ở $src"
  mkdir -p "$O/masterba/$p"
  cp -r "$src/json" "$src/requirements" "$src/traceability" "$O/masterba/$p/" || die "không chép được kết quả $p"
done
echo "- kết thúc: $(date -Is); repo: ${#REPOS[@]}/${#REPOS[@]}" >> "$O/RUNINFO.md"
log "chạy xong, commit và push $BR"      # dòng log cuối, ghi trước commit để cây sạch khi quay về main
git checkout -q -b "$BR" || die "không tạo được nhánh $BR"
git add results/DevBench || die "git add lỗi"
if git ls-files --cached | grep -E 'codex-home|auth\.json'; then die "có file đăng nhập trong index, KHÔNG push"; fi
git commit -q -m "DevBench: đặc tả UT do công cụ BA sinh, chạy bởi $MEMBER" || die "commit lỗi"
git push -q -u origin "$BR" || die "push lỗi, chạy lại: git push -u origin $BR"
git checkout -q main || die "đã push nhưng không quay về được main"
echo "pushed $BR — mở PR và báo Hào"
