# BG-09 compact log publication

Three ZIPs contain raw BA, generation and operations logs with original relative paths and exact bytes. manifest.jsonl records SHA256 and size. llm_calls.tsv remains directly readable. Runtime paths are retained locally, ignored by Git, and restored from archives in a fresh checkout:

    python3 -B work/WS6-viet/xac_nhan/bg09/log_archive.py --restore

Run restore before any preflight, resume or offline audit in a fresh checkout. Existing raw files are never overwritten. The existing publisher refreshes and verifies the archives at each normal checkpoint and applies the existing credential-pattern checks to raw bytes before compression. Worker.log and continuous.log remain local-only, as before; tracked snapshots and event journals are included. Receipts, requests, runs, predictions, specifications and frozen protocol are not moved. Git history is not rewritten. No model calls are made by this utility.

AI-assisted packaging only; Viet reviews. No change to experimental protocol.

BA halt markers may legitimately be renamed to `halt.quota-resumed-*.json` or `halt.infrastructure-resumed-*.json` in the same feature directory. Refresh accepts this only if the new file matches the previous archived SHA256 and byte count. Do not restore a stale halt marker into a live checkout. All other missing paths remain hard errors. For a stopped worker, `log_archive.py --refresh` acquires both worker locks and repacks offline.
