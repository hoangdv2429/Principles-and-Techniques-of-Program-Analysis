# Bảng duyệt 50 ca UT (UTQ-01 ngoài mẫu, bước 2)

Sinh bởi `lam_bang_duyet.py`. Nhãn theo `work/WS3-thuyanh/codebook.md`. AI đề xuất nhãn; Thuỳ Anh đọc **từng ca**, đồng ý hoặc sửa, rồi tự ghi tên vào cột `duyet_boi` của `nhan_50.csv`. Chưa chạy UTQ-01 trên 50 ca này.

## cmt-props (python-docx)

Kịch bản gốc (số dòng tính trong khối gherkin):

```
  2| Feature: Get comment properties
  3|   In order to characterize comments by their metadata
  4|   As a developer using python-docx
  5|   I need methods to access comment metadata properties
  8|   Scenario: Comment.id
  9|     Given a Comment object
 10|      Then comment.comment_id is the comment identifier
 13|   Scenario: Comment.author
 14|     Given a Comment object
 15|      Then comment.author is the author of the comment
 18|   Scenario: Comment.initials
 19|     Given a Comment object
 20|      Then comment.initials is the initials of the comment author
 23|   Scenario: Comment.timestamp
 24|     Given a Comment object
 25|      Then comment.timestamp is the date and time the comment was authored
 28|   Scenario: Comment.paragraphs[0].text
 29|     Given a Comment object
 30|      When I assign para_text = comment.paragraphs[0].text
 31|      Then para_text is the text of the first paragraph in the comment
 34|   Scenario: Retrieve embedded image from a comment
 35|     Given a Comment object containing an embedded image
 36|      Then I can extract the image from the comment
```

### Ca 1 · `TC-UT-0001`

- **precondition:** A supplied comment has an identifier whose source value is available for comparison.
- **input:** The comment with its identifier present.
- **steps:** Invoke Access comment identifier with the supplied comment. → Compare the returned identifier with the source identifier.
- **expected:** The returned identifier equals the supplied comment's identifier.

**AI đề xuất:** `lap_examples` · Khớp Then dòng 10 (comment_id là mã định danh của comment); giá trị lấy từ fixture như bước Then. Không thêm đầu vào hay kỳ vọng mới.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 2 · `TC-UT-0003`

- **precondition:** A supplied comment's author has initials whose source value is available for comparison.
- **input:** The comment with its author's initials present.
- **steps:** Invoke Access comment author's initials with the supplied comment. → Compare the returned initials with the author's source initials.
- **expected:** The returned initials equal the supplied comment author's initials.

**AI đề xuất:** `lap_examples` · Khớp Then dòng 20 (initials của tác giả); giá trị lấy từ fixture như bước Then. Không thêm đầu vào hay kỳ vọng mới.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

## par-access-inner-content (python-docx)

Kịch bản gốc (số dòng tính trong khối gherkin):

```
  2| Feature: Access paragraph inner-content including hyperlinks
  3|   In order to extract paragraph content with high-fidelity
  4|   As a developer using python-docx
  5|   I need to access differentiated paragraph content in document order
  8|   Scenario Outline: Paragraph.contains_page_break reports presence of page-break
  9|     Given a paragraph having <zero-or-more> rendered page breaks
 10|      Then paragraph.contains_page_break is <value>
 12|     Examples: Paragraph.contains_page_break cases
 13|       | zero-or-more | value |
 14|       | no           | False |
 15|       | one          | True  |
 16|       | two          | True  |
 19|   Scenario Outline: Paragraph.hyperlinks contains Hyperlink for each link in paragraph
 20|     Given a paragraph having <zero-or-more> hyperlinks
 21|      Then paragraph.hyperlinks has length <value>
 22|       And paragraph.hyperlinks contains only Hyperlink instances
 24|     Examples: Paragraph.hyperlinks cases
 25|       | zero-or-more | value |
 26|       | no           |   0   |
 27|       | one          |   1   |
 28|       | three        |   3   |
 31|   Scenario: Paragraph.iter_inner_content() generates the paragraph's runs and hyperlinks
 32|     Given a paragraph having three hyperlinks
 33|      Then paragraph.iter_inner_content() generates the paragraph runs and hyperlinks
 36|   Scenario Outline: Paragraph.rendered_page_breaks contains paragraph RenderedPageBreaks
 37|     Given a paragraph having <zero-or-more> rendered page breaks
 38|      Then paragraph.rendered_page_breaks has length <value>
 39|       And paragraph.rendered_page_breaks contains only RenderedPageBreak instances
 41|     Examples: Paragraph.rendered_page_breaks cases
 42|       | zero-or-more | value |
 43|       | no           |   0   |
 44|       | one          |   1   |
 45|       | two          |   2   |
 48|   Scenario: Paragraph.text contains both run-text and hyperlink-text
 49|     Given a paragraph having three hyperlinks
 50|      Then paragraph.text contains the text of both the runs and the hyperlinks
```

### Ca 3 · `TC-UT-0005`

- **precondition:** The processing step can be invoked in isolation with a supplied paragraph.
- **input:** Paragraph content: hyperlink H1, run R1, hyperlink H2, run R2.
- **steps:** Execute the differentiated paragraph content processing step with the paragraph.
- **expected:** The returned access exposes H1, R1, H2, R2 in document order, retaining their differentiated types.

**AI đề xuất:** `lap_examples` · Khớp scenario iter_inner_content (dòng 31–33): trả về run và hyperlink theo thứ tự tài liệu. Đoạn có 2 hyperlink xen 2 run thay cho 3 hyperlink: chỉ thay giá trị cùng loại.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 4 · `TC-UT-0008`

- **precondition:** The processing step can be invoked in isolation.
- **input:** A paragraph with no content.
- **steps:** Execute the differentiated paragraph content processing step with the paragraph.
- **expected:** The returned access exposes no differentiated content entries.

**AI đề xuất:** `ca_bien` · Thêm đoạn văn rỗng cho iter_inner_content; scenario dòng 31–33 chỉ có đoạn có 3 hyperlink. Kỳ vọng cụ thể: không có phần tử nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 5 · `TC-UT-0009`

- **precondition:** A paragraph contains ordinary run text and no rendered page breaks.
- **input:** The paragraph with zero rendered page breaks.
- **steps:** Invoke the rendered page-break presence operation with the paragraph.
- **expected:** The operation returns an absence indication.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 14 (no → contains_page_break False); 'absence indication' là nói lại False.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 6 · `TC-UT-0011`

- **precondition:** A paragraph contains exactly two rendered page breaks.
- **input:** The paragraph with two rendered page breaks.
- **steps:** Invoke the rendered page-break presence operation with the paragraph.
- **expected:** The operation returns a presence indication.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 16 (two → contains_page_break True).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 7 · `TC-UT-0017`

- **precondition:** A paragraph contains three distinct hyperlinks H1, H2 and H3 interspersed with runs.
- **input:** The paragraph with exactly three hyperlinks.
- **steps:** Invoke the paragraph hyperlink collection access operation with the paragraph.
- **expected:** The collection contains exactly three entries, one corresponding to each of H1, H2 and H3, with no non-hyperlink entries. Entry order is not asserted.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 28 (three → hyperlinks dài 3) và Then dòng 22 (chỉ Hyperlink).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 8 · `TC-UT-0018`

- **precondition:** The collection-building processing step can be invoked in isolation.
- **input:** A paragraph containing runs and no hyperlinks.
- **steps:** Execute the hyperlink collection-building processing step with the paragraph.
- **expected:** The returned collection is empty.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 26 (no hyperlinks → độ dài 0).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 9 · `TC-UT-0021`

- **precondition:** A paragraph contains runs and hyperlinks but no rendered page breaks.
- **input:** The paragraph with zero rendered page breaks.
- **steps:** Invoke the paragraph rendered page-break collection access operation with the paragraph.
- **expected:** The returned collection contains zero entries.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 43 (no → rendered_page_breaks dài 0).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 10 · `TC-UT-0028`

- **precondition:** A paragraph contains runs only.
- **input:** Runs with text 'RunAlpha' and 'RunBeta'.
- **steps:** Invoke the paragraph text access operation with the paragraph.
- **expected:** The returned paragraph text includes the complete text of both runs: 'RunAlpha' and 'RunBeta'.

**AI đề xuất:** `ca_bien` · Thêm đoạn chỉ có run, không có hyperlink, cho paragraph.text; scenario dòng 48–50 chỉ có đoạn có 3 hyperlink. Kỳ vọng cụ thể: chứa 'RunAlpha' và 'RunBeta'.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 11 · `TC-UT-0030`

- **precondition:** The paragraph text processing step can be invoked in isolation.
- **input:** A paragraph containing runs with text 'RunAlpha' and 'RunBeta' and hyperlinks with text 'LinkGamma' and 'LinkDelta'.
- **steps:** Execute the paragraph text processing step with the paragraph.
- **expected:** The returned paragraph text includes the complete text of every supplied run and hyperlink: 'RunAlpha', 'RunBeta', 'LinkGamma' and 'LinkDelta'.

**AI đề xuất:** `lap_examples` · Khớp scenario paragraph.text (dòng 48–50): text gồm chữ của run và hyperlink; chỉ thay giá trị cùng loại.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 12 · `TC-UT-0032`

- **precondition:** The paragraph text processing step can be invoked in isolation.
- **input:** A paragraph containing only hyperlinks with text 'LinkGamma' and 'LinkDelta'.
- **steps:** Execute the paragraph text processing step with the paragraph.
- **expected:** The returned paragraph text includes the complete text of both hyperlinks: 'LinkGamma' and 'LinkDelta'.

**AI đề xuất:** `ca_bien` · Thêm đoạn chỉ có hyperlink, không có run, cho paragraph.text; scenario dòng 48–50 có cả run và hyperlink. Kỳ vọng cụ thể: chứa 'LinkGamma' và 'LinkDelta'.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

## sty-latent-props (python-docx)

Kịch bản gốc (số dòng tính trong khối gherkin):

```
  2| Feature: Get and set latent style properties
  3|   In order to adjust latent style properties to suit my needs
  4|   As a developer using python-docx
  5|   I need a set of read/write latent style properties
  8|   Scenario Outline: Get default latent style properties
  9|     Given a latent styles object with known defaults
 10|      Then latent_styles.<prop-name> is <value>
 12|     Examples: known latent_styles property values
 13|       | prop-name                   | value |
 14|       | default_priority            | 99    |
 15|       | load_count                  | 276   |
 16|       | default_to_hidden           | True  |
 17|       | default_to_locked           | False |
 18|       | default_to_quick_style      | False |
 19|       | default_to_unhide_when_used | True  |
 22|   Scenario Outline: Set default latent style properties
 23|     Given a latent styles object with known defaults
 24|      When I assign <new-value> to latent_styles.<prop-name>
 25|      Then latent_styles.<prop-name> is <value>
 27|     Examples: known latent_styles property values
 28|       | prop-name                   | new-value | value |
 29|       | default_priority            |   42      | 42    |
 30|       | load_count                  |   240     | 240   |
 31|       | default_to_hidden           |   False   | False |
 32|       | default_to_locked           |   True    | True  |
 33|       | default_to_quick_style      |   True    | True  |
 34|       | default_to_unhide_when_used |   False   | False |
 37|   Scenario: Get latent style name
 38|     Given a latent style having a known name
 39|      Then latent_style.name is the known name
 42|   Scenario Outline: Get latent style display sort order
 43|     Given a latent style having priority of <setting>
 44|      Then latent_style.priority is <value>
 46|     Examples: latent_style.priority values
 47|       | setting    | value |
 48|       | no setting | None  |
 49|       | 42         | 42    |
 52|   Scenario Outline: Set latent style display sort order
 53|     Given a latent style having priority of <setting>
 54|      When I assign <new-value> to latent_style.priority
 55|      Then latent_style.priority is <value>
 57|     Examples: Latent style priority values
 58|       | setting    | new-value | value |
 59|       | no setting | 42        | 42    |
 60|       | 42         | 24        | 24    |
 61|       | 42         | None      | None  |
 64|   Scenario Outline: Get on/off latent style properties
 65|     Given a latent style having <prop-name> set <setting>
 66|      Then latent_style.<prop-name> is <value>
 68|     Examples: Latent style hidden values
 69|       | prop-name        | setting    | value |
 70|       | hidden           | on         | True  |
 71|       | hidden           | off        | False |
 72|       | hidden           | no setting | None  |
 73|       | locked           | on         | True  |
 74|       | locked           | off        | False |
 75|       | locked           | no setting | None  |
 76|       | quick_style      | on         | True  |
 77|       | quick_style      | off        | False |
 78|       | quick_style      | no setting | None  |
 79|       | unhide_when_used | on         | True  |
 80|       | unhide_when_used | off        | False |
 81|       | unhide_when_used | no setting | None  |
 84|   Scenario Outline: Set on/off latent style properties
 85|     Given a latent style having <prop-name> set <setting>
 86|      When I assign <new-value> to latent_style.<prop-name>
 87|      Then latent_style.<prop-name> is <value>
 89|     Examples: Latent style hidden values
 90|       | prop-name        | setting    | new-value | value |
 91|       | hidden           | no setting | True      | True  |
 92|       | hidden           | on         | False     | False |
 93|       | hidden           | off        | None      | None  |
 94|       | locked           | no setting | False     | False |
 95|       | locked           | off        | True      | True  |
 96|       | locked           | on         | None      | None  |
 97|       | quick_style      | no setting | True      | True  |
 98|       | quick_style      | on         | False     | False |
 99|       | quick_style      | off        | None      | None  |
100|       | unhide_when_used | no setting | False     | False |
101|       | unhide_when_used | off        | True      | True  |
102|       | unhide_when_used | on         | False     | False |
```

### Ca 13 · `TC-UT-0002`

- **precondition:** The latent styles object has known defaults.
- **input:** Property load_count; assignment value 240.
- **steps:** Read latent_styles.load_count. → Assign 240 to latent_styles.load_count. → Read latent_styles.load_count.
- **expected:** The first read returns 276. The subsequent read returns 240.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 15 (load_count 276) và dòng 30 (gán 240 → 240); gộp hai dòng.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 14 · `TC-UT-0003`

- **precondition:** The latent styles object has known defaults.
- **input:** Property default_to_hidden; assignment value False.
- **steps:** Read latent_styles.default_to_hidden. → Assign False to latent_styles.default_to_hidden. → Read latent_styles.default_to_hidden.
- **expected:** The first read returns True. The subsequent read returns False.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 16 (default_to_hidden True) và dòng 31 (gán False → False); gộp hai dòng.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 15 · `TC-UT-0009`

- **precondition:** The target latent style has priority set to 42.
- **input:** Property priority; assignment value 24.
- **steps:** Read latent_style.priority. → Assign 24 to latent_style.priority. → Read latent_style.priority.
- **expected:** The first read returns 42. The subsequent read returns 24.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 60 (priority 42, gán 24 → 24) và dòng 49 (đọc 42).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 16 · `TC-UT-0010`

- **precondition:** The target latent style has priority set to 42.
- **input:** Property priority; assignment value None.
- **steps:** Read latent_style.priority. → Assign None to latent_style.priority. → Read latent_style.priority.
- **expected:** The first read returns 42. Assignment clears the priority, and the subsequent read returns None.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 61 (priority 42, gán None → None) và dòng 49 (đọc 42).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 17 · `TC-UT-0018`

- **precondition:** The target latent style has quick_style set to on.
- **input:** Property quick_style; assignment value False.
- **steps:** Read latent_style.quick_style. → Assign False to latent_style.quick_style. → Read latent_style.quick_style.
- **expected:** The first read returns True. Assignment updates the setting to off, and the subsequent read returns False.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 98 (quick_style on, gán False → False) và dòng 76 (on → True).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 18 · `TC-UT-0021`

- **precondition:** The target latent style has unhide_when_used set to off.
- **input:** Property unhide_when_used; assignment value True.
- **steps:** Read latent_style.unhide_when_used. → Assign True to latent_style.unhide_when_used. → Read latent_style.unhide_when_used.
- **expected:** The first read returns False. Assignment updates the setting to on, and the subsequent read returns True.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 101 (unhide_when_used off, gán True → True) và dòng 80 (off → False).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 19 · `TC-UT-0022`

- **precondition:** The target latent style has unhide_when_used set to on.
- **input:** Property unhide_when_used; assignment value False.
- **steps:** Read latent_style.unhide_when_used. → Assign False to latent_style.unhide_when_used. → Read latent_style.unhide_when_used.
- **expected:** The first read returns True. Assignment updates the setting to off, and the subsequent read returns False.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 102 (unhide_when_used on, gán False → False) và dòng 79 (on → True).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

## sty-style-props (python-docx)

Kịch bản gốc (số dòng tính trong khối gherkin):

```
  2| Feature: Get and set style properties
  3|   In order to adjust a style to suit my needs
  4|   As a developer using python-docx
  5|   I need a set of read/write style properties
  8|   Scenario Outline: Get base style
  9|     Given a style based on <base-style>
 10|      Then style.base_style is <value>
 12|     Examples: Base style values
 13|       | base-style | value            |
 14|       | no style   | None             |
 15|       | Normal     | styles['Normal'] |
 18|   Scenario Outline: Set base style
 19|     Given a style based on <base-style>
 20|      When I assign <assigned-value> to style.base_style
 21|      Then style.base_style is <value>
 23|     Examples: Base style values
 24|       | base-style | assigned-value   | value            |
 25|       | no style   | styles['Normal'] | styles['Normal'] |
 26|       | Normal     | styles['Base']   | styles['Base']   |
 27|       | Base       | None             | None             |
 30|   Scenario Outline: Get hidden value
 31|     Given a style having hidden set <setting>
 32|      Then style.hidden is <value>
 34|     Examples: Style hidden values
 35|       | setting    | value |
 36|       | on         | True  |
 37|       | off        | False |
 38|       | no setting | False |
 41|   Scenario Outline: Set hidden value
 42|     Given a style having hidden set <setting>
 43|      When I assign <new-value> to style.hidden
 44|      Then style.hidden is <value>
 46|     Examples: Style hidden values
 47|       | setting    | new-value | value |
 48|       | no setting | True      | True  |
 49|       | on         | False     | False |
 52|   Scenario Outline: Get locked value
 53|     Given a style having locked set <setting>
 54|      Then style.locked is <value>
 56|     Examples: Style locked values
 57|       | setting    | value |
 58|       | on         | True  |
 59|       | off        | False |
 60|       | no setting | False |
 63|   Scenario Outline: Set locked value
 64|     Given a style having locked set <setting>
 65|      When I assign <new-value> to style.locked
 66|      Then style.locked is <value>
 68|     Examples: Style locked values
 69|       | setting    | new-value | value |
 70|       | no setting | True      | True  |
 71|       | on         | False     | False |
 74|   Scenario: Get name
 75|     Given a style having a known name
 76|      Then style.name is the known name
 79|   Scenario: Set name
 80|     Given a style having a known name
 81|      When I assign a new name to the style
 82|      Then style.name is the new name
 85|   Scenario Outline: Get next paragraph style
 86|     Given a style having next paragraph style set to <setting>
 87|      Then style.next_paragraph_style is <value>
 89|     Examples: Style next paragraph style values
 90|       | setting    | value      |
 91|       | no setting | Base       |
 92|       | Sub Normal | Sub Normal |
 93|       | Foobar     | Sub Normal |
 96|   Scenario Outline: Set next paragraph style
 97|     Given a style having next paragraph style set to <setting>
 98|      When I assign <new-value> to style.next_paragraph_style
 99|      Then style.next_paragraph_style is <value>
101|     Examples: Results of assignment to .next_paragraph_style
102|       | setting    | new-value  | value      |
103|       | no setting | Citation   | Citation   |
104|       | Sub Normal | Base       | Base       |
105|       | Base       | None       | Foo        |
108|   Scenario Outline: Get style display sort order
109|     Given a style having priority of <setting>
110|      Then style.priority is <value>
112|     Examples: style.priority values
113|       | setting    | value |
114|       | no setting | None  |
115|       | 42         | 42    |
118|   Scenario Outline: Set style display sort order
119|     Given a style having priority of <setting>
120|      When I assign <new-value> to style.priority
121|      Then style.priority is <value>
123|     Examples: Style priority values
124|       | setting    | new-value | value |
125|       | no setting | 42        | 42    |
126|       | 42         | 24        | 24    |
127|       | 42         | None      | None  |
130|   Scenario Outline: Get quick-style value
131|     Given a style having quick-style set <setting>
132|      Then style.quick_style is <value>
134|     Examples: Style quick-style values
135|       | setting    | value |
136|       | on         | True  |
137|       | off        | False |
138|       | no setting | False |
141|   Scenario Outline: Set quick-style value
142|     Given a style having quick-style set <setting>
143|      When I assign <new-value> to style.quick_style
144|      Then style.quick_style is <value>
146|     Examples: Style quick_style values
147|       | setting    | new-value | value |
148|       | no setting | True      | True  |
149|       | on         | False     | False |
152|   Scenario: Get style id
153|     Given a style having a known style id
154|      Then style.style_id is the known style id
157|   Scenario: Set style id
158|     Given a style having a known style id
159|      When I assign a new value to style.style_id
160|      Then style.style_id is the new style id
163|   Scenario: Get style type
164|     Given a style having a known type
165|      Then style.type is the known type
168|   Scenario Outline: Get unhide-when-used value
169|     Given a style having unhide-when-used set <setting>
170|      Then style.unhide_when_used is <value>
172|     Examples: Style unhide-when-used values
173|       | setting    | value |
174|       | on         | True  |
175|       | off        | False |
176|       | no setting | False |
179|   Scenario Outline: Set unhide-when-used value
180|     Given a style having unhide-when-used set <setting>
181|      When I assign <new-value> to style.unhide_when_used
182|      Then style.unhide_when_used is <value>
184|     Examples: Style unhide_when_used values
185|       | setting    | new-value | value |
186|       | no setting | True      | True  |
187|       | on         | False     | False |
```

### Ca 20 · `TC-UT-0003`

- **precondition:** The supplied style has no base style; styles['Normal'] is available.
- **input:** Assign styles['Normal'] to style.base_style.
- **steps:** Assign styles['Normal'] to style.base_style. → Read style.base_style.
- **expected:** The subsequent read returns styles['Normal'].

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 25 (no style, gán styles['Normal'] → styles['Normal']).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 21 · `TC-UT-0007`

- **precondition:** The supplied style has hidden explicitly off.
- **input:** Read style.hidden.
- **steps:** Read style.hidden.
- **expected:** The read returns False.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 37 (hidden off → False).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 22 · `TC-UT-0010`

- **precondition:** The supplied style has hidden on.
- **input:** Assign False to style.hidden.
- **steps:** Assign False to style.hidden. → Read style.hidden.
- **expected:** The subsequent read returns False.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 49 (hidden on, gán False → False).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 23 · `TC-UT-0016`

- **precondition:** The supplied style has a known name N recorded in the fixture.
- **input:** Read style.name.
- **steps:** Read style.name.
- **expected:** The read returns exactly N.

**AI đề xuất:** `lap_examples` · Khớp scenario Get name (dòng 74–76): đọc ra tên đã biết; giá trị lấy từ fixture như bước Then.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 24 · `TC-UT-0017`

- **precondition:** The supplied style has a known name N; a distinct new name M is supplied for the specified assignment case.
- **input:** Assign M to style.name.
- **steps:** Assign M to style.name. → Read style.name.
- **expected:** The subsequent read returns exactly M.

**AI đề xuất:** `lap_examples` · Khớp scenario Set name (dòng 79–82): gán tên mới rồi đọc ra tên đó.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 25 · `TC-UT-0019`

- **precondition:** The supplied style has next-paragraph-style setting Sub Normal.
- **input:** Read style.next_paragraph_style.
- **steps:** Read style.next_paragraph_style.
- **expected:** The read returns Sub Normal.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 92 (Sub Normal → Sub Normal).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 26 · `TC-UT-0022`

- **precondition:** The supplied style has next-paragraph-style setting Sub Normal; Base is available.
- **input:** Assign Base to style.next_paragraph_style.
- **steps:** Assign Base to style.next_paragraph_style. → Read style.next_paragraph_style.
- **expected:** The subsequent read returns Base.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 104 (Sub Normal, gán Base → Base).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 27 · `TC-UT-0027`

- **precondition:** The supplied style has priority 42.
- **input:** Assign 24 to style.priority.
- **steps:** Assign 24 to style.priority. → Read style.priority.
- **expected:** The subsequent read returns 24.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 126 (priority 42, gán 24 → 24).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 28 · `TC-UT-0029`

- **precondition:** The supplied style has quick-style on.
- **input:** Read style.quick_style.
- **steps:** Read style.quick_style.
- **expected:** The read returns True.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 136 (quick-style on → True).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 29 · `TC-UT-0031`

- **precondition:** The supplied style has no quick-style setting.
- **input:** Read style.quick_style.
- **steps:** Read style.quick_style.
- **expected:** The read returns False.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 138 (no setting → False).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 30 · `TC-UT-0034`

- **precondition:** The supplied style has a known identifier I recorded in the fixture.
- **input:** Read style.style_id.
- **steps:** Read style.style_id.
- **expected:** The read returns exactly I.

**AI đề xuất:** `lap_examples` · Khớp scenario Get style id (dòng 152–154): đọc ra style id đã biết; giá trị lấy từ fixture như bước Then.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 31 · `TC-UT-0036`

- **precondition:** The supplied style has a known type T recorded in the fixture.
- **input:** Read style.type.
- **steps:** Read style.type.
- **expected:** The read returns exactly T.

**AI đề xuất:** `lap_examples` · Khớp scenario Get style type (dòng 163–165): đọc ra kiểu đã biết; giá trị lấy từ fixture như bước Then.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

## tbl-row-props (python-docx)

Kịch bản gốc (số dòng tính trong khối gherkin):

```
  2| Feature: Get and set table row properties
  3|   In order to format a table row to my requirements
  4|   As a developer using python-docx
  5|   I need a way to get and set the properties of a table row
  8|   Scenario Outline: Get Row.grid_cols_after
  9|     Given a table row ending with <count> empty grid columns
 10|      Then row.grid_cols_after is <count>
 12|     Examples: Row.grid_cols_after value cases
 13|       | count |
 14|       | 0     |
 15|       | 1     |
 16|       | 2     |
 19|   Scenario Outline: Get Row.grid_cols_before
 20|     Given a table row starting with <count> empty grid columns
 21|      Then row.grid_cols_before is <count>
 23|     Examples: Row.grid_cols_before value cases
 24|       | count |
 25|       | 0     |
 26|       | 1     |
 27|       | 3     |
 30|   Scenario Outline: Get Row.height_rule
 31|     Given a table row having height rule <state>
 32|      Then row.height_rule is <value>
 34|     Examples: Row.height_rule value cases
 35|       | state               | value    |
 36|       | no explicit setting | None     |
 37|       | automatic           | AUTO     |
 38|       | at least            | AT_LEAST |
 41|   Scenario Outline: Set Row.height_rule
 42|     Given a table row having height rule <state>
 43|      When I assign <value> to row.height_rule
 44|      Then row.height_rule is <value>
 46|     Examples: Row.height_rule assignment cases
 47|       | state               | value    |
 48|       | no explicit setting | AUTO     |
 49|       | automatic           | AT_LEAST |
 50|       | at least            | None     |
 51|       | no explicit setting | None     |
 54|   Scenario Outline: Get Row.height
 55|     Given a table row having height of <state>
 56|      Then row.height is <value>
 58|     Examples: Row.height value cases
 59|       | state               | value   |
 60|       | no explicit setting | None    |
 61|       | 2 inches            | 1828800 |
 62|       | 3 inches            | 2743200 |
 65|   Scenario Outline: Set row height
 66|     Given a table row having height of <state>
 67|      When I assign <value> to row.height
 68|      Then row.height is <value>
 70|     Examples: Row.height assignment cases
 71|       | state               | value   |
 72|       | no explicit setting | 1828800 |
 73|       | 2 inches            | 2743200 |
 74|       | 3 inches            | None    |
 75|       | no explicit setting | None    |
```

### Ca 32 · `TC-UT-0002`

- **precondition:** The target row has one trailing empty grid column.
- **input:** The target row.
- **steps:** Read Row.grid_cols_after for the target row.
- **expected:** The operation returns integer 1.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 15 (grid_cols_after 1).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 33 · `TC-UT-0007`

- **precondition:** The target row has no explicitly set height rule.
- **input:** The target row.
- **steps:** Read Row.height_rule for the target row.
- **expected:** The operation returns None.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 36 (không đặt height rule → None).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 34 · `TC-UT-0009`

- **precondition:** The target row has an explicitly set at-least height rule.
- **input:** The target row.
- **steps:** Read Row.height_rule for the target row.
- **expected:** The operation returns AT_LEAST.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 38 (at least → AT_LEAST).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 35 · `TC-UT-0015`

- **precondition:** The target row has an explicitly set height of 2 inches.
- **input:** The target row.
- **steps:** Read Row.height for the target row.
- **expected:** The operation returns integer 1828800.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 61 (2 inches → 1828800).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 36 · `TC-UT-0018`

- **precondition:** The target row has an explicitly set height of 2 inches.
- **input:** The target row and assigned integer value 2743200.
- **steps:** Assign 2743200 to Row.height for the target row. → Read Row.height for the target row.
- **expected:** The subsequent read returns integer 2743200.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 73 (2 inches, gán 2743200 → 2743200).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 37 · `TC-UT-0019`

- **precondition:** The target row has an explicitly set height of 3 inches.
- **input:** The target row and assigned value None.
- **steps:** Assign None to Row.height for the target row. → Read Row.height for the target row.
- **expected:** The explicit height is cleared and the subsequent read returns None.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 74 (3 inches, gán None → None).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

## txt-font-props (python-docx)

Kịch bản gốc (số dòng tính trong khối gherkin):

```
  2| Feature: Get or set font properties
  3|   In order to customize the character formatting of text in a document
  4|   As a python-docx developer
  5|   I need a set of read/write properties on the Font object
  8|   Scenario Outline: Get highlight color
  9|     Given a font having <color> highlighting 
 10|      Then font.highlight_color is <value>
 12|     Examples: font.highlight_color values
 13|       | color           | value        |
 14|       | no              | None         |
 15|       | yellow          | YELLOW       |
 16|       | bright green    | BRIGHT_GREEN |
 19|   Scenario Outline: Set highlight color
 20|     Given a font having <color> highlighting
 21|      When I assign <value> to font.highlight_color
 22|      Then font.highlight_color is <value>
 24|     Examples: font.highlight_color values
 25|       | color           | value        |
 26|       | no              | YELLOW       |
 27|       | yellow          | None         |
 28|       | bright green    | BRIGHT_GREEN |
 31|   Scenario Outline: Get typeface name
 32|     Given a font having typeface name <name>
 33|      Then font.name is <value>
 35|     Examples: font.name values
 36|       | name          | value        |
 37|       | not specified | None         |
 38|       | Avenir Black  | Avenir Black |
 41|   Scenario Outline: Set typeface name
 42|     Given a font having typeface name <name>
 43|      When I assign <value> to font.name
 44|      Then font.name is <value>
 46|     Examples: font.name values
 47|       | name          | value        |
 48|       | not specified | Avenir Black |
 49|       | Avenir Black  | Calibri      |
 50|       | Avenir Black  | None         |
 53|   Scenario Outline: Get font size
 54|     Given a font of size <size>
 55|      Then font.size is <value>
 57|     Examples: font.size values
 58|       | size        | value  |
 59|       | unspecified | None   |
 60|       | 14 pt       | 177800 |
 63|   Scenario Outline: Set font size
 64|     Given a font of size <size>
 65|      When I assign <value> to font.size
 66|      Then font.size is <value>
 68|     Examples: font.size post-assignment values
 69|       | size        | value  |
 70|       | unspecified | 177800 |
 71|       | 14 pt       | 228600 |
 72|       | 18 pt       | None   |
 75|   Scenario: Get font color object
 76|     Given a font
 77|      Then font.color is a ColorFormat object
 80|   Scenario Outline: Get font underline value
 81|     Given a font having <underline-type> underline
 82|      Then font.underline is <value>
 84|     Examples: font underline values
 85|       | underline-type | value               |
 86|       | inherited      | None                |
 87|       | no             | False               |
 88|       | single         | True                |
 89|       | double         | WD_UNDERLINE.DOUBLE |
 92|   Scenario Outline: Change font underline
 93|     Given a font having <underline-type> underline
 94|      When I assign <new-value> to font.underline
 95|      Then font.underline is <expected-value>
 97|     Examples: underline property values
 98|       | underline-type | new-value           | expected-value      |
 99|       | inherited      | True                | True                |
100|       | inherited      | False               | False               |
101|       | inherited      | None                | None                |
102|       | inherited      | WD_UNDERLINE.SINGLE | True                |
103|       | inherited      | WD_UNDERLINE.DOUBLE | WD_UNDERLINE.DOUBLE |
104|       | single         | None                | None                |
105|       | single         | True                | True                |
106|       | single         | False               | False               |
107|       | single         | WD_UNDERLINE.SINGLE | True                |
108|       | single         | WD_UNDERLINE.DOUBLE | WD_UNDERLINE.DOUBLE |
111|   Scenario Outline: Get font sub/superscript value
112|     Given a font having <vertAlign-state> vertical alignment
113|      Then font.subscript is <sub-value>
114|       And font.superscript is <super-value>
116|     Examples: font sub/superscript values
117|       | vertAlign-state | sub-value | super-value |
118|       | inherited       | None      | None        |
119|       | subscript       | True      | False       |
120|       | superscript     | False     | True        |
123|   Scenario Outline: Change font sub/superscript
124|     Given a font having <vertAlign-state> vertical alignment
125|      When I assign <value> to font.<name>script
126|      Then font.<name-2>script is <expected-value>
128|     Examples: value of sub/superscript after assignment
129|       | vertAlign-state | name  | value | name-2  | expected-value |
130|       | inherited       | sub   | True  |  sub    | True           |
131|       | inherited       | sub   | True  |  super  | False          |
132|       | inherited       | sub   | False |  sub    | None           |
133|       | inherited       | super | True  |  super  | True           |
134|       | inherited       | super | True  |  sub    | False          |
135|       | inherited       | super | False |  super  | None           |
136|       | subscript       | sub   | True  |  sub    | True           |
137|       | subscript       | sub   | False |  sub    | None           |
138|       | subscript       | sub   | None  |  sub    | None           |
139|       | subscript       | super | True  |  sub    | False          |
140|       | subscript       | super | False |  sub    | True           |
141|       | subscript       | super | None  |  sub    | None           |
142|       | superscript     | super | True  |  super  | True           |
143|       | superscript     | super | False |  super  | None           |
144|       | superscript     | super | None  |  super  | None           |
145|       | superscript     | sub   | True  |  super  | False          |
146|       | superscript     | sub   | False |  super  | True           |
147|       | superscript     | sub   | None  |  super  | None           |
150|   Scenario Outline: Apply boolean property to a run
151|     Given a run
152|      When I assign True to its <boolean_prop_name> property
153|      Then the run appears in <boolean_prop_name> unconditionally
155|     Examples: Boolean run properties
156|       | boolean_prop_name |
157|       | all_caps          |
158|       | bold              |
159|       | complex_script    |
160|       | cs_bold           |
161|       | cs_italic         |
162|       | double_strike     |
163|       | emboss            |
164|       | hidden            |
165|       | italic            |
166|       | imprint           |
167|       | math              |
168|       | no_proof          |
169|       | outline           |
170|       | rtl               |
171|       | shadow            |
172|       | small_caps        |
173|       | snap_to_grid      |
174|       | spec_vanish       |
175|       | strike            |
176|       | web_hidden        |
179|   Scenario Outline: Set <boolean_prop_name> off unconditionally
180|     Given a run
181|      When I assign False to its <boolean_prop_name> property
182|      Then the run appears without <boolean_prop_name> unconditionally
184|     Examples: Boolean run properties
185|       | boolean_prop_name |
186|       | all_caps          |
187|       | bold              |
188|       | complex_script    |
189|       | cs_bold           |
190|       | cs_italic         |
191|       | double_strike     |
192|       | emboss            |
193|       | hidden            |
194|       | italic            |
195|       | imprint           |
196|       | math              |
197|       | no_proof          |
198|       | outline           |
199|       | rtl               |
200|       | shadow            |
201|       | small_caps        |
202|       | snap_to_grid      |
203|       | spec_vanish       |
204|       | strike            |
205|       | web_hidden        |
208|   Scenario Outline: Remove boolean property from a run
209|     Given a run having <boolean_prop_name> set on
210|      When I assign None to its <boolean_prop_name> property
211|      Then the run appears with its inherited <boolean_prop_name> setting
213|     Examples: Boolean run properties
214|       | boolean_prop_name |
215|       | all_caps          |
216|       | bold              |
217|       | complex_script    |
218|       | cs_bold           |
219|       | cs_italic         |
220|       | double_strike     |
221|       | emboss            |
222|       | hidden            |
223|       | italic            |
224|       | imprint           |
225|       | math              |
226|       | no_proof          |
227|       | outline           |
228|       | rtl               |
229|       | shadow            |
230|       | small_caps        |
231|       | snap_to_grid      |
232|       | spec_vanish       |
233|       | strike            |
234|       | web_hidden        |
```

### Ca 38 · `TC-UT-0002`

- **precondition:** Each parameter row uses an independent font initialized to the stated highlighting state.
- **input:** Rows (initial highlighting, assigned value, expected subsequent read): (absent, YELLOW, YELLOW); (yellow, None, None); (bright green, BRIGHT_GREEN, BRIGHT_GREEN).
- **steps:** For each row, assign the specified value to the fixture's Font.highlight_color. → For each row, read the fixture's Font.highlight_color.
- **expected:** Every subsequent read equals the expected value in its row: YELLOW, None, or BRIGHT_GREEN respectively.

**AI đề xuất:** `lap_examples` · Gộp đúng 3 dòng Examples 26–28 của Set highlight color.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 39 · `TC-UT-0005`

- **precondition:** One font has an unspecified size; another has a size of 14 pt.
- **input:** Read requests for Font.size on both fixtures.
- **steps:** Read Font.size on the fixture with an unspecified size. → Read Font.size on the fixture with a size of 14 pt.
- **expected:** The respective results are None and 177800.

**AI đề xuất:** `lap_examples` · Gộp Examples dòng 59–60 (unspecified → None; 14 pt → 177800).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 40 · `TC-UT-0006`

- **precondition:** Each parameter row uses an independent font initialized to the stated size.
- **input:** Rows (initial size, assigned value, expected subsequent read): (unspecified, 177800, 177800); (14 pt, 228600, 228600); (18 pt, None, None).
- **steps:** For each row, assign the specified value to the fixture's Font.size. → For each row, read the fixture's Font.size.
- **expected:** Every subsequent read equals its row's expected value. Assigning None to the 18 pt fixture clears the size and the subsequent read is None.

**AI đề xuất:** `lap_examples` · Gộp đúng 3 dòng Examples 70–72 của Set font size.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 41 · `TC-UT-0013`

- **precondition:** Each parameter row uses an independent font initialized to the stated vertical alignment.
- **input:** Rows (initial alignment, assigned property, observed property, expected subsequent read): (inherited, Font.subscript, Font.subscript, None); (subscript, Font.subscript, Font.subscript, None); (superscript, Font.subscript, Font.superscript, True); (inherited, Font.superscript, Font.superscript, None); (superscript, Font.superscript, Font.superscript, None); (subscript, Font.superscript, Font.subscript, True). The assigned value is False in every row.
- **steps:** For each row, assign False to the selected property on its fixture. → For each row, read the specified observed property.
- **expected:** Every subsequent read equals its row's expected result: None for the four clearing rows and boolean True for the two rows retaining the opposite alignment.

**AI đề xuất:** `lap_examples` · Cả 6 hàng đều có trong Examples (dòng 132, 135, 137, 140, 143, 146): gán False rồi đọc; gộp nhiều dòng.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 42 · `TC-UT-0015`

- **precondition:** Independent run fixtures cover every combination of the listed selected properties, inherited setting on or off, and initial local state on, off, or inherited. A fixture inspection mechanism can determine the effective property effect without assuming a public getter return contract.
- **input:** Assign True to each selected property: all_caps, bold, complex_script, cs_bold, cs_italic, double_strike, emboss, hidden, italic, imprint, math, no_proof, outline, rtl, shadow, small_caps, snap_to_grid, spec_vanish, strike, web_hidden.
- **steps:** For every fixture combination, assign True to its selected run property. → For every fixture combination, inspect the effective effect of the selected property.
- **expected:** The selected property is applied in every combination, including fixtures with an inherited setting of off, regardless of the initial local state.

**AI đề xuất:** `ca_bien` · RANH GIỚI. Thêm tổ hợp mới: thuộc tính kế thừa đang tắt và trạng thái cục bộ ban đầu bật/tắt/kế thừa; scenario dòng 150–153 chỉ có 'Given a run'. Có thể là khong_kiem_duoc vì ca nói kiểm qua 'cơ chế kiểm tra fixture', không qua getter công khai; Thuỳ Anh chọn ca_bien (17/12) sau khi hỏi AI giải thích: kỳ vọng vẫn cụ thể (thuộc tính được bật).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

## v2indexerclient_responses (algorand-sdk)

Kịch bản gốc (số dòng tính trong khối gherkin):

```
  2| @unit
  3| Feature: Indexer Client v2 Responses
  5|   @unit.indexer
  6|   Scenario Outline: LookupAssetBalances response
  7|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
  8|     When we make any LookupAssetBalances call
  9|     Then expect error string to contain "<err>"
 10|     And the parsed LookupAssetBalances response should be valid on round <roundNum>, and contain an array of len <len> and element number <idx> should have address "<address>" amount <amount> and frozen state "<frozenState>"
 11|     Examples:
 12|       | jsonfiles                  | directory                     | err | roundNum | len | idx | address                                                    | amount  | frozenState |
 13|       | lookupAssetBalances_0.json | v2indexerclient_responsejsons |     | 6222956  | 22  | 1   | B2IID7Y54ROV2H6OXO3IXVSF64CBJ2GLEKCHYE2ZZE63RBMROO5FARL4IQ | 4900000 | false       |
 15|   @unit.indexer
 16|   Scenario Outline: LookupAssetTransactions response
 17|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
 18|     When we make any LookupAssetTransactions call
 19|     Then expect error string to contain "<err>"
 20|     And the parsed LookupAssetTransactions response should be valid on round <roundNum>, and contain an array of len <len> and element number <idx> should have sender "<sender>"
 21|     Examples:
 22|       | jsonfiles                      | directory                     | err | roundNum | len | idx | sender                                                     |
 23|       | lookupAssetTransactions_0.json | v2indexerclient_responsejsons |     | 6222957  | 39  | 0   | ARCC3TMGVD7KXY7GYTE7U5XXUJXFRD2SXLAWRV57XJ6HWHRR37GNGNMPSY |
 25|   @unit.indexer
 26|   Scenario Outline: LookupAccountTransactions response
 27|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
 28|     When we make any LookupAccountTransactions call
 29|     Then expect error string to contain "<err>"
 30|     And the parsed LookupAccountTransactions response should be valid on round <roundNum>, and contain an array of len <len> and element number <idx> should have sender "<sender>"
 31|     Examples:
 32|       | jsonfiles                        | directory                     | err | roundNum | len | idx | sender |
 33|       | lookupAccountTransactions_0.json | v2indexerclient_responsejsons |     | 6222956  | 0   | 0   | N/A    |
 35|   @unit.indexer
 36|   Scenario Outline: LookupBlock response
 37|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
 38|     When we make any LookupBlock call
 39|     Then expect error string to contain "<err>"
 40|     And the parsed LookupBlock response should have previous block hash "<prevHash>"
 41|     Examples:
 42|       | jsonfiles          | directory                     | err | prevHash                                     |
 43|       | lookupBlock_0.json | v2indexerclient_responsejsons |     | jIYt/5YlDB/fzOoLIZXKwCD9e9Y37YXoz3umPCoo7Rw= |
 45|   @unit.indexer
 46|   Scenario Outline: LookupAccountByID response
 47|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
 48|     When we make any LookupAccountByID call
 49|     Then expect error string to contain "<err>"
 50|     And the parsed LookupAccountByID response should have address "<address>"
 51|     Examples:
 52|       | jsonfiles                | directory                     | err | address                                                    |
 53|       | lookupAccountByID_0.json | v2indexerclient_responsejsons |     | BZNKXBBXIVZ7GFAXHNC26ERYUD5TQWWV327IU2N4SKG6WLNFGMMCRQEFZE |
 55|   @unit.indexer
 56|   Scenario Outline: LookupAssetByID response
 57|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
 58|     When we make any LookupAssetByID call
 59|     Then expect error string to contain "<err>"
 60|     And the parsed LookupAssetByID response should have index <index>
 61|     Examples:
 62|       | jsonfiles              | directory                     | err | index  |
 63|       | lookupAssetByID_0.json | v2indexerclient_responsejsons |     | 163650 |
 65|   @unit.indexer
 66|   Scenario Outline: SearchAccounts response
 67|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
 68|     When we make any SearchAccounts call
 69|     Then expect error string to contain "<err>"
 70|     And the parsed SearchAccounts response should be valid on round <roundNum> and the array should be of len <len> and the element at index <index> should have address "<address>"
 71|     Examples:
 72|       | jsonfiles                | directory                     | err | roundNum | len | index | address                                                    |
 73|       | searchForAccounts_0.json | v2indexerclient_responsejsons |     | 6222956  | 1   | 0     | BZNKXBBXIVZ7GFAXHNC26ERYUD5TQWWV327IU2N4SKG6WLNFGMMCRQEFZE |
 75|   @unit.indexer
 76|   Scenario Outline: SearchForTransactions response
 77|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
 78|     When we make any SearchForTransactions call
 79|     Then expect error string to contain "<err>"
 80|     And the parsed SearchForTransactions response should be valid on round <roundNum> and the array should be of len <len> and the element at index <index> should have sender "<sender>"
 81|     Examples:
 82|       | jsonfiles                    | directory                     | err | roundNum | len | index | sender                                                     |
 83|       | searchForTransactions_0.json | v2indexerclient_responsejsons |     | 6222958  | 10  | 0     | I3345FUQQ2GRBHFZQPLYQQX5HJMMRZMABCHRLWV6RCJYC6OO4MOLEUBEGU |
 86|   @unit.indexer.blockheaders
 87|   Scenario Outline: SearchForBlockHeaders response
 88|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
 89|     When we make any SearchForBlockHeaders call
 90|     Then expect error string to contain "<err>"
 91|     And the parsed SearchForBlockHeaders response should have a block array of len <len> and the element at index <index> should have round "<round>"
 92|     Examples:
 93|       | jsonfiles                    | directory                     | err | len | index | round    |
 94|       | searchForBlockHeaders_0.json | v2indexerclient_responsejsons |     | 6   | 1     | 41000001 |
 96|   @unit.indexer
 97|   Scenario Outline: SearchForAssets response
 98|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
 99|     When we make any SearchForAssets call
100|     Then expect error string to contain "<err>"
101|     And the parsed SearchForAssets response should be valid on round <roundNum> and the array should be of len <len> and the element at index <index> should have asset index <assetIndex>
102|     Examples:
103|       | jsonfiles              | directory                     | err | roundNum | len | index | assetIndex |
104|       | searchForAssets_0.json | v2indexerclient_responsejsons |     | 6222956  | 3   | 0     | 5          |
106|   @unit.indexer.rekey
107|   Scenario Outline: SearchForAccounts response, authorizing address
108|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
109|     When we make any SearchAccounts call
110|     And the parsed SearchAccounts response should be valid on round <roundNum> and the array should be of len <len> and the element at index <index> should have authorizing address "<authaddr>"
111|     Examples:
112|       | jsonfiles                | directory                     | err | roundNum | len | index | authaddr                                                   |
113|       | searchForAccounts_1.json | v2indexerclient_responsejsons |     | 6222956  | 1   | 0     | PRIC4GIQTJFD2SZIEQGAYBV2KUJ7YQR3EV3KSOZKLOHPDNRDXXVWMHDAQA |
115|   @unit.indexer.rekey
116|   Scenario Outline: SearchForTransactions response, rekey-to
117|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
118|     When we make any SearchForTransactions call
119|     And the parsed SearchForTransactions response should be valid on round <roundNum> and the array should be of len <len> and the element at index <index> should have rekey-to "<rekeyto>"
120|     Examples:
121|       | jsonfiles                    | directory                     | err | roundNum | len | index | rekeyto                                                    |
122|       | searchForTransactions_1.json | v2indexerclient_responsejsons |     | 6222958  | 10  | 1     | PRIC4GIQTJFD2SZIEQGAYBV2KUJ7YQR3EV3KSOZKLOHPDNRDXXVWMHDAQA |
124|   @unit.indexer.heartbeat
125|   Scenario Outline: SearchForTransactions response, heartbeat
126|     Given mock http responses in "<jsonfiles>" loaded from "<directory>"
127|     When we make any SearchForTransactions call
128|     Then expect error string to contain "<err>"
129|     And the parsed SearchForTransactions response should be valid on round <roundNum> and the array should be of len <len> and the element at index <index> should have hbaddress "<hbaddress>"
130|     Examples:
131|       | jsonfiles                    | directory                     | err | roundNum | len | index | hbaddress                                                  |
132|       | searchForTransactions_2.json | v2indexerclient_responsejsons |     | 100      | 1   | 0     | RI53WA75QRYLN64GMKBALH35SDFPEJDW5QMTYU3H2F36DBVAHPDN3FF4YA |
```

### Ca 43 · `TC-UT-0006`

- **precondition:** The LookupAccountTransactions processing step is available for isolated invocation.
- **input:** JSON content of lookupAccountTransactions_0.json.
- **steps:** Execute the LookupAccountTransactions processing step with the input content.
- **expected:** The returned reported round is 6222956 and the transactions array is empty.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 33 (LookupAccountTransactions: round 6222956, mảng rỗng).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 44 · `TC-UT-0008`

- **precondition:** The LookupBlock processing step is available for isolated invocation.
- **input:** JSON content of lookupBlock_0.json.
- **steps:** Execute the LookupBlock processing step with the input content.
- **expected:** The result exposes the previous block hash exactly equal to "jIYt/5YlDB/fzOoLIZXKwCD9e9Y37YXoz3umPCoo7Rw=".

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 43 (LookupBlock: previous block hash).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 45 · `TC-UT-0014`

- **precondition:** The SearchAccounts module is available for isolated invocation.
- **input:** JSON content of searchForAccounts_1.json.
- **steps:** Invoke SearchAccounts with the input content.
- **expected:** The returned reported round is 6222956. The accounts array contains one element. Element at zero-based index 0 exposes the authorizing address as a string exactly equal to "PRIC4GIQTJFD2SZIEQGAYBV2KUJ7YQR3EV3KSOZKLOHPDNRDXXVWMHDAQA".

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 113 (SearchAccounts, searchForAccounts_1: round, len 1, authorizing address tại index 0).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 46 · `TC-UT-0018`

- **precondition:** The SearchForTransactions module is available for isolated invocation.
- **input:** JSON content of searchForTransactions_1.json.
- **steps:** Invoke SearchForTransactions with the input content.
- **expected:** The returned reported round is 6222958. The transactions array contains 10 elements in input order. Element at zero-based index 1 exposes the rekey-to address as a string exactly equal to "PRIC4GIQTJFD2SZIEQGAYBV2KUJ7YQR3EV3KSOZKLOHPDNRDXXVWMHDAQA".

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 122 (SearchForTransactions, searchForTransactions_1: round, len 10, rekey-to tại index 1).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 47 · `TC-UT-0021`

- **precondition:** The SearchForTransactions processing step is available for isolated invocation.
- **input:** JSON content of searchForTransactions_1.json.
- **steps:** Execute the SearchForTransactions processing step with the input content.
- **expected:** The returned reported round is 6222958. The transactions array contains 10 elements in input order. Element at zero-based index 1 exposes rekey-to address "PRIC4GIQTJFD2SZIEQGAYBV2KUJ7YQR3EV3KSOZKLOHPDNRDXXVWMHDAQA".

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 122, trùng nội dung với TC-UT-0018 (chỉ khác mục detail design).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 48 · `TC-UT-0022`

- **precondition:** The SearchForTransactions processing step is available for isolated invocation.
- **input:** JSON content of searchForTransactions_2.json.
- **steps:** Execute the SearchForTransactions processing step with the input content.
- **expected:** The returned reported round is 100. The transactions array contains one element in input order. Element at zero-based index 0 exposes hbaddress "RI53WA75QRYLN64GMKBALH35SDFPEJDW5QMTYU3H2F36DBVAHPDN3FF4YA".

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 132 (searchForTransactions_2: round 100, len 1, hbaddress tại index 0).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 49 · `TC-UT-0024`

- **precondition:** The SearchForBlockHeaders processing step is available for isolated invocation.
- **input:** JSON content of searchForBlockHeaders_0.json.
- **steps:** Execute the SearchForBlockHeaders processing step with the input content.
- **expected:** The returned block array contains six elements in input order. Element at zero-based index 1 exposes round 41000001.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 94 (SearchForBlockHeaders: len 6, round 41000001 tại index 1).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 50 · `TC-UT-0025`

- **precondition:** The SearchForAssets module is available for isolated invocation.
- **input:** JSON content of searchForAssets_0.json.
- **steps:** Invoke SearchForAssets with the input content.
- **expected:** The returned reported round is 6222956. The assets array contains three elements in input order. Element at zero-based index 0 exposes asset index 5 as an integer.

**AI đề xuất:** `lap_examples` · Khớp Examples dòng 104 (SearchForAssets: round 6222956, len 3, asset index 5 tại index 0).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______
