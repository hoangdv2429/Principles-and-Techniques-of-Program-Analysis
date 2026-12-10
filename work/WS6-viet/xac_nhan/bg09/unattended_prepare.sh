#!/bin/bash
set -euo pipefail
cd /home/recollector/work
exec python3 -B work/WS6-viet/xac_nhan/bg09/unattended_prepare.py >> work/WS6-viet/xac_nhan/bg09/logs/unattended/worker.log 2>&1
