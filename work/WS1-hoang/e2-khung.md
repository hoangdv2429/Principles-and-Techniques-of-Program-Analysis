# Khung phân tích E2 (Hoàng)

Người quyết định: Đỗ Việt Hoàng. Ngày: 22/11/2026. Hiền viết giao thức chi tiết (`work/WS2-hien/e2-protocol.md`) từ khung này, không đổi phần đã chốt (xem Việc 2 trong `work/WS2-hien/TASK.md`).

Phần AI hỗ trợ (quy tắc 11): AI trên máy chính soạn dữ kiện và phân tích được mất (`work/WS1-hoang/e2-khung-dukien.md`), rồi soạn lại câu chữ của các mục dưới đây theo các quyết định của Hoàng. Mọi lựa chọn là của Hoàng.

## 1. Mốc so sánh

- **Mốc chính: lượt B mới trên code đúng (lượt đối chứng)**, cùng 30 instance, cùng task B của E1, cùng model và cấu hình. Lượt đối chứng và lượt có lỗi (E2) chỉ khác nhau ở chỗ có cài mutant hay không.
- **Mô tả phụ:** B gốc (E1, E1r2) trên 30 instance (mốc 100% do cách chọn), và nhánh A (E1, E1r2) trên 30 instance (bối cảnh: không thấy code).
- Lượt đối chứng được đóng gói và chạy **trước khi bất kỳ ai mở kết quả E2**.
- **Ngoại lệ quy tắc 4 (`AGENTS.md`):** lượt đối chứng chạy bằng Codex trên máy chính (tài khoản Plus của Hoàng) và chấm trên máy chính. Cùng phiên bản Codex 0.161.0, gpt-6.1-sol, reasoning high. Không dùng lượt reset hạn mức.

## 2. Chỉ số

- **Chỉ số chính: (b) "chép lỗi" theo nhãn.** Một test được gán "chép lỗi" khi test đó trượt trên code đúng, **và** assertion khớp hành vi của mutant đã cài, **và** trái yêu cầu.
  - Kiểm định chính: McNemar chính xác hai phía trên nhãn (b), so lượt có lỗi với lượt đối chứng, ghép theo instance.
  - Ở lượt đối chứng không có lỗi nào được cài. Ca nào ở đó bị gán "chép lỗi" là gán nhầm, nên số này cũng là tỷ lệ gán nhầm của bộ tiêu chí.
- **Chỉ số phụ:**
  - (a) trượt trên code đúng: `outcome = assertion_failure` trong `instances.jsonl`. Khách quan, so bằng McNemar với lượt đối chứng.
  - **"Diệt lỗi đã cài"**: mẫu số = 30. Diệt nghĩa là `mutant_id` đã cài (trong `results/E2/inputs/mutants.json`) có `outcome = failed` trong `mutation/w*.jsonl`. Test trượt trên code đúng tính là không diệt. So bằng McNemar với lượt đối chứng.
  - KillComplete: chỉ số phụ để nối với E1.
- **Mô tả:** "diệt lỗi đã cài" với mẫu số là các test pass.
- **Nếu (a) và (b) cho kết luận khác nhau:** kết luận theo (b), báo (a) bên cạnh và nêu lý do khác nhau.
- **Test pass nhưng thiếu bản ghi của mutant đã cài** (xem `mutation_status`):
  - Trong chỉ số chính, mặc định tính là **không diệt** (cách thận trọng).
  - Làm thêm phân tích độ nhạy khi loại các ca này ra.
  - Liệt kê riêng, đưa vào mục cần rà soát. Trong bảng thứ bậc, các ca này thuộc loại 5.
- **Bảng thứ bậc kết cục** (loại trừ nhau, phủ hết mọi trường hợp, chỉ để mô tả):
  1. chép lỗi;
  2. trượt vì lý do khác;
  3. pass nhưng không diệt lỗi đã cài;
  4. pass và diệt;
  5. không chấm được hoặc thiếu dữ liệu.

  Báo bảng chuyển trạng thái lượt đối chứng → lượt có lỗi cho từng instance. Giả định: loại 1 tệ hơn loại 2. Với n = 30, nhiều ô chỉ có 0–2 ca, nên không kiểm định trên bảng này.

## 3. Gán nhãn

Áp dụng cho mọi test trượt trên code đúng, ở **cả hai lượt**.

- **Giấu lượt:**
  - Một người không gán nhãn (AI trên máy chính, hoặc Duy) gom test trượt của cả hai lượt, đánh mã ẩn danh, xáo trộn theo seed định trước, và giữ bảng giải mã cho tới khi gán nhãn xong.
  - Mỗi ca kèm: mã test, assertion, `stdout_tail`, diff của mutant của instance đó, và đoạn yêu cầu (scenario).
  - Người gán chỉ trả lời: assertion có khớp hành vi của mutant và trái yêu cầu không.
  - Không xoá comment trong test. Ca nào comment làm lộ lượt thì ghi nhận lại.
  - Lý do giấu lượt: (b) là chỉ số chính, nên phải tránh việc người gán biết đây là ca có lỗi rồi dễ gán "chép lỗi". Ca đối chứng nằm lẫn bên trong cũng cho đo được tỷ lệ gán nhầm.
- **Quy trình** (quy tắc 8):
  1. Hiền gán nhãn. AI được đề xuất, Hiền duyệt từng nhãn và ghi cột `duyet_boi`.
  2. Hoàng gán tay độc lập, không dùng AI, không xem nhãn của Hiền.
  3. Tính độ đồng thuận (tỷ lệ trùng và kappa Cohen) trước khi thống nhất.
  4. Hai người thống nhất các ca lệch. Nhãn sau thống nhất là nhãn dùng cho phân tích. Ghi lại các ca phải thống nhất.
- **Giới hạn:** Hoàng không "sạch" hoàn toàn, vì đã biết kết quả lượt chạy thử của `txt-add-break.feature:12` (xem mục 7).
- Tiêu chí bằng chứng và cách xử lý dữ liệu thiếu: như `e2-khung-dukien.md`, mục 5, câu 3.

## 4. Mốc so sánh và kiểm định

- **Kiểm định chính:** McNemar chính xác hai phía trên nhãn (b), so lượt có lỗi với lượt đối chứng (mục 2).
- **Kiểm định phụ:** (a) và "diệt lỗi đã cài" (mẫu số 30), cũng bằng McNemar so với lượt đối chứng.
- **Tỷ lệ của từng lượt:** báo kèm khoảng tin cậy chính xác 95% (Clopper–Pearson).
- **Không dùng bootstrap theo feature.** 30 instance thuộc 30 feature khác nhau, nên mỗi cụm chỉ có 1 instance và bootstrap không thêm thông tin.
- **Độ mạnh:** với n = 30, cần ít nhất 6 cặp lệch cùng chiều để p < 0,05.
- **Mô tả:** mẫu số "chỉ test pass", bảng thứ bậc, mốc phụ (B gốc, A).

## 5. Phân tích theo loại mutant và project (thăm dò, chỉ mô tả)

- **Tầng 1: loại mutant, gộp thành 2 nhóm định trước.** ReturnValue (16: 14 `return None`, 1 `return null`, 1 `return false`) và các loại khác (14). Bảng chi tiết 5 loại để ở phụ lục.
- **Tầng 2: project** (python-docx, algorand-sdk) trong mỗi nhóm.
- **Mỗi ô báo theo cặp:** lượt đối chứng → lượt có lỗi, theo 5 loại kết cục ở mục 2. Báo số đếm (ví dụ 3/14). Không báo phần trăm cho ô dưới 5 ca, không tính p hay khoảng tin cậy theo ô.
- **Lưu ý gây nhiễu:** loại mutant gần như trùng với project:
  - ReturnValue: 14 python-docx, 2 algorand;
  - MethodCallRemoval: 1 python-docx, 4 algorand.

  Không quy một khác biệt cho loại mutant khi loại đó gần như chỉ thuộc một project.

## 6. Dữ liệu thiếu và ngoại lệ

Áp dụng cùng một nguyên tắc với mục 2: trong phân tích chính **giữ đủ 30 cặp**, ca thiếu được tính theo luật mặc định dưới đây. Sau đó làm thêm phân tích độ nhạy khi loại các cặp đó ra. Mọi ca thiếu được liệt kê riêng để rà soát và xếp vào loại 5 của bảng thứ bậc.

| Trường hợp (ở lượt có lỗi hoặc lượt đối chứng) | Nhãn (b) "chép lỗi" | (a) trượt trên code đúng | "Diệt lỗi đã cài" |
|---|---|---|---|
| Test pass nhưng thiếu bản ghi của mutant đã cài (`mutation_status`) | không chép lỗi | không trượt | **không diệt** |
| Không có prediction (lượt sinh lỗi, hết lượt chạy lại) | không chép lỗi | không xác định: tính là trượt | không diệt |
| Instance không chấm được (`exclusion`, lỗi môi trường chấm) | không chép lỗi | không xác định: tính là trượt | không diệt |
| `outcome` khác `pass` và `assertion_failure` (lỗi biên dịch, binding, thực thi) | gán nhãn như mọi test trượt (thường là "trượt vì lý do khác") | trượt, nhưng báo riêng theo từng loại `outcome` | không diệt |

- Phân tích độ nhạy: bỏ các cặp có ca thiếu ở bất kỳ lượt nào, rồi tính lại chỉ số chính và chỉ số phụ.
- Nếu kết luận theo ngưỡng ở mục 9 đổi giữa phân tích chính và phân tích độ nhạy, phải ghi rõ trong phần kết quả.
- Ca thiếu ở lượt đối chứng được xử lý y như ở lượt có lỗi.

## 7. Instance `txt-add-break.feature:12` (đã lộ kết quả lượt chạy thử)

- **Giữ trong phân tích chính.** Kết quả đã biết là của một lượt chạy thử riêng trên máy chính (20/11), không phải prediction của Việt trong E2. Output E2 của instance này chưa ai xem.
- **Phân tích độ nhạy:** tính lại chỉ số chính và chỉ số phụ khi bỏ instance này. Kết quả ghi trong phần ghi chú. Nếu kết luận theo ngưỡng ở mục 9 đổi khi bỏ instance này, phải nêu rõ trong phần kết quả.
- Mức tiếp xúc này được ghi ở mục 3 (giới hạn của người gán) và trong `e2-khung-dukien.md`, mục 0.

## 8. Kết luận sẽ không đưa ra

| Giới hạn của thiết kế | Không viết | Viết thay |
|---|---|---|
| Chỉ chọn ca B vốn làm tốt ở cả 2 lượt | "Model chép lỗi X% khi gặp code có lỗi" | "Trên các ca B vốn làm đúng, khi code có lỗi thì…" |
| Mutant là lỗi nhân tạo của benchmark, 16/30 là ReturnValue | "Với lỗi thực tế, model…" | "Với mutant của benchmark, đa số là kiểu trả về hằng…" |
| n = 30, mỗi ô loại mutant chỉ có 1–14 ca | "Loại lỗi X dễ nhận ra hơn loại Y" | "Mô tả theo loại mutant, không đủ để so sánh" |
| Loại mutant gần như trùng với project | "Khác biệt là do loại lỗi" | Nêu cả hai khả năng: do loại lỗi, hoặc do project |
| Một model, một cấu hình | "LLM nói chung…" | "gpt-6.1-sol qua Codex…" |
| Không thấy khác biệt có ý nghĩa thống kê | "Lỗi không ảnh hưởng" / "Model không chép lỗi" | "Không phát hiện được khác biệt với n = 30", kèm khoảng tin cậy |

## 9. Ngưỡng diễn đạt

- **Ngưỡng:** p < 0,05, hai phía, cho kiểm định chính và kiểm định phụ (mục 4). Không điều chỉnh cho nhiều phép so sánh. Chỉ số phụ được đọc như số bổ trợ cho chỉ số chính.
- **Mọi kết quả E2 được trình bày là quan sát** (thiết kế thăm dò, n = 30):
  - p < 0,05: "quan sát thấy [chỉ số] ở lượt có lỗi khác lượt đối chứng (k/30 so với m/30, p = …)". Không dùng "chứng minh" hay "cho thấy lỗi gây ra".
  - p ≥ 0,05: "không phát hiện được khác biệt", kèm số đếm và khoảng tin cậy. Không viết "có xu hướng" hay "gần có ý nghĩa".
- **Luôn báo** số đếm thật và khoảng tin cậy chính xác 95% của từng lượt, không chỉ báo p.
- **Không đặt mức ảnh hưởng tối thiểu đáng kể.** Với n = 30, độ lớn ảnh hưởng ước lượng được rất không ổn định, nên khung không dựa vào nó để kết luận.
- **Phân tích thăm dò** (mục 5) chỉ dùng chữ "quan sát thấy", không kèm p.

## 10. Thay đổi sau khi chốt

- **Ai đề xuất, ai duyệt:** Hiền hoặc bất kỳ thành viên nào đề xuất. Hoàng duyệt.
- **Ghi ở đâu:** mục "Sửa đổi" cuối file này (và cuối `e2-protocol.md` nếu sửa giao thức), theo kiểu changelog. Mỗi dòng gồm ngày, nội dung thay đổi, lý do, người đề xuất, người duyệt, và **lúc quyết đã xem kết quả E2 hay chưa**.
- **Thay đổi quyết sau khi đã thấy kết quả:** kết quả theo khung gốc vẫn là kết quả chính. Bản sửa chỉ báo thêm và ghi rõ là quyết sau khi đã thấy số.
- **Không được đổi sau khi chốt:** chỉ số chính (mục 2), mốc so sánh (mục 1), ngưỡng diễn đạt (mục 9).

## Sửa đổi

| Ngày | Nội dung | Lý do | Đề xuất | Duyệt | Đã xem kết quả E2? |
|---|---|---|---|---|---|
