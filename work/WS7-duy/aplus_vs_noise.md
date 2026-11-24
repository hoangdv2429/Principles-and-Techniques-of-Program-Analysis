# A+ so với mức dao động giữa các lượt (WS7, việc 3)

Người làm: Lê Hoàng Duy · Ngày: 23/11/2026 · Script: `work/WS7-duy/aplus_vs_noise.py`

Chạy lại từ thư mục gốc repo:

```sh
python work/WS7-duy/aplus_vs_noise.py          # in bảng, cập nhật phần bảng dưới đây
python work/WS7-duy/aplus_vs_noise.py --check  # kiểm tra các bảng dưới đây đúng là số script chạy ra
```

Phần giữa hai mốc `BEGIN` / `END` do script sinh ra, không sửa tay.

## Câu hỏi

Trên cùng 45 instance của A+ mẫu vừa, A+ khác A có nhiều hơn mức hai lượt A tự khác nhau không? Nếu không thì chưa thể nói đặc tả UT của công cụ BA tạo sinh làm test tốt lên hay xấu đi.

## Đầu vào

| Lượt | Ký hiệu | File | Máy, tài khoản |
|---|---|---|---|
| A lượt 1 | A1 | `results/E1/runs/E1-A-*/*/th/instances.jsonl` | máy chính |
| A lượt 2 | A2 | `results/E1r2/runs/E1r2-A-*/*/th/instances.jsonl` | máy chính |
| A+ lượt 1 | P1 | `results/Aplus2/runs/Aplus2-*/*/th/instances.jsonl` | máy của Việt (`zeki`) |
| A+ lượt 2 | P2 | `results/Aplus2r2/runs/Aplus2r2-*/*/th/instances.jsonl` | máy của Việt (`zeki`) |

Chỉ lấy 45 instance có trong A+. Thêm `quota_events.tsv` của 4 thí nghiệm để biết instance nào bị chặn hạn mức giữa chừng rồi sinh lại. Không có instance nào bị `exclusion`.

Đối chiếu: số Pass và KC từng lượt A+ khớp với `report.md` của benchmark trong từng run (ví dụ A+ lượt 1, algorand-sdk: Pass 19/21 = 90,5%, KC 11/21 = 52,4%; A+ lượt 2, algorand-sdk: 16/21 = 76,2%, 8/21 = 38,1%). Không chạy được `tools/aplus/compare.py` vì script đọc đường dẫn trên máy chính.

## Định nghĩa

- **Pass** = `passed`, **KC** = `kill_complete` trong `instances.jsonl`, mỗi instance 0 hoặc 1.
- **Hai lượt khác nhau ở một instance** khi giá trị 0/1 của hai lượt khác nhau. "Số instance khác nhau" đếm trên 45.
- **Nhiễu A** = số instance A1 khác A2. **Nhiễu A+** = số instance P1 khác P2. Cùng đầu vào, cùng model, chỉ khác lần gọi model.
- **Phép so của TASK** (Bảng 2): số instance P1 khác A1, đặt cạnh số instance A1 khác A2. Có 4 lượt nên còn 4 cặp khác nhánh (P1–A1, P1–A2, P2–A1, P2–A2) và 2 cặp cùng nhánh. Bảng 3 lấy trung bình để không phụ thuộc cặp nào được chọn.
- **Kiểm định hoán vị** (Bảng 4): nếu A+ không khác A ngoài nhiễu thì 4 lượt của một instance hoán đổi được cho nhau. Thống kê W = tổng số cặp khác nhau bên trong nhánh. Với dữ liệu 0/1 và 4 lượt, chỉ instance có kiểu 2–2 (ví dụ `1100`) mới phân biệt được các cách chia, nên phép này có ít thông tin. Bảng 4 ghi số instance có thông tin.
- **Nhiễu A+ so với nhiễu A** (Bảng 5): đếm instance chỉ A+ dao động và instance chỉ A dao động, kiểm định dấu hai phía.
- **Chiều** (Bảng 6): mỗi nhánh lấy điểm 0–2 = tổng hai lượt; đếm instance A+ cao hơn và thấp hơn A, kiểm định dấu hai phía.
- **Độ nhạy** (Bảng 7): bỏ instance bị chặn hạn mức rồi sinh lại ở bất kỳ lượt nào (`quota_events.tsv`, `kind = quota`).
- Mọi p là chính xác, hai phía (trừ Bảng 4, một phía), không điều chỉnh đa so sánh, và **chỉ để tham khảo**: các phép so này không được định trước trong một giao thức.

## Bảng

<!-- BEGIN aplus_vs_noise.py -->
Mẫu: 45 instance (algorand-sdk 21, python-docx 24).

### Bảng 1. Số instance đạt theo từng lượt

| Chỉ số | Phạm vi | A lượt 1 | A lượt 2 | A+ lượt 1 | A+ lượt 2 |
|---|---|---|---|---|---|
| Pass | tất cả | 37/45 | 36/45 | 37/45 | 34/45 |
| Pass | algorand-sdk | 20/21 | 19/21 | 19/21 | 16/21 |
| Pass | python-docx | 17/24 | 17/24 | 18/24 | 18/24 |
| KC | tất cả | 20/45 | 22/45 | 23/45 | 19/45 |
| KC | algorand-sdk | 11/21 | 11/21 | 11/21 | 8/21 |
| KC | python-docx | 9/24 | 11/24 | 12/24 | 11/24 |

### Bảng 2. Số instance khác nhau giữa hai lượt (câu hỏi của TASK)

Cột "chỉ X / chỉ Y": số instance mà chỉ lượt X đạt / chỉ lượt Y đạt. p: McNemar chính xác hai phía, chỉ để đọc chiều, không phải phép so chính.

| Chỉ số | So | Loại | Khác nhau | Chỉ X / chỉ Y | p (McNemar) |
|---|---|---|---|---|---|
| Pass | A lượt 1 – A lượt 2 | nhiễu A | 1/45 | 1 / 0 | 1.000 |
| Pass | A+ lượt 1 – A+ lượt 2 | nhiễu A+ | 7/45 | 5 / 2 | 0.453 |
| Pass | A+ lượt 1 – A lượt 1 | A+ so với A | 2/45 | 1 / 1 | 1.000 |
| Pass | A+ lượt 1 – A lượt 2 | A+ so với A | 3/45 | 2 / 1 | 1.000 |
| Pass | A+ lượt 2 – A lượt 1 | A+ so với A | 5/45 | 1 / 4 | 0.375 |
| Pass | A+ lượt 2 – A lượt 2 | A+ so với A | 6/45 | 2 / 4 | 0.688 |
| KC | A lượt 1 – A lượt 2 | nhiễu A | 2/45 | 0 / 2 | 0.500 |
| KC | A+ lượt 1 – A+ lượt 2 | nhiễu A+ | 10/45 | 7 / 3 | 0.344 |
| KC | A+ lượt 1 – A lượt 1 | A+ so với A | 5/45 | 4 / 1 | 0.375 |
| KC | A+ lượt 1 – A lượt 2 | A+ so với A | 3/45 | 2 / 1 | 1.000 |
| KC | A+ lượt 2 – A lượt 1 | A+ so với A | 7/45 | 3 / 4 | 1.000 |
| KC | A+ lượt 2 – A lượt 2 | A+ so với A | 7/45 | 2 / 5 | 0.453 |

### Bảng 3. Gộp: trung bình số instance khác nhau mỗi cặp lượt

| Chỉ số | Cùng nhánh (A1–A2, P1–P2), TB mỗi cặp | Khác nhánh (4 cặp A–A+), TB mỗi cặp | Khác nhánh − cùng nhánh |
|---|---|---|---|
| Pass | 4.00 (1 và 7) | 4.00 (2, 3, 5, 6) | +0.00 |
| KC | 6.00 (2 và 10) | 5.50 (5, 3, 7, 7) | -0.50 |

### Bảng 4. Kiểm định hoán vị trong từng instance (100.000 lần. seed 20261124)

W = tổng số cặp khác nhau bên trong nhánh (A1–A2 cộng P1–P2) theo cách chia thật. Nếu A+ khác A thật, W phải nhỏ hơn kỳ vọng khi gán nhãn nhánh ngẫu nhiên. p một phía = P(W ngẫu nhiên ≤ W quan sát).

| Chỉ số | Phạm vi | W quan sát | W kỳ vọng dưới H0 | Instance có thông tin | p một phía |
|---|---|---|---|---|---|
| Pass | tất cả | 8 | 8.00 | 0 | 1.000 |
| Pass | algorand-sdk | 6 | 6.00 | 0 | 1.000 |
| Pass | python-docx | 2 | 2.00 | 0 | 1.000 |
| KC | tất cả | 12 | 11.33 | 1 | 1.000 |
| KC | algorand-sdk | 7 | 7.00 | 0 | 1.000 |
| KC | python-docx | 5 | 4.33 | 1 | 1.000 |

### Bảng 5. Nhiễu của A+ có lớn hơn nhiễu của A không (cùng instance)

Mỗi instance: A dao động = A1 ≠ A2; A+ dao động = P1 ≠ P2. p: kiểm định dấu chính xác hai phía trên các instance chỉ một nhánh dao động.

| Chỉ số | Chỉ A+ dao động | Chỉ A dao động | Cả hai | p |
|---|---|---|---|---|
| Pass | 7 | 1 | 0 | 0.070 |
| KC | 9 | 1 | 1 | 0.021 |

### Bảng 6. Chiều: A+ so với A, gộp 2 lượt mỗi nhánh

Mỗi instance: điểm A = A1 + A2, điểm A+ = P1 + P2 (0–2). p: kiểm định dấu chính xác hai phía trên các instance có điểm khác nhau.

| Chỉ số | Phạm vi | A+ > A | A+ < A | Bằng | Tỷ lệ A (TB 2 lượt) | Tỷ lệ A+ (TB 2 lượt) | p |
|---|---|---|---|---|---|---|---|
| Pass | tất cả | 3 | 5 | 37 | 81.1% | 78.9% | 0.727 |
| Pass | algorand-sdk | 1 | 5 | 15 | 92.9% | 83.3% | 0.219 |
| Pass | python-docx | 2 | 0 | 22 | 70.8% | 75.0% | 0.500 |
| KC | tất cả | 5 | 5 | 35 | 46.7% | 46.7% | 1.000 |
| KC | algorand-sdk | 2 | 5 | 14 | 52.4% | 45.2% | 0.453 |
| KC | python-docx | 3 | 0 | 21 | 41.7% | 47.9% | 0.250 |

### Bảng 7. Độ nhạy: bỏ instance bị chặn hạn mức rồi sinh lại ở bất kỳ lượt nào

Instance bị chặn rồi sinh lại (theo `quota_events.tsv`, dòng `kind = quota`): A lượt 1: 1; A lượt 2: 3; A+ lượt 1: 0; A+ lượt 2: 6. Bỏ 10 instance, còn 35.

| Chỉ số | Nhiễu A (A1–A2) | Nhiễu A+ (P1–P2) | A+ lượt 1 – A lượt 1 | Chỉ A+ dao động / chỉ A dao động, p | A+ > A / A+ < A (gộp 2 lượt), p |
|---|---|---|---|---|---|
| Pass | 0/35 | 4/35 | 2/35 | 4 / 0, 0.125 | 1 / 3, 0.625 |
| KC | 2/35 | 5/35 | 3/35 | 4 / 1, 0.375 | 2 / 3, 1.000 |

### Bảng 8. Instance có kết quả không ổn định (khác nhau ở ít nhất một trong 4 lượt)

Thứ tự cột: A1 A2 P1 P2 (1 = đạt). Cột cuối: lượt mà instance bị chặn hạn mức rồi sinh lại.

| Instance | Pass | KC | Sinh lại |
|---|---|---|---|
| `algorand-sdk/features/unit/atomic_transaction_composer.feature:175` | 1110 | 1110 | – |
| `algorand-sdk/features/unit/atomic_transaction_composer.feature:40` | 1111 | 0001 | – |
| `algorand-sdk/features/unit/atomic_transaction_composer.feature:7` | 1011 | 0010 | P2 |
| `algorand-sdk/features/unit/v2algodclient_paths.feature:34` | 1101 | 1101 | – |
| `algorand-sdk/features/unit/v2algodclient_paths.feature:50` | 1110 | 1110 | – |
| `algorand-sdk/features/unit/v2algodclient_paths.feature:83` | 1110 | 1110 | P2 |
| `algorand-sdk/features/unit/v2algodclient_paths.feature:94` | 1110 | 1110 | P2 |
| `python-docx/features/blk-add-table.feature:10` | 0001 | 0001 | A1 |
| `python-docx/features/doc-settings.feature:18` | 1111 | 0110 | – |
| `python-docx/features/doc-settings.feature:28` | 1111 | 0010 | A2 |
| `python-docx/features/hdr-header-footer.feature:79` | 1111 | 0111 | – |
| `python-docx/features/tbl-merge-cells.feature:42` | 0010 | 0000 | – |
<!-- END aplus_vs_noise.py -->

## Đọc kết quả

Phần này viết tay theo số ở trên. Chạy lại script mà số đổi thì phải sửa lại.

1. **Phép so của TASK.** A+ lượt 1 khác A lượt 1 ở 2/45 instance về Pass và 5/45 về KC. Hai lượt A khác nhau ở 1/45 và 2/45. Về số đếm, A+ khác A nhiều hơn một chút, nhưng chênh chỉ 1–3 instance và không theo một chiều (Pass 1 lên / 1 xuống, KC 4 lên / 1 xuống).
2. **Nhưng A+ tự dao động nhiều hơn A.** Hai lượt A+ khác nhau ở 7/45 (Pass) và 10/45 (KC). Khi lấy trung bình mọi cặp lượt (Bảng 3), cặp khác nhánh khác nhau 4,0 (Pass) và 5,5 (KC) instance, còn cặp cùng nhánh khác nhau 4,0 và 6,0. Khác biệt giữa A+ và A **không vượt** mức hai lượt cùng nhánh tự khác nhau. Kiểm định hoán vị (Bảng 4) cho p = 1, nhưng chỉ có 0 instance (Pass) và 1 instance (KC) mang thông tin (kiểu 2 đạt / 2 trượt), nên p = 1 ở đây không phải bằng chứng cho hay chống gì; phép so dựa vào Bảng 3, 5 và 6.
3. **Không thấy chiều nào.** Gộp 2 lượt mỗi nhánh: Pass của A 81,1%, của A+ 78,9%; KC của cả hai là 46,7%. Số instance A+ cao hơn và thấp hơn A gần bằng nhau (Pass 3 và 5, KC 5 và 5).
4. **Vì sao A+ dao động nhiều hơn.** Trên 45 instance, KC có 9 instance chỉ A+ dao động, 1 instance chỉ A dao động (p = 0,021 nếu đọc riêng). Phần lớn nằm ở algorand-sdk của A+ lượt 2: 4 instance có kiểu `1110` (A+ lượt 2 trượt). Hai trong số đó (`v2algodclient_paths.feature:83`, `:94`) thuộc 6 instance bị chặn hạn mức giữa chừng rồi sinh lại sau khoảng 3 giờ chờ. Bỏ mọi instance bị sinh lại ở bất kỳ lượt nào (còn 35), chênh lệch nhiễu còn 4 / 0 (Pass, p = 0,125) và 4 / 1 (KC, p = 0,375). Vậy không kết luận được A+ vốn kém ổn định hơn A. Hai lượt A+ còn chạy trên máy và tài khoản khác hai lượt A.
5. **Mức nhiễu A trên 45 instance khớp với 180 instance.** Ở `stability.md`, hai lượt A khác nhau ở 7/180 (Pass) và 12/180 (KC), tức kỳ vọng khoảng 1,8 và 3,0 trên 45 instance. Ở đây là 1 và 2.

**Kết luận:** trên 45 instance này, **không phát hiện được** A+ khác A nhiều hơn mức dao động giữa các lượt, ở cả Pass và KC. Không được viết "A+ không giúp gì" hay "A+ làm kém đi".

## Cỡ mẫu cho phép kết luận đến đâu

- Với 45 instance, một phép McNemar hay kiểm định dấu chỉ đạt p < 0,05 khi có ít nhất 6 instance lệch **cùng một chiều** và không instance nào lệch ngược lại (6/0: p = 0,031; 6/1: p = 0,125). 6 instance là 13 điểm phần trăm. Khác biệt thật nhỏ hơn mức đó, hoặc lẫn hai chiều, gần như không phát hiện được.
- Hai lượt mỗi nhánh chỉ cho một ước lượng thô của nhiễu. Nhiễu ở đây là vài instance, nên mỗi instance dao động đều làm số đổi đáng kể.
- Mẫu A+ chọn theo kết quả A lượt 1 (phân tầng: có fail, pass chưa đủ KC, đủ KC; `results/Aplus2/README.md`). Kết quả chỉ nói về 45 instance này, không suy ra cho 180 instance của E1.
- Ở algorand-sdk, A+ thấy thêm các scenario khác của cùng feature qua đặc tả UT (`DECISIONS.md`, 19/11). Khác biệt ở project này không chỉ do đặc tả UT.
- Lượt A và lượt A+ khác máy, tài khoản và ngày chạy. Không quy toàn bộ khác biệt giữa A và A+ cho đặc tả UT.
- Pilot A+ (13 instance, `results/Aplus`) chỉ có một lượt nên không đưa vào.

## Phần dùng AI

Claude Code (Claude Opus 5.5) chọn định nghĩa, viết `aplus_vs_noise.py`, chạy ra số, đối chiếu với `report.md` của benchmark và soạn bản nháp file này. Phép độ nhạy theo instance bị sinh lại được thêm sau khi thấy A+ lượt 2 dao động nhiều ở algorand-sdk, nên đây là phân tích hậu kiểm. Duy đã đọc và duyệt định nghĩa, các bảng và phần đọc kết quả (24/11/2026).
