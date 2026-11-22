#!/bin/bash
# Build 5 repo Java của DevBench (DevEval @ bb593c1f) bằng JDK 14 trong Docker,
# chạy unit test, đo JaCoCo bằng init script, rồi ghi build_baseline.csv.
#
# Dùng:  work/WS5-luu/build.sh [repo ...]      (mặc định: cả 5 repo)
# Biến môi trường:
#   DEVEVAL       đường dẫn repo DevEval (mặc định: <repo nhóm>/../DevEval)
#   WORK_DIR      nơi chép repo ra để build (mặc định: ~/.cache/ws5-devbench)
#   GRADLE_CACHE  cache Gradle dùng lại giữa các lần chạy (mặc định: ~/.cache/ws5-gradle)
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
DEVEVAL="${DEVEVAL:-$ROOT/../DevEval}"
# Docker (colima) chỉ thấy thư mục trong $HOME, nên không dùng /tmp.
WORK_DIR="${WORK_DIR:-$HOME/.cache/ws5-devbench}"
GRADLE_CACHE="${GRADLE_CACHE:-$HOME/.cache/ws5-gradle}"
IMAGE="ws5-devbench-jdk14"
COMMIT="bb593c1f"

REPOS=("$@")
[ ${#REPOS[@]} -eq 0 ] && REPOS=(idcenter java_heap image-similarity redis-cache Actor_relationship_game)

# DevEval phải ở đúng commit.
if [ ! -d "$DEVEVAL/.git" ]; then
    echo "Chưa có DevEval. Clone trước:"
    echo "  git clone https://github.com/open-compass/DevEval.git $DEVEVAL && git -C $DEVEVAL checkout $COMMIT"
    exit 1
fi
head=$(git -C "$DEVEVAL" rev-parse --short=8 HEAD)
[ "$head" = "$COMMIT" ] || { echo "DevEval đang ở $head, cần $COMMIT"; exit 1; }

docker build -q -t "$IMAGE" "$HERE" >/dev/null
mkdir -p "$WORK_DIR" "$GRADLE_CACHE" "$HERE/logs"

for repo in "${REPOS[@]}"; do
    echo "== $repo"
    src="$DEVEVAL/benchmark_data/java/$repo"
    dst="$WORK_DIR/$repo"
    # Build trên bản sao sạch, không đụng vào DevEval.
    rm -rf "$dst"
    cp -R "$src" "$dst"

    # java_heap tải Gradle từ mirror Tencent, hay bị timeout hoặc tải hỏng.
    # Trên bản sao, đổi sang trang chính thức của Gradle, cùng phiên bản.
    wrapper="$dst/gradle/wrapper/gradle-wrapper.properties"
    if grep -q "mirrors.cloud.tencent.com" "$wrapper"; then
        # -i.bak chạy được cả trên macOS lẫn Linux.
        sed -i.bak 's#https://mirrors.cloud.tencent.com/gradle/#https\\://services.gradle.org/distributions/#' "$wrapper"
        rm -f "$wrapper.bak"
        echo "wrapper đổi từ mirror Tencent sang services.gradle.org (cùng bản $(grep -o 'gradle-[0-9.]*-bin' "$wrapper"))" > "$dst/ws5_note.txt"
    fi

    needs_redis=0
    [ "$repo" = "redis-cache" ] && needs_redis=1

    # Actor_relationship_game gọi TMDB API thật; lấy key từ setup script của repo.
    tmdb_key=""
    if [ -f "$src/setup_shell_script.sh" ]; then
        tmdb_key=$(sed -n 's/^export TMDB_API_KEY=//p' "$src/setup_shell_script.sh")
    fi

    docker run --rm \
        -v "$dst:/repo" \
        -v "$HERE:/ws5:ro" \
        -v "$GRADLE_CACHE:/root/.gradle" \
        -e NEEDS_REDIS="$needs_redis" \
        -e TMDB_API_KEY="$tmdb_key" \
        "$IMAGE" bash /ws5/run_in_container.sh

    cp "$dst/ws5_build.log" "$HERE/logs/${repo}_build.log"
    [ -f "$dst/ws5_test.log" ] && cp "$dst/ws5_test.log" "$HERE/logs/${repo}_test.log"
    cat "$dst/ws5_meta.txt"
done

python3 "$HERE/parse_results.py" "$WORK_DIR" "$HERE/build_baseline.csv" "${REPOS[@]}"
