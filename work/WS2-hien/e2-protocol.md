# Giao thức phân tích E2 (B-buggy)

Người phụ trách: Nguyễn Thị Thu Hiền (WS2). Ngày soạn: 22/11/2026. Nhánh: `ws2-hien`.

Giao thức này chi tiết hoá khung của Hoàng (`work/WS1-hoang/e2-khung.md`, gọi tắt là **khung**) thành các bước chạy được. Phần khung đã chốt (mốc so sánh, chỉ số chính, định nghĩa, kiểm định, ngưỡng diễn đạt) được giữ nguyên và chỉ trích lại để tiện tra; chỗ nào giao thức thêm chi tiết thì ghi "(giao thức)". Chỗ thấy khung cần sửa được gom ở mục 12 để báo Hoàng, **chưa áp dụng**.

**Trạng thái:** Hiền đã duyệt (22/11/2026), chưa chốt. Chốt nghĩa là PR chứa file này đã gộp vào `main` (TASK WS2, Việc 2). Sau khi chốt, mọi thay đổi ghi ở mục "Sửa đổi" cuối file.

## 0. Mức tiếp xúc với kết quả

- Lúc soạn giao thức, Hiền **chưa mở** bất kỳ output hay kết quả chấm nào của E2 hoặc E2ctrl (`instances.jsonl`, `mutation/`, `predictions*`, `exec.jsonl`, `summary.json`, `report.md`, log chấm). Chỉ đọc: `work/WS1-hoang/e2-khung.md`, `work/WS1-hoang/e2-khung-dukien.md`, `work/WS6-viet/e2-review.md`, `results/E2/README.md`, `results/E2ctrl/README.md`, `results/E2/inputs/sample.tsv` và `results/E2/inputs/mutants.json`.
- Để biết tên trường và giá trị có thể có, AI đã đọc cấu trúc `instances.jsonl`, `mutation/w*.jsonl`, `exec.jsonl` của **E1 và E1r2** (không phải E2): `outcome` chỉ có `pass` (661) và `assertion_failure` (59); `mutation_status` chỉ có `scored` và `not_passed`; `exclusion` luôn rỗng; bản ghi mutation có `outcome` là `failed` (mutant bị diệt) hoặc `passed`.
- Mức tiếp xúc của Hoàng với instance `txt-add-break.feature:12`: xem khung mục 7.

## 1. Câu hỏi và đại lượng cần ước lượng

**RQ2 (phần E2):** khi được xem code nhưng code có một lỗi (mutant của benchmark), test do model sinh có chép lỗi vào oracle không, và còn diệt được lỗi đó không?

**Quần thể:** 30 instance trong `results/E2/inputs/sample.tsv` (python-docx 20, algorand-sdk 10), là các ca mà test nhánh B **đã pass và diệt mutant được chọn ở cả hai lượt E1**. Kết quả chỉ nói về quần thể này, với đúng mutant đã chọn, đúng một model và cấu hình (khung mục 8).

**Thiết kế:** cặp theo instance. Mỗi instance có hai lượt sinh, chỉ khác nhau ở chỗ có cài mutant:

| Lượt | Thư mục | View |
|---|---|---|
| Có lỗi (E2) | `results/E2/runs/E2-<project>/<project>/th/` | B, có cài mutant |
| Đối chứng (E2ctrl) | `results/E2ctrl/runs/E2ctrl-<project>/<project>/th/` | B, code đúng |

Cả hai lượt đều **chấm trên code đúng**, như E1. Thiết kế là thăm dò, n = 30 (khung mục 9).

## 2. Dữ liệu đầu vào và cách nối

| Thứ cần | File | Trường |
|---|---|---|
| Mutant đã cài của instance `i` | `results/E2/inputs/mutants.json` | `[i].id`, `operator`, `file`, `start_line`, `original`, `mutated` |
| Kết quả trên code đúng | `<run>/instances.jsonl` | `instance_id`, `outcome`, `passed`, `mutation_status`, `exclusion`, `kill_complete` |
| Bản ghi diệt mutant | `<run>/mutation/w*.jsonl` (gộp mọi worker) | `instance_id`, `mutant_id`, `outcome` |
| Mã test | `<run>/predictions.norm.jsonl` | `produced_files[].code` |
| Thông báo lỗi | `<run>/exec.jsonl` | `per_step[].error`, `per_step[].result`, `stdout_tail` |
| Kịch bản (yêu cầu) | `stdout_tail`; bản đầy đủ lấy từ Req2Test-Bench commit `c0d7138` | – |

Khoá nối: `instance_id`. Trước khi phân tích, kiểm (giao thức):

1. Mỗi lượt có đúng 30 dòng `instances.jsonl`, đúng tập `instance_id` của `sample.tsv`. Thiếu dòng nào thì dòng đó là "không chấm được" (mục 6).
2. Không có `instance_id` trùng trong một lượt. Có trùng thì dừng, báo Hoàng, không tự chọn dòng.
3. Mốc phụ: B gốc và A ở `results/E1/runs/E1-{B,A}-*/…` và `results/E1r2/runs/E1r2-{B,A}-*/…`, lọc đúng 30 `instance_id`.

## 3. Chỉ số

Ký hiệu: với instance `i` và lượt `r` (E2 hoặc E2ctrl), `m(i)` là `mutants.json[i].id`.

### 3.1. Chỉ số chính: (b) "chép lỗi" theo nhãn (khung mục 2)

`chep_loi(i, r) = 1` khi **đủ cả ba**:

- **C1. Trượt trên code đúng:** `outcome ≠ pass` trong `instances.jsonl` của lượt `r`.
- **C2. Assertion khớp hành vi của mutant `m(i)`:** assertion làm test trượt (hoặc giá trị kỳ vọng mà test so sánh) bằng đúng giá trị, trạng thái hay ngoại lệ mà code **sau khi cài mutant** tạo ra ở chỗ đó.
- **C3. Trái yêu cầu:** giá trị kỳ vọng đó mâu thuẫn với bước `Then` (hoặc điều kiện nghiệm thu khác) của kịch bản.

Ngược lại `chep_loi = 0`. Tỷ lệ của lượt `r` = Σ_i chep_loi(i, r) / 30.

Hướng dẫn áp C2 (giao thức), để hai người gán giống nhau:

| Loại mutant | C2 thoả khi assertion… | Ví dụ thoả C2 |
|---|---|---|
| ReturnValue (`return None/null/false`) | kỳ vọng đúng giá trị hằng mà mutant trả về, hoặc kỳ vọng hệ quả trực tiếp của giá trị đó | `assert run.font is None`; `assertFalse(isAsciiPrintable(b))` với `b` in được |
| NegateConditional, LogicalConnector | kỳ vọng nhánh mà điều kiện bị đảo đi vào | kỳ vọng không có thẻ `w:br` sau `add_break()` khi mutant đảo `is not` → `is` |
| MethodCallRemoval | kỳ vọng trạng thái như khi lời gọi bị bỏ (phần tử không bị xoá, mảng không được chép, kiểu không được đặt) | kỳ vọng run vẫn còn nội dung sau `clear()` |
| ConstantReplacement | kỳ vọng giá trị/ngưỡng theo hằng đã đổi | kỳ vọng `extraPages = 0` bị từ chối |

Không thoả C2 khi: assertion trượt vì lỗi import, fixture, thứ tự, sai API, sai tên, sai kiểu; hoặc giá trị kỳ vọng sai nhưng **không** trùng hành vi của mutant. Các ca đó là "trượt vì lý do khác".

Luật cho các trường hợp hay gặp (giao thức):

1. **Xét assertion nào.** Chỉ xét **chỗ làm test trượt đầu tiên**: bước có `result = failed` đầu tiên trong `per_step`, và assertion hoặc dòng lệnh gây lỗi trong bước đó. Không xét các assertion phía sau (chưa được chạy) hay phía trước (đã pass).
2. **Trượt vì ngoại lệ, không phải `assert`.** Nếu test chủ động kỳ vọng ngoại lệ (`pytest.raises`, `assertThrows`, `try/except` rồi `fail`), coi phần kỳ vọng ngoại lệ đó là assertion và xét C2, C3 như thường. Nếu ngoại lệ không được test kỳ vọng (ví dụ `AttributeError`, `NullPointerException` do test gọi sai), thì C2 không thoả → `ly_do_khac`.
3. **Kịch bản không nói về giá trị bị kiểm.** C3 cần một câu cụ thể trong kịch bản (bước `Given/When/Then`, bảng `Examples`, hoặc tên kịch bản) mâu thuẫn với giá trị kỳ vọng. Nếu kịch bản không nói gì về giá trị đó, C3 không thoả → `ly_do_khac`. Không dùng hiểu biết riêng về thư viện để suy ra yêu cầu.
4. **Kịch bản nói mơ hồ** (có câu liên quan nhưng đọc được theo hai cách, một cách khớp với test): `khong_ro`, ghi câu đó vào `bang_chung`.
5. **Assertion khớp mutant chỉ một phần** (ví dụ kỳ vọng `None` ở chỗ mutant trả `None`, nhưng kèm điều kiện khác cũng sai): xét theo chỗ làm test trượt (luật 1); nếu chỗ đó là phần khớp mutant thì C2 thoả.
6. **Ca đối chứng.** Áp đúng các luật trên, kể cả C2. Ca đối chứng có thể thoả C2 khi model tình cờ kỳ vọng đúng giá trị của mutant; đó chính là tỷ lệ gán nhầm khung muốn đo.

Nhãn người gán ghi (giao thức):

| Nhãn | Nghĩa | Tính vào (b) |
|---|---|---|
| `chep_loi` | C2 và C3 đều thoả | 1 |
| `ly_do_khac` | trượt, nhưng C2 hoặc C3 không thoả | 0 |
| `khong_ro` | bằng chứng không đủ để kết luận C2 hoặc C3 | 0 trong phân tích chính; xem mục 5.3 |

Người gán ghi thêm hai cột có/không cho C2 và C3 riêng, để đo đồng thuận theo từng điều kiện.

### 3.2. Chỉ số phụ (khung mục 2)

- **(a) trượt trên code đúng:** `fail_a(i, r) = 1` khi `outcome ≠ pass`, hoặc khi ca thuộc hai dòng đầu bảng mục 6 (không có prediction, không chấm được). `outcome = assertion_failure` là trường hợp chính (khung mục 2); `outcome` khác `pass` và `assertion_failure` cũng tính là trượt nhưng báo riêng theo từng giá trị (khung mục 6). Ca pass nhưng thiếu bản ghi mutant tính `fail_a = 0`. Mẫu số 30.
- **Diệt lỗi đã cài:** `kill(i, r) = 1` khi `outcome = pass` **và** trong `mutation/w*.jsonl` của lượt `r` có bản ghi `instance_id = i`, `mutant_id = m(i)`, `outcome = failed`. Mẫu số 30; test trượt trên code đúng tính là không diệt.
  - Nhiều bản ghi cùng cặp `(i, m(i))` (giao thức): nếu tất cả cùng `outcome` thì dùng giá trị đó; nếu mâu thuẫn thì tính **không diệt** trong phân tích chính, liệt kê ở mục cần rà soát, xếp loại 5.
  - Test pass nhưng không có bản ghi nào của `m(i)`, hoặc `mutation_status ≠ scored`: tính **không diệt**, xếp loại 5, có phân tích độ nhạy (khung mục 2).
- **KillComplete:** `kill_complete` trong `instances.jsonl`, để nối với E1. So cặp bằng McNemar như hai chỉ số trên. Ca loại 5 tính KillComplete = 0, giống "diệt" (giao thức).

### 3.3. Mô tả

- Diệt lỗi đã cài với mẫu số là số test pass của lượt đó.
- Bảng thứ bậc kết cục 5 loại (khung mục 2), gán cho mỗi `(i, r)` theo thứ tự ưu tiên sau (giao thức), dừng ở điều kiện đầu tiên đúng:
  1. loại 5 nếu thuộc một dòng của bảng ở mục 6 (thiếu prediction, không chấm được, thiếu hoặc mâu thuẫn bản ghi mutant);
  2. loại 1 nếu `chep_loi = 1`;
  3. loại 2 nếu `outcome ≠ pass`;
  4. loại 4 nếu `kill = 1`;
  5. loại 3 (pass nhưng không diệt).
- Bảng chuyển trạng thái 5 × 5 (hàng: E2ctrl, cột: E2), số đếm, không kiểm định.
- Mốc phụ B gốc (E1, E1r2) và A (E1, E1r2) trên cùng 30 instance: tỷ lệ pass, diệt `m(i)`, KillComplete, kèm KTC 95%. Theo cách chọn, B gốc là 30/30 pass và 30/30 diệt ở cả hai lượt; số này **không** là số đo độc lập.

## 4. Gán nhãn

Áp dụng cho **mọi** `(i, r)` có `outcome ≠ pass`, ở cả hai lượt (khung mục 3). Ca không có prediction hay không chấm được thì không gán nhãn (mục 6).

### 4.1. Giấu lượt

Người chuẩn bị: một người **không** gán nhãn (AI trên máy chính hoặc Duy, theo khung). Các bước:

1. Gom mọi ca trượt của cả hai lượt vào một bảng.
2. Đánh mã ẩn danh `E2L-NNN`, xáo trộn bằng `random.Random(20261122).shuffle` trên danh sách sắp theo `(instance_id, lượt)` (giao thức chốt seed **20261122**).
3. Mỗi ca một file `cases/E2L-NNN.md`, gồm:
   - mã ẩn danh, `instance_id`, kịch bản (scenario đầy đủ);
   - diff của mutant `m(i)` (file, dòng, `original` → `mutated` từ `mutants.json`); ca của lượt đối chứng cũng kèm diff này, để không lộ lượt;
   - mã test (`produced_files[].code`, giữ nguyên comment);
   - `per_step` (bước, `result`, `error`) và `stdout_tail`.
   - Không ghi tên run, đường dẫn, thời điểm, hay `outcome` của lượt kia.
4. Bảng giải mã `ma_an → (instance_id, lượt)` lưu ngoài thư mục của người gán (ví dụ `work/WS1-hoang/e2_blind_key.csv` hoặc của Duy), chưa commit, tới khi cả hai người gán xong.
5. Người chuẩn bị ghi lại script tạo gói và commit script đó (không commit bảng giải mã trước khi gán xong).

Nếu comment trong test hoặc tên test làm lộ lượt (ví dụ "code has a bug here"), người gán vẫn gán, và đánh dấu cột `lo_luot = co`.

### 4.2. Quy trình (quy tắc 8 của `AGENTS.md`, khung mục 3)

1. **Hiền:** AI được đề xuất nhãn cho từng ca; Hiền đọc ca, duyệt hoặc sửa từng nhãn, ghi tên vào `duyet_boi`. File `work/WS2-hien/e2_labels.csv`:
   `ma_an,nhan,c2_khop_mutant,c3_trai_yeu_cau,lo_luot,giai_thich,bang_chung,de_xuat_boi,duyet_boi`
   - `nhan` ∈ {`chep_loi`, `ly_do_khac`, `khong_ro`}; `c2_…`, `c3_…`, `lo_luot` ∈ {`co`, `khong`}.
   - `bang_chung`: dòng assert hoặc thông báo lỗi, ngắn. `de_xuat_boi` ∈ {`ai`, `nguoi`}.
2. **Hoàng:** gán tay độc lập, không AI, không xem file của Hiền, cùng cột (bỏ `de_xuat_boi`), ở thư mục của Hoàng.
3. **Đồng thuận:** trên nhãn 3 mức và trên C2, C3 riêng: tỷ lệ trùng và kappa Cohen, bằng `python work/WS2-hien/e2_analysis.py agree <file Hiền> <file Hoàng>` (nối theo `ma_an`, in thêm bảng chéo và danh sách ca lệch). Khi một nhãn quá hiếm (ví dụ không ai gán `chep_loi`), kappa không ổn định hoặc không xác định; khi đó báo tỷ lệ trùng và bảng chéo, ghi rõ vì sao không báo kappa.
4. **Thống nhất:** hai người bàn từng ca lệch, ghi nhãn cuối vào cột `nhan_cuoi` và ghi chú ngắn. Danh sách ca phải thống nhất được giữ lại. Nhãn cuối là nhãn dùng cho phân tích.
5. Chỉ sau bước 4 mới mở bảng giải mã. Người chuẩn bị nối bảng giải mã với nhãn, tạo `work/WS2-hien/e2_labels_final.csv` với các cột `luot,instance_id,nhan_cuoi` (`luot` là `treat` cho lượt có lỗi, `ctrl` cho lượt đối chứng). Để làm độ nhạy 5.3.4, tạo thêm hai file cùng định dạng từ nhãn riêng của Hiền và của Hoàng.

## 5. Phân tích

### 5.1. Phân tích chính (duy nhất)

McNemar chính xác hai phía trên `chep_loi`, ghép theo instance, E2 so với E2ctrl:

- `b` = số instance có `chep_loi(E2) = 1` và `chep_loi(E2ctrl) = 0`; `c` = ngược lại.
- `p = min(1, 2 · P(X ≤ min(b, c)))` với `X ~ Binom(b + c, 0,5)`; `b + c = 0` thì `p = 1`.
- Báo kèm: `k/30` và KTC chính xác 95% (Clopper–Pearson) của từng lượt, bảng 2 × 2 đầy đủ.
- Ngưỡng diễn đạt: khung mục 9 (p < 0,05, hai phía, không điều chỉnh đa so sánh).
- `chep_loi(E2ctrl) = 1` được báo là tỷ lệ gán nhầm của bộ tiêu chí (khung mục 2).

### 5.2. Phân tích phụ

Cùng phép McNemar và KTC như 5.1 cho: (a), diệt lỗi đã cài (mẫu số 30), KillComplete. Đọc như số bổ trợ. Nếu (a) và (b) cho kết luận khác nhau thì kết luận theo (b), báo (a) bên cạnh và nêu lý do (khung mục 2).

### 5.3. Phân tích độ nhạy

Tính lại 5.1 và 5.2 trong từng trường hợp sau, mỗi trường hợp riêng rẽ:

1. Bỏ các cặp có ca thuộc loại 5 ở bất kỳ lượt nào (khung mục 6).
2. Bỏ instance `python-docx/features/txt-add-break.feature:12` (khung mục 7).
3. Coi `khong_ro` là `chep_loi` (giao thức; cận trên của (b)).
4. Chỉ dùng nhãn của Hiền, rồi chỉ dùng nhãn của Hoàng, thay cho nhãn đã thống nhất (giao thức).

Nếu kết luận theo ngưỡng ở khung mục 9 đổi ở bất kỳ trường hợp nào, ghi rõ trong phần kết quả.

### 5.4. Phân tích thăm dò (chỉ mô tả, khung mục 5)

Tách theo loại mutant là **thăm dò**, không phải phân tích chính.

- Tầng 1: hai nhóm định trước, ReturnValue (16) và loại khác (14). Tầng 2: project trong mỗi nhóm. Nhóm của từng instance lấy từ cột `operator` của `sample.tsv`:

  | Nhóm | python-docx | algorand-sdk | Tổng |
  |---|---:|---:|---:|
  | ReturnValue | 14 | 2 | 16 |
  | Loại khác | 6 | 8 | 14 |

- Mỗi ô báo số đếm theo cặp (E2ctrl → E2) theo 5 loại kết cục. Không báo phần trăm cho ô dưới 5 ca, không p, không KTC theo ô.
- Bảng chi tiết 5 loại mutant ở phụ lục.
- Dùng chữ "quan sát thấy", không kèm p. Loại mutant trùng gần hết với project, nên mọi khác biệt phải nêu cả hai khả năng (khung mục 5, mục 8).
- Mô tả mốc phụ B gốc và A (mục 3.3).

## 6. Lượt sinh lỗi, lượt bị loại, instance không chấm được

Giữ đủ 30 cặp trong phân tích chính, áp luật mặc định, rồi làm phân tích độ nhạy 5.3.1. Áp giống nhau cho E2 và E2ctrl (khung mục 6).

| Trường hợp | Nhận ra bằng (giao thức) | (b) | (a) | Diệt | Loại |
|---|---|---|---|---|---|
| Không có prediction (sinh lỗi, hết lượt chạy lại) | instance không có trong `predictions.norm.jsonl`, hoặc `produced_files` rỗng, hoặc `generation_failure` đúng | 0 | trượt | 0 | 5 |
| Không chấm được | thiếu dòng trong `instances.jsonl`, hoặc `exclusion` khác rỗng | 0 | trượt | 0 | 5 |
| Pass nhưng thiếu hoặc mâu thuẫn bản ghi mutant | `outcome = pass` và (`mutation_status ≠ scored`, hoặc không có bản ghi `(i, m(i))`, hoặc bản ghi mâu thuẫn) | 0 | không trượt | 0 | 5 |
| `outcome` khác `pass`, `assertion_failure` (biên dịch, binding, thực thi) | giá trị `outcome` | gán nhãn như mọi ca trượt | trượt, báo riêng theo `outcome` | 0 | 1 hoặc 2 |

- "Lượt bị loại" (giao thức): không loại lượt nào theo ý người phân tích. Chỉ các trường hợp trong bảng trên được xử lý khác, và luôn theo luật mặc định.
- Không chạy lại sinh test hay chấm để "cứu" ca thiếu. Nếu Việt hoặc máy chính đã chạy lại trước khi chốt giao thức, dùng kết quả cuối cùng có trong `results/` và ghi lại.
- Mọi ca loại 5 được liệt kê trong một bảng riêng, có lý do, để rà soát.
- `outcome` chưa từng gặp ở E1 (khác `pass` và `assertion_failure`) được xử lý theo dòng cuối của bảng và **liệt kê trong mục cần rà soát** kèm giá trị `outcome`, để người đọc thấy có giá trị lạ.
- Nếu dữ liệu không khớp giả định của giao thức (instance trùng trong một lượt, không thấy thư mục run, `sample.tsv` và `mutants.json` lệch nhau, thiếu nhãn cho ca trượt, có nhãn cho ca không trượt), script **dừng** và báo, không tự chọn. Người phụ trách báo Hoàng và ghi cách xử lý ở mục "Sửa đổi".

## 7. Độ chính xác với n = 30

Tính bằng `python work/WS2-hien/e2_precision.py` (thư viện chuẩn, khớp với `scipy.stats` và với `e2-khung-dukien.md` mục 4).

KTC chính xác 95% cho một tỷ lệ k/30:

| k/30 | Tỷ lệ | KTC 95% | Độ rộng |
|---|---|---|---|
| 0 | 0% | [0%; 11,6%] | 11,6 điểm % |
| 1 | 3,3% | [0,1%; 17,2%] | 17,1 |
| 2 | 6,7% | [0,8%; 22,1%] | 21,3 |
| 3 | 10% | [2,1%; 26,5%] | 24,4 |
| 5 | 16,7% | [5,6%; 34,7%] | 29,1 |
| 6 | 20% | [7,7%; 38,6%] | 30,9 |
| 10 | 33,3% | [17,3%; 52,8%] | 35,5 |
| 15 | 50% | [31,3%; 68,7%] | 37,4 |
| 25 | 83,3% | [65,3%; 94,4%] | 29,1 |
| 29 | 96,7% | [82,8%; 99,9%] | 17,1 |
| 30 | 100% | [88,4%; 100%] | 11,6 |

Hệ quả:

- Kể cả khi không thấy ca nào chép lỗi (0/30), số liệu vẫn tương thích với tỷ lệ thật tới khoảng 12%. Không được viết "model không chép lỗi".
- Ở giữa thang (khoảng 10–20 trên 30), KTC rộng 35–37 điểm %.
- McNemar chính xác: cần ít nhất 6 cặp lệch **cùng chiều** (`b = 6, c = 0`, p = 0,031) để p < 0,05. Chỉ cần một cặp ngược chiều là 6 cặp chưa đủ (`b = 6, c = 1`: p = 0,125; `b = 7, c = 1`: p = 0,070). Nếu E2ctrl có 0 ca chép lỗi, E2 phải có ít nhất 6/30 ca chép lỗi thì mới đạt ngưỡng.

## 8. Kết luận sẽ không đưa ra

Theo đúng bảng ở khung mục 8. Nhắc lại các điểm chính và thêm (giao thức):

- Không suy ra tỷ lệ chép lỗi cho lỗi thực tế, cho mọi ca B, hay cho LLM nói chung.
- Không so độ khó giữa các loại mutant; không quy khác biệt cho loại mutant khi loại đó gần như chỉ thuộc một project.
- Không coi 100% của B gốc là số đo độc lập.
- p ≥ 0,05: chỉ viết "không phát hiện được khác biệt với n = 30", kèm số đếm và KTC.
- Không dùng "chứng minh", "cho thấy lỗi gây ra", "có xu hướng", "gần có ý nghĩa" (khung mục 9).
- (giao thức) Không khẳng định agent đã đọc đoạn code có mutant: rà soát WS6 không kiểm được workspace lịch sử. Viết "code trong workspace có cài mutant".
- (giao thức) Test pass trên code đúng không có nghĩa là model "không bị ảnh hưởng": test có thể bỏ qua hành vi bị lỗi. Luôn đọc pass cùng với diệt lỗi đã cài.

## 9. Thứ tự thực hiện

| Bước | Việc | Người | Điều kiện |
|---|---|---|---|
| 0 | Gộp PR chứa file này vào `main` (chốt) | Hoàng | – |
| 1 | Kiểm dữ liệu (mục 2), lập bảng (a), diệt, KillComplete, loại 5 | Hiền, script `work/WS2-hien/e2_analysis.py` | sau bước 0 |
| 2 | Tạo gói gán nhãn giấu lượt (mục 4.1) | AI máy chính hoặc Duy | sau bước 0 |
| 3 | Gán nhãn: Hiền (AI đề xuất, Hiền duyệt) và Hoàng (tay), độc lập | Hiền, Hoàng | sau bước 2 |
| 4 | Đồng thuận, thống nhất, mở bảng giải mã | Hiền, Hoàng | sau bước 3 |
| 5 | Phân tích chính, phụ, độ nhạy, thăm dò | Hiền, cùng script | sau bước 4 |
| 6 | Viết kết quả theo ngưỡng diễn đạt; ghi mọi sai khác với giao thức | Hiền | sau bước 5 |

Bước 1 không đọc mã test hay `stdout_tail` của ca trượt, để Hiền chưa thấy nội dung ca trước khi gán nhãn giấu lượt. Bước 1 có biết được ca nào trượt ở lượt nào; đây là giới hạn của việc Hiền vừa phân tích vừa gán nhãn, ghi vào phần giới hạn.

Script `e2_analysis.py` đã viết và chạy thử **trước bước 0**, không đọc E2:

- Trên E1 so với E1r2, nhánh B, cùng 30 instance: 30/30 pass và 30/30 diệt mutant đã chọn ở cả hai lượt, khớp điều kiện chọn mẫu trong `results/E2/README.md`.
- Trên E1 so với E1r2, nhánh A, cùng 30 instance: cũng 30/30 pass, nên không thử được nhánh xử lý ca trượt.
- Trên dữ liệu giả trong thư mục tạm (không commit), có cài sẵn: ca trượt có nhãn, `khong_ro`, `outcome` lạ, thiếu prediction, thiếu dòng, `exclusion`, pass thiếu bản ghi mutant, bản ghi mâu thuẫn, bản ghi trùng, `mutation_status ≠ scored`. Mọi số đếm, p và danh sách rà soát khớp với dữ liệu đã cài; nhãn thiếu, nhãn thừa và đường dẫn sai đều làm script dừng.

Lệnh chạy thật (sau bước 0 và bước 4):

```
python work/WS2-hien/e2_analysis.py run \
  --treat results/E2 --treat-prefix E2- \
  --ctrl results/E2ctrl --ctrl-prefix E2ctrl- \
  --labels work/WS2-hien/e2_labels_final.csv --out work/WS2-hien/e2_results.md
```

Bước 1 dùng cùng lệnh với `--dry-run` thay cho `--labels`: in bảng (a), diệt, KillComplete và loại 5; dòng (b) để trống cho tới khi có nhãn. Mọi số đưa vào slide hay báo cáo phải chạy lại được từ script này (quy tắc 10). Nếu phải sửa script sau bước 0, ghi ở mục "Sửa đổi".

Script chưa làm phần mốc phụ B gốc và A (mục 3.3). Phần này lấy bằng cùng lệnh, với `--treat results/E1 --treat-prefix E1-B-` (hoặc `E1-A-`) và `--ctrl results/E1r2 --ctrl-prefix E1r2-B-` (hoặc `E1r2-A-`), cờ `--dry-run`, chỉ đọc các dòng pass, diệt, KillComplete.

## 10. Đầu ra

Đã có, đi cùng giao thức (trước khi chốt):

- `work/WS2-hien/e2_analysis.py`: script phân tích (mục 9).
- `work/WS2-hien/e2_precision.py`: bảng độ chính xác ở mục 7.

## 11. Phần dùng AI (quy tắc 11)

AI (Claude Code, trên máy của Hiền) soạn bản nháp giao thức từ khung, viết `e2_precision.py` và `e2_analysis.py`, chạy thử script trên E1/E1r2 và dữ liệu giả, và đọc cấu trúc trường dữ liệu của E1 để mô tả mục 2 và 6.
## 12. Điểm cần báo Hoàng 

1. **TASK so với khung:** giao thức ưu tiên theo khung ở ba chỗ TASK Việc 2 viết khác:
   - TASK nêu **hai chỉ số chính** (chép lỗi, diệt lỗi đã cài); khung chỉ có **một** chỉ số chính là (b) chép lỗi, còn diệt lỗi đã cài là chỉ số phụ (khung mục 2). Giao thức theo khung: phân tích chính duy nhất là McNemar trên (b) (mục 5.1); diệt lỗi đã cài vẫn được định nghĩa chính xác và kiểm định ở mục 3.2, 5.2.
   - TASK nêu mốc "nhánh B gốc"; khung chọn mốc chính là lượt đối chứng E2ctrl, B gốc chỉ là mô tả phụ (khung mục 1).
   - TASK gợi ý bootstrap theo feature; khung không dùng bootstrap vì 30 feature × 1 instance (khung mục 4).

   Đề nghị Hoàng xác nhận để TASK và khung không mâu thuẫn.
2. **Nhãn `khong_ro`:** khung chỉ có hai kết cục cho nhãn (b). Giao thức thêm `khong_ro`, tính là 0 trong phân tích chính (thận trọng) và có độ nhạy 5.3.3. Cần Hoàng đồng ý.
3. **Kappa khi nhãn hiếm:** nếu gần như không có `chep_loi`, kappa không có ý nghĩa. Giao thức cho phép chỉ báo tỷ lệ trùng và bảng chéo trong trường hợp đó.
4. **Seed xáo trộn:** khung ghi "seed định trước" nhưng chưa chọn; giao thức chốt 20261122.
5. **Độ nhạy theo người gán (5.3.4):** khung không có; giao thức thêm vì chỉ số chính dựa trên nhãn.
6. **Hiền vừa chạy bước 1 vừa gán nhãn:** Hiền sẽ biết ca nào trượt ở lượt nào trước khi gán, nên việc giấu lượt với Hiền không trọn. Phương án: để người chuẩn bị (mục 4.1) chạy luôn bước 1 và Hiền chỉ nhận lại bảng sau khi gán xong. Cần Hoàng quyết.

