# Rà soát độc lập phân tích A+ (TASK WS2, Việc 3)

Người làm: Nguyễn Thị Thu Hiền. Ngày: 02/12/2026. Trạng thái: **AI soạn, Hiền đã duyệt 02/12/2026**.

## 1. Phạm vi và cách làm

- Đầu vào: `results/Aplus2/runs/Aplus2-*/*/th/instances.jsonl` (A+ mẫu vừa, 45 instance); `results/E1/runs/E1-A-*/*/th/instances.jsonl` và `results/E1r2/runs/E1r2-A-*/*/th/instances.jsonl` (A, hai lượt, cùng 45 instance).
- Script: `work/WS2-hien/aplus_recompute.py`. Chạy từ thư mục gốc repo:

  ```
  python work/WS2-hien/aplus_recompute.py
  ```

- Script chỉ đọc `instances.jsonl`, tự đếm `passed` và `kill_complete`, tự tính McNemar chính xác. Không dùng `tools/aplus/compare.py`, không đọc kết quả có sẵn trước khi in số (AGENTS.md, quy tắc 6). Sau khi có số mới đọc `tools/aplus/compare.py` và `work/WS7-duy/aplus_vs_noise.md` (trên `origin/main`) để đối chiếu (mục 3).
- B1/B2 (nhánh B, hai lượt) chỉ để tham chiếu; TASK Việc 3 chỉ yêu cầu A và A+.

## 2. Kết quả

### 2.1. Số đạt

| Chỉ số | Phạm vi | A1 | A2 | A+ | B1 | B2 |
|---|---|---:|---:|---:|---:|---:|
| Pass | tất cả (45) | 37/45 = 82,2% | 36/45 = 80,0% | 37/45 = 82,2% | 42/45 = 93,3% | 42/45 = 93,3% |
| Pass | algorand-sdk (21) | 20/21 = 95,2% | 19/21 = 90,5% | 19/21 = 90,5% | 21/21 = 100% | 21/21 = 100% |
| Pass | python-docx (24) | 17/24 = 70,8% | 17/24 = 70,8% | 18/24 = 75,0% | 21/24 = 87,5% | 21/24 = 87,5% |
| KillComplete | tất cả (45) | 20/45 = 44,4% | 22/45 = 48,9% | 23/45 = 51,1% | 21/45 = 46,7% | 25/45 = 55,6% |
| KillComplete | algorand-sdk (21) | 11/21 = 52,4% | 11/21 = 52,4% | 11/21 = 52,4% | 10/21 = 47,6% | 13/21 = 61,9% |
| KillComplete | python-docx (24) | 9/24 = 37,5% | 11/24 = 45,8% | 12/24 = 50,0% | 11/24 = 45,8% | 12/24 = 50,0% |

### 2.2. Cặp lệch A+ so với A

`A+ only` = A+ đạt, A trượt; `A only` = A đạt, A+ trượt. p là McNemar chính xác hai phía, chỉ để đọc chiều, không phải phép kiểm định đã đăng ký trước.

| Chỉ số | So với | A+ only | A only | Cả hai | Không | p |
|---|---|---:|---:|---:|---:|---:|
| Pass | A1 | 1 | 1 | 36 | 7 | 1,000 |
| Pass | A2 | 2 | 1 | 35 | 7 | 1,000 |
| KillComplete | A1 | 4 | 1 | 19 | 21 | 0,375 |
| KillComplete | A2 | 2 | 1 | 21 | 21 | 1,000 |

### 2.3. Instance lệch

- **Pass, A+ so với A1**: A+ only = `python-docx/features/tbl-merge-cells.feature:42`; A only = `algorand-sdk/features/unit/v2algodclient_paths.feature:34`.
- **Pass, A+ so với A2**: A+ only = `algorand-sdk/features/unit/atomic_transaction_composer.feature:7`, `python-docx/features/tbl-merge-cells.feature:42`; A only = `algorand-sdk/features/unit/v2algodclient_paths.feature:34`.
- **KillComplete, A+ so với A1**: A+ only = `algorand-sdk/features/unit/atomic_transaction_composer.feature:7`, `python-docx/features/doc-settings.feature:18`, `python-docx/features/doc-settings.feature:28`, `python-docx/features/hdr-header-footer.feature:79`; A only = `algorand-sdk/features/unit/v2algodclient_paths.feature:34`.
- **KillComplete, A+ so với A2**: A+ only = `algorand-sdk/features/unit/atomic_transaction_composer.feature:7`, `python-docx/features/doc-settings.feature:28`; A only = `algorand-sdk/features/unit/v2algodclient_paths.feature:34`.

## 3. Đối chiếu với `tools/aplus/compare.py` và kết quả có sẵn

- `tools/aplus/compare.py` tính A1, A2, A+, B1, B2, in bảng Pass/KillComplete và các metric khác, McNemar A+ so với A1/A2/B1, kèm bootstrap theo cụm feature. Script hard-code `R = ~/.req2test/runs` và import `analyze` từ `~/work/tools/e1`, nên **không chạy được trên máy này**. Vì vậy không có đầu ra `compare.py` cục bộ để đối chiếu nguyên bản.
- Kết quả gần nhất có sẵn là `work/WS7-duy/aplus_vs_noise.md` (trên `origin/main`; WS7, phân tích A+ so với dao động giữa các lượt; dùng P1 = `Aplus2`, P2 = `Aplus2r2`). Các ô trùng với phép tính của mình **khớp toàn bộ**:
  - Pass: A1 37/45, A2 36/45, P1 37/45.
  - KillComplete: A1 20/45, A2 22/45, P1 23/45.
  - Cặp lệch P1–A1: Pass 1/1; KC 4/1. P1–A2: Pass 2/1; KC 2/1.
- **Khác phạm vi; các ô Pass/KC trùng khớp, các metric khác chưa đối chiếu**: `compare.py` và file của Duy có thêm B, P2 và các phép bootstrap/kiểm định khác; Việc 3 chỉ yêu cầu A (E1, E1r2) và A+ (Aplus2).
- Tham chiếu ngoài phạm vi: file của Duy ghi P2 = 34/45 Pass, 19/45 KC; A+ dao động giữa hai lượt nhiều hơn A (Pass 7/45, KC 10/45). Đây là ngữ cảnh để đọc kết quả, không phải số của lần rà soát này.

## 4. Đọc kết quả

- **A+ so với A1**: Pass 37/45 so với 37/45, 1 cặp lệch mỗi chiều, p = 1,000. KillComplete 23/45 so với 20/45, 4 cặp A+ only / 1 cặp A only, p = 0,375.
- **A+ so với A2**: Pass 37/45 so với 36/45, 2 cặp A+ only / 1 cặp A only, p = 1,000. KillComplete 23/45 so với 22/45, 2 cặp A+ only / 1 cặp A only, p = 1,000.
- Với n = 45 và số cặp lệch nhỏ (mỗi chiều 1–4 cặp; tổng 2–5 cặp), **không phát hiện được khác biệt** giữa A+ và A ở cả Pass và KillComplete. Không được viết "A+ không giúp gì" hay "A+ làm kém đi"; chỉ được viết "không phát hiện được khác biệt với n = 45".
- Chiều của các cặp lệch không nhất quán: so với A1, A+ có 4 cặp KC only và 1 cặp A only; so với A2, A+ có 2 cặp KC only và 1 cặp A only. Ở Pass: so với A1, mỗi chiều 1 cặp; so với A2, A+ only 2 cặp và A only 1 cặp. Không có bằng chứng về một hiệu ứng một chiều.
- A+ chỉ có một lượt. Theo chính file của Duy, A+ tự dao động giữa hai lượt nhiều hơn A (7/45 Pass, 10/45 KC so với 1/45 và 2/45). Vì vậy so một lượt A+ với một lượt A là phép so yếu; các chênh lệch 1–4 cặp theo một chiều nằm trong mức dao động đã quan sát.

## 5. Sai khác và giới hạn

- **Không chạy được `compare.py`** trên máy này (đường dẫn và import chỉ có trên máy chính); đã đối chiếu với kết quả của Duy, không đối chiếu với đầu ra gốc của `compare.py`.
- **A+ một lượt**, A hai lượt; không gộp trung bình thành một phép kiểm định.
- **Mẫu A+ chọn theo A1** (phân tầng fail / pass chưa đủ KC / đủ KC), nên A+ và A1 không phải hai mẫu ngẫu nhiên độc lập.
- **Khác máy, tài khoản, ngày** giữa A và A+; với algorand-sdk, A+ còn thấy thêm các scenario khác của cùng feature qua đặc tả UT (`DECISIONS.md`, 19/11). Không quy toàn bộ khác biệt cho đặc tả UT.
- **B1/B2 chỉ tham chiếu**: B pass cao hơn A/A+ rõ rệt (42/45), nhưng KC trung bình hai lượt B = 23/45, ngang A+ (23/45); B2 25/45 cao hơn còn B1 21/45 thấp hơn. Không dùng B để kết luận cho Việc 3.
- Mọi số đọc từ `instances.jsonl`; không đọc prediction hay log chấm.

## 6. Phần dùng AI (quy tắc 11)

AI (Claude Code, máy của Hiền) viết `aplus_recompute.py`, chạy script, đọc `tools/aplus/compare.py` và `work/WS7-duy/aplus_vs_noise.md` sau khi đã có số, rồi soạn file này. Hiền đã duyệt số và kết luận ngày 02/12/2026.
