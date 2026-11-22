#!/bin/bash
# Chạy bên trong container ws5-devbench-jdk14, với bản sao repo ở /repo.
# Ghi kết quả vào /repo/ws5_meta.txt để parse_results.py đọc.
set -u
cd /repo
chmod +x gradlew

GRADLE="./gradlew --no-daemon --console=plain -I /ws5/jacoco.init.gradle"

# redis-cache cần Redis đang chạy (giống unit_test_script.sh của repo).
if [ "${NEEDS_REDIS:-0}" = "1" ]; then
    redis-server --daemonize yes >/dev/null
fi

# Bước 1: biên dịch main + test. build_ok = bước này thành công.
$GRADLE testClasses > /repo/ws5_build.log 2>&1
build_rc=$?

# Bước 2: chạy unit test và báo cáo JaCoCo, đo thời gian.
test_rc=-1
secs=""
if [ $build_rc -eq 0 ]; then
    start=$(date +%s.%N)
    $GRADLE test jacocoTestReport > /repo/ws5_test.log 2>&1
    test_rc=$?
    end=$(date +%s.%N)
    secs=$(awk -v a="$start" -v b="$end" 'BEGIN{printf "%.1f", b-a}')
fi

jdk=$(java -version 2>&1 | grep -o 'version "[^"]*"' | tr -d '"' | cut -d' ' -f2)
{
    echo "build_rc=$build_rc"
    echo "test_rc=$test_rc"
    echo "seconds=$secs"
    echo "jdk=$jdk"
} > /repo/ws5_meta.txt
