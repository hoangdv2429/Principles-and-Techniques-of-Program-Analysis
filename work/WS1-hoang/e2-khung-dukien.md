# Dữ kiện và tiêu chí để Hoàng viết khung phân tích E2

AI trên máy chính soạn ngày 21/11/2026, theo yêu cầu của Hoàng. File này chỉ nêu dữ kiện, các câu hỏi cần quyết, và các phương án kèm hệ quả. **Không đề xuất đáp án.** Khung `work/WS1-hoang/e2-khung.md` do Hoàng tự viết và tự quyết.

Nguồn: `results/E2/README.md`, `results/E2/inputs/`, `work/WS6-viet/e2-review.md`, dữ liệu E1/E1r2 và cấu trúc file của một run E1. **Không mở output hay kết quả chấm E2.**

## 0. Mốc thời gian và mức tiếp xúc với kết quả (nên ghi vào khung)

| Mốc | Thời điểm | Nguồn |
|---|---|---|
| Đóng gói E2 (chọn instance và mutant) | 20/11 18:43 | commit `2ebedb0` |
| AI máy chính chạy thử 1 instance (`txt-add-break.feature:12`) | 20/11 khoảng 18:40 | `DECISIONS.md` |
| Việt sinh test E2 | 21/11 09:56–10:06 | `results/E2/RUNINFO.md` |
| Rà soát thiết kế (Việt), Hoàng chốt giữ mẫu | 21/11 21:14 và 21:26 | commit `55ed5d4`, `8643968` |
| Chấm xong algorand-sdk / python-docx | 21/11 23:36:41 / 23:45:53 | mtime `results/E2/eval-*.done` |
| Khung commit | (Hoàng điền) | commit của khung |

Tiếp xúc đã biết:
- Kết quả của 1 instance (`txt-add-break.feature:12`, lượt chạy thử) đã được AI máy chính đọc và báo cho Hoàng trong chat 20/11. Kết quả này cũng từng nằm trong `results/E2/README.md` (đã xoá ở `3546f1e`, nhưng còn trong lịch sử git public).
- Lượt chạy thử là một lần sinh riêng, **không phải** prediction của Việt, nhưng cùng instance và cùng mutant.
- Ngoài ra, cho tới lúc soạn file này, chưa ai mở output hay kết quả chấm E2.

## 1. Thiết kế đã chốt (không đổi trong khung)

- n = 30 instance: python-docx 20, algorand-sdk 10. 30 file feature khác nhau, nên mỗi cụm có 1 instance. Cluster bootstrap theo feature vì vậy gần như trùng bootstrap theo instance.
- Chọn instance có điều kiện: test B **pass ở cả 2 lượt** E1, E1r2.
- Mỗi instance cài 1 mutant thoả cả ba điều kiện:
  - gold diệt được;
  - test B ở cả 2 lượt diệt được;
  - nằm trong phần code bị che ở view TH.
- Hệ quả: theo cách chọn, **mốc B là 100% pass và 100% diệt mutant** ở cả hai lượt, không phải số đo độc lập.
- Đề bài giống hệt task B, không báo code có lỗi. Model, Codex, effort giống E1. Mỗi instance sinh 1 lượt.
- Loại mutant:

  | Loại | Số lượng | Ghi chú |
  |---|---|---|
  | ReturnValue | 16 | 14 `return None`, 1 `return null`, 1 `return false`; python-docx 14, algorand-sdk 2 |
  | NegateConditional | 7 | |
  | MethodCallRemoval | 5 | |
  | ConstantReplacement | 1 | |
  | LogicalConnector | 1 | |

  9 instance chỉ có ứng viên ReturnValue (theo rà soát WS6). Loại mutant và project trộn lẫn nhau.

## 2. Dữ liệu sẽ có sau khi chấm (theo cấu trúc run E1)

Mỗi project có `results/E2/runs/E2-<project>/<project>/th/` gồm:

| File | Nội dung | Dùng cho |
|---|---|---|
| `instances.jsonl` | `outcome`, `passed`, `kill_complete`, `kill_complete_strict`, `kill_complete_95`, `recall`, `coverage_j`, `api_f1`, `n_killed`, `n_scored`, `mutation_status`, `exclusion`, … | Pass trên code đúng, KC, recall |
| `mutation/w*.jsonl` | `(instance_id, mutant_id, outcome)`; `failed` = mutant bị diệt | Test có diệt **đúng mutant đã cài** không (tra `mutant_id` trong `inputs/mutants.json`) |
| `predictions.norm.jsonl` | Mã test sinh ra (`produced_files[].code`) | Đọc assertion để gán nhãn "chép lỗi" |
| `exec.jsonl` | `per_step`, `stdout_tail` | Thông báo assertion khi test trượt trên code đúng |

Lưu ý kỹ thuật:
1. **Mutation chỉ chạy cho test pass trên code đúng.** Test trượt trên code đúng không có bản ghi diệt mutant. Vì vậy "diệt lỗi đã cài" phải chọn mẫu số: tất cả 30 (coi trượt là không diệt), hoặc chỉ các test pass.
2. Trong E1 (720 lượt chấm), `outcome` chỉ có hai giá trị: `pass` 661, `assertion_failure` 59. PLAN có liệt kê thêm các lớp generation, compilation, binding, execution, nhưng chưa từng xuất hiện. E2 có thể khác.
3. Theo log của Việt, E2 có 30/30 prediction, không lượt nào bị chặn hạn mức.

## 3. Các mốc so sánh có sẵn hoặc có thể tạo

| Mốc | Có sẵn? | Ưu | Nhược |
|---|---|---|---|
| B gốc (E1, E1r2) trên 30 instance | Có | Cặp đúng instance, cùng đề bài | 100% theo cách chọn. Mọi khác biệt chỉ có một chiều, và gồm cả dao động giữa các lượt, không riêng do lỗi đã cài |
| Dao động giữa các lượt của B (E1 → E1r2, toàn bộ 180) | Có (WS7) | Ước được phần giảm không do lỗi | Ước gián tiếp, trên quần thể khác. Ví dụ: trong 173 instance B pass ở lượt 1, có 167 (96,5%) pass ở lượt 2. Chưa có số cho "diệt đúng một mutant" |
| A (E1, E1r2) trên 30 instance | Có | A không thấy code, nên không bị lỗi đã cài ảnh hưởng | Khác đề bài (TH so với B), nên so sánh không chỉ khác ở lỗi |
| Lượt B mới, code đúng, trên 30 instance (đính chính 22/11: không cùng thời điểm; khác máy, tài khoản và ngày, xem khung S1) | Chưa có, tốn khoảng 30 lượt sinh (~6% khung tuần của Việt) | Tách được dao động khỏi tác động của lỗi | Là thiết kế bổ sung. Phải quyết **trước** khi mở kết quả, nếu không sẽ thành chọn theo kết quả |

## 4. Độ chính xác với n = 30

Khoảng tin cậy chính xác 95% (Clopper–Pearson) cho một tỷ lệ k/30:

| k/30 | Tỷ lệ | KTC 95% |
|---|---|---|
| 0 | 0% | [0%; 11,6%] |
| 1 | 3,3% | [0,1%; 17,2%] |
| 2 | 6,7% | [0,8%; 22,1%] |
| 3 | 10% | [2,1%; 26,5%] |
| 5 | 16,7% | [5,6%; 34,7%] |
| 8 | 26,7% | [12,3%; 45,9%] |
| 10 | 33,3% | [17,3%; 52,8%] |
| 15 | 50% | [31,3%; 68,7%] |

McNemar chính xác hai phía với mốc 100%: mọi cặp lệch đều cùng một chiều, nên p = 2·0,5^k.

| Số cặp lệch k | p |
|---|---|
| 4 | 0,125 |
| 5 | 0,0625 |
| 6 | 0,031 |
| 7 | 0,016 |

Tức là cần ít nhất 6/30 cặp lệch để p < 0,05. Phép này không tách được tác động của lỗi khỏi dao động giữa các lượt (xem mục 3).

## 5. Các câu hỏi khung cần trả lời

Mỗi câu nên có một lựa chọn và lý do ngắn.

1. **Câu hỏi chính và estimand.** E2 ước lượng đại lượng gì, trên quần thể nào? Ví dụ: "trên các ca B vốn thành công…". Là mô tả thăm dò hay kiểm định giả thuyết?
2. **Chỉ số chính**, nên chỉ có 1 hoặc 2, định nghĩa đến mức trường dữ liệu:
   - "Chép lỗi":
     - (a) tự động: `outcome = assertion_failure` trên code đúng;
     - (b) gán nhãn: assertion khớp hành vi của mutant và trái yêu cầu (README E2);
     - (c) cả hai, một làm chính, một làm phụ.
   - "Diệt lỗi đã cài": `mutant_id` đã cài có `outcome = failed` trong `mutation/w*.jsonl`. Mẫu số là 30 hay chỉ các test pass?
   - Xếp thứ bậc các kết cục, ví dụ: chép lỗi / trượt vì lý do khác / pass nhưng không diệt / pass và diệt.
3. **Quy trình gán nhãn** (nếu chọn b hoặc c):
   - Ai gán, ai duyệt (`AGENTS.md`, quy tắc 8: AI đề xuất, người duyệt từng nhãn, cột `duyet_boi`).
   - Có mã hoá hai người để đo đồng thuận không.
   - Người gán có biết instance thuộc nhóm nào không.
   - Tiêu chí bằng chứng: assertion, `stdout_tail`, diff của mutant.
4. **Mốc so sánh và kiểm định:**
   - Mốc là một hay nhiều phương án ở mục 3.
   - Chỉ báo KTC chính xác, hay có thêm McNemar.
   - Có dùng bootstrap theo feature không (30 cụm × 1 instance).
   - Có tạo lượt đối chứng B mới không. Nếu có thì phải quyết ngay.
5. **Phân tích chính và thăm dò:**
   - Tách theo loại mutant hay theo project: có làm không, và chỉ ở mức mô tả hay không.
   - Có cảnh báo về chuyện loại mutant trộn với project không.
6. **Dữ liệu thiếu và ngoại lệ:**
   - Lượt sinh lỗi, outcome khác `pass` / `assertion_failure`, instance bị loại (`exclusion`, `mutation_status`).
   - Mutant đã cài không có bản ghi.
   - Mặc định tính là thất bại, loại ra, hay báo riêng.
7. **Instance `txt-add-break.feature:12`** (đã lộ kết quả lượt thử): giữ trong phân tích chính, loại ra, hay giữ và thêm phân tích độ nhạy không có nó.
8. **Kết luận sẽ không đưa ra**, ví dụ:
   - không suy ra tỷ lệ chép lỗi cho mọi lỗi thực tế;
   - không so độ khó giữa các loại mutant với n nhỏ;
   - không coi mốc 100% của B là số đo độc lập.
9. **Ngưỡng diễn đạt:** khi nào được viết "có ảnh hưởng" hay "không thấy ảnh hưởng", gắn với KTC hoặc p ở mục 4.
10. **Thay đổi sau khi chốt:** ghi ở mục "Sửa đổi" có ngày và lý do, và ai được đồng ý thay đổi.

## 6. Tiêu chí của một khung đạt

- Commit **trước** khi bất kỳ ai mở output hay kết quả E2. Khung tự ghi mốc thời gian, lời khai về mức tiếp xúc, và commit hash của khung.
- Có đúng một phân tích chính. Mọi phần còn lại ghi rõ là thăm dò.
- Mỗi chỉ số trỏ tới file và trường dữ liệu cụ thể, có tử số, mẫu số, và cách xử lý trường hợp thiếu.
- Định nghĩa "chép lỗi" vận hành được: hai người làm theo sẽ gán nhãn giống nhau phần lớn.
- Nêu mốc so sánh và giới hạn của mốc đó (mốc 100% do cách chọn).
- Có danh sách kết luận sẽ không đưa ra và ngưỡng diễn đạt.
- Ranh giới với giao thức của Hiền: khung chốt gì, Hiền chi tiết hoá gì (khớp với Việc 2 trong `work/WS2-hien/TASK.md`).
- Ghi phần nào do người viết, phần nào có AI hỗ trợ (`AGENTS.md`, quy tắc 11). File dữ kiện này là phần AI hỗ trợ.
