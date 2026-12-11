#!/bin/bash
cd /home/recollector/work || exit 1
exec .venv/bin/python -B work/WS6-viet/xac_nhan/bg09/continuous.py >> work/WS6-viet/xac_nhan/bg09/logs/unattended/continuous.log 2>&1
