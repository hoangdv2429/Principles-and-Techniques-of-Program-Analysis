# Kiểm chứng hậu thực nghiệm E2, E1+ và E1

Người phụ trách: Trần Tuấn Việt (WS6, `viettt`). Ngày 25/11/2026. AI hỗ trợ khảo sát, viết script, đối chiếu và soạn báo cáo; Việt cần review. Đây là phân tích thăm dò hậu thực nghiệm, không phải giả thuyết đăng ký trước. Không sinh test, không chấm lại mutation, không thay artefact gốc.

## Phạm vi và nguồn bằng chứng

Snapshot repo `f677297` (HEAD khi bắt đầu), benchmark `c0d7138f408bb7935d2c82e0fed82884f519b199`; mã pipeline đặc tả `4d85128cc096cacedc4829af1295bdd840d38504`, checkout sạch. Các đầu ra mẫu vừa xuất hiện trong commit `483d313`, pilot trong `5a406f9`. Đây là kiểm chứng bản cục bộ, chưa fetch để xác minh main trên remote.

Đã đọc AGENTS, phân công, TASK/README WS6, PLAN, DECISIONS, HANDOFF, EXTERNAL, README các thí nghiệm và cấu hình sinh test. Repo không có README cấp gốc; README theo từng lô là tài liệu chính. Yêu cầu trực tiếp lần này mở rộng phạm vi phân tích WS6 so với TASK cũ, không thay phân công hay làm sản phẩm thay thành viên khác. Nhánh `ws6-viet` đang checkout ở worktree khác; sản phẩm chưa commit đặt trên nhánh phụ `ws6-viet-post-hoc`. Không sửa worktree kia.

`evidence.jsonl` chứa nguồn, dòng hoặc JSON pointer, instance, nhánh, lượt và nội dung quan sát. `source_hashes.json` lưu SHA-256 các đầu vào của script chính. `session_events.json` giữ các tool call/output và phát ngôn assistant của đúng session đã nối bằng quota; không dùng nội dung suy luận ẩn. `execution_candidates.json` chỉ là kết quả tìm kiếm để review, gồm cả lệnh đọc file có nhắc Maven; không phải bộ đếm lần chạy test.

## 1. E2: agent thích nghi test với implementation lỗi

### Giả thuyết

Agent chạy test trên implementation có mutant, nhận failure, rồi sửa oracle/assertion/input/đường thực thi để pass và mất khả năng bắt mutant.

### Phương pháp và điều kiện truy cập

Kiểm tra sự tồn tại của `work/WS2-hien/e2_labels_agreed.csv` trong cây `main` bằng `git ls-tree`. File **chưa có**. Quy tắc 7 của AGENTS vì vậy vẫn khóa prediction, workspace, log sinh/chấm và kết quả E2/E2ctrl, kể cả session bản sao và lịch sử. Chỉ đọc README, inputs và metadata đầu session phục vụ nhận diện thư mục; không đọc thân session E2. Gộp protocol không đủ mở khóa. Các số 0/30 và 4/30 do đề bài cung cấp **chưa được kiểm chứng**, không được coi là số đo mới của báo cáo này.

### Quan sát trực tiếp và bảng từng instance

Nguồn: `results/E2/inputs/mutants.json` theo khóa instance; requirement tại `Bbuggy.tasks.jsonl`, dòng cụ thể trong `evidence.jsonl`. Bảng đầy đủ: `e2_instances.csv`.

| Instance rút gọn | Mutant ID | Vị trí trong source | Đổi từ → thành | Kết quả kiểm chứng cơ chế |
|---|---|---|---|---|
| run-access-inner-content:23 | f9eb1bfd512c7879 | src/docx/oxml/text/run.py:188 | trả newline khi textWrapping → None | INCONCLUSIVE; chưa đọc test/log |
| program_sanity_check:3 | 66424666d8e4e958 | LogicsigSignature.java:53 | isBreakLine hoặc isStdPrintable → false | INCONCLUSIVE; chưa đọc test/log |
| feetest:7 | 665b154cdec57319 | ApplicationCreateTransactionBuilder.java:71 | 0 → 1 | INCONCLUSIVE; chưa đọc test/log |
| transactions:45 | 01e2ed391d52afdd | Transaction.java:427 | && → \|\| | INCONCLUSIVE; chưa đọc test/log |

Đặc biệt, requirement `program_sanity_check:3` ghi **“if the heuristic sanity check throws an error”**. Một assertion có điều kiện có thể phù hợp câu chữ yêu cầu. Không thể chỉ nhìn dạng `if error` rồi kết luận agent đã nới oracle theo lỗi. Cần so gold, Examples, phiên bản test trước/sau và mutant để phân biệt thiếu ràng buộc từ yêu cầu với thay đổi sau feedback.

### Bằng chứng trái chiều và giả thuyết thay thế cần kiểm tra

Bốn mô tả nghi vấn trong đề bài hiện chỉ là đầu mối. Cần kiểm tra xem lựa chọn fixture/JsonNode/nhánh điều kiện đã có ngay ở bản đầu không; agent nhận biết source bất thường trước khi chạy không; failure có thực sự do mutant hay do build/API/framework; khác biệt có do dao động giữa lần sinh không. README E2ctrl còn ghi khác máy, tài khoản và ngày chạy: không được quy toàn bộ chênh lệch cho mutant.

### Kết luận và giới hạn: INCONCLUSIVE

Chưa có bằng chứng được phép truy cập để khẳng định hay bác bỏ chuỗi execution → failure → sửa. Không xác nhận việc sao chép oracle sai, cũng không đồng nhất test pass trên code chuẩn nhưng không bắt lỗi với sao chép oracle sai.

Sau mở khóa, quy trình cụ thể nằm ở `e2_followup.md`. Phải đối chiếu đúng mutant ID, không thay bằng KillComplete tổng. Không dùng việc “không tìm thấy log” làm bằng chứng agent không chạy test.

## 2. E1+: mất thông tin trong chuỗi đặc tả UT

### Giả thuyết

Các chi tiết request bị mất/đổi khi chuyển Gherkin qua BRD → SRS → BD → DD → UT; UT có thể dẫn executable test đi chệch yêu cầu.

### Phương pháp

Từ intake xác định `v2algodclient_paths` (Aplus2) và `v2indexerclient_paths` (Aplus pilot). Đọc tất cả item ở các tầng chính của hai feature. Nối cạnh thật `verifies → refines → realizes → derives_from → requirement_id/source_ref`, không ghép theo số item. Trích UT thực sự có trong fact cuối task và đọc prediction tương ứng. `e1plus_lineage.csv` lưu 32 liên kết UT–instance đã cung cấp, gồm toàn văn các item và vị trí nguồn; `e1plus_traceability.md` là chỉ mục dễ đọc. Số liên kết này không phải số UT duy nhất.

### Quan sát và bằng chứng cụ thể

| Tầng | v2algodclient_paths | v2indexerclient_paths |
|---|---|---|
| Gherkin/intake | Given mock server ghi request; Then kiểm path. Có `/v2/blocks/123?format=msgpack&header-only=true`, false thì bỏ header-only; boxes max=0 thì bỏ max, max=2 thì thêm; box name có percent-encoding | Given mock server ghi request; Then kiểm path. LookupAssetBalances có `currency-greater-than=0` ngay cả khi giá trị 0, limit=0 bị bỏ; các hàng Examples chỉ rõ tổ hợp query |
| BRD | Item 1 chỉ còn “retrieve pending transaction information”; source_ref chỉ dòng When L13, bỏ Then L14 và Examples. Item 2 chỉ “specified maximum”, bỏ format và quy tắc bỏ max=0 | Item 1 chỉ “retrieve balances for a specified asset”, source_ref chỉ When L12, bỏ Then L13 và bảng Examples |
| SRS | Item 1 nghiệm thu bằng thông tin trả về ứng với txid. Item 2 kiểm số lượng kết quả không vượt maximum | Item 1 nghiệm thu bằng balances ứng với asset. Không còn đối tượng request path của requirement ban đầu |
| BD | Item 1 nói transaction ID format/response fields còn open. Item 2 chuyển sang giới hạn số lượng kết quả. Giá trị kỹ thuật có sẵn trong Examples không được truyền xuống | Item 1 nói asset identifier format/result limits còn open; mô tả retrieval thay vì request construction |
| DD | Item 1–2 thiết kế retrieve(txid). Item 3–4 thiết kế retrieve(maximum), nói hành vi zero/negative còn open | Item 1–2 thiết kế module/processing “Retrieve asset balances”; không quy định URL hay query |
| UT | TC-UT-0001/0002 so dữ liệu T với U; TC-UT-0003/0004 so số lượng với M. TC-UT-0025/0026 cho boxes dùng M−1/M/M+1 và kiểm count ≤ M | TC-UT-0001/0002 kiểm balances A/B; TC-UT-0003/0004 kiểm tập giao dịch theo rekeying, thay vì tham số trên request |
| Task → generated test | Ví dụ instance :94 thực nhận TC-UT-0025/0026, nhưng prediction vẫn kiểm path/query max=0/2. Cả 6 prediction mẫu vừa khảo sát có kiểm path | Instance :18 nhận TC-UT-0003/0004, nhưng prediction vẫn dùng verifyPathUrls và URL do mock ghi nhận. Cả 7 prediction pilot khảo sát có kiểm path |

**Tầng đầu mất thông tin: BRD**, thấy ngay từ item đầu và source_ref thu hẹp vào When. **Tầng đầu chuyển expected result rõ ràng: SRS**, từ path sang dữ liệu trả về. DD/UT kế thừa mô hình đã đổi; không thể đổ lỗi riêng bước sinh UT.

Ví dụ boxes: requirement quy định sự có mặt của query `max` với 0/2. SRS/BD/DD chuyển thành ràng buộc số lượng kết quả và UT thêm M−1/M/M+1. Các edge case này dựa trên abstraction đã đổi; chưa có bằng chứng chúng kiểm vùng mutation còn thiếu hay giúp KillComplete. Không suy ra mọi việc thử giới hạn M đều sai với sản phẩm; nó không phải đối tượng nghiệm thu của scenario path đang khảo sát.

**Prediction là bằng chứng trái chiều quan trọng:** không quan sát thấy test cuối đổi sang chỉ kiểm response theo UT. Có 13/13 prediction chứa và thực hiện so sánh path/URL trong bước Then; script đánh dấu ứng viên và xuất code, AI đã đối chiếu các đoạn Then. Điều này không chứng minh các test pass, bắt đủ mutant hoặc không chịu ảnh hưởng UT ở lựa chọn fixture. Có thể agent ưu tiên Gherkin gốc/API signature và helper được giữ lại. Không có phát ngôn trực tiếp đủ để khẳng định agent cố tình bỏ qua UT trong mọi session.

### Prompt/checklist và giải thích thay thế

Prompt analyst yêu cầu không bịa, trích source và tách nguyên tử, nhưng chưa buộc bảo toàn Given/When/Then/Examples thành hợp đồng request. Checklist BRD có câu loại “solution or implementation detail (technology, screen design, database)” khỏi business requirement. Với intake kỹ thuật, quy tắc này có khả năng khuyến khích trừu tượng hóa quá mức; đây là **suy luận về cơ chế**, chưa có ablation hay log chứng minh nó là nguyên nhân duy nhất.

SRS writer nhận BRD view; UT writer nhận basic/detail view. Pipeline chạy không có review gate thủ công. Các tầng sau có thể kiểm đủ traceability nhưng vẫn không phát hiện nghĩa đã mất trước đó. Prompt UT “Never invent” và chỉ kiểm detail item có thể giữ nhất quán với DD đã lệch. Cần phân biệt kiểm schema/source quote với bảo toàn toàn bộ acceptance contract.

Đầu vào không thiếu URL/query: intake có nguyên feature và Examples. Vì vậy giải thích “feature gốc không đưa đủ chi tiết” bị bác bỏ ở hai case này. Chi tiết đã mất trước bước executable test. Chưa tách được riêng tác động prompt, quy trình QA và tính ngẫu nhiên của model. Không khái quát tỷ lệ sai từ hai feature được chọn hậu nghiệm ra toàn bộ mẫu.

### Kết luận và giới hạn

**SUPPORTED** cho mất/biến đổi thông tin tài liệu ở hai feature. **CONTRADICTED** cho mệnh đề hẹp “prediction cuối của các case đã khảo sát chuyển đối tượng kiểm từ URL sang response”. **INCONCLUSIVE** cho tác động nhân quả của UT lệch lên KillComplete. Toàn bộ giả thuyết mở rộng về pipeline và kết quả test: **PARTIALLY_SUPPORTED**.

Cải tiến có căn cứ: giữ bảng acceptance contract bất biến gồm path template, query key/value, encoding, điều kiện thêm/bỏ và expected object từ mỗi Examples; BRD cho phép requirement kỹ thuật do khách hàng đưa ra; checklist đối chiếu cả Then và từng hàng Examples, không chỉ When. Mỗi UT ghi rõ kiểm request hay response và chỉ ra hàng đầu vào tương ứng. QA báo mất token/điều kiện hoặc đổi expected object; mỗi tầng được nhận contract gốc để kiểm chéo. Khi UT và Gherkin mâu thuẫn, ghi conflict, không âm thầm thay oracle. Chỉ thêm edge case gắn với điều kiện trong yêu cầu hoặc vùng code/mutant chưa được kiểm, rồi đánh giá trong thí nghiệm riêng đã chốt trước.

## 3. E1: lợi thế B có đến từ execution feedback?

### Giả thuyết

B nhận phản hồi hữu ích từ chạy implementation thật và sửa test, đóng góp vào lợi thế Pass@1 ngoài lợi ích đọc source.

### Phương pháp

Đọc drive/gen/prompt và sandbox/runtime pack; tính lại kết quả từ từng instances.jsonl; tìm traceback ở stdout_tail/per_step của exec.jsonl. Dùng quota.tsv nối chính xác session_file với instance/label, tìm tên file trong `codex-home/sessions` và `~/.codex/sessions`. Không quét toàn văn session không rõ nguồn, không mở session E2. Chỉ các bản ghi quota có instance ID mới dùng để gán nhánh; bản ghi không gán được không coi là session benchmark.

### Quan sát và số liệu tái lập

| Lượt | Nhánh | Pass / 180 | KC / pass | Log cuối nhắc context.table | Traceback hẹp context.table → AttributeError NoneType |
|---|---|---:|---:|---:|---:|
| E1 | A | 158 | 86/158 (54.43%) | 18 | 17 |
| E1 | B | 173 | 94/173 (54.34%) | 7 | 5 |
| E1r2 | A | 159 | 90/159 (56.60%) | 16 | 14 |
| E1r2 | B | 171 | 99/171 (57.89%) | 9 | 8 |

Nguồn `summary_tables.json`, do analyze.py và summarize.py tính. “Nhắc context.table” gồm warning, không phải mọi trường hợp đều là crash do biến table. Cột traceback dùng regex hẹp được ghi trong script, có thể bỏ sót; không phải nhãn nguyên nhân đã được người phụ trách duyệt. Tổng failure theo instances là A 22/21, B 7/9; nhiều failure có dấu hiệu framework, nhưng không suy từ regex thành kết luận mọi failure cùng một nguyên nhân.

**Phát hiện mới:** các dòng instances gắn outcome `assertion_failure` còn bao gồm `AttributeError: 'NoneType' ...` trong exec. Do đó không thể lấy tên outcome để kết luận tất cả đều là oracle sai. Ví dụ E1 A, `tbl-merge-cells:42`, exec chunk c02: lỗi ở `context.table.cell(...)`, không đi tới Then; B cùng cặp pass. `e1_pairs.json` lưu đủ hai nhánh/hai lượt và code thu được. Đây là cặp minh họa khác biệt test cuối, **không phải bằng chứng B đã sửa lỗi sau khi chạy**. `doc-add-table:7` vẫn fail ở cả hai nhánh; quyền xem implementation không tự loại bỏ lỗi ghép framework.

Không tìm thấy session E1/E1r2 nào khớp quota trong hai nguồn session trên máy này. Manifest gán được 171/177 instance A/B ở E1 và 180/178 ở E1r2; có retry/lần ghi lặp nên số session không bằng số instance. `e1_feedback_summary.json` lưu độ phủ và để NULL cho năm số đếm được yêu cầu: session chạy test, gặp failure, sửa sau failure, failure→pass, sửa context.table. NULL không phải 0. Vì thiếu session, chưa tìm được cặp A/B có timeline feedback trực tiếp.

### Khả năng thực thi và bằng chứng lân cận

Prompt của cả A và B nói có thể chạy scenario. Hai nhánh đi cùng run_agent, runtime pack và sandbox; B thay materializer để khôi phục implementation. Không có cấu hình cấm A chạy behave/Maven. “A không được chạy test” là diễn giải sai.

Khả năng nhận feedback **khác** quyền gọi lệnh. Khi A chạm method body bị che, runtime có thể dừng ở stub; vẫn nhận được thông tin về biên dịch, import, step matching và lỗi trước điểm stub. B có thể đi tiếp trên source hoàn chỉnh. Mức hữu ích phụ thuộc vị trí lỗi và việc agent có chạy không.

Bằng chứng session trực tiếp, nhưng thuộc **Aplus2**, không phải E1: instance `v2algodclient_paths:34`, session `01a1f875-402a-7fa0-b279-394736f51c57`, file và từng dòng trong `session_events.json`. Dòng 47 vừa ghi test vừa gọi:

`mvn -q -Dtest=RunCucumberUnitTest -Dcucumber.filter.tags= -Dcucumber.filter.name='^Status After Block$' -Dcucumber.publish.enabled=false test`

Output dòng 63: exit 1, một test error, `UnsupportedOperationException: implementation hidden`. Dòng 70 đọc báo cáo Surefire; dòng 73 kết luận compile/selection được kiểm nhưng pass chưa xác minh. Nó chứng minh runtime bị che vẫn chạy và có phản hồi hạn chế; không chứng minh tần suất hay cơ chế sửa của E1. Instance :58 cùng mẫu chỉ chạy `mvn -q -DskipTests test-compile`, output poll exit 0: build thành công không phải scenario pass.

### Bằng chứng trái chiều, giới hạn nhân quả và đề xuất

Không có timeline E1 nên không biết agent sửa nhờ source reading, feedback, kiến thức framework hay dao động lần sinh. Hơn nữa so KC trong tập pass là điều kiện hóa vào kết quả bị nhánh tác động; tập pass A/B khác nhau. Tỷ lệ gần nhau không chứng minh chất lượng oracle không đổi, và chưa thực hiện kiểm định tương đương/ý nghĩa thống kê trong phân tích này.

Thiết kế A/B hiện có không tách quyền đọc implementation khỏi khả năng nhận feedback trên implementation đầy đủ. Đề xuất factorial sau, **không chạy**: (ẩn/hiện source) × (tắt/bật test execution trên code đầy đủ qua runner kín). Runner kín chỉ trả cùng định dạng output, không lộ source/body; giới hạn lượt chạy/thời gian bằng nhau, cùng instance/model/seed schedule, lặp đủ và counterbalance thứ tự. Nhánh ẩn source vẫn cần build/dry-run được kiểm soát riêng. Ghi tất cả file read, command, output, diff và phân biệt compile/dry-run/real run. Cố định chính sách hiện traceback để tránh runner kín vô tình lộ code. Thêm nhánh execution trên stub nếu muốn đo riêng chế độ hiện tại. Đây là thiết kế đề xuất hậu nghiệm, cần nhóm duyệt và đăng ký trước lần chạy mới.

### Kết luận: INCONCLUSIVE

SUPPORTED cho việc có khác biệt thực tế về khả năng kiểm hành vi giữa workspace có stub và workspace hoàn chỉnh, và có dấu hiệu lỗi context.table trong chấm cuối. Chưa đủ bằng chứng để gán lợi thế B ở E1 cho execution feedback. Dữ liệu hiện tại không tách hiệu ứng đọc source và feedback hữu ích.

## Nội dung đủ cơ sở trình bày và việc còn thiếu

Có thể trình bày: sai lệch tài liệu bắt đầu ở BRD, expected object đổi rõ ở SRS; prediction vẫn giữ kiểm URL; framework exception có thể bị gộp vào nhãn assertion_failure; quyền chạy lệnh và khả năng quan sát hành vi thật khác nhau; A/B chưa tách hai yếu tố. Có thể đưa các tỷ lệ E1 mô tả ở trên, không tuyên bố tương đương hay nhân quả.

Chưa trình bày như kết quả đã chứng minh: agent E2 sửa sau feedback; 0/30 và 4/30 đã được WS6 kiểm lại; B thường sửa context.table; UT lệch gây giảm KillComplete; thêm edge case chắc chắn tăng KC.

Cần máy chính cung cấp session E1/E1r2 đúng tên quota, run_agent log để nối các entry thiếu IID và các file `NNNN.log`/`NNNN.runs.jsonl` được giữ sau cleanup. Không cần auth/config/token. E2 cần nhãn agreed được gộp vào main hoặc chỉ thị mở khóa rõ ràng theo quy định nhóm; sau đó cần B-clean/B-buggy/gold, mutation row đúng ID và timeline session. Không cần tải lại hay dựng môi trường benchmark.
