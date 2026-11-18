#!/bin/bash
# Xem nhanh tiến độ E1.
O=$HOME/work/results/E1
echo "== bước đã xong: $(ls $O/*.done 2>/dev/null | wc -l)"; tail -8 $O/timings.tsv 2>/dev/null
echo "== checkB: $(ls $O/checkB.ok $O/checkB.fail 2>/dev/null)"
echo "== prediction: A $(cat $HOME/r2t-work/E1/gen/A/*/predictions.jsonl 2>/dev/null | wc -l)/180, B $(cat $HOME/r2t-work/E1/gen/B/*/predictions.jsonl 2>/dev/null | wc -l)/180"
echo "== hạn mức (dòng cuối quota.tsv):"; tail -1 $O/quota.tsv 2>/dev/null | cut -f2,3,8,9
echo "== sự kiện hạn mức:"; tail -3 $O/quota_events.tsv 2>/dev/null
