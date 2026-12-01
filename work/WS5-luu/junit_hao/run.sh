#!/bin/bash
# Việc 4: đo chính thức JUnit của Hào (work/WS4-hao/junit) bằng build.sh và init script JaCoCo của Việc 2.
#
# Mỗi repo chạy 2 lượt trên bản sao sạch của DevEval @ bb593c1f:
#   truoc: chỉ test gốc của repo;
#   sau:   test gốc + JUnit của Hào (EXTRA_SRC).
# Rồi parse_junit.py ghi ket_qua_ca_ut.csv (từng ca) và do_phu.csv (số test, độ phủ kèm tử/mẫu).
#
# Dùng:  work/WS5-luu/junit_hao/run.sh       (DEVEVAL như build.sh)
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
WS5="$(cd "$HERE/.." && pwd)"
ROOT="$(cd "$WS5/../.." && pwd)"
REPOS=(idcenter java_heap)

WORK_DIR="$HOME/.cache/ws5-junit-truoc" OUT_CSV="$HERE/truoc.csv" LOG_DIR="$HERE/logs/truoc" \
    "$WS5/build.sh" "${REPOS[@]}"

EXTRA_SRC="$ROOT/work/WS4-hao/junit" \
WORK_DIR="$HOME/.cache/ws5-junit-sau" OUT_CSV="$HERE/sau.csv" LOG_DIR="$HERE/logs/sau" \
    "$WS5/build.sh" "${REPOS[@]}"

python3 "$HERE/parse_junit.py" "$HOME/.cache/ws5-junit-truoc" "$HOME/.cache/ws5-junit-sau" "$HERE" "${REPOS[@]}"
