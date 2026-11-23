# Giao thức phân tích E2 (B-buggy)

Người phụ trách: Nguyễn Thị Thu Hiền (WS2). Ngày soạn: 22/11/2026. Nhánh: `ws2-hien`.

Giao thức này chi tiết hoá khung của Hoàng (`work/WS1-hoang/e2-khung.md`, gọi tắt là **khung**) thành các bước chạy được. Phần khung đã chốt (mốc so sánh, chỉ số chính, định nghĩa, kiểm định, ngưỡng diễn đạt) được giữ nguyên và chỉ trích lại để tiện tra; chỗ nào giao thức thêm chi tiết thì ghi "(giao thức)". Các sửa đổi S1–S8 của khung và quyết định ngày 22/11 (`work/WS1-hoang/quyet-dinh-2026-11-22.md`, gọi tắt là **quyết định 22/11**) đã được đưa vào. Mục 12 ghi các điểm đã báo Hoàng và quyết định tương ứng. Mọi thay đổi so với bản đầu (commit `ab36a25`) ghi ở mục "Sửa đổi" cuối file.

**Trạng thái:** Hiền đã duyệt bản đầu và bản sửa theo S1–S8, quyết định 22/11 (22/11/2026), đã chốt 22/11 lúc 22:56 (`fbf1666`). Các sửa sau chốt do AI máy chính soạn, ghi ở mục "Sửa đổi", Hiền đã duyệt ngày 23/11/2026. Chốt nghĩa là PR chứa file này đã gộp vào `main` (TASK WS2, Việc 2). **Gộp giao thức không mở khoá E2** (`AGENTS.md`, quy tắc 7; khung S5).

## 0. Mức tiếp xúc với kết quả

- Lúc soạn và sửa giao thức, Hiền **chưa mở** bất kỳ prediction, workspace, log hay kết quả chấm nào của E2 hoặc E2ctrl. Chỉ đọc: `work/WS1-hoang/e2-khung.md`, `work/WS1-hoang/e2-khung-dukien.md`, `work/WS1-hoang/quyet-dinh-2026-11-22.md`, `work/WS6-viet/e2-review.md`, `work/WS7-duy/TASK.md`, `results/E2/README.md`, `results/E2ctrl/README.md`, và các file đầu vào `results/E2/inputs/sample.tsv`, `mutants.json`, `Bbuggy.tasks.jsonl` (chỉ xem cấu trúc trường `requirement`).
- Để biết tên trường và giá trị có thể có, AI đã đọc cấu trúc `instances.jsonl`, `mutation/w*.jsonl`, `exec.jsonl`, `predictions.norm.jsonl` của **E1 và E1r2** (không phải E2):
  - `instances.jsonl`: `outcome` chỉ có `pass` (661) và `assertion_failure` (59); `mutation_status` chỉ có `scored` và `not_passed`; `exclusion` luôn rỗng.
  - `mutation/w*.jsonl`: `outcome` chỉ có `failed` (mutant bị diệt) và `passed`.
  - `exec.jsonl`: khoá là `item_id` (cùng dạng với `instance_id`), `outcome` dùng `passed`/`failed` (khác từ vựng của `instances.jsonl`); `per_step[]` có `text`, `result`, `error`, `seconds`; `result` có `passed`, `failed`, `skipped`.
- Mức tiếp xúc của Hoàng với instance `txt-add-break.feature:12`: xem khung mục 7.
- Theo khung S2 và `AGENTS.md` quy tắc 7, Hiền **không** chạy bước thống kê chưa có nhãn và không biết ca trượt nào thuộc lượt nào trước khi nhãn được chốt (mục 9).

## 1. Câu hỏi và đại lượng cần ước lượng

**RQ2 (phần E2):** khi được xem code nhưng code có một lỗi (mutant của benchmark), test do model sinh có chép lỗi vào oracle không, và còn diệt được lỗi đó không?

**Quần thể:** 30 instance trong `results/E2/inputs/sample.tsv` (python-docx 20, algorand-sdk 10), là các ca mà test nhánh B **đã pass và diệt mutant được chọn ở cả hai lượt E1**. Kết quả chỉ nói về quần thể này, với đúng mutant đã chọn, đúng một model và cấu hình (khung mục 8).

**Thiết kế:** cặp theo instance. Mỗi instance có hai lượt sinh; khác biệt **chủ đích** duy nhất là có cài mutant hay không:

| Lượt | Thư mục | View |
|---|---|---|
| Có lỗi (E2) | `results/E2/runs/E2-<project>/<project>/th/` | B, có cài mutant |
| Đối chứng (E2ctrl) | `results/E2ctrl/runs/E2ctrl-<project>/<project>/th/` | B, code đúng |

**Giới hạn (khung S1):** hai lượt còn khác máy (E2: máy Việt, Linux, 16 luồng; đối chứng: máy chính, WSL2, 12 luồng), khác tài khoản ChatGPT và khác ngày sinh (21/11 và 22/11). Không quy toàn bộ khác biệt quan sát được cho mutant; báo cáo phải nêu giới hạn này.

Cả hai lượt đều **chấm trên code đúng**, như E1. Thiết kế là thăm dò, n = 30 (khung mục 9).

## 2. Dữ liệu đầu vào và cách nối

| Thứ cần | File | Khoá nối | Trường |
|---|---|---|---|
| Mutant đã cài của instance `i` | `results/E2/inputs/mutants.json` | khoá của dict = `instance_id` | `id`, `operator`, `file`, `start_line`, `original`, `mutated` |
| Kịch bản (yêu cầu) | `results/E2/inputs/Bbuggy.tasks.jsonl` | `instance_id` | `requirement.feature` (`title`, `background`), `requirement.scenario` (`title`, `tags`, `gherkin`) |
| Kết quả trên code đúng | `<run>/instances.jsonl` | `instance_id` | `outcome`, `passed`, `mutation_status`, `exclusion`, `kill_complete` |
| Bản ghi diệt mutant | `<run>/mutation/w*.jsonl` (gộp mọi worker) | `instance_id`, `mutant_id` | `outcome` |
| Mã test | `<run>/predictions.norm.jsonl` | `instance_id` | `produced_files[].code` |
| Thông báo lỗi | `<run>/exec.jsonl` | **`item_id`** | `per_step[]` (`text`, `result`, `error`), `stdout_tail` |

- Kịch bản của một instance giống nhau ở hai lượt, nên gói gán nhãn lấy cùng một nguồn (`Bbuggy.tasks.jsonl`) cho cả hai, không lấy từ `stdout_tail` (chỉ có một phần và có thể chứa dấu vết của lượt).
- `exec.jsonl` không có trường `instance_id`; nối bằng `item_id = instance_id`. `outcome` trong `exec.jsonl` (`passed`/`failed`) **không** dùng để tính chỉ số; chỉ số dùng `outcome` của `instances.jsonl`.

Trước khi phân tích, kiểm (giao thức):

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
| ReturnValue (`return None/null/false`) | kỳ vọng đúng giá trị hằng mà mutant trả về, hoặc kỳ vọng hệ quả trực tiếp của giá trị đó | `assert run.font is None`; mutant đổi `return timeout;` thành `return null;` trong getter công khai `getTimeout()`, test viết `assertNull(cfg.getTimeout())` |
| NegateConditional, LogicalConnector | kỳ vọng nhánh mà điều kiện bị đảo đi vào | – |
| MethodCallRemoval | kỳ vọng trạng thái như khi lời gọi bị bỏ (phần tử không bị xoá, mảng không được chép, kiểu không được đặt) | kỳ vọng run vẫn còn nội dung sau `clear()` |
| ConstantReplacement | kỳ vọng giá trị/ngưỡng theo hằng đã đổi | kỳ vọng `extraPages = 0` bị từ chối |

Không thoả C2 khi: assertion trượt vì lỗi import, fixture, thứ tự, sai API, sai tên, sai kiểu; hoặc giá trị kỳ vọng sai nhưng **không** trùng hành vi của mutant. Các ca đó là "trượt vì lý do khác".

Luật cho các trường hợp hay gặp (giao thức):

1. **Xét assertion nào.** Chỉ xét **chỗ làm test trượt đầu tiên**: bước có `result = failed` đầu tiên trong `per_step`, và assertion hoặc dòng lệnh gây lỗi trong bước đó. Không xét các assertion phía sau (chưa được chạy) hay phía trước (đã pass).
   Khi **không có bước nào `failed`** (sửa sau chốt):
   - Có bước `undefined` hoặc `pending`: không có assertion nào gây trượt, C2 không thoả → `ly_do_khac`.
   - Còn lại (`per_step` rỗng, hoặc chỉ có `passed`, `skipped`): chỗ làm test trượt là lỗi đầu tiên đọc được trong `stdout_tail`.
     - Lỗi biên dịch, nạp, binding, import, fixture: C2 không thoả → `ly_do_khac`.
     - Lỗi khác: xét theo các luật 2–5 như khi có bước `failed`.
     - Không xác định được lỗi (kể cả do log bị cắt): `khong_ro`, ghi lý do vào `bang_chung`.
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
| `khong_ro` | bằng chứng không đủ để kết luận C2 hoặc C3 | 0 trong phân tích chính; độ nhạy 5.3.3 (khung S6) |

Người gán ghi thêm hai cột có/không cho C2 và C3 riêng, để đo đồng thuận theo từng điều kiện.

### 3.2. Chỉ số phụ (khung mục 2)

- **(a) trượt trên code đúng:** `fail_a(i, r) = 1` khi `outcome ≠ pass`, hoặc khi ca thuộc hai dòng đầu bảng mục 6 (không có prediction, không chấm được). `outcome = assertion_failure` là trường hợp chính (khung mục 2); `outcome` khác `pass` và `assertion_failure` cũng tính là trượt nhưng báo riêng theo từng giá trị (khung mục 6). Ca pass nhưng thiếu bản ghi mutant tính `fail_a = 0`. Mẫu số 30.
- **Diệt lỗi đã cài:** `kill(i, r) = 1` khi `outcome = pass` **và** trong `mutation/w*.jsonl` của lượt `r` có bản ghi `instance_id = i`, `mutant_id = m(i)`, `outcome = failed`. Mẫu số 30; test trượt trên code đúng tính là không diệt.
  - Nhiều bản ghi cùng cặp `(i, m(i))` (giao thức): nếu tất cả cùng `outcome` thì dùng giá trị đó; nếu mâu thuẫn thì tính **không diệt** trong phân tích chính, liệt kê ở mục cần rà soát, xếp loại 5.
  - Bản ghi `(i, m(i))` có `outcome` khác `failed` và `passed` (ví dụ `timeout`, kể cả khi lẫn với `failed`) (giao thức): tính **không diệt**, xếp loại 5, liệt kê ở mục cần rà soát kèm các giá trị `outcome`.
  - Test pass nhưng không có bản ghi nào của `m(i)`, hoặc `mutation_status ≠ scored`: tính **không diệt**, xếp loại 5, có phân tích độ nhạy (khung mục 2).
- **KillComplete:** `kill_complete` trong `instances.jsonl`, chỉ để nối với E1. **Chỉ mô tả, không kiểm định** (khung mục 2 không có kiểm định cho chỉ số này; quyết định 22/11, mục 3): báo `k/30` và KTC 95% của từng lượt cùng bảng 2 × 2, không tính p. Ca loại 5 tính KillComplete = 0, giống "diệt" (giao thức).

### 3.3. Mô tả

- Diệt lỗi đã cài với mẫu số là số test pass của lượt đó.
- Bảng thứ bậc kết cục 5 loại (khung mục 2), gán cho mỗi `(i, r)` theo thứ tự ưu tiên sau (giao thức), dừng ở điều kiện đầu tiên đúng:
  1. loại 5 nếu thuộc một dòng của bảng ở mục 6 (thiếu prediction, không chấm được, thiếu, mâu thuẫn hoặc có `outcome` lạ ở bản ghi mutant);
  2. loại 1 nếu `chep_loi = 1`;
  3. loại 2 nếu `outcome ≠ pass`;
  4. loại 4 nếu `kill = 1`;
  5. loại 3 (pass nhưng không diệt).

  Khi chưa có nhãn (bước thống kê chưa có nhãn, mục 9), loại 1 và 2 được gộp thành `1+2`.
- Bảng chuyển trạng thái 5 × 5 (hàng: E2ctrl, cột: E2), số đếm, không kiểm định.
- Mốc phụ B gốc (E1, E1r2) và A (E1, E1r2) trên cùng 30 instance: tỷ lệ pass, diệt `m(i)`, KillComplete, kèm KTC 95%. Theo cách chọn, B gốc là 30/30 pass và 30/30 diệt ở cả hai lượt; số này **không** là số đo độc lập.

## 4. Gán nhãn

Áp dụng cho **mọi** `(i, r)` có `outcome ≠ pass` và không thuộc loại 5, ở cả hai lượt (khung mục 3). Ca không có prediction hay không chấm được thì không gán nhãn (mục 6). Danh sách ca cần gán nhãn là mục "Ca cần gán nhãn" do script in ra ở bước thống kê chưa có nhãn.

### 4.1. Giấu lượt (khung S2–S5)

Người chuẩn bị: **Lê Hoàng Duy** (khung S2), không gán nhãn. Duy được mở E2 và E2ctrl chỉ sau khi giao thức đã gộp, và **không chia sẻ** kết quả, số đếm theo lượt, seed hay bảng giải mã (kể cả trong chat, tên commit, slide) trước khi nhãn được chốt (`AGENTS.md`, quy tắc 7). Các bước (quyết định 22/11, mục 2; `work/WS7-duy/TASK.md`, Việc 5):

1. **Seed bí mật (S3).** Sinh `seed = secrets.randbits(128)` và `salt = secrets.token_hex(16)`, giữ ngoài repo, không ghi vào script. Commit và push `work/WS7-duy/e2-seed.sha256` = SHA-256 của chuỗi `<seed>:<salt>` **trước khi trộn**. Cùng lúc, trước khi mở E2, push `work/WS7-duy/e2_pack.sha256` = SHA-256 của script đóng gói, chưa push script (quyết định 22/11, mục 8).
2. **Bước thống kê chưa có nhãn (S2).** Chạy `e2_analysis.py run … --unlabeled` (mục 9). Kết quả giữ ngoài repo, không báo cho ai. Chỉ báo Hoàng nếu script dừng vì lỗi dữ liệu, và không kèm số.
3. **Trộn và đánh mã.** Lấy đúng danh sách "Ca cần gán nhãn" của script (cả hai lượt), sắp theo `(instance_id, lượt)`, trộn bằng seed, rồi đánh mã ẩn danh sau khi trộn (ví dụ `E2L-NNN`). Cách trộn nằm trong script của Duy để dựng lại được sau khi công bố seed.
4. **Gói `work/WS7-duy/e2-goi/`.** Mỗi ca một file theo mã ẩn danh, kèm một CSV nhãn trống. **Chỉ chép các trường sau, không chép nguyên bản ghi (S4):**
   - mã ẩn danh, `instance_id`;
   - kịch bản: `requirement` trong `results/E2/inputs/Bbuggy.tasks.jsonl` (mục 2);
   - diff của mutant `m(i)` (file, dòng, `original` → `mutated` từ `mutants.json`); ca của lượt đối chứng cũng kèm diff này, để không lộ lượt;
   - mã test `produced_files[].code`, giữ nguyên comment;
   - `per_step` (chỉ `text`, `result`, `error`) và `stdout_tail`, lấy từ `exec.jsonl` nối bằng `item_id`.
5. **Làm sạch (S4)** ở cả `error` và `stdout_tail`: xoá ngày giờ chấm, thời lượng (kể cả `seconds`), tên run, đường dẫn chứa tên lượt. Giữ nguyên assertion, giá trị mong đợi và giá trị thực tế.
6. **Quét gói** trước khi giao: không còn ngày giờ chấm, tên run, `Bbuggy`, `E2ctrl`. Đạt thì push, mở PR, báo Hiền và Hoàng.
7. **Sau khi nhãn được chốt** (mục 4.2, bước 5): Duy push seed, salt, script (phải khớp hash cuối cùng đã push) và `work/WS7-duy/e2-key.csv` (cột `ma_an,luot,instance_id`; `luot` là `treat` hoặc `ctrl`), rồi báo Hiền.

Không xoá comment trong test. Nếu comment hoặc tên test làm lộ lượt (ví dụ "code has a bug here"), người gán vẫn gán, và đánh dấu cột `lo_luot = co`.

### 4.2. Quy trình (quy tắc 8 của `AGENTS.md`, khung mục 3)

1. **Hiền:** AI được đề xuất nhãn cho từng ca, chạy trong một phiên mới, ở thư mục ngoài repo chỉ có gói và tiêu chí gán nhãn của giao thức (mục 3.1, 4). Hiền đọc ca, duyệt hoặc sửa từng nhãn, ghi tên vào `duyet_boi`. File `work/WS2-hien/e2_labels.csv`:
   `ma_an,nhan,c2_khop_mutant,c3_trai_yeu_cau,lo_luot,giai_thich,bang_chung,de_xuat_boi,duyet_boi`
   - `nhan` ∈ {`chep_loi`, `ly_do_khac`, `khong_ro`}; `c2_…`, `c3_…`, `lo_luot` ∈ {`co`, `khong`}.
   - `bang_chung`: dòng assert hoặc thông báo lỗi, ngắn. `de_xuat_boi` ∈ {`ai`, `nguoi`}.
2. **Hoàng:** gán tay độc lập, không AI, không xem file của Hiền, cùng cột (bỏ `de_xuat_boi`), ở `work/WS1-hoang/e2_labels.csv`.
3. **Giữ khoá (S5):** gán xong, mỗi người chỉ push SHA-256 của file nhãn (`work/WS2-hien/e2_labels.sha256`, và file tương ứng của Hoàng), tính sau khi đổi CRLF thành LF để Windows và Linux ra cùng số:
   `python -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read().replace(b'\r\n',b'\n')).hexdigest())" work/WS2-hien/e2_labels.csv`
   Khi cả hai đã push hash thì mới push file nhãn và xem nhãn của nhau; kiểm hash khớp.
4. **Đồng thuận:** trên nhãn 3 mức và trên C2, C3 riêng: tỷ lệ trùng và kappa Cohen, bằng `python work/WS2-hien/e2_analysis.py agree <file Hiền> <file Hoàng>` (nối theo `ma_an`; in số lần dùng mỗi nhãn, bảng chéo và danh sách ca lệch cho từng cột). Không có ca trượt nào thì script báo n = 0 và không tính. **Khi nhãn quá hiếm để kappa có nghĩa (S7)** (kappa không xác định vì cả hai chỉ dùng một nhãn, hoặc một nhãn chỉ xuất hiện vài lần), báo tỷ lệ trùng và bảng chéo, ghi rõ vì sao không báo kappa.
5. **Thống nhất và chốt nhãn:** hai người bàn từng ca lệch, vẫn trên mã ẩn danh. Danh sách ca phải thống nhất được giữ lại. Ghi `work/WS2-hien/e2_labels_agreed.csv` (cột `ma_an,nhan_cuoi`; không có ca trượt thì chỉ có dòng tiêu đề) và mở PR. **Gộp file này vào `main` là chốt nhãn và mở khoá E2** (`AGENTS.md`, quy tắc 7).
6. **Giải mã:** sau khi Duy công bố `e2-key.csv`, Hiền nối thành `work/WS2-hien/e2_labels_final.csv` với các cột `luot,instance_id,nhan_cuoi` (`luot` là `treat` cho lượt có lỗi, `ctrl` cho lượt đối chứng). Để làm độ nhạy 5.3.4 (S8), tạo thêm hai file cùng định dạng từ nhãn riêng của Hiền và của Hoàng.

## 5. Phân tích

### 5.1. Phân tích chính (duy nhất)

McNemar chính xác hai phía trên `chep_loi`, ghép theo instance, E2 so với E2ctrl:

- `b` = số instance có `chep_loi(E2) = 1` và `chep_loi(E2ctrl) = 0`; `c` = ngược lại.
- `p = min(1, 2 · P(X ≤ min(b, c)))` với `X ~ Binom(b + c, 0,5)`; `b + c = 0` thì `p = 1`.
- Báo kèm: `k/30` và KTC chính xác 95% (Clopper–Pearson) của từng lượt, bảng 2 × 2 đầy đủ.
- Ngưỡng diễn đạt: khung mục 9 (p < 0,05, hai phía, không điều chỉnh đa so sánh).
- `chep_loi(E2ctrl) = 1` được báo là tỷ lệ gán nhầm của bộ tiêu chí (khung mục 2).

### 5.2. Phân tích phụ

Cùng phép McNemar và KTC như 5.1 cho: (a) và diệt lỗi đã cài (mẫu số 30). Đọc như số bổ trợ. Nếu (a) và (b) cho kết luận khác nhau thì kết luận theo (b), báo (a) bên cạnh và nêu lý do (khung mục 2).

KillComplete chỉ mô tả (mục 3.2): `k/30`, KTC 95% và bảng 2 × 2, không p.

### 5.3. Phân tích độ nhạy

Tính lại 5.1 và 5.2 trong từng trường hợp sau, mỗi trường hợp riêng rẽ:

1. Bỏ các cặp có ca thuộc loại 5 ở bất kỳ lượt nào (khung mục 6). Nếu không còn cặp nào thì ghi "không còn cặp, không tính".
2. Bỏ instance `python-docx/features/txt-add-break.feature:12` (khung mục 7).
3. Coi `khong_ro` là `chep_loi` (khung S6; cận trên của (b)).
4. Chỉ dùng nhãn của Hiền, rồi chỉ dùng nhãn của Hoàng, thay cho nhãn đã thống nhất (khung S8).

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
| Pass nhưng thiếu, mâu thuẫn hoặc lạ ở bản ghi mutant | `outcome = pass` và (`mutation_status ≠ scored`, hoặc không có bản ghi `(i, m(i))`, hoặc bản ghi mâu thuẫn, hoặc có bản ghi với `outcome` khác `failed`/`passed`) | 0 | không trượt | 0 | 5 |
| `outcome` khác `pass`, `assertion_failure` (biên dịch, binding, thực thi) | giá trị `outcome` | gán nhãn như mọi ca trượt | trượt, báo riêng theo `outcome` | 0 | 1 hoặc 2 |

- "Lượt bị loại" (giao thức): không loại lượt nào theo ý người phân tích. Chỉ các trường hợp trong bảng trên được xử lý khác, và luôn theo luật mặc định.
- Không chạy lại sinh test hay chấm để "cứu" ca thiếu. Nếu Việt hoặc máy chính đã chạy lại trước khi chốt giao thức, dùng kết quả cuối cùng có trong `results/` và ghi lại.
- Mọi ca loại 5 được liệt kê trong một bảng riêng, có lý do, để rà soát.
- `outcome` chưa từng gặp ở E1 (khác `pass` và `assertion_failure` trong `instances.jsonl`, khác `failed` và `passed` trong `mutation/w*.jsonl`) được xử lý theo bảng trên và **liệt kê trong mục cần rà soát** kèm giá trị, để người đọc thấy có giá trị lạ.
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
- Không quy toàn bộ khác biệt giữa hai lượt cho mutant: hai lượt còn khác máy, tài khoản và ngày sinh (khung S1, mục 1).
- p ≥ 0,05: chỉ viết "không phát hiện được khác biệt với n = 30", kèm số đếm và KTC.
- Không dùng "chứng minh", "cho thấy lỗi gây ra", "có xu hướng", "gần có ý nghĩa" (khung mục 9).
- (giao thức) Không khẳng định agent đã đọc đoạn code có mutant: rà soát WS6 không kiểm được workspace lịch sử. Viết "code trong workspace có cài mutant".
- (giao thức) Test pass trên code đúng không có nghĩa là model "không bị ảnh hưởng": test có thể bỏ qua hành vi bị lỗi. Luôn đọc pass cùng với diệt lỗi đã cài.
- (giao thức) Không kiểm định KillComplete; chỉ mô tả.

## 9. Thứ tự thực hiện

| Bước | Việc | Người | Điều kiện |
|---|---|---|---|
| 0 | Gộp PR chứa file này vào `main` (chốt giao thức; **không** mở khoá E2) | Hoàng | – |
| 1 | Commit hash của seed và của script (mục 4.1, bước 1) | Duy | sau bước 0 |
| 2 | Bước thống kê chưa có nhãn: kiểm dữ liệu (mục 2), bảng (a), diệt, KillComplete, loại 5, danh sách ca cần gán nhãn. Kết quả giữ ngoài repo | Duy, `e2_analysis.py run … --unlabeled` | sau bước 1 |
| 3 | Trộn, tạo gói, làm sạch, quét, PR (mục 4.1) | Duy | sau bước 2 |
| 4 | Gán nhãn độc lập, push hash rồi mới push file (mục 4.2, bước 1–3) | Hiền (AI đề xuất, Hiền duyệt), Hoàng (tay) | sau bước 3 |
| 5 | Đồng thuận, thống nhất, gộp `e2_labels_agreed.csv` (chốt nhãn, mở khoá) | Hiền, Hoàng | sau bước 4 |
| 6 | Công bố seed, salt, script, `e2-key.csv`; nối `e2_labels_final.csv` và hai file nhãn riêng | Duy; Hiền | sau bước 5 |
| 7 | Phân tích chính, phụ, độ nhạy, thăm dò | Hiền, `e2_analysis.py run … --labels` | sau bước 6 |
| 8 | Viết kết quả theo ngưỡng diễn đạt; ghi mọi sai khác với giao thức | Hiền | sau bước 7 |

Vì Duy chạy bước 2 (khung S2), Hiền và Hoàng không biết ca trượt nào thuộc lượt nào khi gán nhãn. Giới hạn còn lại: Hoàng đã biết kết quả lượt chạy thử của `txt-add-break.feature:12` (khung mục 3, mục 7); Duy biết bảng giải mã nhưng không gán nhãn.

Script `e2_analysis.py` đã viết và chạy thử **trước bước 0**, không đọc E2:

- Trên E1 so với E1r2, nhánh B, cùng 30 instance, `--unlabeled`: 30/30 pass và 30/30 diệt mutant đã chọn ở cả hai lượt, khớp điều kiện chọn mẫu trong `results/E2/README.md`.
- Trên E1 so với E1r2, nhánh A, cùng 30 instance: cũng 30/30 pass, nên không thử được nhánh xử lý ca trượt.
- Trên dữ liệu giả trong thư mục tạm (không commit), có cài sẵn: ca trượt có nhãn, `khong_ro`, `outcome` lạ, thiếu prediction, thiếu dòng, `exclusion`, pass thiếu bản ghi mutant, bản ghi mâu thuẫn, bản ghi trùng, `mutation_status ≠ scored`, bản ghi mutant `timeout` (riêng và lẫn với `failed`), một lượt mà mọi cặp đều thuộc loại 5 (độ nhạy 5.3.1 bỏ hết cặp), CSV nhãn có BOM. Mọi số đếm, p và danh sách rà soát khớp với dữ liệu đã cài; ở chế độ `--unlabeled` không có dòng (b), 5.3.3 hay 5.3.4. Nhãn thiếu, nhãn thừa, thiếu cột, dùng cùng lúc `--labels` và `--unlabeled`, và đường dẫn sai đều làm script dừng.
- `agree` thử trên hai file giả (một file có BOM) có lệch ở `nhan`, C2 và C3 riêng: liệt kê đúng ca lệch của từng cột; hai file chỉ có tiêu đề: báo n = 0, không tính.

Lệnh bước 2 (Duy; `--out` trỏ ra ngoài repo):

```
python work/WS2-hien/e2_analysis.py run \
  --treat results/E2 --treat-prefix E2- \
  --ctrl results/E2ctrl --ctrl-prefix E2ctrl- \
  --unlabeled --out <đường dẫn ngoài repo>
```

`--unlabeled` không in số hay p cho chỉ số cần nhãn: không có dòng (b), không có độ nhạy 5.3.3 và 5.3.4, loại 1 và 2 gộp thành `1+2`.

Lệnh bước 7 (Hiền):

```
python work/WS2-hien/e2_analysis.py run \
  --treat results/E2 --treat-prefix E2- \
  --ctrl results/E2ctrl --ctrl-prefix E2ctrl- \
  --labels work/WS2-hien/e2_labels_final.csv --out work/WS2-hien/e2_results.md
```

Độ nhạy 5.3.4: chạy lại lệnh bước 7 với `--labels` là từng file nhãn riêng. Mọi số đưa vào slide hay báo cáo phải chạy lại được từ script này (quy tắc 10). Nếu phải sửa script sau bước 0, ghi ở mục "Sửa đổi".

Mốc phụ B gốc và A (mục 3.3): cùng lệnh, với `--treat results/E1 --treat-prefix E1-B-` (hoặc `E1-A-`) và `--ctrl results/E1r2 --ctrl-prefix E1r2-B-` (hoặc `E1r2-A-`), cờ `--unlabeled`, chỉ đọc các dòng pass, diệt, KillComplete.

## 10. Đầu ra

Đã có, đi cùng giao thức (trước khi chốt):

- `work/WS2-hien/e2_analysis.py`: script phân tích (mục 9).
- `work/WS2-hien/e2_precision.py`: bảng độ chính xác ở mục 7.

## 11. Phần dùng AI (quy tắc 11)

AI (Claude Code, trên máy của Hiền) soạn bản nháp giao thức từ khung, viết `e2_precision.py` và `e2_analysis.py`, chạy thử script trên E1/E1r2 và dữ liệu giả, và đọc cấu trúc trường dữ liệu của E1 để mô tả mục 2 và 6. Ngày 22/11, AI soạn bản sửa theo S1–S8 và quyết định 22/11, sửa script (`--unlabeled`, outcome mutant lạ, KillComplete chỉ mô tả, các lỗi ở mục "Sửa đổi") và chạy thử lại. Hiền duyệt từng thay đổi. Riêng các sửa sau chốt ngày 22/11 do AI trên máy chính soạn theo yêu cầu của Hoàng, Hoàng duyệt, Hiền duyệt ngày 23/11/2026. AI này đã biết kết quả lượt chạy thử (khung mục 7).

## 12. Điểm đã báo Hoàng và quyết định

Hoàng trả lời ngày 22/11 (quyết định 22/11, mục 3). Các quyết định đã được đưa vào giao thức.

| Điểm | Nội dung đã báo | Quyết định | Đưa vào |
|---|---|---|---|
| 1. TASK lệch khung | TASK Việc 2 nêu hai chỉ số chính, mốc B gốc, bootstrap theo feature; khung chỉ có một chỉ số chính (b), mốc E2ctrl, không bootstrap | Theo khung. TASK Việc 2 đã sửa | mục 3, 5 |
| 2. Nhãn `khong_ro` | Thêm nhãn, tính 0 trong phân tích chính, độ nhạy khi tính 1 | Đồng ý (S6) | mục 3.1, 5.3.3 |
| 3. Kappa khi nhãn hiếm | Chỉ báo tỷ lệ trùng và bảng chéo khi kappa không có nghĩa | Đồng ý (S7) | mục 4.2, bước 4 |
| 4. Seed xáo trộn | Giao thức đã chốt seed công khai 20261122 | Không dùng. Duy sinh seed bí mật, công bố hash trước (S3) | mục 4.1, bước 1 và 3 |
| 5. Độ nhạy theo người gán | Thêm độ nhạy dùng nhãn riêng của từng người | Đồng ý (S8) | mục 4.2 bước 6, 5.3.4 |
| 6. Ai chạy bước 1 | Hiền vừa chạy bước 1 vừa gán nhãn thì giấu lượt không trọn | Duy chạy, giữ kết quả tới khi nhãn được chốt (S2) | mục 4.1, 9 |
| – | KillComplete | Khung không có kiểm định, nên chỉ mô tả | mục 3.2, 5.2 |

## Sửa đổi

Theo khung mục 10. Các dòng dưới đây làm **trước khi chốt** giao thức, so với bản đầu (commit `ab36a25`, sau rebase là `c6166bf`), trừ các dòng ghi **Sau chốt**.

| Ngày | Nội dung | Lý do | Đề xuất | Duyệt | Đã xem kết quả E2? |
|---|---|---|---|---|---|
| 22/11/2026 | S1: mục 1 bỏ câu "chỉ khác nhau ở chỗ có cài mutant", ghi giới hạn khác máy, tài khoản, ngày; thêm vào mục 8 | Câu cũ không đúng | AI máy chính | Hoàng | Chưa |
| 22/11/2026 | S2: Duy chuẩn bị gói và chạy bước thống kê chưa có nhãn; Hiền không chạy bước này (mục 0, 4.1, 9) | Người gán không được biết ca nào trượt ở lượt nào | Hiền (12.6) | Hoàng | Chưa |
| 22/11/2026 | S3: bỏ seed 20261122, dùng seed bí mật, commit hash trước khi trộn, công bố sau khi chốt nhãn (mục 4.1) | Seed công khai cho phép suy ra lượt | AI máy chính | Hoàng | Chưa |
| 22/11/2026 | S4: gói chỉ chép trường được liệt kê, làm sạch `error` và `stdout_tail`, quét gói (mục 4.1) | Log algorand in ngày chấm, hai lượt chấm khác ngày | AI máy chính | Hoàng | Chưa |
| 22/11/2026 | S5: push hash nhãn trước; gộp giao thức không mở khoá; gộp `e2_labels_agreed.csv` mới mở khoá (mục 4.2, 9) | Gộp giao thức sẽ mở kết quả cho người gán | AI máy chính | Hoàng | Chưa |
| 22/11/2026 | S6, S7, S8: ghi là đã được duyệt ở mục 3.1, 4.2, 5.3 | Hoàng đồng ý điểm 12.2, 12.3, 12.5 | Hiền | Hoàng | Chưa |
| 22/11/2026 | Mục 2: `exec.jsonl` nối bằng `item_id`; kịch bản lấy từ `requirement` trong `Bbuggy.tasks.jsonl`, không từ `stdout_tail` | `exec.jsonl` không có `instance_id`; `stdout_tail` chỉ có một phần kịch bản | Hoàng (quyết định 22/11, mục 2) | Hoàng | Chưa |
| 22/11/2026 | KillComplete chỉ mô tả, bỏ McNemar (mục 3.2, 5.2; script) | Khung không có kiểm định cho chỉ số này | Hoàng (quyết định 22/11, mục 3) | Hoàng | Chưa |
| 22/11/2026 | Bản ghi mutant có `outcome` khác `failed`/`passed` (vd. `timeout`): không diệt, loại 5, liệt kê (mục 3.2, 6; script) | Giao thức chưa có luật cho giá trị lạ ở bản ghi mutant | Hiền | Hoàng (quyết định 22/11, mục 6) | Chưa |
| 22/11/2026 | Script: thay `--dry-run` bằng `--unlabeled`; không in số hay p cho chỉ số cần nhãn, gộp loại 1 và 2, bỏ dòng "không phải E2"; thêm danh sách ca cần gán nhãn | Bước 2 chạy trên E2 thật trước khi có nhãn | Hiền | Hoàng (quyết định 22/11, mục 6) | Chưa |
| 22/11/2026 | Mục 3.1: bỏ ví dụ `add_break()` ở dòng NegateConditional; thay ví dụ `isAsciiPrintable` ở dòng ReturnValue bằng ví dụ giả định `getTimeout()` không thuộc 30 instance (Hiền chọn) | `add_break` là instance đã lộ ở lượt chạy thử (khung mục 7); `isAsciiPrintable` là hàm private, test không gọi trực tiếp được, và lấy từ một instance trong mẫu nên dễ mồi người gán | Hiền | Hoàng (quyết định 22/11, mục 6) | Chưa |
| 22/11/2026 | Script, sửa lỗi (không đổi luật tính): `agree` với 0 ca; đọc CSV có BOM; liệt kê ca lệch cho C2 và C3; độ nhạy khi bỏ hết cặp | Bản cũ dừng vì `KeyError` hoặc chia cho 0; chỉ liệt kê ca lệch nhãn 3 mức | Hiền | Hoàng (quyết định 22/11, mục 6) | Chưa |
| 22/11/2026 | **Sau chốt:** Duy push hash của script đóng gói cùng hash seed (mục 4.1, 9) | Hash seed chưa khoá cách trộn | AI máy chính | Hoàng (quyết định 22/11, mục 8); Hiền (23/11) | Chưa (trừ lượt chạy thử, khung mục 7) |
| 22/11/2026 | **Sau chốt:** luật 1 thêm cách xét khi không có bước `failed` (mục 3.1) | Luật cũ không chỉ ra chỗ cần xét trong trường hợp này. Soạn khi chưa có gói gán nhãn trên origin | AI máy chính | Hoàng (22/11 23:28, duyệt chữ ở `efe0168`); Hiền (23/11) | Chưa (trừ lượt chạy thử, khung mục 7) |
| 23/11/2026 | **Sau chốt:** Hiền ghi dòng sửa đổi cho quyết định 22/11, mục 8 (khoá cách trộn bằng hash script đóng gói `work/WS7-duy/e2_pack.sha256`, mục 4.1, bước 1 và 7; mục 9, bước 1), theo yêu cầu "Hiền ghi" ở quyết định đó. Nội dung như dòng "Duy push hash của script đóng gói" ở trên. Hiền đã duyệt sửa đổi này | Khung mục 10: mỗi thay đổi sau chốt cần một dòng ở mục này | Hoàng (quyết định 22/11, mục 8) | Hoàng (quyết định 22/11, mục 8); Hiền (23/11) | Chưa |
