# TASK · Lê Hoàng Duy · WS7 số liệu vận hành và độ ổn định

Thư mục: `work/WS7-duy/` · Nhánh: `ws7-duy`. Đọc `AGENTS.md` trước. Mọi việc chỉ cần Python đọc file có sẵn, không chạy benchmark.

## Việc 1 · Bảng vận hành v1 (hạn 22/11)

- Đầu vào, trong từng thư mục `results/E1/`, `results/E1r2/`, `results/Aplus/`, `results/Aplus2/` (thêm Aplus2r2, E2 khi có):
  - `timings.tsv`: thời gian từng bước, cột `secs` dạng `H:MM:SS`.
  - `quota.tsv`: mỗi instance một dòng, gồm `total_tokens`, `calls_est`, `primary_5h_used_pct`, `secondary_week_used_pct`.
  - `quota_events.tsv`.
  - `llm_calls.tsv`: lượt gọi công cụ BA, chỉ có ở A+.
- Bảng phải trả lời:
  1. Thời gian sinh test và thời gian chấm, theo thí nghiệm và project.
  2. Số lượt gọi và số token trung bình mỗi instance.
  3. Mỗi 10 instance tốn bao nhiêu phần trăm hạn mức khung 5 giờ và hạn mức tuần.
  4. Công cụ BA: thời gian, token, số lượt gọi mỗi feature, số lượt lỗi.
- Đầu ra: `work/WS7-duy/ops.py`, `work/WS7-duy/ops_table.csv`, `work/WS7-duy/ops.md`. Trong `ops.md` ghi cách hiểu từng cột log; phần trăm hạn mức là số cộng dồn nên phải lấy chênh lệch.
- Xong khi: chạy `python work/WS7-duy/ops.py` ra đúng các bảng trong `ops.md`.

## Việc 2 · Kiểm chứng độc lập độ ổn định 2 lượt E1 (hạn 23/11)

- Đầu vào: `results/E1/runs/*/*/th/instances.jsonl` và `results/E1r2/runs/*/*/th/instances.jsonl`. Không mở `results/E1rep/` trước khi có số của mình (`AGENTS.md`, quy tắc 6).
- Tự viết `work/WS7-duy/stability.py`, tính:
  - tỷ lệ instance có Pass trùng nhau giữa 2 lượt, theo nhánh;
  - tỷ lệ instance có KillComplete trùng nhau giữa 2 lượt, theo nhánh;
  - số instance mà chênh lệch A–B đổi chiều giữa 2 lượt (tự định nghĩa và ghi rõ);
  - số instance mà B hơn A ở cả 2 lượt.
- Sau đó mới đối chiếu với `results/E1rep/RESULTS.md`: trùng Pass 94–96%, trùng KillComplete 89–93%, 25 instance đổi chiều, 5 instance B hơn A ở cả 2 lượt. Chỗ nào khác thì chỉ ra do định nghĩa hay do lỗi.
- Đầu ra: `work/WS7-duy/stability.md`.

## Việc 3 · So A+ với mức dao động (hạn 24/11, sau khi A+ mẫu vừa chấm xong)

- Câu hỏi: trên cùng 45 instance, A+ khác A nhiều hơn mức hai lượt A khác nhau hay không?
- So số instance A+ khác A lượt 1 với số instance A lượt 1 khác A lượt 2, cho cả Pass và KillComplete. Khi có A+ lượt 2 thì làm thêm phép so A+ lượt 1 với A+ lượt 2.
- Đầu ra: `work/WS7-duy/aplus_vs_noise.py` và `work/WS7-duy/aplus_vs_noise.md`. Ghi rõ với cỡ mẫu này kết luận được đến đâu.

## Việc 4 · Slide M2 (hạn 24/11)

- 1–2 slide và lời nói khoảng 2–3 phút: chi phí vận hành và mức dao động giữa các lượt. Đặt ở `work/WS7-duy/m2/`.

## Việc 5 · Gói gán nhãn E2 (hạn chiều 23/11; **khi đủ điều kiện thì làm trước Việc 3 và 4**)

Hoàng giao ngày 22/11. Ngoại lệ quy tắc 1 (`AGENTS.md`): Hoàng cho AI trên máy chính thêm việc này vào TASK.

- **Điều kiện bắt đầu:** `work/WS2-hien/e2-protocol.md` đã gộp vào `main`. Chưa gộp thì không mở E2, E2ctrl. Chạy `git pull origin main` trước khi làm.
- **Vai trò:** người chuẩn bị, không gán nhãn. Đây là ngoại lệ của quy tắc 7: Duy được mở hai lượt, nhưng **không chia sẻ** kết quả, số đếm theo lượt, seed hay bảng giải mã (kể cả trong chat, tên commit, slide) trước khi nhãn được chốt.
- **Đầu vào:** giao thức E2, khung `work/WS1-hoang/e2-khung.md` (S2–S5), `results/E2/`, `results/E2ctrl/`.
- **Các bước:**
  1. Viết `work/WS7-duy/e2_pack.py`. Thử trên E1 và E1r2 (coi như hai lượt) trước khi chạy trên E2.
  2. Sinh `seed = secrets.randbits(128)` và `salt = secrets.token_hex(16)`, giữ ngoài repo. Commit và push `work/WS7-duy/e2-seed.sha256`, là SHA-256 của chuỗi `<seed>:<salt>`, **trước khi trộn**. Không ghi seed vào script.
  3. Chạy bước thống kê chưa có nhãn bằng `work/WS2-hien/e2_analysis.py` theo giao thức. Kết quả giữ ngoài repo. Chỉ báo Hoàng nếu script dừng vì lỗi dữ liệu, và không kèm số.
  4. Tạo gói `work/WS7-duy/e2-goi/`: mỗi ca trượt của hai lượt là một file theo mã ẩn danh, đánh mã sau khi trộn, kèm một CSV nhãn trống.
     - Kịch bản lấy từ `requirement` trong `results/E2/inputs/Bbuggy.tasks.jsonl`. `exec.jsonl` nối bằng `item_id`.
     - Chỉ chép: mã ẩn danh, `instance_id`, kịch bản, diff của mutant, mã test, `per_step` (`text`, `result`, `error`), `stdout_tail`.
     - Làm sạch theo S4 ở cả `error` và `stdout_tail`: ngày giờ chấm, thời lượng, tên run, đường dẫn chứa tên lượt. Giữ nguyên assertion, giá trị mong đợi và giá trị thực tế.
  5. Quét gói: không còn ngày giờ chấm, tên run, `Bbuggy`, `E2ctrl`. Đạt thì push, mở PR, báo Hiền và Hoàng.
  6. **Sau khi** `work/WS2-hien/e2_labels_agreed.csv` đã gộp vào `main`: push seed, salt và `work/WS7-duy/e2-key.csv` (cột `ma_an,luot,instance_id`; `luot` là `treat` hoặc `ctrl`), rồi báo Hiền.
- **Xong khi:** gói qua bước quét, hash seed có trước gói trong lịch sử git, và sau khi công bố thì seed cùng script dựng lại đúng gói và bảng giải mã.

## Sản phẩm cuối

`work/WS7-duy/README.md` liệt kê các sản phẩm trên, ngày làm, và phần nào dùng AI.
