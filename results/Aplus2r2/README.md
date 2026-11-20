# Aplus2r2 — A+ lượt 2 (45 instance)

Lượt lặp thứ hai của nhánh A+ trên đúng 45 instance của `results/Aplus2`. Đầu vào là `results/Aplus2/Aplus.tasks.jsonl`,
tức cùng đặc tả UT do master-ba viết ở lượt 1 (không chạy lại master-ba), cùng model gpt-6.1-sol high, Codex 0.161.0.
Mục đích: A+ có 2 lượt như A (E1, E1r2), để so A+ với A công bằng và đo độ dao động giữa các lượt của A+.

Chạy trên máy thành viên: `JOB=aplus2r2 MEMBER=<tên> bash ~/work/tools/aplus/gen_only.sh` (xem `HANDOFF.md`).
Đánh giá mutation trên máy chính, run-id `Aplus2r2-<project>`.
