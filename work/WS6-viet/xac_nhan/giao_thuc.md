# BG-08 · Xác nhận cổng 2 và cổng 4 trên instance chưa dùng

Người phụ trách: Trần Tuấn Việt (WS6). Soạn ngày 07/12/2026 theo BAN_GIAO.md BG-08, BG-09; Duy kiểm chứng độc lập ở BG-09. **Bản sửa 09/12 theo [duyệt có điều kiện của Hoàng](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/29#issuecomment-7553853728). Chờ Duy kiểm, merge main và receipt thử máy chính. Chưa cho phép chạy BG-09.** AI hỗ trợ rà dữ liệu, viết mã và giao thức; Việt chịu trách nhiệm kiểm tra. Không coi ngày soạn là đăng ký trước: mốc đăng ký là commit chứa bộ này được merge main trước phiên model đầu tiên, cùng xác nhận của Hoàng.

## 1. Câu hỏi, phạm vi và bằng chứng cũ

Câu hỏi xác nhận: cùng đặc tả UT, thêm quy trình cổng 2 + cổng 4 và sửa có giới hạn có tăng KillComplete trên mutant ngoài mẫu của executable test so với sinh một lần không cổng không? Đánh giá toàn bộ quy trình gồm chi phí sửa; không quy riêng hiệu ứng cho một cổng. Kết quả dùng RQ3/RQ4; không thay RQ hay C1–C4 đã chốt.

Các nguồn đã đối chiếu: AGENTS.md, PHAN_CONG.md, TASK.md WS6, BAN_GIAO.md, DECISIONS.md, HANDOFF.md, EXTERNAL.md; README/RUNINFO và đầu vào/đầu ra các lượt trong `source_inventory.json`; các tài liệu WS6 (e2-review, bằng chứng Aplus2, post_hoc_analysis, y1mr-m2); `work/WS1-hoang/quan_sat/`, giao thức và kết quả y-kien-1-2/y1-mo-rong; `work/WS2-hien/e2_results.md`; định nghĩa chỉ số trong Req2Test-Bench/docs/metrics.md. `history_counts.json` tính lại từ từng file instance, không sao chép bảng phân tích của người khác. Không tái chạy benchmark để xác minh tính đúng của harness.

| Nguồn | Vai trò đối với thiết kế mới | Giới hạn cần giữ |
|---|---|---|
| E1, E1r2, E1rep | Sai số giữa lượt; Pass và KC khác nhau; mẫu loại trừ | A/B không tách source visibility khỏi feedback hữu ích; E1rep là phân tích lại, không có lượt sinh mới |
| Aplus, Aplus2, Aplus2r2 | Cùng task A + một fact UT; xác định mẫu đã dùng | Mẫu được chọn theo kết quả cũ; lượt 2 dùng lại UT; không suy ra tác dụng nhân quả từ case chọn hậu nghiệm |
| E2, E2ctrl | Lý do không ép test pass trên source cài lỗi; loại mẫu đã dùng | Mẫu có điều kiện B từng bắt được mutant; khác máy/ngày ở đối chứng cũ; pass không chứng minh không chép lỗi |
| y-kien-1-2, y1-mo-rong | Ghép cặp, cân thứ tự thời gian và cụm feature | Không dùng lại các instance đó làm xác nhận |
| quan_sat cổng 1/2/4, sửa context.table | Đóng băng luật ứng viên và k=10 | Trần lợi ích sau khi xem số; R2b cũng đã chỉnh hậu nghiệm; không trình bày như hiệu quả xác nhận |
| post_hoc_analysis WS6 | Bảo toàn Gherkin/Examples và giữ log sửa | Tài liệu 25/11 giữ trạng thái khóa lịch sử; hiện file nhãn agreed đã có trên main; không bù session thiếu bằng suy đoán |
| DevBench, WS4/WS5 | Bối cảnh nối framework khác và giới hạn tổng quát | Không trộn Java DevBench vào mẫu Req2Test; không chạy lại việc của WS4/WS5 |

## 2. Khung lấy mẫu và chống trùng

Nguồn eval cục bộ: dataset-v1.1, benchmark commit c0d7138. SHA256 và mọi số đếm ở `data_audit.json`; `audit_data.py` tái lập độc lập từ eval và artefact cũ. Chỉ python-docx/algorand-sdk. Bỏ hợp của mọi ID xuất hiện trong đầu vào đã chọn, prediction, kết quả, metadata các lượt E1/E1r2/Aplus*/E2*, y-kien-1-2/y1-mo-rong, CT và phần WS6 m2. Thêm smoke/overnight để tránh gọi ca pilot là mới. E1rep chỉ có bảng gộp; ID kế thừa E1/E1r2.

Hai loại tệp tham chiếu được kiểm cấu trúc/hash nhưng không dùng để loại toàn bộ eval: `behaviour/gold_run.jsonl` chứa baseline reference toàn project; `results/smoke/tasks-{python-docx,algorand-sdk}.jsonl` là kho task toàn project trước chọn. Task subset/prediction/instances tương ứng vẫn được dùng để loại. Mỗi ngoại lệ có `reference_only=true` trong inventory, không dựa outcome tốt/xấu. Dữ liệu JSONL lỗi hoặc scope bắt buộc mất thì dừng. Script kiểm điều kiện mở E2 trên main trước khi đọc.

Tại snapshot soạn: eval hai project có 348 ID; hợp lịch sử 203 ID; còn 103 python-docx và 42 algorand-sdk. Chọn mỗi project 20 ID đầu khi sắp SHA256(`BG08-20261207|instance_id`), tổng 40, không trùng. Danh sách đóng băng `heldout.ids`, dữ liệu gốc tương ứng `heldout.jsonl`, toàn bộ ứng viên `remaining.ids`, tập loại `used.ids`. Không chọn theo Pass/KC, API hay mutant sống. Nếu chạy lại không còn đủ 20/project hoặc tổng dưới khoảng 40 thì báo Hoàng, không tự thay quota hay tái sử dụng ca cũ.

**Held-out theo instance, không theo feature hoặc repository.** Kiểm tra feature chưa dùng cho thấy không còn feature mới trong phần còn lại. Source, feature đầy đủ hoặc baseline gold của các ID này có thể từng được đóng gói trong thí nghiệm cũ. Không gọi đây là dữ liệu chưa từng được nhìn thấy dưới mọi hình thức. Hoàng chấp nhận mức độc lập này ngày 09/12; đây là giới hạn về tính hợp lệ. Không đọc gold test body hoặc kết quả mới để thiết kế luật. Không dùng dữ liệu NDA.

## 3. Hai nhánh và ngân sách cố định

- `control`: task A+ trên view TH, một lượt sinh, giữ prediction đầu tiên hợp lệ.
- `gates`: cùng task A+, lượt sinh độc lập; sau đó cổng 2, tối đa một phiên sửa vì cổng 2; cổng 4, tối đa một phiên sửa vì cổng 4; cổng 2 kiểm lại sau mỗi sửa. Tối đa ba phiên/instance. Không thêm nhánh A, không thay luật sau thấy số.
- UT được sinh mới một lần/feature từ feature gốc, dùng chung cho hai nhánh. Công cụ BA tạo sinh mức medium như Aplus2; executable test và sửa mức high. Truy vết và thêm đúng một fact theo `tools/aplus/aplus_tasks.py`; lưu trường hợp fallback-all, không sửa UT để cứu kết quả. Không có cổng 1 trong can thiệp.
- Codex **0.161.0**, **gpt-6.1-sol**, reasoning **high** cho sinh/sửa test; Plus của Việt, cùng một máy và tài khoản cho cả hai nhánh của mọi cặp. Không dùng reset hạn mức, không đổi model khi quota hết. Không dùng API trả tiền.
- Lịch `schedule.json`: project → lô năm instance → hai nhánh theo thứ tự hash cố định, chạy đủ nhánh đầu rồi nhánh sau; một worker để truy nguyên thời gian, không chạy hai nhánh đồng thời. Sửa thuộc nhánh gates hoàn thành trước lô kế tiếp. Ghi thời điểm chờ quota. Nếu đổi máy thì dừng và xin sửa giao thức trước tiếp tục.
- Trần 80 phiên sinh đầu + tối đa 80 phiên sửa; BA tối đa 20 lượt gọi/feature, quá trần thì dừng và báo Hoàng, không tự rút bớt feature. Trần đã được Hoàng chấp nhận ngày 09/12, không phải ước tính token đã đo. Sinh/sửa: 30 phút/phiên, giữ artefact dở; không lấy phiên khác tốt hơn. Một lần retry lỗi hạ tầng không có prediction, ghi rõ; chạm quota thì cách ly artefact dở và chờ reset tự nhiên, ghi lần gọi tốn thêm. Không dùng hết quota chỉ để hoàn thành bằng mọi giá.
- Hạn dừng sinh: 23:59 16/12/2026 +07; chấm 18/12. Nếu duyệt muộn không tự gia hạn hay chọn thêm mẫu theo kết quả. Báo thiếu và chờ Hoàng quyết trước khi phân tích.

## 4. Cổng 2: tĩnh và sandbox trên code đúng

`gates.py` là bản đóng băng: Python phát hiện Store vào `context.table/text/feature/scenario` bằng AST, lỗi cú pháp báo riêng; Java dùng R1 (URL client chứa /v2 hoặc getRequestUrl trước execute) và R2b (Examples có path, giá trị false/0 bị đưa vào setter không có if bảo vệ). Đây là heuristic, có false positive/negative; không coi cảnh báo là oracle sai. Không tự thay toàn bộ context.table vì có thể phá data table thật.

Sandbox kiểm biên dịch, binding và chạy chính scenario + toàn bộ Examples trên code đúng, dùng runtime pack/kit có sẵn, giới hạn 10 phút/lượt; không source có cài lỗi. TH là view sinh; runner kín có implementation đúng để chấm. Cả hai nhánh được agent chạy trong TH như A+ cũ; chỉ gates có vòng kiểm/sửa bổ sung trên code đúng. Không cho sửa production, feature, gold, harness hay dependency. Runtime feedback chỉ gồm stage, command, rc, log lỗi; không cung cấp gold test hoặc full mutant outcomes.

Nếu có cảnh báo tĩnh hoặc sandbox không đạt: gửi đúng một yêu cầu sửa, giữ nguyên Gherkin/Examples và expected, trả prediction cũ + warning + runtime log; yêu cầu sửa fixture/API/framework, không đổi chuẩn theo hành vi code. Sau sửa chạy lại tĩnh + sandbox; vẫn lỗi thì dừng sửa, giữ candidate cuối, không bỏ instance. Cổng 4 chỉ chạy khi sandbox pass; lỗi hạ tầng không coi là lỗi test, chờ resume. Lưu diff và SHA256 trước/sau để rà hành vi hạ oracle hậu nghiệm.

## 5. Cổng 4: mẫu mutation và báo động giả

Trước phiên test đầu, máy chính xuất **effective G_i** theo docs/metrics.md: gold killed trừ reference exclusions của kit, không dùng outcome candidate. Duy giao JSONL `{instance_id, mutant_ids:[...]}` và hash kit/pool/exclusions. Chạy `pipeline.py sample` để chọn đúng 10 mutant (mọi |G_i| ≥ 15) theo SHA256(`20261207|instance_id|mutant_id`), đồng nhất pool giữa hai nhánh. Khóa file mẫu, hash và nguồn trước sinh. Không dùng gold body làm prompt, không chọn mẫu sau khi biết mutant sống. Pool dưới 15 mutant/lỗi manifest: báo Hoàng trước sinh, không thay instance.

Máy chính thực thi chính mẫu đó trên candidate sau cổng 2, ghi outcome từng mutant. Với hai project này: `passed` = sống; `failed` = diệt; timeout/infrastructure = chưa xác định, không phải diệt hoặc sống. Cảnh báo nếu ít nhất một mutant sống, chưa đủ kết quả thì trạng thái incomplete. Tối đa một phiên sửa nhận các mutant sống trong mẫu, vị trí và diff mutation cùng Gherkin, yêu cầu thêm kiểm tra phù hợp hợp đồng; không cung cấp mutant ngoài mẫu. Sau sửa chạy cổng 2 và chấm lại **cùng mẫu**, không rút lại. Sau đó giữ prediction cuối kể cả còn cảnh báo. Mọi mẫu/phiên sửa được lưu riêng; prediction control không đổi theo chấm.

Cổng 4 control chỉ đo ngoại tuyến sau khi prediction khóa, không feedback. Chấm full pool cuối cả hai nhánh trên máy chính và xuất outcome từng mutant theo ID. G_i là effective pool đã khóa; S_i là đúng 10 mutant trong `mutant_sample.json`; G_i trừ S_i luôn còn ít nhất 5 mutant. Chỉ số chính dùng phần ngoài mẫu này ở cả hai nhánh. KC trên toàn bộ G_i chỉ mô tả vì có feedback trên S_i ở nhánh gates. Diff mutant cung cấp cho phiên sửa làm lộ một phần mã bị che riêng cho nhánh gates; đây là threat to validity. Hiệu ứng đo được là của toàn bộ quy trình cổng + sửa + feedback, không phải tác động riêng của từng cổng. Không gọi mutant ngoài mẫu là hoàn toàn chưa từng thấy trong huấn luyện hoặc lịch sử.

Báo động giả có hai định nghĩa, phải báo riêng:

1. **Theo KC benchmark:** trên candidate trước sửa, FPR = số cảnh báo trong test full KC / số test full KC. Với cùng pool và execution ổn định thì bằng 0 theo định nghĩa; mẫu số 0 thì NA. Không quảng bá số 0 là kiểm chứng độ đúng nghiệp vụ. Báo số trường hợp sample/full mâu thuẫn, drop/timeout và không lặng lẽ loại.
2. **Theo hợp đồng scenario:** người duyệt đọc cặp mutant sống và Gherkin, đánh dấu mutant có làm sai hợp đồng scenario không. Cảnh báo giả nếu không có survivor nào trong mẫu vi phạm hợp đồng; FDR = số cảnh báo giả / số cảnh báo đã duyệt, thêm số chưa duyệt. Độ nhạy và FPR theo hợp đồng cần nhãn cho cả test không cảnh báo; nếu chưa có thì NA, không gọi FDR là FPR. AI đề xuất nhãn trên gói ẩn nhánh, Việt duyệt từng dòng `duyet_boi`; không dùng AI mã hóa lại đo đồng thuận.

## 6. Chỉ số và quyết định viết trước

**Một chỉ số chính:** hiệu tỷ lệ KC_ngoài cuối (`gates − control`) trên 40 cặp cố định. KC_ngoài = pass trên code đúng và diệt mọi mutant trong G_i trừ S_i, với S_i lấy từ mẫu cổng 4 đã khóa. Hai nhánh dùng cùng G_i, S_i. KC toàn bộ G_i giữ làm chỉ số phụ mô tả. `pipeline.py analyze` tính KC_ngoài từ outcome từng mutant, đối chiếu KC toàn bộ, từ chối pool/mẫu không khớp hoặc outcome thiếu/không xác định. Lỗi sinh/compile/binding/execution/assertion tính KC=0. Cổng chặn không được lấy khỏi mẫu số. Pass mà chưa chấm xong, pool không chấm được hoặc hạ tầng chưa giải quyết thì chưa phân tích chính; resume chấm, không biến unknown thành 0. Nếu đến hạn vẫn thiếu, báo chưa đủ xác nhận, chỉ mô tả và nêu đủ danh sách thiếu.

**Một phép kiểm định chính:** hoán dấu chênh KC_ngoài theo cụm file feature, hai phía, alpha 0,05. Tất cả instance cùng feature lật dấu cùng nhau. Tính chính xác nếu tối đa 20 cụm có tổng chênh khác 0; nếu nhiều hơn, 100.000 hoán dấu, p=(hits+1)/(100000+1), seed 20261207. Hiệu tính theo instance, không coi 80 prediction là 80 mẫu độc lập. KTC 95% bootstrap cụm feature trong từng project, 10.000 lần, seed 20261207, phân vị 2,5/97,5 (script dùng thứ hạng 250 và 9750). CI là độ bất định đi kèm chỉ số chính, không thêm kiểm định.

Quyết định: p<0,05 và hiệu>0: có bằng chứng cải thiện KC_ngoài; p<0,05 và hiệu<0: có bằng chứng giảm KC_ngoài; còn lại: chưa phát hiện khác biệt, báo CI, không nói tương đương hoặc không có tác dụng. Không gọi bộ cổng triển khai hiệu quả chỉ từ KC nếu tăng chi phí hay cảnh báo nghiệp vụ sai; trình bày cặp lợi/hại. n=40 và cụm feature ít có thể thiếu lực thống kê; không thêm mẫu hoặc dừng sớm theo chiều kết quả.

Chỉ số phụ **mô tả/thăm dò, không p bổ sung**: Pass, KC toàn bộ G_i (kèm hiệu tỷ lệ chỉ mô tả), recall ngoài mẫu (trung bình theo instance trong số test pass, ghi mẫu số), tỷ lệ báo/bỏ sót cổng 2, độ nhạy cổng 4 trong các test pass không full KC, FPR/FDR nói trên; chi phí input/output/cached/total token (theo log session, không suy từ % quota), thời gian sinh, sửa, tĩnh, sandbox, sample mutation, full mutation, chờ quota và wall-clock lô. Báo tổng và theo project, số missing; BA chung báo một lần và phân bổ đều hai nhánh nếu so tổng chi phí. Không cộng token tích lũy qua nhiều token_count; lấy tổng cuối mỗi session và tách retry/quarantine. Không có log thì NULL, không 0. `pipeline.py analyze` tính số chính và tổng chi phí chuẩn hóa; bảng phụ từ receipts phải có nguồn tới từng dòng.

## 7. Đóng băng, kiểm tra và trách nhiệm

BG-08 chỉ tạo file và kiểm file; các script trong gói không gọi model, không thực thi generated test. Pipeline tác nghiệp BG-09 ở `HUONG_DAN.md`: cần Duy kiểm bản sửa khớp quyết định Hoàng 09/12 và merge bằng merge commit main; Việt điền approval/hash theo quyết định thật và chạy preflight. Trước mọi BA/sinh/sửa, máy chính phải thử trọn 1 instance (sandbox cổng 2 và đúng 10 mutant mẫu) có receipt; chưa đạt thì báo Hoàng, không tự đổi thiết kế. Duy gom yêu cầu máy chính theo lô 5 instance. `preflight.py` kiểm commit thuộc main và hash khớp. Đổi luật, mẫu, ngân sách hay phép chính trước sinh phải có bản duyệt mới; đổi sau thấy output thành thăm dò và công bố deviation.

Việt sinh test và lưu mọi phiên; Duy điều phối request cho máy chính (nhánh, run-id, sample IDs, hạn) để chạy sandbox/mutation; máy chính chấm. Duy kiểm chứng độc lập số chính từ artefact gốc trước mở kết quả Việt. Không viết thay biên bản kiểm chứng của Duy; không tự xác nhận Hoàng đã duyệt. BG-10 nhận gói cuối public benchmark sau BG-09, không kèm thông tin công ty hoặc công cụ nhạy cảm.
