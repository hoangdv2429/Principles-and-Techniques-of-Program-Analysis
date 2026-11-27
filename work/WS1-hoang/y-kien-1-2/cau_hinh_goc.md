# Cấu hình gốc và cách làm lần chạy ý kiến 1–2

Ghi 26/11/2026, trước khi sinh test. Nguồn: `results/E2/RUNINFO.md`, `results/E2ctrl/RUNINFO.md`, `results/E2/README.md`, `tools/overnight/gen.py`, `tools/overnight/drive.py`, `tools/overnight/viewb.py`, `Req2Test-Bench/req2test/inference/{prompt,run_agent}.py`.

## Cấu hình cũ (giữ nguyên)

| Mục | Giá trị | Nguồn |
|---|---|---|
| Codex | 0.161.0, `~/work/tools/codex` | RUNINFO |
| Model, reasoning | gpt-6.1-sol, `model_reasoning_effort=high` | `gen.py` (`MODEL`, `EFFORT`, `CODEX_ARGS`) |
| Cờ Codex, sandbox, mạng | nguyên `CODEX_ARGS` và các `--allow`, `--bind` của `gen.py` | `gen.py` |
| Req2Test-Bench | `c0d7138` | RUNINFO |
| Seed | Codex không có seed. Seed chỉ dùng khi lấy mẫu B-norun (20261126) | — |
| Instance, mutant E2 | 30 task `results/E2/inputs/Bbuggy.tasks.jsonl`; mutant theo `results/E2/inputs/mutants.json` (áp theo byte bằng `viewb.apply_mutant`) | `results/E2/README.md` |
| View | E2: view B + mutant (`viewb.materialize_bbuggy`); E2ctrl: view B (`viewb.materialize_b`) | `drive.py` |
| Task B-norun | task B gốc của E1, `results/E1/inputs/B-python-docx.tasks.jsonl` | — |
| Chấm | `req2test evaluate --metrics all --workers 3`, như E1 và `tools/aplus/eval_aplus2.sh` | — |

**Khác biệt máy:**
- E2 cũ sinh trên máy của thành viên "zeki" (Linux 6.8.0, 16 luồng).
- E2ctrl cũ sinh trên máy chính (WSL2, 12 luồng).
- Lần này cả ba nhánh sinh trên máy chính. So E2p với E2 cũ vì vậy lẫn thêm khác biệt máy; so E2pctrl với E2ctrl cũ thì cùng máy.

## Cách làm mà không sửa `tools/` hay bản clone

Hoàng duyệt ngày 26/11/2026, 00:4x.

- **`gen_yk.py`:** nạp `tools/overnight/gen.py` nguyên vẹn, chỉ đổi `gen.HERE` sang thư mục này. Nhờ vậy `gen.py` gọi `drive.py` ở đây, là symlink tới `drive_yk.py`. Model, cờ Codex, cơ chế chờ hạn mức và cách ly lượt bị chặn giữ nguyên.
- **`drive_yk.py`:** giống `tools/overnight/drive.py`.
  - **E2p:** `materialize_bbuggy` (view B + mutant). Thay `run_agent.build_prompt` bằng bản đổi **hai** câu "run and pass against the unmodified production code" (Hoàng chọn đổi cả hai). Xem `prompt_e2p.diff`.
  - **E2pctrl:** `materialize_b` (code đúng), cùng prompt E2p.
  - **Bnorun:** `materialize_b`, prompt gốc. Thay `run_agent.sandbox` để thêm vào danh sách `hide` (tmpfs rỗng, chỉ đọc) thư mục `usr/local/lib/python3.12/site-packages/behave` của rootfs runtime python-docx, tại đúng chỗ mount trong sandbox.
    - Lệnh chạy test của agent đi qua runner của pack, mà runner này dựng sandbox lồng từ chính rootfs đó, nên `behave` và `python -m behave` đều không import được.
    - Shim PATH không chặn được `python -m behave`.
    - `req2test evaluate` không dùng `drive_yk.py`, nên môi trường chấm không đổi.
- **Đầu ra thô:** `~/r2t-work/{E2p,E2pctrl,Bnorun}/` (gen, log) và `~/.req2test/runs/<run-id>` (chấm). Commit vào `y-kien-1-2/`: prediction, `instances.jsonl`, `mutation/` của run và bảng số. Không ghi vào `results/`.
