# BG-09 local log archive

The old published snapshot (1,958 raw files, 72,234,029 bytes) is preserved at commit 91cce711862a65444685598a4badbdc7c108213f; `../receipts/log_archive_baseline.json` identifies every removed Git blob (three ZIPs, manifest and 52 workspace logs). No history rewrite or evidence deletion. The live archive set and verbose logs are now ignored, not pushed at each checkpoint. `llm_calls.tsv` remains tracked.

**Before any resume or audit after pulling the cleanup commit, with the worker stopped:**

    python3 -B work/WS6-viet/xac_nhan/bg09/log_archive.py --restore
    python3 -B work/WS6-viet/xac_nhan/bg09/log_archive.py --verify

Restore retrieves missing baseline files from the immutable parent commit, verifies Git blob IDs/lengths, then verifies ZIP members against SHA256 and restores missing raw files without overwriting local files. Never restore a stale halt marker from a separate older archive into an advanced live run. A partial archive set containing newer data fails closed. The two worker locks are acquired for restore. Existing raw logs may remain local; do not delete or reset the live ledger/checkpoints.

The publisher refreshes local ZIPs at required handoffs and at terminal checkpoints, and records only a small checksum receipt in Git. Local-only logs after the baseline must be preserved on the operator machine or backed up until the final evidence handover. They are not recoverable from Git alone. Deliver the complete new archive and workspace log evidence as one separately reviewed final bundle, not incremental binary commits. Predictions, *.runs.jsonl, final locks, inputs, requests, receipts, specifications and protocol remain tracked. The quarantined recovery evidence is unchanged. Older WS6 experiments are untouched.

BA halt-marker rename reconciliation and raw-byte credential checks remain in force. Offline refresh acquires both worker locks. No model calls or protocol changes.
