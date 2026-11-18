#!/bin/bash
# Kiểm tra view B (gt_tests phải đạt như mã gốc) cho cả 180 instance, trước khi gọi model nhánh B.
. ~/work/tools/e1/common.sh
ok=1
for p in algorand-sdk python-docx; do
  step checkB-$p python3 $T/checkb.py $I/$p.ids.txt $W/checkB/$p $O/checkB-$p.json $I/A-$p.tasks.jsonl || ok=0
done
if [ $ok = 1 ]; then touch $O/checkB.ok; else touch $O/checkB.fail; fi
