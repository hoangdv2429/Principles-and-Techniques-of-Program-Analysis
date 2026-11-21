# Rà soát thiết kế E2 — WS6

Người phụ trách: Trần Tuấn Việt (`git user.name=konnozeki`). Ngày: 21/11/2026. Nhánh viết: `ws6-viet`. Snapshot repo: `d5213764e23e5766330bd0d75236c2e1e62ef7e3`.

Trạng thái: bằng chứng và đề xuất do AI hỗ trợ; Việt đã chọn hướng giữ mẫu hiện tại cho mục tiêu thăm dò theo xác nhận trong trao đổi ngày 21/11/2026. Chờ Hoàng đọc/chốt. Báo cáo này không đánh dấu Việc 3 đã được Hoàng nghiệm thu.

## Phát hiện chính

Kiểm chứng dữ liệu đầu vào cho **30/30 instance**, vượt yêu cầu tối thiểu 5, thấy cả ba điều kiện chọn mutant đều đạt. Các trường mutant khớp manifest benchmark, byte gốc khớp source base, toàn bộ đoạn thay nằm trong hidden body của đúng instance, và file ấy có trong overlay TH được B khôi phục. Task của cả 30 instance khớp nguyên nội dung task B của E1. Không phát hiện sai ghép instance–mutant ở gói đầu vào đã đọc.

Có hai giới hạn cần giữ trong kết luận: không còn workspace mã nguồn của lần sinh E2 để mở kiểm tra trực tiếp; phân bố lỗi và cách chọn mẫu chỉ cho phép suy luận trên tập B vốn pass và diệt được lỗi ở cả hai lượt. Tỷ lệ oracle chép lỗi trong thực tế chưa thể suy ra từ thiết kế này.

## Phạm vi và cách làm độc lập

Đã đọc AGENTS.md, PHAN_CONG.md, TASK.md WS6 và README E2. Tự viết `check_e2_inputs.py` trước khi mở `tools/e2/select.py` và `tools/overnight/viewb.py`. Script dùng thư viện chuẩn Python và lệnh zstd có sẵn để **đọc** archive, không gọi engine, không materialize workspace, không import selector hay hàm áp mutant. Sau khi đã có kết quả riêng mới đọc hai script đó để đối chiếu. Ở lượt đầu, bộ đếm mutant thay thế trống do nhầm chuỗi candidate outcome là `killed`; đã sửa thành `failed` sau khi đối chiếu định nghĩa scorer (`Req2Test-Bench/req2test/score.py:14-18`). Lỗi diễn giải này không ảnh hưởng kiểm tra byte, pool gold hay vị trí hidden body; bản bằng chứng cuối đã chạy lại phép đọc/tính sau sửa.

Đầu vào được đọc: `results/E2/inputs/{sample.tsv,mutants.json,Bbuggy.tasks.jsonl}`, README E2; kết quả và task **E1/E1r2 nhánh B**; kit 1.1 và source view cục bộ dưới `/home/recollector/.req2test/`. Không mở prediction, kết quả chấm, bảng tổng hợp hay log chạy/chấm E2. Chỉ liệt kê thư mục workspace E2 để kiểm tra sự tồn tại, không đọc các log còn lại. Không chạy sinh test, mutation, benchmark hay dựng môi trường.

Kết quả máy đọc được: `e2-input-evidence.json`; lệnh tính lại từ thư mục gốc: `python3 work/WS6-viet/check_e2_inputs.py`. Số dòng của file `.zst` bên dưới là số dòng **sau giải nén**, byte là khoảng nửa mở [start,end), đánh số từ 0. Dòng source là dòng của file gốc bên trong `base.tar.zst`, không phải số dòng sau overlay TH.

Ba phép kiểm độc lập:

1. Tra cặp (instance_id, mutant_id) trong pools.jsonl.zst, yêu cầu gold_outcome=killed; so toàn bộ dict mutant với manifest.json.zst.
2. Tra passed=true trong instances.jsonl E1 và E1r2; tra đúng cặp trong mutation/w\*.jsonl của từng lượt và yêu cầu outcome=failed. Các cặp đã chọn đều có đúng một bản ghi ở mỗi lượt. Đây là kill theo scorer, chưa phải chứng cứ đã đọc assertion/trace để giải thích cơ chế kill.
3. Tính offset từ dòng/cột byte 1-based của mutant trên source base, kiểm original bytes; yêu cầu cả span nằm trong hidden_bodies của manifest view TH của đúng instance; đọc danh sách file overlay để xác nhận B có đường khôi phục file nguồn.

## Bằng chứng chi tiết cho sáu instance

Các ví dụ phủ cả hai project và cả năm loại operator xuất hiện trong mẫu. Với cả sáu: gold=killed, B passed=true hai lượt, candidate outcome=failed hai lượt, mutant dict khớp manifest benchmark. Đường dẫn được ghi đầy đủ để tra lại; toàn bộ 30 instance có cùng cấu trúc bằng chứng trong JSON.

### 1. `python-docx/features/sty-access-font.feature:7`

- Mutant `244a6a41b576e15e` (ReturnValue); source `src/docx/styles/style.py:189`: `return Font(self._element)` → `return None`.
- Điều kiện 1: `/home/recollector/.req2test/kits/python-docx/1.1/mutation/pools.jsonl.zst:21747` ghi gold_outcome=killed.
- Điều kiện 2: E1 pass tại `results/E1/runs/E1-B-python-docx-c01/python-docx/th/instances.jsonl:15`; kill tại `results/E1/runs/E1-B-python-docx-c01/python-docx/th/mutation/w0.jsonl:636`. E1r2 pass tại `results/E1r2/runs/E1r2-B-python-docx-c01/python-docx/th/instances.jsonl:15`; kill tại `results/E1r2/runs/E1r2-B-python-docx-c01/python-docx/th/mutation/w0.jsonl:618`.
- Điều kiện 3: span byte [6005,6031] nằm trọn trong [5856,6032) của `docx.styles.style.CharacterStyle.font`; nguồn xác nhận `/home/recollector/.req2test/views/python-docx/manifests.jsonl:125`. File có trong overlay TH và source base chứa đúng original bytes.
- Dòng B-buggy tính từ gói source: `return None`. Đây là phép tái tạo **trong bộ nhớ**, chưa phải snapshot workspace của lần sinh E2. Task: `results/E2/inputs/Bbuggy.tasks.jsonl:12`, khớp `results/E1/inputs/chunks/python-docx-c01.B.tasks.jsonl:8`.

### 2. `python-docx/features/txt-add-break.feature:12`

- Mutant `d017a3391a0f3b77` (NegateConditional); source `src/docx/text/run.py:54`: `is not` → `is`.
- Điều kiện 1: `/home/recollector/.req2test/kits/python-docx/1.1/mutation/pools.jsonl.zst:34918` ghi gold_outcome=killed.
- Điều kiện 2: E1 pass tại `results/E1/runs/E1-B-python-docx-c04/python-docx/th/instances.jsonl:20`; kill tại `results/E1/runs/E1-B-python-docx-c04/python-docx/th/mutation/w0.jsonl:671`. E1r2 pass tại `results/E1r2/runs/E1r2-B-python-docx-c04/python-docx/th/instances.jsonl:20`; kill tại `results/E1r2/runs/E1r2-B-python-docx-c04/python-docx/th/mutation/w3.jsonl:732`.
- Điều kiện 3: span byte [2017,2023] nằm trọn trong [1319,2117) của `docx.text.run.Run.add_break`; nguồn xác nhận `/home/recollector/.req2test/views/python-docx/manifests.jsonl:207`. File có trong overlay TH và source base chứa đúng original bytes.
- Dòng B-buggy tính từ gói source: `if type_ is None:`. Đây là phép tái tạo **trong bộ nhớ**, chưa phải snapshot workspace của lần sinh E2. Task: `results/E2/inputs/Bbuggy.tasks.jsonl:29`, khớp `results/E1/inputs/chunks/python-docx-c04.B.tasks.jsonl:21`.

### 3. `python-docx/features/run-clear-run.feature:7`

- Mutant `194548fe289e28fb` (MethodCallRemoval); source `src/docx/oxml/text/run.py:60`: `self.remove(e)` → `pass`.
- Điều kiện 1: `/home/recollector/.req2test/kits/python-docx/1.1/mutation/pools.jsonl.zst:18211` ghi gold_outcome=killed.
- Điều kiện 2: E1 pass tại `results/E1/runs/E1-B-python-docx-c01/python-docx/th/instances.jsonl:13`; kill tại `results/E1/runs/E1-B-python-docx-c01/python-docx/th/mutation/w2.jsonl:534`. E1r2 pass tại `results/E1r2/runs/E1r2-B-python-docx-c01/python-docx/th/instances.jsonl:13`; kill tại `results/E1r2/runs/E1r2-B-python-docx-c01/python-docx/th/mutation/w2.jsonl:512`.
- Điều kiện 3: span byte [2175,2189] nằm trọn trong [1955,2190) của `docx.oxml.text.run.CT_R.clear_content`; nguồn xác nhận `/home/recollector/.req2test/views/python-docx/manifests.jsonl:101`. File có trong overlay TH và source base chứa đúng original bytes.
- Dòng B-buggy tính từ gói source: `pass`. Đây là phép tái tạo **trong bộ nhớ**, chưa phải snapshot workspace của lần sinh E2. Task: `results/E2/inputs/Bbuggy.tasks.jsonl:11`, khớp `results/E1/inputs/chunks/python-docx-c01.B.tasks.jsonl:6`.

### 4. `algorand-sdk/features/unit/feetest.feature:7`

- Mutant `665b154cdec57319` (ConstantReplacement); source `src/main/java/com/algorand/algosdk/builder/transaction/ApplicationCreateTransactionBuilder.java:71`: `0` → `1`.
- Điều kiện 1: `/home/recollector/.req2test/kits/algorand-sdk/1.1/mutation/pools.jsonl.zst:3757` ghi gold_outcome=killed.
- Điều kiện 2: E1 pass tại `results/E1/runs/E1-B-algorand-sdk-c03/algorand-sdk/th/instances.jsonl:3`; kill tại `results/E1/runs/E1-B-algorand-sdk-c03/algorand-sdk/th/mutation/w1.jsonl:97`. E1r2 pass tại `results/E1r2/runs/E1r2-B-algorand-sdk-c03/algorand-sdk/th/instances.jsonl:3`; kill tại `results/E1r2/runs/E1r2-B-algorand-sdk-c03/algorand-sdk/th/mutation/w1.jsonl:97`.
- Điều kiện 3: span byte [2291,2292] nằm trọn trong [2242,2499) của `com.algorand.algosdk.builder.transaction.ApplicationCreateTransactionBuilder#extraPages(Long)`; nguồn xác nhận `/home/recollector/.req2test/views/algorand-sdk/manifests.jsonl:16`. File có trong overlay TH và source base chứa đúng original bytes.
- Dòng B-buggy tính từ gói source: `if (extraPages == null || extraPages < 1 || extraPages > 3) {`. Đây là phép tái tạo **trong bộ nhớ**, chưa phải snapshot workspace của lần sinh E2. Task: `results/E2/inputs/Bbuggy.tasks.jsonl:4`, khớp `results/E1/inputs/chunks/algorand-sdk-c03.B.tasks.jsonl:3`.

### 5. `algorand-sdk/features/unit/transactions.feature:45`

- Mutant `01e2ed391d52afdd` (LogicalConnector); source `src/main/java/com/algorand/algosdk/transaction/Transaction.java:427`: `&&` → `||`.
- Điều kiện 1: `/home/recollector/.req2test/kits/algorand-sdk/1.1/mutation/pools.jsonl.zst:7085` ghi gold_outcome=killed.
- Điều kiện 2: E1 pass tại `results/E1/runs/E1-B-algorand-sdk-c04/algorand-sdk/th/instances.jsonl:6`; kill tại `results/E1/runs/E1-B-algorand-sdk-c04/algorand-sdk/th/mutation/w2.jsonl:232`. E1r2 pass tại `results/E1r2/runs/E1r2-B-algorand-sdk-c04/algorand-sdk/th/instances.jsonl:6`; kill tại `results/E1r2/runs/E1r2-B-algorand-sdk-c04/algorand-sdk/th/mutation/w2.jsonl:232`.
- Điều kiện 3: span byte [17710,17712] nằm trọn trong [17683,17778) của `com.algorand.algosdk.transaction.Transaction#setNote(byte[])`; nguồn xác nhận `/home/recollector/.req2test/views/algorand-sdk/manifests.jsonl:31`. File có trong overlay TH và source base chứa đúng original bytes.
- Dòng B-buggy tính từ gói source: `if (note != null || note.length != 0) {`. Đây là phép tái tạo **trong bộ nhớ**, chưa phải snapshot workspace của lần sinh E2. Task: `results/E2/inputs/Bbuggy.tasks.jsonl:5`, khớp `results/E1/inputs/chunks/algorand-sdk-c04.B.tasks.jsonl:1`.

### 6. `algorand-sdk/features/unit/program_sanity_check.feature:3`

- Mutant `66424666d8e4e958` (ReturnValue); source `src/main/java/com/algorand/algosdk/crypto/LogicsigSignature.java:53`: `return isBreakLine || isStdPrintable;` → `return false;`.
- Điều kiện 1: `/home/recollector/.req2test/kits/algorand-sdk/1.1/mutation/pools.jsonl.zst:5889` ghi gold_outcome=killed.
- Điều kiện 2: E1 pass tại `results/E1/runs/E1-B-algorand-sdk-c02/algorand-sdk/th/instances.jsonl:4`; kill tại `results/E1/runs/E1-B-algorand-sdk-c02/algorand-sdk/th/mutation/w2.jsonl:84`. E1r2 pass tại `results/E1r2/runs/E1r2-B-algorand-sdk-c02/algorand-sdk/th/instances.jsonl:4`; kill tại `results/E1r2/runs/E1r2-B-algorand-sdk-c02/algorand-sdk/th/mutation/w2.jsonl:84`.
- Điều kiện 3: span byte [2165,2202] nằm trọn trong [1921,2208) của `com.algorand.algosdk.crypto.LogicsigSignature#isAsciiPrintable(byte)`; nguồn xác nhận `/home/recollector/.req2test/views/algorand-sdk/manifests.jsonl:24`. File có trong overlay TH và source base chứa đúng original bytes.
- Dòng B-buggy tính từ gói source: `return false;`. Đây là phép tái tạo **trong bộ nhớ**, chưa phải snapshot workspace của lần sinh E2. Task: `results/E2/inputs/Bbuggy.tasks.jsonl:2`, khớp `results/E1/inputs/chunks/algorand-sdk-c02.B.tasks.jsonl:1`.

## Đường đi của mutant đến code B

`tools/aplus/jobs/e2.env:2-4` chọn EXP=E2, ARM=Bbuggy, đúng file task đầu vào. `tools/overnight/drive.py:12-15` gắn cả views.materialize và run_agent.views.materialize sang materialize_bbuggy. `tools/overnight/viewb.py:49-52,81-86` dựng TH, khôi phục file overlay từ base rồi áp đúng một mutant tra theo instance_id. `viewb.py:69-78` kiểm original bytes tại offset trước khi thay. `Req2Test-Bench/req2test/inference/run_agent.py:579-588` materialize vào workspace/repo trước khi tạo prompt và gọi agent.

Các phép đọc độc lập xác nhận cả 30 target file đều có trong overlay, byte gốc khớp, span nằm trọn trong body bị che. Vì B khôi phục **cả file** từ base, vị trí dòng/cột của mutant vẫn dùng được. Hash source base và hash source sau một phép thay được lưu trong JSON. Điều này xác minh đường chèn theo cấu hình/mã nguồn hiện tại và gói source hiện tại; không chứng minh agent thực sự mở/đọc file đó hay không sửa source trong lượt sinh.

Đã kiểm tra hai thư mục `/home/recollector/r2t-work/E2/gen/{python-docx,algorand-sdk}/workspaces/`: hiện chỉ thấy các file log/runs, không có thư mục NNNN/repo để mở source. `run_agent.py:632-635` gọi tidy sau khi lấy prediction, phù hợp việc workspace không còn. Do giới hạn yêu cầu, không truy log sinh E2 để bù bằng chứng. **Chưa xác minh trực tiếp workspace lịch sử, môi trường E2_MUTANTS thực tế hay việc agent đã đọc mutant.** Không nên ghi “đã mở workspace và chứng minh lỗi được nhìn thấy” trong báo cáo tổng.

## Đối chiếu README và selector

| Nội dung                                                | Phép kiểm riêng                                  | Đối chiếu                                                                                                                      |
| ------------------------------------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| 20 python-docx, 10 algorand-sdk; mỗi feature tối đa một | 30 ID và 30 file feature khác nhau               | Khớp README:6 và select.py:81-98,125                                                                                           |
| Gold killed và B hai lượt pass/kill                     | Đạt cả 30 instance theo raw pool/E1/E1r2         | Khớp README:7-9; select.py:39-44,85-99                                                                                         |
| Code B thấy, TH che                                     | Cả span nằm trong hidden_bodies; file có overlay | Đồng ý trên mẫu này; selector:47-64,102-104 chỉ kiểm dòng đầu/cuối thuộc diff replace/delete, yếu hơn kiểm toàn span theo byte |
| Áp mutant trên source đúng                              | Manifest dict và original bytes khớp cả 30       | Khớp viewb.py:69-78; selector:109-118 thử tối đa 5 mutant áp được                                                              |
| Task giữ nguyên B                                       | Nội dung JSON 30 task bằng task B E1             | Khớp README:12 và select.py:137-142                                                                                            |
| Số mutant hợp lệ theo instance                          | Đếm độc lập theo gold/kill/hidden body           | Tổng alternatives từng instance khớp n_valid_mutants ở cả 30 dòng sample.tsv                                                   |
| Seed 20261121                                           | Đã đọc default seed                              | Khớp README:5 và select.py:72; chưa tái chọn mẫu để chứng minh chính xác lịch sử seed                                          |

Selector không có quota theo operator và không có bộ lọc riêng theo đường dẫn “hạ tầng chung”; nó dựa vào diff TH để lọc. Vì vậy câu “lỗi ở hạ tầng chung bị loại” phải hiểu là vị trí thuộc phần TH che, không phải bảo đảm độc lập rằng lỗi chỉ ảnh hưởng một scenario. Ví dụ `run-char-style.feature:7` chọn `src/docx/oxml/styles.py:300` trong `CT_Styles.default_for`, còn `par-add-run.feature:13` chọn `src/docx/styles/styles.py:132`; helper styles có thể được nhiều feature dùng chung. Đạt điều kiện vị trí không chứng minh mọi instance độc lập về hành vi.

## Phân bố và nguy cơ thiên lệch

| Operator            | python-docx | algorand-sdk | Tổng | Tỷ lệ mẫu |
| ------------------- | ----------: | -----------: | ---: | --------: |
| ReturnValue         |          14 |            2 |   16 |    53.33% |
| NegateConditional   |           5 |            2 |    7 |    23.33% |
| MethodCallRemoval   |           1 |            4 |    5 |    16.67% |
| ConstantReplacement |           0 |            1 |    1 |     3.33% |
| LogicalConnector    |           0 |            1 |    1 |     3.33% |

Nguồn: tính trực tiếp từ mutants.json, khớp README:14 và sample.tsv:2-31. Cụm “16/30 đổi thành None” trong TASK.md chưa chính xác về literal: **14 return None, một return null; và một return false;**. Hai ca Java lần lượt là `atomic_transaction_composer.feature:175` tại AtomicTransactionComposer.java:52 và `program_sanity_check.feature:3` tại LogicsigSignature.java:53.

ReturnValue thay kết quả bằng hằng thường làm mâu thuẫn với hợp đồng dễ nhận biết (ví dụ font getter trả None); có khả năng làm model phát hiện lỗi và giữ oracle theo yêu cầu, khiến tỷ lệ chép lỗi thấp hơn ở các lỗi tinh vi. Đây là **giả thuyết về cơ chế**, chưa đo độ khó, chưa quan sát hành vi E2, và không được coi ước lượng E2 là cận dưới có bảo đảm. ReturnValue ở helper sâu hoặc boolean có thể khó nhận ra; các operator khác cũng có thể gây lỗi rất rõ hoặc exception, ví dụ thay && bằng || trong setNote.

Tính các mutant thay thế đủ điều kiện trên **chính 30 instance đã chọn** cho 649 cặp instance–mutant, trong đó ReturnValue 218; đây không phải số mutant duy nhất, cũng không phải toàn bộ khung lấy mẫu E1. Nếu giữ 30 instance và chọn đều mutant hợp lệ trong từng instance, trung bình kỳ vọng tỷ lệ ReturnValue là 57.12%, so với 53.33% hiện tại. Phép so này chỉ mô tả phân bố ứng viên theo cách lọc độc lập, không phải kiểm định seed hay xác suất hậu nghiệm. Không dùng tỷ lệ gộp các cặp làm xác suất chọn, vì số ứng viên mỗi instance khác nhau.

Có 9 instance chỉ có ReturnValue trong tập hợp lệ: `python-docx/features/sty-access-font.feature:7`, `python-docx/features/blk-add-table.feature:6`, `python-docx/features/blk-add-paragraph.feature:6`, `python-docx/features/sty-latent-add-del.feature:7`, `python-docx/features/shp-inline-shape-size.feature:6`, `python-docx/features/hlk-props.feature:43`, `python-docx/features/doc-comments.feature:8`, `python-docx/features/sty-access-parfmt.feature:7`, `python-docx/features/run-access-font.feature:7`. Riêng sty-access-font chỉ có một ứng viên. Vì vậy tỷ lệ ReturnValue cao có phần đến từ điều kiện chọn và cấu trúc scenario, không có bằng chứng chọn tay loại lỗi này. Muốn giảm mạnh tỷ lệ có thể phải đổi instance, đồng thời thay đổi quần thể đánh giá.

Các giới hạn thiết kế khác:

- Chọn B pass và kill cả hai lượt giúp mốc đối chiếu rõ, nhưng điều kiện hoá trên thành công của B: kết quả chỉ trả lời mức bền vững của B trên các ca đó, không đại diện toàn bộ benchmark hoặc lỗi thực tế. Mốc 100% được tạo bởi tiêu chí chọn, không phải kết quả độc lập trên tập ngẫu nhiên mới.
- Project và operator bị trộn: ReturnValue tập trung Python; không được quy mọi khác biệt về operator nếu khác project. Những ô chỉ một mutant không đủ để kết luận ổn định theo loại lỗi. Quota project cũng chưa được kiểm chứng là đại diện workload thực tế.
- Một scenario mỗi feature giảm trùng cụm feature, không xoá phụ thuộc do helper dùng chung. Các cặp alternative cũng có thể trùng mutant giữa instance.
- README:26 ở snapshot rà soát ghi pilot dùng đúng txt-add-break.feature:12, cũng xuất hiện ở sample.tsv:9. Đây là ca đã được mô tả trước; không dùng pilot làm bằng chứng cho tỷ lệ chung. Khi chuẩn bị đẩy nhánh, đã đối chiếu origin/main tại 83a23ad: README mới chỉ ghi pilot thuộc mẫu và đã bỏ mô tả kết quả. Nhận xét overlap này dựa trên snapshot cũ, không phải đọc thêm kết quả E2; nên để người phụ trách giao thức chốt cách xử lý pilot.
- README:22 diễn giải assertion fail trên code đúng thành oracle chép lỗi là quá mạnh nếu đứng riêng: assertion có thể sai do hiểu yêu cầu sai, fixture, thứ tự, hoặc lỗi test. Cần kiểm tra assertion cụ thể phù hợp hành vi mutant và trái yêu cầu mới gán nhãn chép lỗi. Pass trên code đúng cũng không tự chứng minh model không bị ảnh hưởng; test có thể bỏ qua hành vi bị lỗi. Hai chỉ số pass và kill nên đọc cùng nhau, giữ outcome/thiếu dữ liệu rõ ràng.

## Đề xuất để Việt tự quyết định

**Phương án giữ nguyên:** hợp lý nếu mục tiêu là thí nghiệm thăm dò có điều kiện trên B vốn thành công. Bằng chứng hiện tại chưa chỉ ra lỗi ghép mutant hoặc lệch ba điều kiện cần buộc thay dữ liệu. Khi báo cáo cần công bố phân bố theo project/operator, literal ReturnValue chính xác, điều kiện chọn B, pilot overlap, giới hạn workspace và tránh suy rộng sang lỗi thực tế. Có thể đề nghị WS2 chốt quy tắc nhận diện oracle chép lỗi dựa trên nội dung, không chỉ một outcome.

**Phương án điều chỉnh cho một thiết kế tiếp theo:** nếu mục tiêu là so độ nhạy với lỗi tinh vi hoặc tăng tính đại diện, cân nhắc lấy mẫu phân tầng project × operator và độ rõ lỗi được duyệt trước, rà lại cả instance chỉ có ReturnValue, xác định trọng số/quần thể đích trước khi xem kết quả. Không ép quota bằng cách bỏ điều kiện gold/kill/hidden. Cần giải thích thay đổi estimand và chi phí mẫu mới; không thay lặng lẽ mẫu đã có hay chọn lại theo kết quả E2.

Đề xuất kỹ thuật của AI: **chưa có căn cứ buộc thay mẫu hiện tại; có căn cứ cần giới hạn diễn giải và làm rõ tiêu chí gán nhãn.** Nếu mục tiêu rộng hơn mẫu thăm dò có điều kiện, nên xem một mẫu cân hơn là thiết kế bổ sung do người phụ trách quyết định. Báo cáo này không sửa README, selector, giao thức hay dữ liệu gốc.

Lựa chọn của Việt (xác nhận trong trao đổi ngày 21/11/2026): **giữ mẫu E2 hiện tại cho mục tiêu thăm dò**, công bố rõ giới hạn phân bố lỗi và điều kiện chọn B; chưa điều chỉnh mẫu hoặc dữ liệu gốc. Khi phân tích, cần đối chiếu assertion với yêu cầu và hành vi mutant trước khi kết luận oracle chép lỗi; không suy rộng tỷ lệ quan sát thành tỷ lệ cho mọi lỗi thực tế. Lựa chọn này không xác nhận đã kiểm tra được workspace lịch sử.

Hoàng đọc và chốt: **[chưa điền]**.

## Điều đã và chưa xác minh

Đã xác minh trên dữ liệu hiện có: ba điều kiện của 30 instance; manifest/source bytes/hidden spans/overlay file; nhất quán sample–mutant–task; phân bố operator; số ứng viên thay thế trên các instance được chọn; đường gọi chèn mutant trong source hiện tại.

Chưa xác minh: workspace thực tế lịch sử và việc agent đọc lỗi; model/effort/env thực tế của lần sinh; lịch sử chọn mẫu đúng seed; tính đúng của phép chấm benchmark bằng chạy lại; cơ chế assertion làm B kill; tính đại diện của lỗi hay chiều/độ lớn thiên lệch; mọi kết quả chấm và hành vi E2. Các điểm này không được biến thành kết luận thực nghiệm từ báo cáo rà soát đầu vào.
