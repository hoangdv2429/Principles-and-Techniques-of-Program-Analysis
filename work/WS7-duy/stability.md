# Độ ổn định giữa 2 lượt E1: kiểm chứng độc lập (WS7, việc 2)

Người làm: Lê Hoàng Duy · Ngày: 21/11/2026 · Script: `work/WS7-duy/stability.py`

Chạy lại từ thư mục gốc repo:

```sh
python work/WS7-duy/stability.py          # in bảng, cập nhật phần bảng dưới đây
python work/WS7-duy/stability.py --check  # kiểm tra bảng dưới đây đúng là số script chạy ra
```

## Đầu vào

- Lượt 1: `results/E1/runs/*/*/th/instances.jsonl`. Lượt 2: `results/E1r2/runs/*/*/th/instances.jsonl`.
- Hai lượt cùng đầu vào, cùng model và cấu hình, chỉ khác lần gọi model.
- Nhánh (A hoặc B) lấy từ tên run `E1*-<nhánh>-<project>-cNN`. Ghép hai lượt theo (nhánh, `instance_id`).
- Dùng hai cột `passed` và `kill_complete` (KillComplete, viết tắt KC).

Quy trình độc lập (`AGENTS.md`, quy tắc 6): script này viết và chạy ra số trước. Chỉ sau đó mới mở `results/E1rep/RESULTS.md` và `tools/e1/repeats.py` để đối chiếu (mục "Đối chiếu" ở cuối).

## Định nghĩa (chốt trước khi tính)

- **Trùng:** cùng một nhánh, cùng một instance, giá trị `passed` (hoặc `kill_complete`) của lượt 1 bằng lượt 2. Tỷ lệ trùng = số instance trùng / số instance ghép được.
  - Kèm khoảng tin cậy 95% (Wilson) và Cohen's κ. κ cho biết mức trùng vượt mức trùng do ngẫu nhiên bao nhiêu. Khi gần như mọi instance cùng đạt, tỷ lệ trùng cao nhưng κ thấp, như Pass của nhánh B.
- **Chênh lệch A–B của một instance trong một lượt:** d = chỉ số của A − chỉ số của B.
  - Với Pass và KC, d nhận giá trị −1, 0 hoặc 1.
  - Thêm điểm gộp Pass+KC (0, 1 hoặc 2) để xem thứ bậc mịn hơn.
  - d₁ là của lượt 1, d₂ là của lượt 2.
- **Đổi chiều:** dấu của d₁ khác dấu của d₂, với ba dấu là âm, 0 và dương. Định nghĩa này gồm cả trường hợp một lượt hoà còn lượt kia có bên hơn. Đây là số chính để so với `RESULTS.md`.
  - **Đổi chiều chặt:** d₁·d₂ < 0, tức lượt này A hơn, lượt kia B hơn.
  - **Đổi chiều nới:** d₁ ≠ d₂. Chỉ khác "đổi chiều" ở điểm gộp Pass+KC.
- **B hơn A ở cả 2 lượt:** d₁ < 0 và d₂ < 0. Tương tự cho A hơn B ở cả 2 lượt.

## Kết quả

<!-- BEGIN stability.py -->
Số instance ghép được giữa 2 lượt: nhánh A: 180 (chỉ có ở lượt 1: 0, chỉ ở lượt 2: 0); nhánh B: 180 (chỉ có ở lượt 1: 0, chỉ ở lượt 2: 0).

### Bảng 1. Tỷ lệ instance có kết quả trùng nhau giữa 2 lượt

| Chỉ số | Nhánh | Project | n | Trùng | KTC 95% (Wilson) | κ | Số đạt lượt 1 → lượt 2 | Đạt→trượt / trượt→đạt |
|---|---|---|---|---|---|---|---|---|
| Pass | A | tất cả | 180 | 173/180 = 96.1% | [92.2; 98.1] | 0.82 | 158 → 159 | 3 / 4 |
| Pass | A | algorand-sdk | 57 | 53/57 = 93.0% | [83.3; 97.2] | 0.46 | 53 → 53 | 2 / 2 |
| Pass | A | python-docx | 123 | 120/123 = 97.6% | [93.1; 99.2] | 0.90 | 105 → 106 | 1 / 2 |
| Pass | B | tất cả | 180 | 170/180 = 94.4% | [90.1; 97.0] | 0.35 | 173 → 171 | 6 / 4 |
| Pass | B | algorand-sdk | 57 | 57/57 = 100.0% | [93.7; 100.0] | nan | 57 → 57 | 0 / 0 |
| Pass | B | python-docx | 123 | 113/123 = 91.9% | [85.7; 95.5] | 0.33 | 116 → 114 | 6 / 4 |
| KC | A | tất cả | 180 | 168/180 = 93.3% | [88.7; 96.1] | 0.87 | 86 → 90 | 4 / 8 |
| KC | A | algorand-sdk | 57 | 51/57 = 89.5% | [78.9; 95.1] | 0.79 | 25 → 29 | 1 / 5 |
| KC | A | python-docx | 123 | 117/123 = 95.1% | [89.8; 97.7] | 0.90 | 61 → 61 | 3 / 3 |
| KC | B | tất cả | 180 | 161/180 = 89.4% | [84.1; 93.1] | 0.79 | 94 → 99 | 7 / 12 |
| KC | B | algorand-sdk | 57 | 47/57 = 82.5% | [70.6; 90.2] | 0.65 | 27 → 31 | 3 / 7 |
| KC | B | python-docx | 123 | 114/123 = 92.7% | [86.7; 96.1] | 0.85 | 67 → 68 | 4 / 5 |

### Bảng 2. Chênh lệch A–B theo từng instance qua 2 lượt (n = 180 instance có đủ A, B ở cả 2 lượt)

| Chỉ số | Instance A≠B (lượt 1 / lượt 2) | Đổi chiều (dấu khác) | Đổi chiều nới (d₁ ≠ d₂) | Đổi chiều chặt (d₁·d₂ < 0) | B hơn A cả 2 lượt | A hơn B cả 2 lượt |
|---|---|---|---|---|---|---|
| Pass | 15 / 12 | 15 | 15 | 0 | 6 | 0 |
| KC | 18 / 19 | 25 | 25 | 0 | 5 | 1 |
| Pass+KC | 25 / 23 | 28 | 30 | 0 | 9 | 1 |

Với Pass và KC (d ∈ {−1, 0, 1}), "dấu khác" và "d₁ ≠ d₂" trùng nhau. Chúng chỉ khác nhau ở điểm gộp Pass+KC.

### Danh sách instance

- Pass, B hơn A cả 2 lượt (6): `algorand-sdk/features/unit/v2algodclient_paths.feature:58`, `algorand-sdk/features/unit/v2indexerclient_paths.feature:100`, `python-docx/features/tbl-add-row-or-col.feature:7`, `python-docx/features/tbl-cell-access.feature:30`, `python-docx/features/tbl-merge-cells.feature:18`, `python-docx/features/tbl-merge-cells.feature:42`
- Pass, đổi chiều chặt (0): không có
- KC, B hơn A cả 2 lượt (5): `algorand-sdk/features/unit/atomic_transaction_composer.feature:40`, `algorand-sdk/features/unit/v2algodclient_paths.feature:58`, `python-docx/features/blk-iter-inner-content.feature:17`, `python-docx/features/doc-settings.feature:28`, `python-docx/features/tbl-cell-access.feature:30`
- KC, đổi chiều chặt (0): không có
- Pass+KC, B hơn A cả 2 lượt (9): `algorand-sdk/features/unit/atomic_transaction_composer.feature:40`, `algorand-sdk/features/unit/v2algodclient_paths.feature:58`, `algorand-sdk/features/unit/v2indexerclient_paths.feature:100`, `python-docx/features/blk-iter-inner-content.feature:17`, `python-docx/features/doc-settings.feature:28`, `python-docx/features/tbl-add-row-or-col.feature:7`, `python-docx/features/tbl-cell-access.feature:30`, `python-docx/features/tbl-merge-cells.feature:18`, `python-docx/features/tbl-merge-cells.feature:42`
- Pass+KC, đổi chiều chặt (0): không có
<!-- END stability.py -->


## Đọc kết quả

- **Pass rất ổn định:** trùng 96,1% ở A và 94,4% ở B.
  - κ của B thấp (0,35) vì 171–173/180 instance của B đều đạt, nên mức trùng do ngẫu nhiên đã rất cao.
  - Mọi lần đổi Pass của B đều ở python-docx. algorand-sdk B đạt 57/57 ở cả hai lượt.
- **KC kém ổn định hơn Pass:** trùng 93,3% ở A và 89,4% ở B. algorand-sdk dao động nhiều nhất (A 89,5%, B 82,5%).
  - Ở lượt 2, số instance đạt KC tăng ở cả hai nhánh (A 86 → 90, B 94 → 99).
  - Với n = 180 thì mức tăng này nằm trong vùng dao động: số chuyển trượt→đạt và đạt→trượt là 8/4 và 12/7.
- **Chênh lệch A–B ở từng instance không ổn định:**
  - Theo KC, chỉ khoảng 18–19 instance mỗi lượt có A ≠ B, vậy mà 25 instance đổi chiều giữa hai lượt.
  - Cả 25 đều là kiểu "một lượt hoà, lượt kia có bên hơn". **Không có instance nào đảo hẳn từ A hơn sang B hơn** (đổi chiều chặt = 0, cả với Pass, KC và Pass+KC).
- **Chỉ ít instance có chiều ổn định:**
  - Theo KC: B hơn A ở cả hai lượt 5 instance, A hơn B ở cả hai lượt 1 instance.
  - Theo Pass: B hơn A ở cả hai lượt 6 instance, không instance nào ngược lại.
- **Hệ quả cho phân tích:** không nên đọc chênh lệch A–B ở từng instance từ một lượt. Kết luận A so với B nên dựa trên số gộp nhiều instance (và gộp 2 lượt). Đây cũng là mốc dao động để so với A+ ở việc 3.

## Đối chiếu với `results/E1rep/RESULTS.md` (mở sau khi đã có số trên)

| Đại lượng | Số của tôi | `RESULTS.md` | Khớp? |
|---|---|---|---|
| Trùng Pass, nhánh A / B | 173/180 (96,1%) / 170/180 (94,4%) | 173/180 (96%) / 170/180 (94%) | Khớp |
| Trùng KC, nhánh A / B | 168/180 (93,3%) / 161/180 (89,4%) | 168/180 (93%) / 161/180 (89%) | Khớp |
| κ (A Pass, A KC, B Pass, B KC) | 0,82; 0,87; 0,35; 0,79 | 0,82; 0,87; 0,35; 0,79 | Khớp |
| Số đạt lượt 1 → 2 và số chỉ đạt ở một lượt | như Bảng 1 | như nhau | Khớp |
| Đổi chiều KC | 25 | 25 | Khớp |
| B hơn A cả 2 lượt (KC) | 5 | 5 | Khớp |
| A hơn B cả 2 lượt (KC) | 1 | 1 | Khớp |
| Luôn bằng nhau (KC) | 180 − 25 − 5 − 1 = 149 | 149 | Khớp |

TASK.md ghi khoảng "trùng Pass 94–96%, trùng KillComplete 89–93%": đó là giá trị của hai nhánh B và A, khớp với số trên.

Về định nghĩa:

- `tools/e1/repeats.py` (dòng 55–57) gọi "đổi chiều" là mọi instance không thuộc ba nhóm "luôn bằng", "luôn B > A", "luôn A > B". Định nghĩa này trùng với "dấu khác" ở trên, nên ra cùng số 25. Không có chỗ lệch do lỗi.
- Script có sẵn chỉ báo một con số 25 và không tách đổi chiều chặt. Tách ra thì đổi chiều chặt = 0. Khi trình bày, nên nói "25 instance có chiều chênh lệch không lặp lại giữa 2 lượt, không instance nào đảo hẳn". Nói "25 instance đổi chiều" dễ bị hiểu là A và B đảo vị trí cho nhau.
