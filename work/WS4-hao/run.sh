#!/bin/bash
# WS4 · Việc 4: chạy JUnit chuyển từ ca UT của công cụ BA trên repo DevBench, đo JaCoCo.
#
# Build và đo theo đúng cách của Lưu (WS5), chỉ đọc, không sửa file nào của Lưu:
#   work/WS5-luu/Dockerfile            môi trường JDK 14
#   work/WS5-luu/run_in_container.sh   testClasses, rồi test + jacocoTestReport
#   work/WS5-luu/jacoco.init.gradle    bật JaCoCo, không sửa file build của repo
# Khác build.sh của Lưu ở 2 chỗ: chép thêm JUnit của WS4 vào lượt "sau", và ghi kết quả vào
# work/WS4-hao/ thay vì work/WS5-luu/.
#
# Với mỗi repo, 2 lượt trên bản sao sạch của DevEval @ bb593c1f:
#   truoc: chỉ test gốc của repo (đối chiếu với work/WS5-luu/build_baseline.csv);
#   sau:   test gốc + work/WS4-hao/junit/<repo>/src.
# Kết quả: rq1_devbench.csv, do_phu.csv, logs/ trong work/WS4-hao/.
#
# Dùng:  work/WS4-hao/run.sh [repo ...]      (mặc định: idcenter java_heap)
# Biến môi trường:
#   DEVEVAL       đường dẫn repo DevEval (mặc định: <repo nhóm>/../DevEval)
#   WORK_DIR      nơi chép repo ra để build (mặc định: ~/.cache/ws4-devbench)
#   GRADLE_CACHE  cache Gradle (mặc định: ~/.cache/ws4-gradle)
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
LUU="$ROOT/work/WS5-luu"
DEVEVAL="${DEVEVAL:-$ROOT/../DevEval}"
WORK_DIR="${WORK_DIR:-$HOME/.cache/ws4-devbench}"
GRADLE_CACHE="${GRADLE_CACHE:-$HOME/.cache/ws4-gradle}"
IMAGE="ws5-devbench-jdk14"
COMMIT="bb593c1f"

REPOS=("$@")
[ ${#REPOS[@]} -eq 0 ] && REPOS=(idcenter java_heap)

# Đường dẫn cho docker -v: trên Windows (Git Bash) cần dạng E:/..., trên Linux/macOS giữ nguyên.
hostpath() { if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else echo "$1"; fi; }

if [ ! -d "$DEVEVAL/.git" ]; then
    echo "Chưa có DevEval. Clone trước:"
    echo "  git clone https://github.com/open-compass/DevEval.git $DEVEVAL && git -C $DEVEVAL checkout $COMMIT"
    exit 1
fi
head=$(git -C "$DEVEVAL" rev-parse --short=8 HEAD)
[ "$head" = "$COMMIT" ] || { echo "DevEval đang ở $head, cần $COMMIT"; exit 1; }

docker build -q -t "$IMAGE" "$(hostpath "$LUU")" >/dev/null
mkdir -p "$WORK_DIR" "$GRADLE_CACHE" "$HERE/logs"

for repo in "${REPOS[@]}"; do
    [ -d "$HERE/junit/$repo/src" ] || { echo "Không có $HERE/junit/$repo/src"; exit 1; }
    for lan in truoc sau; do
        echo "== $repo · $lan"
        dst="$WORK_DIR/$repo-$lan"
        rm -rf "$dst"
        mkdir -p "$dst"
        # Lấy repo thẳng từ git của DevEval, đúng commit. core.autocrlf=false để giữ LF:
        # Git cho Windows mặc định autocrlf=true, gradlew thành CRLF và không chạy được trong Linux.
        git -C "$DEVEVAL" -c core.autocrlf=false archive "$COMMIT" "benchmark_data/java/$repo" \
            | tar -x -C "$dst" --strip-components=3

        # Như build.sh của Lưu: java_heap tải Gradle từ mirror Tencent, đổi sang trang chính thức, cùng bản.
        wrapper="$dst/gradle/wrapper/gradle-wrapper.properties"
        if grep -q "mirrors.cloud.tencent.com" "$wrapper"; then
            sed -i.bak 's#https://mirrors.cloud.tencent.com/gradle/#https\\://services.gradle.org/distributions/#' "$wrapper"
            rm -f "$wrapper.bak"
        fi

        if [ "$lan" = "sau" ]; then
            cp -R "$HERE/junit/$repo/src/." "$dst/src/"
        fi

        # MSYS_NO_PATHCONV: Git Bash trên Windows không đổi /repo, /ws5 thành đường dẫn Windows.
        # tr -d '\r': trên Windows, bản checkout của script Lưu có thể là CRLF (core.autocrlf);
        # bỏ \r vào file tạm trong container rồi chạy, không sửa file của Lưu. Không dùng "| bash"
        # vì Gradle đọc stdin và nuốt mất phần còn lại của script.
        MSYS_NO_PATHCONV=1 docker run --rm \
            -v "$(hostpath "$dst"):/repo" \
            -v "$(hostpath "$LUU"):/ws5:ro" \
            -v "$(hostpath "$GRADLE_CACHE"):/root/.gradle" \
            -e NEEDS_REDIS=0 \
            "$IMAGE" bash -c "tr -d '\r' < /ws5/run_in_container.sh > /tmp/ws5_run.sh && bash /tmp/ws5_run.sh"

        cp "$dst/ws5_build.log" "$HERE/logs/${repo}_${lan}_build.log"
        [ -f "$dst/ws5_test.log" ] && cp "$dst/ws5_test.log" "$HERE/logs/${repo}_${lan}_test.log"
        cat "$dst/ws5_meta.txt"
    done
done

# Trên Windows, python3 có thể chỉ là lối tắt của Microsoft Store: thử python3 rồi python.
PY=python3
"$PY" -c "" 2>/dev/null || PY=python
"$PY" "$HERE/parse_rq1.py" "$WORK_DIR" "$HERE" "${REPOS[@]}"
