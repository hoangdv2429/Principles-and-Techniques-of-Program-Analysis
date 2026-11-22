# E2ctrl — lượt đối chứng của E2 (30 instance)

Mốc chính của E2 theo khung `work/WS1-hoang/e2-khung.md` (mục 1, commit `514b2bd`).

- **Instance và task:** đúng 30 instance của E2. Task là `results/E2/inputs/Bbuggy.tasks.jsonl`, giống hệt task B của E1 (đã kiểm từng instance).
- **View:** view B trên **code đúng**, nhánh `B` của `tools/overnight/drive.py`, không cài mutant. Lượt đối chứng và E2 chỉ khác nhau ở chỗ có mutant hay không.
- **Cấu hình:** Codex 0.161.0, gpt-6.1-sol, reasoning high, ChatGPT Plus, giống E1 và E2. Không dùng lượt reset hạn mức.
- **Chạy trên máy chính**, tài khoản Plus của Hoàng. Đây là ngoại lệ quy tắc 4 của `AGENTS.md`, ghi trong khung mục 1.
  - Sinh test: `JOB=e2ctrl MEMBER=hoang bash tools/aplus/gen_only.sh`.
  - Chấm: `EXP=E2ctrl bash tools/aplus/eval_aplus2.sh`, run-id `E2ctrl-<project>`.
- **Thứ tự:** đóng gói và chạy sau khi khung đã commit (`514b2bd`), và trước khi bất kỳ ai mở kết quả E2.
- **Kết quả** khoá cùng E2 (`AGENTS.md`, quy tắc 7) cho tới khi `work/WS2-hien/e2-protocol.md` được gộp.
