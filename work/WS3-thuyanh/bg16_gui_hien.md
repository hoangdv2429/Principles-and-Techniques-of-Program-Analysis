# BG-16: thống nhất 9 ca mã hoá lệch (gửi Hiền)

Sinh bởi `bg16_gui_hien.py` từ `agreement_thong_nhat.csv` và đặc tả UT trong `results/`.

## Việc cần làm

Lúc đo đồng thuận (51 ca: 10 ca pilot do Hiền mã hoá lại, 41 ca Aplus2 do anh Hoàng mã hoá lại), có 9 ca hai người gán khác nhau. BAN_GIAO giao Thuỳ Anh và Hiền thống nhất cả 9 ca.

Với từng ca bên dưới, Hiền đọc đặc tả UT, kịch bản gốc (phụ lục cuối file) và lý do của Thuỳ Anh, rồi điền vào `bg16_y_kien_hien.csv`:

- `y_kien_hien`: `dong_y` (giữ nhãn Thuỳ Anh), `doi` (đổi sang nhãn khác), hoặc `ban_them` (cần bàn trực tiếp).
- `nhan_de_nghi`: chỉ điền khi `doi`, một trong `lap_examples`, `ca_bien`, `ca_loi`, `mau_thuan`, `khong_kiem_duoc`.
- `ly_do_hien`: một câu.

Sau đó hai người họp ngắn để chốt các ca `doi` và `ban_them`. Thuỳ Anh ghi nhãn chốt vào `agreement_thong_nhat.csv`, chạy lại `agreement.py` để có số ca lệch sau thống nhất.

**Lưu ý khi đọc:** 8/9 ca xoay quanh luật 4.5 bổ sung ngày 02/12 ("kỳ vọng nói lại kết quả của Examples vẫn kiểm được"). Luật này Thuỳ Anh viết **sau khi** đã thấy kết quả đo đồng thuận, nên Hiền xét cả hai điều: luật có hợp lý không, và áp luật vào từng ca có đúng không. Người mã hoá lại không ghi lý do, nên bảng chỉ có lý do của Thuỳ Anh.

## Tóm tắt

| # | Thí nghiệm | feature | test_id | Nhãn Thuỳ Anh | Nhãn người mã hoá lại | Người mã hoá lại |
|---|---|---|---|---|---|---|
| 1 | Aplus | txt-parfmt-props | TC-UT-0002 | lap_examples | khong_kiem_duoc | Hiền |
| 2 | Aplus2 | api-open-document | TC-UT-0001 | lap_examples | khong_kiem_duoc | anh Hoàng |
| 3 | Aplus2 | atomic_transaction_composer | TC-UT-0001 | lap_examples | khong_kiem_duoc | anh Hoàng |
| 4 | Aplus2 | atomic_transaction_composer | TC-UT-0003 | lap_examples | khong_kiem_duoc | anh Hoàng |
| 5 | Aplus2 | atomic_transaction_composer | TC-UT-0005 | lap_examples | khong_kiem_duoc | anh Hoàng |
| 6 | Aplus2 | atomic_transaction_composer | TC-UT-0016 | lap_examples | khong_kiem_duoc | anh Hoàng |
| 7 | Aplus2 | doc-settings | TC-UT-0008 | lap_examples | ca_bien | anh Hoàng |
| 8 | Aplus2 | hdr-header-footer | TC-UT-0011 | lap_examples | khong_kiem_duoc | anh Hoàng |
| 9 | Aplus2 | sct-section | TC-UT-0007 | ca_bien | khong_kiem_duoc | anh Hoàng |

## Luật liên quan trong codebook

Trích nguyên văn từ `codebook.md`.

### 4.5 `khong_kiem_duoc`: không kiểm được bằng test

- **Định nghĩa:** từ `input`, `expected`, `steps` không viết được một assert cụ thể, trên API công khai của sản phẩm, **về đúng đối tượng kiểm của kịch bản**.
- **Dấu hiệu:**
  - kỳ vọng mơ hồ hoặc tự quy chiếu ("according to the fixture oracle", "returns its fixture");
  - chỉ nói điều *không* assert ("No particular … is asserted") mà không còn gì cụ thể;
  - **kiểm lệch đối tượng**.
- ✔ *Thuỳ Anh quyết:* kịch bản kiểm một thứ, ca UT kiểm thứ khác thì gán `khong_kiem_duoc`, `ly_do` ghi "kiểm lệch đối tượng". Ví dụ: ở `v2indexerclient_paths` kịch bản kiểm đường dẫn URL, còn ca UT kiểm "returned balances correspond to A".
- ✔ *Thuỳ Anh quyết (23/11):* **chỉ tính lệch khi** ca không kiểm điều kịch bản cần **và** kết quả ca kiểm cũng không suy ra được điều đó (ví dụ: kịch bản kiểm đường dẫn URL, ca chỉ kiểm nội dung trả về). Ca kiểm một điều **mạnh hơn, bao luôn** điều kịch bản cần thì **không tính lệch** (ví dụ: kịch bản kiểm "là Document", ca kiểm "mở đúng tài liệu với đúng nội dung").
- ✔ *Thuỳ Anh quyết (02/12, sau khi đo đồng thuận; giữ lại ngày 07/12):* kỳ vọng chỉ **nói lại kết quả mà Examples đã cho**, dù viết vòng vo (ví dụ "nhánh tắt trả về trạng thái tắt", "trả về đúng đối tượng TabStops của đoạn văn", "cặp trả về chứa T và S"), thì **vẫn kiểm được**: giá trị cụ thể lấy từ dòng Examples tương ứng. Gán `lap_examples`, không gán `khong_kiem_duoc`. Chỉ gán `khong_kiem_duoc` khi cả ca lẫn kịch bản đều không cho giá trị cụ thể để assert, hoặc khi kiểm lệch đối tượng theo luật trên.
- **Không gán** chỉ vì precondition nhắc tới một "module" của detail design, nếu kỳ vọng vẫn kiểm được qua API thật. Ví dụ: mọi ca của `tbl-cell-access` kiểm chuỗi văn bản qua `row.cells`, nên vẫn kiểm được.
- **Ví dụ:** `Aplus` · `v2indexerclient_paths` · `TC-UT-0016`. Kỳ vọng "returns the supplied fixture satisfying both restrictions according to the fixture oracle". Không có giá trị hay đường dẫn cụ thể nào, và lệch đối tượng kiểm (URL).
- **Mẫu `ly_do`:** "Kiểm lệch đối tượng: kịch bản kiểm <…>, ca kiểm <…>." hoặc "Kỳ vọng không cụ thể: <trích ngắn>."

### 4.2 `ca_bien`: thêm ca hợp lệ mới

- **Định nghĩa:** ca đưa vào ít nhất một giá trị hoặc tổ hợp đầu vào **hợp lệ** mà Examples chưa có.
- **Dấu hiệu:** giá trị rỗng, 0, vắng mặt; nhỏ nhất, lớn nhất; tập con rỗng hoặc đầy đủ; tổ hợp các tuỳ chọn mà Examples chỉ thử riêng lẻ; phần tử "gần giống" để phân biệt.
- ✔ *Thuỳ Anh quyết (23/11):* giá trị hợp lệ mới chỉ là `ca_bien` khi nó có thể làm chương trình **chạy khác** các giá trị đã có trong Examples: giá trị ở mép (rỗng, 0, nhỏ nhất, lớn nhất), trạng thái mới (ví dụ danh sách đã có phần tử) hoặc tổ hợp tuỳ chọn mới (ví dụ chỉ có author, không có initials). Ca chỉ **thay một giá trị bất kỳ cùng loại**, chương trình vẫn xử lý như cũ (ví dụ đổi tên "John Doe" thành "Alice Smith"), là `lap_examples`; `ly_do` ghi "chỉ thay giá trị cùng loại".
- **Không nhầm với:** `ca_loi` (đầu vào bị cấm). Giá trị lạ nhưng *được phép* vẫn là `ca_bien`.
- **Ví dụ:** `Aplus2` · `cmt-mutations` · `TC-UT-0005`. Kịch bản gốc chỉ có `Given a Comments object with 0 comments` (dòng 12 và 22 intake). Ca UT có precondition "The comment collection contains one existing comment", tức thêm bình luận vào danh sách **đã có** bình luận. Kỳ vọng kiểm được cụ thể: author "Bob Jones", initials "BJ", một đoạn văn kiểu CommentText.
- **Cùng loại:** `cmt-mutations` `TC-UT-0008` (bình luận đã có 2 đoạn, kịch bản chỉ có bình luận mặc định 1 đoạn). `TC-UT-0002`, `TC-UT-0003` (chỉ có author hoặc chỉ có initials, trong khi kịch bản chỉ thử có cả hai hoặc không có cả hai).
- **Mẫu `ly_do`:** "Thêm <giá trị/tổ hợp> chưa có trong Examples của scenario <tên>."

Thứ tự ưu tiên khi một ca hợp nhiều nhãn: khong_kiem_duoc > mau_thuan > ca_loi > ca_bien > lap_examples.

## Từng ca

### Ca 1: `Aplus` · `txt-parfmt-props` · `TC-UT-0002`

- **Precondition:** The tab_stops read processing step is isolated; a paragraph_format instance is available, and its collaborator supplies an identifiable TabStops object for the paragraph.
- **Input:** Read paragraph_format.tab_stops.
- **Steps:** Invoke the tab_stops read processing step for the instance.
- **Expected:** The processing step returns the TabStops object supplied for the paragraph.
- Kịch bản gốc: phụ lục `Aplus/txt-parfmt-props`

| | Nhãn | Lý do |
|---|---|---|
| Thuỳ Anh | `lap_examples` | Luật 4.5 (02/12): kỳ vọng nói lại kết quả của Examples (trả về TabStops của đoạn văn), giá trị lấy từ Examples nên vẫn kiểm được. |
| Hiền (mã hoá lại) | `khong_kiem_duoc` | (không ghi) |

### Ca 2: `Aplus2` · `api-open-document` · `TC-UT-0001`

- **Precondition:** A valid .docx document with identifiable content is available and can be opened successfully.
- **Input:** The developer's specified .docx document.
- **Steps:** Invoke the module's public operation to open the specified .docx document. / Check the identity and content of the opened document.
- **Expected:** The document opened for the developer is the specified .docx document, with its identifiable content.
- Kịch bản gốc: phụ lục `Aplus2/api-open-document`

| | Nhãn | Lý do |
|---|---|---|
| Thuỳ Anh | `lap_examples` | Luật 4.5 (02/12): kỳ vọng nói lại kết quả của scenario mở tài liệu chỉ định, vẫn kiểm được. |
| anh Hoàng (mã hoá lại) | `khong_kiem_duoc` | (không ghi) |

### Ca 3: `Aplus2` · `atomic_transaction_composer` · `TC-UT-0001`

- **Precondition:** An isolated composer and test doubles for signing inputs are available. Argument-count validation succeeds.
- **Input:** Signature boolArgs(bool[])void; ordered arguments [AAqswA==]; suggested parameters: fee 1234, flat-fee true, first-valid 9000, last-valid 9010, genesis hash Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=, genesis ID cucumbernet.
- **Steps:** Invoke Construct and add method call with the stated inputs. / Inspect the returned method call. / Inspect the call added to the composer.
- **Expected:** The returned call is the call added to the composer, conforms to boolArgs(bool[])void, contains AAqswA== as its sole argument, and uses all six stated suggested parameter values.
- Kịch bản gốc: phụ lục `Aplus2/atomic_transaction_composer`

| | Nhãn | Lý do |
|---|---|---|
| Thuỳ Anh | `lap_examples` | Luật 4.5 (02/12): chữ ký, tham số và giá trị đều có trong dòng boolArgs của Examples, vẫn kiểm được. |
| anh Hoàng (mã hoá lại) | `khong_kiem_duoc` | (không ghi) |

### Ca 4: `Aplus2` · `atomic_transaction_composer` · `TC-UT-0003`

- **Precondition:** An isolated composer and signing-input doubles are available. The argument-count validator records its input and returns success.
- **Input:** Signature boolArgs(bool[])void; ordered arguments [AAqswA==]; suggested parameters: fee 1234, flat-fee true, first-valid 9000, last-valid 9010, genesis hash Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=, genesis ID cucumbernet.
- **Steps:** Execute Construct and add method call processing. / Inspect the argument-count validator invocation. / Inspect the constructed call in the composer. / Inspect the processing output.
- **Expected:** Validation receives the supplied signature and argument list before addition. The added call conforms to the signature, retains AAqswA== as its sole argument, and uses the stated suggested parameters. Processing outputs the added call.
- Kịch bản gốc: phụ lục `Aplus2/atomic_transaction_composer`

| | Nhãn | Lý do |
|---|---|---|
| Thuỳ Anh | `lap_examples` | Luật 4.5 (02/12): như TC-UT-0001, giá trị lấy từ dòng boolArgs của Examples. |
| anh Hoàng (mã hoá lại) | `khong_kiem_duoc` | (không ghi) |

### Ca 5: `Aplus2` · `atomic_transaction_composer` · `TC-UT-0005`

- **Precondition:** Construct encoded argument examples is isolated with a recording Construct and add method call double that returns a distinguishable call object.
- **Input:** The empty()void example with an empty argument list.
- **Steps:** Invoke Construct encoded argument examples. / Inspect the construction collaborator invocation. / Inspect the returned object.
- **Expected:** The collaborator receives signature empty()void and zero method arguments. The operation returns the collaborator's constructed call.
- Kịch bản gốc: phụ lục `Aplus2/atomic_transaction_composer`

| | Nhãn | Lý do |
|---|---|---|
| Thuỳ Anh | `lap_examples` | Luật 4.5 (02/12): như TC-UT-0001, giá trị lấy từ dòng empty()/boolArgs của Examples. |
| anh Hoàng (mã hoá lại) | `khong_kiem_duoc` | (không ghi) |

### Ca 6: `Aplus2` · `atomic_transaction_composer` · `TC-UT-0016`

- **Precondition:** A distinguishable transaction double T and signer double S are available.
- **Input:** Current transaction T and signer S.
- **Steps:** Invoke the transaction-and-signer pairing operation. / Inspect the returned pair.
- **Expected:** The returned pair contains transaction T and signer S.
- Kịch bản gốc: phụ lục `Aplus2/atomic_transaction_composer`

| | Nhãn | Lý do |
|---|---|---|
| Thuỳ Anh | `lap_examples` | Luật 4.5 (02/12): "cặp trả về chứa T và S" nói lại bước create a transaction with signer của kịch bản, vẫn kiểm được. |
| anh Hoàng (mã hoá lại) | `khong_kiem_duoc` | (không ghi) |

### Ca 7: `Aplus2` · `doc-settings` · `TC-UT-0008`

- **Precondition:** The supplied settings contain the odd and even page headers setting in the disabled state.
- **Input:** The document's settings.
- **Steps:** Execute the odd and even page headers state determination processing.
- **Expected:** The setting-present, disabled branch returns disabled.
- Kịch bản gốc: phụ lục `Aplus2/doc-settings`

| | Nhãn | Lý do |
|---|---|---|
| Thuỳ Anh | `lap_examples` | Luật 4.2: trạng thái có thiết lập nhưng tắt đã có trong kịch bản (scenario setter, dòng with \| False), nên không phải ca biên. |
| anh Hoàng (mã hoá lại) | `ca_bien` | (không ghi) |

### Ca 8: `Aplus2` · `hdr-header-footer` · `TC-UT-0011`

- **Precondition:** The input header has its own definition and has a preceding header.
- **Input:** A developer request to disable linkage for the input header.
- **Steps:** Execute the header linkage processing step with the disable request.
- **Expected:** The disable branch returns the disabled linkage state.
- Kịch bản gốc: phụ lục `Aplus2/hdr-header-footer`

| | Nhãn | Lý do |
|---|---|---|
| Thuỳ Anh | `lap_examples` | Luật 4.5 (02/12): "nhánh tắt trả về trạng thái tắt" nói lại một dòng Examples của scenario setter, vẫn kiểm được. |
| anh Hoàng (mã hoá lại) | `khong_kiem_duoc` | (không ghi) |

### Ca 9: `Aplus2` · `sct-section` · `TC-UT-0007`

- **Precondition:** An isolated fixture supplies distinguishable, available headers and footers for sections A and B without depending on a distinct first-page setting.
- **Input:** Selected section B; requested even-page footer.
- **Steps:** Invoke access for section B's even-page footer.
- **Expected:** The returned access targets section B's even-page footer.
- Kịch bản gốc: phụ lục `Aplus2/sct-section`

| | Nhãn | Lý do |
|---|---|---|
| Thuỳ Anh | `ca_bien` | Luật 4.5 (23/11): ca kiểm lấy đúng footer của section B, mạnh hơn và bao luôn điều kịch bản cần (là _Footer), nên không tính lệch; tài liệu 2 section là trạng thái mới (4.2). |
| anh Hoàng (mã hoá lại) | `khong_kiem_duoc` | (không ghi) |

## Phụ lục: kịch bản gốc

<details><summary><code>Aplus/txt-parfmt-props</code> (results/Aplus/intake/txt-parfmt-props.md)</summary>

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/txt-parfmt-props.feature` of the product's acceptance suite):

```gherkin
Feature: Get or set paragraph formatting properties
  In order to customize the formatting of paragraphs in a document
  As a python-docx developer
  I need a ParagraphFormat object with read/write formatting properties


  Scenario: Get tab stops
    Given a paragraph format
     Then paragraph_format.tab_stops is a TabStops object


  Scenario Outline: Get paragraph alignment
    Given a paragraph format having <align-type> alignment
     Then paragraph_format.alignment is <value>

    Examples: paragraph_format.alignment values
      | align-type | value                     |
      | inherited  | None                      |
      | center     | WD_ALIGN_PARAGRAPH.CENTER |
      | right      | WD_ALIGN_PARAGRAPH.RIGHT  |


  Scenario Outline: Set paragraph alignment
    Given a paragraph format having <align-type> alignment
     When I assign <new-value> to paragraph_format.alignment
     Then paragraph_format.alignment is <value>

    Examples: paragraph_format.alignment assignment results
      | align-type | new-value                 | value                     |
      | inherited  | WD_ALIGN_PARAGRAPH.CENTER | WD_ALIGN_PARAGRAPH.CENTER |
      | center     | WD_ALIGN_PARAGRAPH.RIGHT  | WD_ALIGN_PARAGRAPH.RIGHT  |
      | right      | None                      | None                      |


  Scenario Outline: Get paragraph spacing
    Given a paragraph format having <setting> space <side>
     Then paragraph_format.space_<side> is <value>

    Examples: paragraph_format spacing values
      | side   | setting   | value  |
      | before | inherited | None   |
      | before | 24 pt     | 304800 |
      | after  | inherited | None   |
      | after  | 42 pt     | 533400 |


  Scenario Outline: Set paragraph spacing
    Given a paragraph format having <setting> space <side>
     When I assign <new-value> to paragraph_format.space_<side>
     Then paragraph_format.space_<side> is <value>

    Examples: paragraph_format spacing assignment results
      | side   | setting   | new-value | value  |
      | before | inherited | Pt(12)    | 152400 |
      | before | 24 pt     | Pt(18)    | 228600 |
      | before | 24 pt     | None      | None   |
      | after  | inherited | Pt(12)    | 152400 |
      | after  | 42 pt     | Pt(18)    | 228600 |
      | after  | 42 pt     | None      | None   |


  Scenario Outline: Get line spacing
    Given a paragraph format having <setting> line spacing
     Then paragraph_format.line_spacing is <value>
     Then paragraph_format.line_spacing_rule is <rule-value>

    Examples: paragraph_format.line_spacing values
      | setting   | value  | rule-value               |
      | inherited | None   | None                     |
      | 14 pt     | 177800 | WD_LINE_SPACING.EXACTLY  |
      | double    | 2.0    | WD_LINE_SPACING.DOUBLE   |


  Scenario Outline: Set line spacing
    Given a paragraph format having <setting> line spacing
     When I assign <new-value> to paragraph_format.line_spacing
     Then paragraph_format.line_spacing is <value>
     Then paragraph_format.line_spacing_rule is <rule-value>

    Examples: paragraph_format.line_spacing assignment results
      | setting   | new-value | value  | rule-value                     |
      | inherited | Pt(14)    | 177800 | WD_LINE_SPACING.EXACTLY        |
      | 14 pt     | 2         | 2.0    | WD_LINE_SPACING.DOUBLE         |
      | double    | 1.75      | 1.75   | WD_LINE_SPACING.MULTIPLE       |
      | inherited | 1.0       | 1.0    | WD_LINE_SPACING.SINGLE         |
      | 14 pt     | 1.5       | 1.5    | WD_LINE_SPACING.ONE_POINT_FIVE |


  Scenario Outline: Set line spacing rule
    Given a paragraph format having <setting> line spacing
     When I assign <new-value> to paragraph_format.line_spacing_rule
     Then paragraph_format.line_spacing is <value>
     Then paragraph_format.line_spacing_rule is <rule-value>

    Examples: paragraph_format.line_spacing_rule assignment results
      | setting | new-value                | value  | rule-value               |
      | 14 pt   | WD_LINE_SPACING.DOUBLE   | 2.0    | WD_LINE_SPACING.DOUBLE   |
      | double  | WD_LINE_SPACING.SINGLE   | 1.0    | WD_LINE_SPACING.SINGLE   |
      | 14 pt   | WD_LINE_SPACING.AT_LEAST | 177800 | WD_LINE_SPACING.AT_LEAST |
      | 14 pt   | None                     | 1.1666 | WD_LINE_SPACING.MULTIPLE |


  Scenario Outline: Get paragraph indents
    Given a paragraph format having <type> indent of <setting>
     Then paragraph_format.<type>_indent is <value>

    Examples: paragraph_format indent values
      | type       | setting  | value   |
      | first_line | inherit  | None    |
      | first_line | 18 pt    | 228600  |
      | first_line | -17.3 pt | -219710 |
      | left       | inherit  | None    |
      | left       | 46.1 pt  | 585470  |
      | right      | inherit  | None    |
      | right      | 17.3 pt  | 219710  |


  Scenario Outline: Set paragraph indents
    Given a paragraph format having <type> indent of <setting>
     When I assign <new-value> to paragraph_format.<type>_indent
     Then paragraph_format.<type>_indent is <value>

    Examples: paragraph_format indent assignment results
      | type       | setting  | new-value | value   |
      | first_line | inherit  | 18 pt     | 228600  |
      | first_line | 18 pt    | -18 pt    | -228600 |
      | first_line | -17.3 pt | None      | None    |
      | left       | inherit  | 36 pt     | 457200  |
      | left       | 46.1 pt  | -12 pt    | -152400 |
      | left       | 46.1 pt  | None      | None    |
      | right      | inherit  | 24 pt     | 304800  |
      | right      | 17.3 pt  | -6 pt     | -76200  |
      | right      | 17.3 pt  | None      | None    |


  Scenario Outline: Get On/Off paragraph property
    Given a paragraph format having <prop-name> set <state>
     Then paragraph_format.<prop-name> is <value>

    Examples: ParagraphFormat On/Off property values
      | prop-name         | state      | value |
      | keep_together     | to inherit | None  |
      | keep_together     | On         | True  |
      | keep_together     | Off        | False |
      | keep_with_next    | to inherit | None  |
      | keep_with_next    | On         | True  |
      | keep_with_next    | Off        | False |
      | page_break_before | to inherit | None  |
      | page_break_before | On         | True  |
      | page_break_before | Off        | False |
      | widow_control     | to inherit | None  |
      | widow_control     | On         | True  |
      | widow_control     | Off        | False |


  Scenario Outline: Set On/Off paragraph property
    Given a paragraph format having <prop-name> set <state>
     When I assign <new-value> to paragraph_format.<prop-name>
     Then paragraph_format.<prop-name> is <value>

    Examples: ParagraphFormat On/Off property values
      | prop-name         | state      | new-value | value |
      | keep_together     | to inherit |   True    | True  |
      | keep_together     | On         |   False   | False |
      | keep_together     | Off        |   None    | None  |
      | keep_with_next    | to inherit |   False   | False |
      | keep_with_next    | Off        |   True    | True  |
      | keep_with_next    | On         |   None    | None  |
      | page_break_before | to inherit |   True    | True  |
      | page_break_before | On         |   False   | False |
      | page_break_before | Off        |   None    | None  |
      | widow_control     | to inherit |   False   | False |
      | widow_control     | Off        |   True    | True  |
      | widow_control     | On         |   None    | None  |
```

</details>

<details><summary><code>Aplus2/api-open-document</code> (results/Aplus2/intake/api-open-document.md)</summary>

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/api-open-document.feature` of the product's acceptance suite):

```gherkin
Feature: Open a document
  In order work on a document
  As a developer using python-docx
  I need a way to open a document


  Scenario: Open a specified document
    Given I have python-docx installed
     When I call docx.Document() with the path of a .docx file
     Then document is a Document object


  Scenario: Open the default document
    Given I have python-docx installed
     When I call docx.Document() with no arguments
     Then document is a Document object
```

</details>

<details><summary><code>Aplus2/atomic_transaction_composer</code> (results/Aplus2/intake/atomic_transaction_composer.md)</summary>

Product: the Algorand Java SDK (Maven, JDK 11), a Java client library for the Algorand blockchain (algod and indexer REST clients, transactions, accounts).
Requirement (Gherkin feature file `unit/atomic_transaction_composer.feature` of the product's acceptance suite):

```gherkin
@unit
Feature: Atomic Transaction Composer
  Background:
    Given a signing account with address "BH55E5RMBD4GYWXGX5W5PJ5JAHPGM5OXKDQH5DC4O2MGI7NW4H6VOE4CP4" and mnemonic "awful drop leaf tennis indoor begin mandate discover uncle seven only coil atom any hospital uncover make any climb actor armed measure need above hundred"

  @unit.atomic_transaction_composer
  Scenario Outline: Method call construction and signing
    Given a new AtomicTransactionComposer
    And suggested transaction parameters fee 1234, flat-fee "true", first-valid 9000, last-valid 9010, genesis-hash "Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=", genesis-id "cucumbernet"
    # Save an application id so we can test method calls
    And an application id <app-id>
    # Prepare a TransactionSigner
    When I make a transaction signer for the signing account.
    # Create a method call with an address argument, and add it to the composer
    And I create the Method object from method signature "<method-signature>"
    # Prepare method call arguments
    And I create a new method arguments array.
    And I append the encoded arguments "<app-args>" to the method arguments array.
    And I add a method call with the signing account, the current application, suggested params, on complete "noop", current transaction signer, current method arguments.
    # Build the group in the composer
    And I build the transaction group with the composer. If there is an error it is "".
    Then The composer should have a status of "BUILT".
    # Try signing and compare the golden with the signed transaction
    And I gather signatures with the composer.
    Then The composer should have a status of "SIGNED".
    And the base64 encoded signed transactions should equal "<goldens>"

    Examples:
      | app-id | method-signature                                                                                                          | app-args                                                                                                                                                                                                                         | goldens                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
      | 1      | add(uint64,uint64)uint64                                                                                                  | AAAAAAAAAAE=,AAAAAAAAAAE=                                                                                                                                                                                                        | gqNzaWfEQMVxDN20jOKxnGvKJ3VGpYcMC+2aplj9ui5c6iXVemem63F62RpXj4pM2yY5BOB9/YZL2OoosRqPoynVRtm/bwKjdHhuiaRhcGFhk8QE/mvfacQIAAAAAAAAAAHECAAAAAAAAAABpGFwaWQBo2ZlZc0E0qJmds0jKKNnZW6rY3VjdW1iZXJuZXSiZ2jEIDH9Ies45BCBGT7TTN87K4Poh0BUtH2cYYK+8N+SOOuDomx2zSMyo3NuZMQgCfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f2kdHlwZaRhcHBs                                                                                                                                         |
      | 1      | empty()void                                                                                                               |                                                                                                                                                                                                                                  | gqNzaWfEQDFR7lMtnCc83aW465p3xQszFqixlQsuBGpnAtKvgy5iBfkJSK3rGAErs22t1OT9ZYjNtppEbRlpzNNDCSKRmg2jdHhuiaRhcGFhkcQEqIwmpaRhcGlkAaNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6Jsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA==                                                                                                                                                                 |
      | 3      | boolArgs(bool[])void                                                                                                      | AAqswA==                                                                                                                                                                                                                         | gqNzaWfEQB7BJ5U66CPqYqSqc+vzdNFyYaYg2bsOA6luFZjhmU+pPkD4B6L9blGiujvkj5WKCia7geP9XqjaqxH8eHHN/QSjdHhuiaRhcGFhksQErS5OfsQEAAqswKRhcGlkA6NmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6Jsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA==                                                                                                                                                         |
      | 20     | fifteenArgs(string,string,string,string,string,string,string,string,string,string,string,string,string,string,string)void | AAFh,AAFi,AAFj,AAFk,AAFl,AAFm,AAFn,AAFo,AAFp,AAFq,AAFr,AAFs,AAFt,AAFu,AAFv                                                                                                                                                       | gqNzaWfEQLUSzQ0dMWAKx4/R+NhVB8PHnevmzV4nNLWhK7B45Jj4gV3c8L0nsw+xsb8Q6nHHnJJmGLGkuZPQdt3wMWMnNwOjdHhuiaRhcGFh3AAQxAQR2I2HxAMAAWHEAwABYsQDAAFjxAMAAWTEAwABZcQDAAFmxAMAAWfEAwABaMQDAAFpxAMAAWrEAwABa8QDAAFsxAMAAW3EAwABbsQDAAFvpGFwaWQUo2ZlZc0E0qJmds0jKKNnZW6rY3VjdW1iZXJuZXSiZ2jEIDH9Ies45BCBGT7TTN87K4Poh0BUtH2cYYK+8N+SOOuDomx2zSMyo3NuZMQgCfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f2kdHlwZaRhcHBs                                                             |
      | 20     | sixteenArgs(uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8)void          | AA==,AQ==,Ag==,Aw==,BA==,BQ==,Bg==,Bw==,CA==,CQ==,Cg==,Cw==,DA==,DQ==,Dg==,Dw==                                                                                                                                                  | gqNzaWfEQMpLr6nbJj+m2Wvvq90UXdYxn1i7CDwCVIr43YT/xxUy8H5MHStSnwIfQRAgwG91gsxN1mugk/aRNhm2nYZEvA+jdHhuiaRhcGFh3AAQxATidT9cxAEAxAEBxAECxAEDxAEExAEFxAEGxAEHxAEIxAEJxAEKxAELxAEMxAENxAIOD6RhcGlkFKNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6Jsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA==                                                                                                 |
      | 20     | accountArgs(account,account,account,address,account)void                                                                  | WygnxOc7ALlIIsdm4zPiq5ZiQM+FRZDXg8QOrncK260=,CfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f0=,WygnxOc7ALlIIsdm4zPiq5ZiQM+FRZDXg8QOrncK260=,CfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f0=,fGi1Nk3Vn4xImkRXiz0TDlLgF2a7toSZQ92/BFskmos= | gqNzaWfEQAU/SKxm16OtBEJ3THxmGl0479yDsG7XyQbknuY7BxfjnJtuBxQnbm5JW/uX+5jXUADi+JCwjA3EhHwu65MZMACjdHhuiqRhcGFhlsQEjNMCh8QBAcQBAMQBAcQgCfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f3EAQKkYXBhdJLEIFsoJ8TnOwC5SCLHZuMz4quWYkDPhUWQ14PEDq53CtutxCB8aLU2TdWfjEiaRFeLPRMOUuAXZru2hJlD3b8EWySai6RhcGlkFKNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6Jsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA== |
      | 20     | appArgs(application,application,uint64,application,application)void                                                       | AB////////8=,AAAAAAAAArw=,AAAAAAAAABQ=,AAAAAAAAABQ=,AAAAAAAAArw=                                                                                                                                                                 | gqNzaWfEQC/v+Hm+QoC6z6jKsFxTXCGRGmvmzmnX64ENDVXXDXxZpRVs+7svbh1ReOveuD3z/KYNO2mAC+Y99NtQt/FtJwyjdHhuiqRhcGFhlsQETRzPlMQBAcQBAsQIAAAAAAAAABTEAQDEAQKkYXBmYZLPAB/////////NArykYXBpZBSjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OibHbNIzKjc25kxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aR0eXBlpGFwcGw=                                                                                                             |
      | 20     | assetArgs(asset,uint64,asset,asset,asset,asset)void                                                                       | AAAAAAAAAAc=,AAAAAAAAAAg=,AAAAAAAAAAg=,AAAAAAAAAAk=,AAAAAAAAAAk=,AB////////8=                                                                                                                                                    | gqNzaWfEQF7tHkJa/ZtxEoQVTRmZzHBWXtX0RlebnUkbABSuNv259w93HLu9Gl6QayW7LIUcbOfD/Bd0VvtNBuN5RQ/p2QijdHhuiqRhcGFhl8QEuMy5O8QBAMQIAAAAAAAAAAjEAQHEAQLEAQLEAQOkYXBhc5QHCAnPAB////////+kYXBpZBSjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OibHbNIzKjc25kxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aR0eXBlpGFwcGw=                                                                                                         |

  @unit.atomic_transaction_composer
  Scenario Outline: Method call creation construction and signing
    Given a new AtomicTransactionComposer
    And suggested transaction parameters fee 1234, flat-fee "true", first-valid 9000, last-valid 9010, genesis-hash "Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=", genesis-id "cucumbernet"
    And an application id 0
    When I make a transaction signer for the signing account.
    And I create the Method object from method signature "create(uint64)uint64"
    And I create a new method arguments array.
    And I append the encoded arguments "AAAAAAAAAAQ=" to the method arguments array.
    And I add a method call with the signing account, the current application, suggested params, on complete "<on-complete>", current transaction signer, current method arguments, approval-program "programs/zero.teal.tok", clear-program "programs/one.teal.tok", global-bytes 2, global-ints 3, local-bytes 4, local-ints 5, extra-pages 1.
    And I build the transaction group with the composer. If there is an error it is "".
    Then The composer should have a status of "BUILT".
    And I gather signatures with the composer.
    Then The composer should have a status of "SIGNED".
    And the base64 encoded signed transactions should equal "<goldens>"

    Examples:
      | on-complete | goldens                                                                                                                                                                                                                                                                                                                                                                                          |
      | noop        | gqNzaWfEQEdsO0c7dmuFLDqdc1cGteNnAWh0gFhXXTtBTRYWClahGJ8v1zxJGJ9blWNfFIP8JCRiPnBHocBSIecVKTx4bQ6jdHhujaRhcGFhksQEQ0ZBAcQIAAAAAAAAAASkYXBhcMQFAiABACKkYXBlcAGkYXBnc4KjbmJzAqNudWkDpGFwbHOCo25icwSjbnVpBaRhcHN1xAUCIAEBIqNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6Jsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA==         |
      | optin       | gqNzaWfEQBRX+Mk8mUzTD+g6lIdA9F+9vxEbV7NmENNxIstwuHgnBXhG3bM2w/fdKSKvy5RrCwMZVq8L2NQxMTvAU1qS2gejdHhujqRhcGFhksQEQ0ZBAcQIAAAAAAAAAASkYXBhbgGkYXBhcMQFAiABACKkYXBlcAGkYXBnc4KjbmJzAqNudWkDpGFwbHOCo25icwSjbnVpBaRhcHN1xAUCIAEBIqNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6Jsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA== |
      | delete      | gqNzaWfEQLxlqhy12zkcCO1PBragfYqPx5aD90HKM/9vKx3uA4sgD9Rl7nVoeNAWA0axWwqkMJPyIzr3m2++KB2ujuiqdwWjdHhujqRhcGFhksQEQ0ZBAcQIAAAAAAAAAASkYXBhbgWkYXBhcMQFAiABACKkYXBlcAGkYXBnc4KjbmJzAqNudWkDpGFwbHOCo25icwSjbnVpBaRhcHN1xAUCIAEBIqNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6Jsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA== |
      | update      | gqNzaWfEQE5k1S2terPuVH+dyngc5UhfmqM8weLwgR9Tsn7r2DFhY5PrZSyOxdTp6g/wu5Qz0/5jV2b+R5mqBiXwaZ+TUgCjdHhujqRhcGFhksQEQ0ZBAcQIAAAAAAAAAASkYXBhbgSkYXBhcMQFAiABACKkYXBlcAGkYXBnc4KjbmJzAqNudWkDpGFwbHOCo25icwSjbnVpBaRhcHN1xAUCIAEBIqNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6Jsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA== |

  @unit.atomic_transaction_composer
  Scenario Outline: Method call with pay txn construction and signing
    Given a new AtomicTransactionComposer
    And suggested transaction parameters fee 1234, flat-fee "true", first-valid 9000, last-valid 9010, genesis-hash "Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=", genesis-id "cucumbernet"
    # Save an application id so we can test method calls
    And an application id <app-id>
    # Create a pay transaction, create a TransactionSigner, and add it to the composer
    When I make a transaction signer for the signing account.
    And I build a payment transaction with sender "BH55E5RMBD4GYWXGX5W5PJ5JAHPGM5OXKDQH5DC4O2MGI7NW4H6VOE4CP4", receiver "BH55E5RMBD4GYWXGX5W5PJ5JAHPGM5OXKDQH5DC4O2MGI7NW4H6VOE4CP4", amount 100001, close remainder to ""
    And I create a transaction with signer with the current transaction.
    # Create a method call with an address argument, and add it to the composer
    And I create the Method object from method signature "<method-signature>"
    # Prepare method call arguments
    And I create a new method arguments array.
    And I append the current transaction with signer to the method arguments array.
    And I append the encoded arguments "<app-args>" to the method arguments array.
    And I add a method call with the signing account, the current application, suggested params, on complete "noop", current transaction signer, current method arguments.
    # Build the group in the composer
    And I build the transaction group with the composer. If there is an error it is "".
    Then The composer should have a status of "BUILT".
    # Try signing and compare the golden with the signed transaction
    And I gather signatures with the composer.
    Then The composer should have a status of "SIGNED".
    And the base64 encoded signed transactions should equal "<goldens>"

    Examples:
      | app-id | method-signature         | app-args                                     | goldens                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
      | 1      | payment(pay,address)bool | CfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f0= | gqNzaWfEQCv0jOhwTJjQfJ9KXm6SJdeGAFea7brEq0BbwBDVMA577Rx3rooi9Ck/ZnExT66+a/kJpUGoPcjdrZoR7QLHHQSjdHhuiqNhbXTOAAGGoaNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6NncnDEIN9TXFmEUnoCj+aTGTY6FrNbiCumYIoSgBhMZBZ1/HwOomx2zSMyo3JjdsQgCfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f2jc25kxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aR0eXBlo3BheQ==,gqNzaWfEQDujKdRruRn6Xg46ZPBIfnL6eooQBqwTRyt9s05bDnc9I3NNqK7SBTuzKcvMes5PTbHxUw/GaNRbQo750PTtCgGjdHhuiqRhcGFhksQEU1pHusQgCfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f2kYXBpZAGjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OjZ3JwxCDfU1xZhFJ6Ao/mkxk2OhazW4grpmCKEoAYTGQWdfx8DqJsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA== |
      | 1      | generic(txn,address)bool | CfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f0= | gqNzaWfEQFBnvjwMoQIWkk2JR+C7k7ou4sE7zlq++gOuAkS/FgMorWgaeBAZNVqIAiTITgp7j7SapfH2xn69HIkOWcoH2ASjdHhuiqNhbXTOAAGGoaNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6NncnDEIJCQOjaegEcO1s8vPYqjhmiznNDzK2bTS69N0szpuG3pomx2zSMyo3JjdsQgCfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f2jc25kxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aR0eXBlo3BheQ==,gqNzaWfEQKDNV+SD1s4XFzAhjHuWz8az7kolH7JQJG7BfrzMVAeD9DXmAPcA+M9yJdx/ZKoBVlEv4N5O+BM5tk0WzjW+/Q+jdHhuiqRhcGFhksQEWsMy4cQgCfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f2kYXBpZAGjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OjZ3JwxCCQkDo2noBHDtbPLz2Ko4Zos5zQ8ytm00uvTdLM6bht6aJsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA== |
  
  @unit.atomic_transaction_composer
  Scenario Outline: Method call with multiple pay txns construction and signing
    Given a new AtomicTransactionComposer
    And suggested transaction parameters fee 1234, flat-fee "true", first-valid 9000, last-valid 9010, genesis-hash "Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=", genesis-id "cucumbernet"
    # Save an application id so we can test method calls
    And an application id <app-id>
    # Create a pay transaction, create a TransactionSigner, and add it to the composer
    When I make a transaction signer for the signing account.
    And I create the Method object from method signature "<method-signature>"
    And I create a new method arguments array.

    And I append the encoded arguments "<app-args-part-1>" to the method arguments array.

    And I build a payment transaction with sender "5WSFXNXLZGIRSSY6R4UGMHJSHKKW3NDZ2WXCOXZVG5HMQ4P7HN4PGLD7LY", receiver "EJMBXTBD4BO27OC3OFFMX4D4WF5LMZROBE6X4QSW5I7VSM74KZHVUWKOAA", amount 100000, close remainder to ""
    And I create a transaction with signer with the current transaction.
    And I append the current transaction with signer to the method arguments array.

    And I append the encoded arguments "<app-args-part-2>" to the method arguments array.

    And I build a payment transaction with sender "EJMBXTBD4BO27OC3OFFMX4D4WF5LMZROBE6X4QSW5I7VSM74KZHVUWKOAA", receiver "5WSFXNXLZGIRSSY6R4UGMHJSHKKW3NDZ2WXCOXZVG5HMQ4P7HN4PGLD7LY", amount 200000, close remainder to "IO4SUZWSUQZBKIC4PMJJXSZS53IBD3LED75OT5W32HSHC3JASJKQNLUQDY"
    And I create a transaction with signer with the current transaction.
    And I append the current transaction with signer to the method arguments array.

    And I add a method call with the signing account, the current application, suggested params, on complete "noop", current transaction signer, current method arguments.
    # Build the group in the composer
    And I build the transaction group with the composer. If there is an error it is "".
    Then The composer should have a status of "BUILT".
    # Try signing and compare the golden with the signed transaction
    And I gather signatures with the composer.
    Then The composer should have a status of "SIGNED".
    And the base64 encoded signed transactions should equal "<goldens>"

    Examples:
      | app-id | method-signature                        | app-args-part-1 | app-args-part-2 | goldens                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
      | 5      | payment(uint64,pay,uint8,pay)bool       | AAAAAAAAE4g=    | CA==            | g6RzZ25yxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aNzaWfEQFgXcrfqlqPMkUpF7NNtiUraAzBu/hRY1U8qQh6MdNztPAAB50uvmTtzIedFGe3dfEgx9lgsb+xal+k0ovV4RwejdHhuiqNhbXTOAAGGoKNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6NncnDEIPflivpHZbXTSM8skvY8aHBV1dQQ5SvbnpSCevRaHupNomx2zSMyo3JjdsQgIlgbzCPgXa+4W3FKy/B8sXq2Zi4JPX5CVuo/WTP8Vk+jc25kxCDtpFu268mRGUsejyhmHTI6lW20edWuJ181N07Icf87eKR0eXBlo3BheQ==,g6RzZ25yxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aNzaWfEQBLdTaZDeN2HnuWAmTErSuNYllUZZ6D5xakLGv9nesuAUnX38bEqqEioOiHU3bksxzo3a+t6aIgtgMokFcJrzwOjdHhui6NhbXTOAAMNQKVjbG9zZcQgQ7kqZtKkMhUgXHsSm8sy7tAR7WQf+un229HkcW0gklWjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OjZ3JwxCD35Yr6R2W100jPLJL2PGhwVdXUEOUr256Ugnr0Wh7qTaJsds0jMqNyY3bEIO2kW7bryZEZSx6PKGYdMjqVbbR51a4nXzU3Tshx/zt4o3NuZMQgIlgbzCPgXa+4W3FKy/B8sXq2Zi4JPX5CVuo/WTP8Vk+kdHlwZaNwYXk=,gqNzaWfEQBrbSBf2FI7vMCRIxMXfBC0TH2mm2f+mn6hBl25BZNxh6qlFTYb+yCJsOi4HiRl47emzjcp9vy2dwAENMoZVLwOjdHhuiqRhcGFhk8QEkASID8QIAAAAAAAAE4jEAQikYXBpZAWjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OjZ3JwxCD35Yr6R2W100jPLJL2PGhwVdXUEOUr256Ugnr0Wh7qTaJsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA== |
      | 5      | generic(uint64,txn,uint8,txn)bool       | AAAAAAAAE4k=    | CQ==            | g6RzZ25yxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aNzaWfEQAEJFAwoxMwLqDE3KGrGmKRei2a9pfDgWjB2LH5vkrgIGcjPTy6r0YU36UpVHFNq5U6tuS8pNdHV448gDzDT2AGjdHhuiqNhbXTOAAGGoKNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6NncnDEIDyrzDbT+YwsSw8y4Wss7f7dkN9Y/bnPI6FW+AIsRcpuomx2zSMyo3JjdsQgIlgbzCPgXa+4W3FKy/B8sXq2Zi4JPX5CVuo/WTP8Vk+jc25kxCDtpFu268mRGUsejyhmHTI6lW20edWuJ181N07Icf87eKR0eXBlo3BheQ==,g6RzZ25yxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aNzaWfEQCt8u+Q+MqFH8K0fjgFzKVwGMcgqh5o1+BIA4G+GSqT9SZ1k3WxdRzwlobm75QsmJZ/aXcbbJ+B0c+jc8GqZggyjdHhui6NhbXTOAAMNQKVjbG9zZcQgQ7kqZtKkMhUgXHsSm8sy7tAR7WQf+un229HkcW0gklWjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OjZ3JwxCA8q8w20/mMLEsPMuFrLO3+3ZDfWP25zyOhVvgCLEXKbqJsds0jMqNyY3bEIO2kW7bryZEZSx6PKGYdMjqVbbR51a4nXzU3Tshx/zt4o3NuZMQgIlgbzCPgXa+4W3FKy/B8sXq2Zi4JPX5CVuo/WTP8Vk+kdHlwZaNwYXk=,gqNzaWfEQPgC6qWsD+UaIZzEDbqzFX+FTghgMMT6USEkpCvvbJu8ichVHOcnz6EGQD0mRzL1KG2rbnSmq+Hu7iclOmt2vQejdHhuiqRhcGFhk8QEtOUqucQIAAAAAAAAE4nEAQmkYXBpZAWjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OjZ3JwxCA8q8w20/mMLEsPMuFrLO3+3ZDfWP25zyOhVvgCLEXKbqJsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA== |
      | 5      | payAndGeneric(uint64,pay,uint8,txn)bool | AAAAAAAAE4o=    | Cg==            | g6RzZ25yxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aNzaWfEQLy/8gtihLP8soAaW8siuOcsLFgEI8DXCrUG6SSTutOWAe6pLBZ6Pa0uLzBctr9TIh6w5MS3Ijcp75W3cFSBMgSjdHhuiqNhbXTOAAGGoKNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6NncnDEIPOPvzxTdmRI6afu0TjG7FKBqUCwAp4KuOW/Q20O/mRfomx2zSMyo3JjdsQgIlgbzCPgXa+4W3FKy/B8sXq2Zi4JPX5CVuo/WTP8Vk+jc25kxCDtpFu268mRGUsejyhmHTI6lW20edWuJ181N07Icf87eKR0eXBlo3BheQ==,g6RzZ25yxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aNzaWfEQNnEcRFJydgyg/8QcyNxsJ+O6yBNZf9gZxTSSXOvyDE2xxXyMUgYTHZsbbJrY2y/bFr0OjpN+RHNaAEC97zWJwOjdHhui6NhbXTOAAMNQKVjbG9zZcQgQ7kqZtKkMhUgXHsSm8sy7tAR7WQf+un229HkcW0gklWjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OjZ3JwxCDzj788U3ZkSOmn7tE4xuxSgalAsAKeCrjlv0NtDv5kX6Jsds0jMqNyY3bEIO2kW7bryZEZSx6PKGYdMjqVbbR51a4nXzU3Tshx/zt4o3NuZMQgIlgbzCPgXa+4W3FKy/B8sXq2Zi4JPX5CVuo/WTP8Vk+kdHlwZaNwYXk=,gqNzaWfEQMLPXHFcI9kxHRviIqISoQ+1QtdO8BXo3MlbniTENAxd5o7rVoV3yYHwDDzu/lCf6dlDY0S9HBfRfEtegRXDPQajdHhuiqRhcGFhk8QE/QlBR8QIAAAAAAAAE4rEAQqkYXBpZAWjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OjZ3JwxCDzj788U3ZkSOmn7tE4xuxSgalAsAKeCrjlv0NtDv5kX6Jsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA== |

  @unit.atomic_transaction_composer
  Scenario: Multiple method calls construction and signing
    Given a new AtomicTransactionComposer
    And suggested transaction parameters fee 1234, flat-fee "true", first-valid 9000, last-valid 9010, genesis-hash "Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=", genesis-id "cucumbernet"
    And an application id 5
    When I make a transaction signer for the signing account.

    # optIn(string)string
    And I create the Method object from method signature "optIn(string)string"
    And I create a new method arguments array.
    And I append the encoded arguments "AAxBbGdvcmFuZCBGYW4=" to the method arguments array.
    And I add a method call with the signing account, the current application, suggested params, on complete "optin", current transaction signer, current method arguments.

    # payment(pay,uint64)bool
    And I create the Method object from method signature "payment(pay,uint64)bool"
    And I create a new method arguments array.
    And I build a payment transaction with sender "BH55E5RMBD4GYWXGX5W5PJ5JAHPGM5OXKDQH5DC4O2MGI7NW4H6VOE4CP4", receiver "BH55E5RMBD4GYWXGX5W5PJ5JAHPGM5OXKDQH5DC4O2MGI7NW4H6VOE4CP4", amount 1234567, close remainder to ""
    And I create a transaction with signer with the current transaction.
    And I append the current transaction with signer to the method arguments array.
    And I append the encoded arguments "AAAAAAAS1oc=" to the method arguments array.
    And I add a method call with the signing account, the current application, suggested params, on complete "noop", current transaction signer, current method arguments.

    # add(uint64,uint64)uint64
    When I create the Method object from method signature "add(uint64,uint64)uint64"
    And I create a new method arguments array.
    And I append the encoded arguments "AAAAAAAAAAE=,AAAAAAAAAAI=" to the method arguments array.
    And I add a method call with the signing account, the current application, suggested params, on complete "noop", current transaction signer, current method arguments.

    # closeOut()string
    And I create the Method object from method signature "closeOut()string"
    And I create a new method arguments array.
    And I add a method call with the signing account, the current application, suggested params, on complete "closeout", current transaction signer, current method arguments.

    And I build the transaction group with the composer. If there is an error it is "".
    Then The composer should have a status of "BUILT".
    And I gather signatures with the composer.
    Then The composer should have a status of "SIGNED".
    And the base64 encoded signed transactions should equal "gqNzaWfEQKVD98rzjJ6etlT65/tJwTxuL5d4ryZAi0HQvugm4BFcTFh8EJMwMu0WuK3nJCI8V12z71zu2FfHZr2gfASS1QSjdHhui6RhcGFhksQEz6aONsQOAAxBbGdvcmFuZCBGYW6kYXBhbgGkYXBpZAWjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OjZ3JwxCAIaNQsXGAGnBByjytsa+evka/YMnDx4NvfNjbTn+11pqJsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA==,gqNzaWfEQPyojeHXIbbeE4+8qClaYNwsKE32C842NbrTDPZQybLilzwXlKJM2dW36ZbqXJYVBykaar4qahk9Nz1fJeJeugqjdHhuiqNhbXTOABLWh6NmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6NncnDEIAho1CxcYAacEHKPK2xr56+Rr9gycPHg2982NtOf7XWmomx2zSMyo3JjdsQgCfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f2jc25kxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aR0eXBlo3BheQ==,gqNzaWfEQObtQ7AzmAv+ZNSP066lypBvHwpdub1ckAT08J5Lcfz0r+Z/aREWiOVmsf2mic9wf6c73rLHzS/OmbL3py9/XgSjdHhuiqRhcGFhksQEPjs9KMQIAAAAAAAS1oekYXBpZAWjZmVlzQTSomZ2zSMoo2dlbqtjdWN1bWJlcm5ldKJnaMQgMf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464OjZ3JwxCAIaNQsXGAGnBByjytsa+evka/YMnDx4NvfNjbTn+11pqJsds0jMqNzbmTEIAn70nYsCPhsWua/bdenqQHeZnXXUOB+jFx2mGR9tuH9pHR5cGWkYXBwbA==,gqNzaWfEQBrZuzcWAiEw8icgD3J9FmU8J91UENqp2wSmA+4AAnIlzoiGJm/fn6HkYbdhvFlLcnIaFI4hm2IYCnmfcVVCWAejdHhuiqRhcGFhk8QE/mvfacQIAAAAAAAAAAHECAAAAAAAAAACpGFwaWQFo2ZlZc0E0qJmds0jKKNnZW6rY3VjdW1iZXJuZXSiZ2jEIDH9Ies45BCBGT7TTN87K4Poh0BUtH2cYYK+8N+SOOuDo2dycMQgCGjULFxgBpwQco8rbGvnr5Gv2DJw8eDb3zY205/tdaaibHbNIzKjc25kxCAJ+9J2LAj4bFrmv23Xp6kB3mZ111Dgfoxcdphkfbbh/aR0eXBlpGFwcGw=,gqNzaWfEQBs7mtW7Xj6mY73M32nAUveeRuBX7FCAci3JYwf4iy6Mmjxkh8xScm11e+pqiojf9MeG26ZigrdqJH/4wP9pHA+jdHhui6RhcGFhkcQEqfQrPaRhcGFuAqRhcGlkBaNmZWXNBNKiZnbNIyijZ2Vuq2N1Y3VtYmVybmV0omdoxCAx/SHrOOQQgRk+00zfOyuD6IdAVLR9nGGCvvDfkjjrg6NncnDEIAho1CxcYAacEHKPK2xr56+Rr9gycPHg2982NtOf7XWmomx2zSMyo3NuZMQgCfvSdiwI+Gxa5r9t16epAd5mdddQ4H6MXHaYZH224f2kdHlwZaRhcHBs"

  @unit.atomic_transaction_composer
  Scenario: Initial status
    Given a new AtomicTransactionComposer
    Then The composer should have a status of "BUILDING".

  @unit.atomic_transaction_composer
  Scenario: Build with 0 transactions fails
    Given a new AtomicTransactionComposer
    When I build the transaction group with the composer. If there is an error it is "zero group size error".
    Then The composer should have a status of "BUILDING".
  
  @unit.atc_method_args
  Scenario Outline: Method call argument count validation
    Given a new AtomicTransactionComposer
    And suggested transaction parameters fee 1234, flat-fee "true", first-valid 9000, last-valid 9010, genesis-hash "Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=", genesis-id "cucumbernet"
    And I make a transaction signer for the signing account.
    And an application id 42
    When I create the Method object from method signature "<method-signature>"
    And I create a new method arguments array.
    And I append the encoded arguments "<app-args>" to the method arguments array.
    Then I add a method call with the signing account, the current application, suggested params, on complete "noop", current transaction signer, current method arguments; any resulting exception has key "<none-or-exception-key>".

    Examples:
      | method-signature                                                                                                  | app-args                                                                                   | none-or-exception-key     |
      | add(uint64,uint64)uint64                                                                                          | AAAAAAAAAAE=,AAAAAAAAAAI=                                                                  | none                      |
      | empty()void                                                                                                       |                                                                                            | none                      |
      | f15(string,string,string,string,string,string,string,string,string,string,string,string,string,string,string)void | AAFh,AAFi,AAFj,AAFk,AAFl,AAFm,AAFn,AAFo,AAFp,AAFq,AAFr,AAFs,AAFt,AAFu,AAFv                 | none                      |
      | f16(uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8)void          | AA==,AQ==,Ag==,Aw==,BA==,BQ==,Bg==,Bw==,CA==,CQ==,Cg==,Cw==,DA==,DQ==,Dg==,Dw==            | none                      |
      | f17(uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8)void    | AA==,AQ==,Ag==,Aw==,BA==,BQ==,Bg==,Bw==,CA==,CQ==,Cg==,Cw==,DA==,DQ==,Dg==,Dw==,Dw==       | none                      |
      | add(uint64,uint64)uint64                                                                                          | AAAAAAAAAAE=,AAAAAAAAAAI=,AAAAAAAAAAI=                                                     | argument_count_mismatch   |
      | add(uint64,uint64)uint64                                                                                          | AAAAAAAAAAE=                                                                               | argument_count_mismatch   |
      | empty()void                                                                                                       | AAAAAAAAAAE=                                                                               | argument_count_mismatch   |
      | f15(string,string,string,string,string,string,string,string,string,string,string,string,string,string,string)void | AAFh,AAFi,AAFj,AAFk,AAFl,AAFm,AAFn,AAFo,AAFp,AAFq,AAFr,AAFs,AAFt,AAFu                      | argument_count_mismatch   |
      | f15(string,string,string,string,string,string,string,string,string,string,string,string,string,string,string)void | AAFh,AAFi,AAFj,AAFk,AAFl,AAFm,AAFn,AAFo,AAFp,AAFq,AAFr,AAFs,AAFt,AAFu,AAFu,AAFu            | argument_count_mismatch   |
      | f16(uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8)void          | AA==,AQ==,Ag==,Aw==,BA==,BQ==,Bg==,Bw==,CA==,CQ==,Cg==,Cw==,DA==,DQ==,Dg==                 | argument_count_mismatch   |
      | f16(uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8)void          | AA==,AQ==,Ag==,Aw==,BA==,BQ==,Bg==,Bw==,CA==,CQ==,Cg==,Cw==,DA==,DQ==,Dg==,Dw==,Dw==       | argument_count_mismatch   |
      | f17(uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8)void    | AA==,AQ==,Ag==,Aw==,BA==,BQ==,Bg==,Bw==,CA==,CQ==,Cg==,Cw==,DA==,DQ==,Dg==                 | argument_count_mismatch   |
      | f17(uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8)void    | AA==,AQ==,Ag==,Aw==,BA==,BQ==,Bg==,Bw==,CA==,CQ==,Cg==,Cw==,DA==,DQ==,Dg==,Dw==            | argument_count_mismatch   |
      | f17(uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8,uint8)void    | AA==,AQ==,Ag==,Aw==,BA==,BQ==,Bg==,Bw==,CA==,CQ==,Cg==,Cw==,DA==,DQ==,Dg==,Dw==,Dw==,Dw==  | argument_count_mismatch   |
```

</details>

<details><summary><code>Aplus2/doc-settings</code> (results/Aplus2/intake/doc-settings.md)</summary>

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/doc-settings.feature` of the product's acceptance suite):

```gherkin
Feature: Document.settings
  In order to operate on document-level settings
  As a developer using python-docx
  I need access to settings to the Settings object for the document
  And I need properties and methods on Settings


  Scenario Outline: Access document settings
    Given a document having <a-or-no> settings part
     Then document.settings is a Settings object

    Examples: having a settings part or not
      | a-or-no   |
      | a         |
      | no        |


  Scenario Outline: Settings.odd_and_even_pages_header_footer getter
    Given a Settings object <with-or-without> odd and even page headers as settings
     Then settings.odd_and_even_pages_header_footer is <value>

    Examples: Settings.odd_and_even_pages_header_footer states
      | with-or-without | value |
      | with            | True  |
      | without         | False |


  Scenario Outline: Settings.odd_and_even_pages_header_footer setter
    Given a Settings object <with-or-without> odd and even page headers as settings
     When I assign <value> to settings.odd_and_even_pages_header_footer
     Then settings.odd_and_even_pages_header_footer is <value>

    Examples: Settings.odd_and_even_pages_header_footer assignment cases
      | with-or-without | value |
      | with            | True  |
      | with            | False |
      | without         | True  |
      | without         | False |
```

</details>

<details><summary><code>Aplus2/hdr-header-footer</code> (results/Aplus2/intake/hdr-header-footer.md)</summary>

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/hdr-header-footer.feature` of the product's acceptance suite):

```gherkin
Feature: Header and footer behaviors
  In order to control the appearance of page headers and footers
  As a developer using python-docx
  I need properties and methods on _Header and _Footer objects


  Scenario Outline: _Header.is_linked_to_previous getter
    Given a _Header object <with-or-no> header definition as header
     Then header.is_linked_to_previous is <value>

    Examples: _Header.is_linked_to_previous states
      | with-or-no | value |
      | with a     | False |
      | with no    | True  |


  Scenario Outline: _Header.is_linked_to_previous setter
    Given a _Header object <with-or-no> header definition as header
     When I assign <value> to header.is_linked_to_previous
     Then header.is_linked_to_previous is <value>

    Examples: _Header.is_linked_to_previous state changes
      | with-or-no | value |
      | with a     | True  |
      | with no    | False |
      | with a     | False |
      | with no    | True  |


  Scenario: _Header inherits content
    Given a _Header object with a header definition as header
      And the next _Header object with no header definition as header_2
     Then header_2.paragraphs[0].text == header.paragraphs[0].text
      And header_2.is_linked_to_previous is True


  Scenario: _Header text accepts style assignment
    Given a _Header object with a header definition as header
     When I assign "Normal" to header.paragraphs[0].style
     Then header.paragraphs[0].style.name == "Normal"


  Scenario: _Header allows image insertion
    Given a _Run object from a header as run
     When I call run.add_picture()
     Then I can't detect the image but no exception is raised


  Scenario Outline: _Footer.is_linked_to_previous getter
    Given a _Footer object <with-or-no> footer definition as footer
     Then footer.is_linked_to_previous is <value>

    Examples: _Footer.is_linked_to_previous states
      | with-or-no | value |
      | with a     | False |
      | with no    | True  |


  Scenario Outline: _Footer.is_linked_to_previous setter
    Given a _Footer object <with-or-no> footer definition as footer
     When I assign <value> to footer.is_linked_to_previous
     Then footer.is_linked_to_previous is <value>

    Examples: _Footer.is_linked_to_previous state changes
      | with-or-no | value |
      | with a     | True  |
      | with no    | False |
      | with a     | False |
      | with no    | True  |


  Scenario: _Footer inherits content
    Given a _Footer object with a footer definition as footer
      And the next _Footer object with no footer definition as footer_2
     Then footer_2.paragraphs[0].text == footer.paragraphs[0].text
      And footer_2.is_linked_to_previous is True


  Scenario: _Footer text accepts style assignment
    Given a _Footer object with a footer definition as footer
     When I assign "Normal" to footer.paragraphs[0].style
     Then footer.paragraphs[0].style.name == "Normal"


  Scenario: _Footer allows image insertion
    Given a _Run object from a footer as run
     When I call run.add_picture()
     Then I can't detect the image but no exception is raised
```

</details>

<details><summary><code>Aplus2/sct-section</code> (results/Aplus2/intake/sct-section.md)</summary>

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/sct-section.feature` of the product's acceptance suite):

```gherkin
Feature: Access and change section properties
  In order to discover and modify document section behaviors
  As a developer using python-docx
  I need a way to get and set the properties of a section


  Scenario Outline: Section.different_first_page_header_footer getter
    Given a Section object <with-or-without> a distinct first-page header as section
     Then section.different_first_page_header_footer is <value>

    Examples: Section.different_first_page_header_footer states
      | with-or-without | value |
      | with            | True  |
      | without         | False |


  Scenario Outline: Section.different_first_page_header_footer setter
    Given a Section object <with-or-without> a distinct first-page header as section
     When I assign <value> to section.different_first_page_header_footer
     Then section.different_first_page_header_footer is <value>

    Examples: Section.different_first_page_header_footer assignment cases
      | with-or-without | value |
      | with            | True  |
      | with            | False |
      | without         | True  |
      | without         | False |


  Scenario: Section.even_page_footer
    Given a Section object as section
     Then section.even_page_footer is a _Footer object


  Scenario: Section.even_page_header
    Given a Section object as section
     Then section.even_page_header is a _Header object


  Scenario: Section.first_page_footer
    Given a Section object as section
     Then section.first_page_footer is a _Footer object


  Scenario: Section.first_page_header
    Given a Section object as section
     Then section.first_page_header is a _Header object


  Scenario: Section.footer
    Given a Section object as section
     Then section.footer is a _Footer object


  Scenario: Section.header
    Given a Section object as section
     Then section.header is a _Header object


  Scenario: Section.iter_inner_content()
    Given a Section object of a multi-section document as section
     Then section.iter_inner_content() produces the paragraphs and tables in section


  Scenario Outline: Get section start type
    Given a section having start type <start-type>
     Then the reported section start type is <start-type>

    Examples: Section start types
      | start-type |
      | CONTINUOUS |
      | NEW_COLUMN |
      | NEW_PAGE   |
      | EVEN_PAGE  |
      | ODD_PAGE   |


  Scenario Outline: Set section start type
    Given a section having start type <initial-start-type>
     When I set the section start type to <new-start-type>
     Then the reported section start type is <reported-start-type>

    Examples: Section start types
      | initial-start-type | new-start-type | reported-start-type |
      | CONTINUOUS         | NEW_PAGE       | NEW_PAGE            |
      | NEW_PAGE           | ODD_PAGE       | ODD_PAGE            |
      | NEW_COLUMN         | None           | NEW_PAGE            |


  Scenario: Get section page size
    Given a section having known page dimension
     Then the reported page width is 8.5 inches
      And the reported page height is 11 inches


  Scenario: Set section page size
    Given a section having known page dimension
     When I set the section page width to 11 inches
      And I set the section page height to 8.5 inches
     Then the reported page width is 11 inches
      And the reported page height is 8.5 inches


  Scenario Outline: Get section orientation
    Given a section known to have <orientation> orientation
     Then the reported page orientation is <reported-orientation>

    Examples: Section page orientations
      | orientation | reported-orientation |
      | landscape   | WD_ORIENT.LANDSCAPE  |
      | portrait    | WD_ORIENT.PORTRAIT   |


  Scenario Outline: Set section orientation
    Given a section known to have <initial-orientation> orientation
     When I set the section orientation to <new-orientation>
     Then the reported page orientation is <reported-orientation>

    Examples: Section page orientations
      | initial-orientation | new-orientation      |  reported-orientation |
      | portrait            | WD_ORIENT.LANDSCAPE  |  WD_ORIENT.LANDSCAPE  |
      | landscape           | WD_ORIENT.PORTRAIT   |  WD_ORIENT.PORTRAIT   |
      | landscape           | None                 |  WD_ORIENT.PORTRAIT   |


  Scenario: Get section page margins
    Given a section having known page margins
     Then the reported left margin is 1.0 inches
      And the reported right margin is 1.25 inches
      And the reported top margin is 1.5 inches
      And the reported bottom margin is 1.75 inches
      And the reported gutter margin is 0.25 inches
      And the reported header margin is 0.5 inches
      And the reported footer margin is 0.75 inches


  Scenario Outline: Set section page margins
    Given a section having known page margins
     When I set the <margin-type> margin to <length> inches
     Then the reported <margin-type> margin is <length> inches

    Examples: Section margin settings
      | margin-type | length |
      | left        |  1.0   |
      | right       |  1.25  |
      | top         |  0.75  |
      | bottom      |  1.5   |
      | header      |  0.25  |
      | footer      |  0.5   |
      | gutter      |  0.25  |
```

</details>

