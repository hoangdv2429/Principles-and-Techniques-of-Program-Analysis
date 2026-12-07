# Nguyên nhân lượt trượt (TASK WS2, Việc 4)

Người làm: Nguyễn Thị Thu Hiền. Ngày: 02/12/2026; cập nhật trạng thái 07/12/2026 (BG-05). Trạng thái: **AI đề xuất nhãn, Hiền đã duyệt 73/73 ngày 02/12/2026; Thuỳ Anh rà soát độc lập, đồng ý 73/73 ngày 02/12/2026** (6 ca ranh giới có ghi chú).

## 1. Phạm vi

Mọi dòng `outcome != pass` của:

| Thí nghiệm | Lượt | Nhánh | Số ca |
|---|---|---:|---:|
| E1 | 1 | A | 22 |
| E1 | 1 | B | 7 |
| E1 | 2 (E1r2) | A | 21 |
| E1 | 2 (E1r2) | B | 9 |
| A+ pilot (`results/Aplus`) | 1 | A+ | 6 |
| A+ mẫu vừa (`results/Aplus2`) | 1 | A+ | 8 |
| **Tổng** | | | **73** |

- Trường `outcome` của cả 73 ca là `assertion_failure`; lỗi chi tiết trong `exec.jsonl` có cả `NoneType`/`IllegalArgumentException`. Không có ca lỗi biên dịch, timeout hay lỗi hạ tầng.
- 60 ca thuộc python-docx, 13 ca thuộc algorand-sdk.
- Đầu vào cho mỗi ca: `predictions.norm.jsonl` (`produced_files[].code`), `exec.jsonl` (`per_step[].error`, `stdout_tail`), và `requirement.scenario.gherkin` từ task file tương ứng.
- Cả 73 ca đều có ít nhất một `per_step` với `result = failed`; lỗi lấy ở bước failed đầu tiên. Cả 73 ca đều có `stdout_tail` không rỗng; tail chỉ dùng để đối chiếu, không có ca nào phải suy lỗi từ tail.
- Kịch bản lấy từ `requirement.scenario.gherkin` của task file (cùng nguồn Req2Test-Bench commit `c0d7138`), không parse từ `stdout_tail`; bản này đầy đủ hơn và không lẫn dấu vết của lượt chấm.
- E1r2 dùng chung task A/B của E1 (`results/E1/inputs/`).
- A+ pilot dùng `results/Aplus/pilot.Aplus.<project>.tasks.jsonl`; A+ mẫu vừa dùng `results/Aplus2/inputs/A.tasks.jsonl`.
- Không gồm `Aplus2r2` (lượt lặp của A+, ngoài phạm vi "pilot và mẫu vừa" ghi trong TASK).
- Phạm vi số chính thức giữ theo BG-05 (`BAN_GIAO.md`, 07/12/2026): **E1 hai lượt và A+**, con số 72/73. Thuỳ Anh có nêu điểm này khi rà soát (E1 thì lấy cả hai lượt); đã thống nhất 07/12 giữ nguyên phạm vi. Nếu sau này thêm `Aplus2r2` thì phải tính lại toàn bộ số và báo Duy, Hoàng trước khi dùng ở báo cáo.

## 2. Định nghĩa nhãn

| Nhãn | Nghĩa |
|---|---|
| `hieu_sai_yeu_cau` | Test hiểu sai hoặc kiểm sai điều kiện nghiệm thu của kịch bản: kiểm hành vi/đối tượng không có trong Given/When/Then, bỏ qua một điều kiện, hoặc kỳ vọng một hành vi trái với câu chữ của kịch bản. Sai ở mức *hành vi*, không chỉ ở hằng số. |
| `sai_gia_tri_ky_vong` | Test dùng đúng API và kiểm đúng hành vi cần kiểm, nhưng hằng số/định dạng giá trị kỳ vọng sai: số, chuỗi, đơn vị, kiểu thời gian, thứ tự phần tử. |
| `goi_sai_api` | Test gọi sai API/framework/SDK: sai tên hoặc chữ ký, dùng thuộc tính reserved, gọi method có side effect sai thứ tự, so sánh URL thô thay vì API chuẩn, truyền sai kiểu tham số, thiếu setup. |
| `khac` | Không thuộc ba nhóm trên: lỗi môi trường, fixture, hạ tầng, timeout, hoặc bằng chứng không đủ để kết luận. |

## 3. Thứ tự ưu tiên khi một ca hợp nhiều nhãn

1. Nếu lần trượt đầu tiên là exception/`AttributeError`/`TypeError`/`IllegalArgumentException` do cách gọi API hoặc framework, hoặc assertion trượt trực tiếp vì state do API/framework để lại (ví dụ `context.table = None`) → `goi_sai_api`, kể cả khi test cũng có ý định kiểm sai.
2. Nếu assertion so sánh một hằng số/kỳ vọng cụ thể sai trong khi API đúng → `sai_gia_tri_ky_vong`.
3. Nếu test kiểm hành vi/đối tượng khác với kịch bản, hoặc bỏ qua một điều kiện của kịch bản → `hieu_sai_yeu_cau`.
4. Còn lại → `khac`.

Chỉ xét **bước trượt đầu tiên** (`per_step` có `result = failed` đầu tiên); không lấy lỗi ở các bước bị skip phía sau. Khi một ca có cả lỗi API và một kỳ vọng sai, lỗi API là nguyên nhân trực tiếp nên được ưu tiên.

**Ranh giới `goi_sai_api` / `sai_gia_tri_ky_vong`** (thống nhất với Thuỳ Anh 02/12/2026, ghi 07/12): khi test so chuỗi/URL thô hoặc so thứ tự phần tử mà giá trị kỳ vọng vẫn lấy đúng từ kịch bản, lỗi nằm ở cách dùng API của framework (ví dụ so chuỗi URL thay vì `TestingUtils.verifyPathUrls`) → `goi_sai_api`. `sai_gia_tri_ky_vong` chỉ dùng khi test gọi API đúng và kiểm đúng hành vi, nhưng hằng số hoặc định dạng của giá trị kỳ vọng sai (ví dụ hằng số datetime thiếu `tzinfo`). Hai ca `v2indexerclient_paths.feature:276` và `:262` thuộc nhóm đầu.

## 4. Ví dụ thật

### 4.1. `goi_sai_api` (72 ca)

**a) Dùng `context.table` — thuộc tính reserved của behave (59 ca).**

- Ca: E1 lượt 1, nhánh A, `python-docx/features/tbl-cell-access.feature:30`.
- Code: `actual_text = context.table.cell(row, col).text`.
- Lỗi: `'NoneType' object has no attribute 'cell'`.
- Giải thích: `context.table` là data table của bước hiện tại do behave quản lý; behave đặt lại theo từng bước, nên ở bước không có data table nó là `None`. Test dùng nó như biến state, nên bước hiện tại nhận `None`. Cùng lỗi này lặp ở `context.table.cell` (như ví dụ trên), `.rows`, `.columns`, `.style`, `.add_row`, `.add_column`, `.autofit`, `.alignment`, `._tbl`, `._element`.
- Ca cùng nhóm nhưng lỗi là assertion chứ không phải `NoneType`: `python-docx/features/tbl-item-access.feature:21`, `column belongs to a different table` — `context.table` là `None` (có ca truyền qua helper) nên phép so `column.table` với bảng trượt.

**b) Gọi `getRequestUrl()` trước `execute()` (6 ca).**

- Ca: E1 lượt 1, nhánh A, `algorand-sdk/features/unit/v2indexerclient_paths.feature:100`.
- Code: `requestUrl = query.getRequestUrl(); query.execute();`.
- Kỳ vọng: `/v2/accounts?online-only=true`; thực tế: `/v2/accounts/v2/accounts?online-only=true`.
- Giải thích: gọi `getRequestUrl()` trước `execute()` làm SDK ghép path hai lần (path bị lặp trong request thực tế). Đúng ra chỉ cần `execute()` rồi đọc path đã ghi ở mock server, hoặc dùng API kiểm path của benchmark.

**c) Gọi setter boolean với `false` khi kịch bản yêu cầu bỏ tham số (4 ca).**

- Ca: E1 lượt 1, nhánh A, `algorand-sdk/features/unit/v2algodclient_paths.feature:58`.
- Kỳ vọng: `/v2/blocks/123?format=msgpack`; thực tế: `/v2/blocks/123?format=msgpack&header-only=false`.
- Giải thích: setter `headerOnly(false)` vẫn thêm tham số; kịch bản chỉ có tham số này khi giá trị là `true`. Cùng lỗi ở `v2algodclient_paths.feature:58` (E1r2) và `v2algodclient_paths.feature:58` (Aplus2). Ca thứ tư là `v2indexerclient_paths.feature:100` (E1r2): `onlineOnly(false)` thêm `online-only=false` vào `/v2/accounts`.

**d) So sánh chuỗi URL thô làm phụ thuộc thứ tự tham số (2 ca).**

- Ca: E1 lượt 1, nhánh A, `algorand-sdk/features/unit/v2indexerclient_paths.feature:276`.
- Kỳ vọng: `...?application-id=123&include-all=true&limit=456&next=def`; thực tế: `...?next=def&include-all=true&limit=456&application-id=123`.
- Giải thích: cùng tập tham số nhưng thứ tự do thứ tự gọi setter quyết định. Test so chuỗi thô thay vì dùng `TestingUtils.verifyPathUrls` (API so sánh path của benchmark). Ca thứ hai là `v2indexerclient_paths.feature:262` (E1r2).

**e) Truyền sai kiểu tham số ABI (1 ca).**

- Ca: E1 lượt 2, nhánh A, `algorand-sdk/features/unit/atomic_transaction_composer.feature:7`.
- Lỗi: `IllegalArgumentException: cannot add method call in AtomicTransactionComposer: ForeignArray arg type not matching`.
- Giải thích: test giải mã tham số `application`/`asset` thành `long` rồi truyền vào `builder.addMethodArgument`; SDK cần tham chiếu foreign-array đúng kiểu.

### 4.2. `sai_gia_tri_ky_vong` (1 ca)

- Ca: E1 lượt 2, nhánh A, `python-docx/features/doc-coreprops.feature:7`.
- Kỳ vọng: `datetime.datetime(2014, 12, 13, 22, 2)`; thực tế: `datetime.datetime(2014, 12, 13, 22, 2, tzinfo=datetime.timezone.utc)`.
- Giải thích: hằng số kỳ vọng không có `tzinfo`, giá trị thật có `tzinfo` UTC; cùng thời điểm nhưng so sánh bằng trượt. API đọc `core_properties` đúng, chỉ hằng số sai định dạng.

### 4.3. `hieu_sai_yeu_cau` (0 ca)

Không có ca nào trong 73 ca mà hành vi test *dự định* kiểm mâu thuẫn với kịch bản. Ca gần nhất là `python-docx/features/doc-add-table.feature:7` (E1 lượt 1, nhánh B): test kiểm thêm `table == context.table`, chặt hơn câu "the document contains a 2 x 2 table"; nhưng lỗi trượt là `context.table` bằng `None`, nên theo thứ tự ưu tiên vẫn là `goi_sai_api`, không phải hiểu sai yêu cầu.

Vì không có ca thật, mục này **không có ví dụ dẫn chứng**; không tạo ví dụ giả để lấp. Nếu muốn có ví dụ cho codebook, cần một đợt khác có ca kiểm sai hành vi (ví dụ kiểm một cột khác với cột trong scenario).

### 4.4. `khac` (0 ca)

Không có ca lỗi môi trường, fixture, timeout hay hạ tầng trong phạm vi này.

## 5. Phân bố nhãn

| Thí nghiệm | Lượt | Nhánh | Số ca | `goi_sai_api` | `sai_gia_tri_ky_vong` | `hieu_sai_yeu_cau` | `khac` |
|---|---:|---|---:|---:|---:|---:|---:|
| E1 | 1 | A | 22 | 22 | 0 | 0 | 0 |
| E1 | 1 | B | 7 | 7 | 0 | 0 | 0 |
| E1 | 2 | A | 21 | 20 | 1 | 0 | 0 |
| E1 | 2 | B | 9 | 9 | 0 | 0 | 0 |
| Aplus | 1 | A+ | 6 | 6 | 0 | 0 | 0 |
| Aplus2 | 1 | A+ | 8 | 8 | 0 | 0 | 0 |
| **Tổng** | | | **73** | **72** | **1** | **0** | **0** |

- 60/73 ca là python-docx, 13/73 là algorand-sdk.
- Trong 72 ca `goi_sai_api`: 59 ca `context.table`, 6 ca `getRequestUrl` + `execute`, 4 ca setter boolean `false`, 2 ca thứ tự tham số, 1 ca ABI.
- Kết quả này nói về **cách viết test**, không nói test có hiểu đúng yêu cầu hay không: 72/73 ca trượt ở tầng gọi API/framework, không phải ở tầng diễn giải hành vi của kịch bản.

## 6. Trạng thái duyệt và rà soát

- `fail_causes.csv`: 73 dòng, `de_xuat_boi = ai` toàn bộ, `duyet_boi = Hiền` **73/73** (Hiền duyệt 02/12/2026). Khi chạy lại `fail_causes.py`, cột `duyet_boi` được giữ nếu nhãn của dòng không đổi; script không tự duyệt dòng mới.
- `work/WS3-thuyanh/fail_causes_review.csv` và `work/WS3-thuyanh/review_fail_causes.md`: Thuỳ Anh rà soát độc lập từ dữ liệu gốc ngày 02/12/2026 — đồng ý 73, không đồng ý 0, chưa rõ 0; 6 ca ranh giới có ghi chú.
- Hai điểm Thuỳ Anh nêu, đã thống nhất 07/12/2026:
  1. Ranh giới `goi_sai_api` / `sai_gia_tri_ky_vong` cho hai ca so chuỗi URL: đã thêm quy tắc ở mục 3, giữ nhãn `goi_sai_api`.
  2. Có thêm `Aplus2r2` vào phạm vi hay không: giữ ngoài phạm vi theo BG-05, ghi ở mục 1.
- Việc 4 **đạt điều kiện "Xong"** của TASK: Hiền duyệt 73/73, Thuỳ Anh rà soát đồng ý 73/73, không còn bất đồng.

## 7. Cách chạy lại

Từ thư mục gốc repo:

```
python work/WS2-hien/fail_causes.py
```

Script ghi đè `work/WS2-hien/fail_causes.csv` (73 dòng) và in số đếm theo nhãn. Script chỉ đọc `instances.jsonl`, `predictions.norm.jsonl`, `exec.jsonl` và task file; không chạy lại sinh test hay chấm điểm.

## 8. Phần dùng AI (quy tắc 11)

AI (Claude Code, máy của Hiền) đọc từng ca, viết `fail_causes.py`, đề xuất nhãn và soạn file này. Hiền đã duyệt 73/73 dòng ngày 02/12/2026; Thuỳ Anh rà soát độc lập theo TASK WS3 và đồng ý 73/73 ngày 02/12/2026. Không có nhãn nào được coi là chốt trước khi Hiền duyệt.
