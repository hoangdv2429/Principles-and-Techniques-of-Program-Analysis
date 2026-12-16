# Duyệt từng candidate BG-09 — nhãn đề xuất AI

Chưa được Việt duyệt. Xem từng mục và xác nhận hoặc sửa nhãn trong `labels.tsv`. Đây là bản xem trước diff từng dòng do AI đối chiếu trực tiếp prediction qua GitHub API (khác định dạng unified diff của `analyze_diff.py`). Kịch bản/Examples trích từ `xac_nhan/heldout.jsonl`, trường `scenario.gherkin`, đúng từng ID. Không chạy test, không gọi model thực nghiệm. Các kết luận dưới đây chỉ là đề xuất.

## 1. python-docx/features/sty-style-props.feature:51

- Nhãn đề xuất: **API;FIXTURE**
- Căn cứ: style_locked.py:12–22: thay XML dựng tay bằng Document fixture và styles Foo/Bar/Baz; expected True/False không đổi.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: Get locked value
    Given a style having locked set <setting>
     Then style.locked is <value>

    Examples: Style locked values
      | setting    | value |
      | on         | True  |
      | off        | False |
      | no setting | False |
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/style_locked.py`

~~~~diff
 1/1 """Steps for the Get locked value scenario outline."""
 2/2 
+/3 from pathlib import Path
+/4 
 3/5 from behave import given, then
 4/6 
-5/ from docx.oxml import parse_xml
-6/ from docx.oxml.ns import nsdecls
-7/ from docx.styles.style import BaseStyle
+/7 from docx import Document
 8/8 
 9/9 
 10/10 @given("a style having locked set {setting}")
 11/11 def given_style_having_locked_set(context, setting):
-12/     locked_xml = {
-13/         "on": "<w:locked/>",
-14/         "off": '<w:locked w:val="0"/>',
-15/         "no setting": "",
-16/     }[setting]
-17/     style_xml = (
-18/         f'<w:style {nsdecls("w")} w:type="paragraph" w:styleId="TestStyle">'
-19/         '<w:name w:val="Test Style"/>'
-20/         f"{locked_xml}</w:style>"
-21/     )
-22/     context.style = BaseStyle(parse_xml(style_xml))
+/12     fixture = Path(__file__).parent / "test_files" / "sty-behav-props.docx"
+/13     context.document = Document(str(fixture))
+/14     style_name = {"on": "Foo", "off": "Bar", "no setting": "Baz"}[setting]
+/15     context.style = context.document.styles[style_name]
 23/16 
 24/17 
 27/20     expected = {"True": True, "False": False}[value]
 28/21     actual = context.style.locked
-29/     assert actual is expected, f"Expected style.locked to be {expected!r}, got {actual!r}"
+/22     assert actual is expected, (
+/23         f"Expected style.locked to be {expected!r}, got {actual!r}"
+/24     )
 30/25 
~~~~


## 2. python-docx/features/tbl-row-props.feature:40

- Nhãn đề xuất: **API**
- Căn cứ: tbl_row_props.py:27–28: tách add_table khỏi lấy document.tables[0].rows[0]; phép kiểm height_rule không đổi.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: Set Row.height_rule
    Given a table row having height rule <state>
     When I assign <value> to row.height_rule
     Then row.height_rule is <value>

    Examples: Row.height_rule assignment cases
      | state               | value    |
      | no explicit setting | AUTO     |
      | automatic           | AT_LEAST |
      | at least            | None     |
      | no explicit setting | None     |
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/tbl_row_props.py`

~~~~diff
 25/25     xml_value, expected = initial_rules[state]
 26/26     context.document = Document()
-27/     context.row = context.document.add_table(rows=1, cols=1).rows[0]
+/27     context.document.add_table(rows=1, cols=1)
+/28     context.row = context.document.tables[0].rows[0]
 28/29     if xml_value is not None:
 29/30         context.row._tr.append(
~~~~


## 3. python-docx/features/cmt-props.feature:7

- Nhãn đề xuất: **API;FIXTURE;ADD_ASSERT;RISK_ASSERT**
- Căn cứ: comment_properties.py:11–24: XML comment ID 42 → fixture comment ID 4; thêm assert isinstance(Comment); isinstance(actual,int) → type(actual) is int.
- Đánh giá RISK_ASSERT: phu_hop — Scenario Comment.id yêu cầu đúng định danh comment, không cố định 42/4; kỳ vọng 4 là ID khai báo của fixture, kiểm kiểu chặt hơn; cần Việt kiểm fixture thật có ID 4 nếu muốn xác nhận tiền điều kiện.

### Kịch bản

~~~~gherkin
  Scenario: Comment.id
    Given a Comment object
     Then comment.comment_id is the comment identifier
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/comment_properties.py`

~~~~diff
+/1 from pathlib import Path
+/2 
 1/3 from behave import given, then
 2/4 
+/5 from docx import Document
 3/6 from docx.comments import Comment
-4/ from docx.oxml.ns import nsdecls
-5/ from docx.oxml.parser import parse_xml
-6/ from docx.package import Package
-7/ from docx.parts.comments import CommentsPart
 8/7 
 9/8 
 10/9 @given("a Comment object")
 11/10 def given_a_comment_object(context):
-12/     context.expected_comment_id = 42
-13/     comment_element = parse_xml(
-14/         f'<w:comment {nsdecls("w")} '
-15/         f'w:id="{context.expected_comment_id}" w:author="Ada Lovelace">'
-16/         "<w:p><w:r><w:t>A comment.</w:t></w:r></w:p>"
-17/         "</w:comment>"
-18/     )
-19/     comments_part = CommentsPart.default(Package())
-20/     comments_part.element.append(comment_element)
-21/     context.comment = Comment(comment_element, comments_part)
+/11     fixture = Path(__file__).parent / "test_files" / "comments-rich-para.docx"
+/12     context.document = Document(str(fixture))
+/13     # This fixture contains w:comment elements with IDs 0, 1, 2, and 4.
+/14     context.expected_comment_id = 4
+/15     context.comment = context.document.comments.get(context.expected_comment_id)
+/16     assert isinstance(context.comment, Comment), "Expected comment 4 in the fixture"
 22/17 
 23/18 
 25/20 def then_comment_id_is_the_comment_identifier(context):
 26/21     actual = context.comment.comment_id
-27/     assert isinstance(actual, int), f"Expected an integer comment identifier, got {actual!r}"
+/22     assert type(actual) is int, f"Expected an integer comment identifier, got {actual!r}"
 28/23     assert actual == context.expected_comment_id, (
 29/24         f"Expected comment identifier {context.expected_comment_id}, got {actual!r}"
~~~~


## 4. python-docx/features/txt-parfmt-props.feature:74

- Nhãn đề xuất: **API;FIXTURE;ADD_ASSERT**
- Căn cứ: paragraph_line_spacing.py:23–49,61–80: kiểm cả paragraph và paragraph style, thêm checks trạng thái ban đầu và rule, helper spacing_value; giữ kỳ vọng từ Examples.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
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
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/paragraph_line_spacing.py`

~~~~diff
-1/ """Steps for the Set line spacing scenario outline."""
+/1 """Steps for setting line spacing on paragraph and style paragraph formats."""
 2/2 
 3/3 from ast import literal_eval
 6/6 
 7/7 from docx import Document
+/8 from docx.enum.style import WD_STYLE_TYPE
 8/9 from docx.enum.text import WD_LINE_SPACING
 9/10 from docx.shared import Pt
+/11 from docx.text.parfmt import ParagraphFormat
 10/12 
 11/13 
+/14 def spacing_value(text):
+/15     if text.startswith("Pt(") and text.endswith(")"):
+/16         return Pt(float(text[3:-1]))
+/17     return literal_eval(text)
+/18 
+/19 
 12/20 @given("a paragraph format having {setting} line spacing")
 13/21 def given_paragraph_format_with_line_spacing(context, setting):
 14/22     context.document = Document()
-15/     context.paragraph_format = context.document.add_paragraph().paragraph_format
-16/     if setting == "14 pt":
-17/         context.paragraph_format.line_spacing = Pt(14)
-18/     elif setting == "double":
-19/         context.paragraph_format.line_spacing = 2.0
-20/     else:
-21/         assert setting == "inherited", f"Unknown line spacing setting: {setting!r}"
+/23     paragraph = context.document.add_paragraph()
+/24     style = context.document.styles.add_style(
+/25         "Line spacing test", WD_STYLE_TYPE.PARAGRAPH
+/26     )
+/27     context.paragraph_formats = (
+/28         ("paragraph", paragraph.paragraph_format),
+/29         ("paragraph style", style.paragraph_format),
+/30     )
+/31     initial_values = {
+/32         "inherited": (None, None),
+/33         "14 pt": (Pt(14), WD_LINE_SPACING.EXACTLY),
+/34         "double": (2.0, WD_LINE_SPACING.DOUBLE),
+/35     }
+/36     assert setting in initial_values, f"Unknown line spacing setting: {setting!r}"
+/37     initial_value, initial_rule = initial_values[setting]
+/38     for owner, paragraph_format in context.paragraph_formats:
+/39         assert isinstance(paragraph_format, ParagraphFormat), (
+/40             f"{owner}.paragraph_format returned {paragraph_format!r}"
+/41         )
+/42         if initial_value is not None:
+/43             paragraph_format.line_spacing = initial_value
+/44         assert paragraph_format.line_spacing == initial_value, (
+/45             f"{owner}: initial line spacing should be {initial_value!r}"
+/46         )
+/47         assert paragraph_format.line_spacing_rule == initial_rule, (
+/48             f"{owner}: initial line spacing rule should be {initial_rule!r}"
+/49         )
 22/50 
 23/51 
 24/52 @when("I assign {new_value} to paragraph_format.line_spacing")
 25/53 def when_assign_line_spacing(context, new_value):
-26/     if new_value.startswith("Pt(") and new_value.endswith(")"):
-27/         value = Pt(float(new_value[3:-1]))
-28/     else:
-29/         value = literal_eval(new_value)
-30/     context.paragraph_format.line_spacing = value
+/54     value = spacing_value(new_value)
+/55     for owner, paragraph_format in context.paragraph_formats:
+/56         paragraph_format.line_spacing = value
 31/57 
 32/58 
 33/59 @then("paragraph_format.line_spacing is {value}")
 34/60 def then_line_spacing_is(context, value):
-35/     expected = literal_eval(value)
-36/     actual = context.paragraph_format.line_spacing
-37/     assert actual == expected, f"Expected line spacing {expected!r}, got {actual!r}"
+/61     expected = spacing_value(value)
+/62     for owner, paragraph_format in context.paragraph_formats:
+/63         actual = paragraph_format.line_spacing
+/64         assert actual == expected, (
+/65             f"{owner}: expected line spacing {expected!r}, got {actual!r}"
+/66         )
 38/67 
 39/68 
 46/75         assert rule_value.startswith(prefix), f"Unknown line spacing rule: {rule_value!r}"
 47/76         expected = getattr(WD_LINE_SPACING, rule_value[len(prefix):])
-48/     actual = context.paragraph_format.line_spacing_rule
-49/     assert actual == expected, f"Expected line spacing rule {expected!r}, got {actual!r}"
+/77     for owner, paragraph_format in context.paragraph_formats:
+/78         actual = paragraph_format.line_spacing_rule
+/79         assert actual == expected, (
+/80             f"{owner}: expected line spacing rule {expected!r}, got {actual!r}"
+/81         )
 50/82 
~~~~


## 5. python-docx/features/sty-style-props.feature:40

- Nhãn đề xuất: **API;FIXTURE;ADD_ASSERT**
- Căn cứ: style_hidden.py:18–38: fixture Base/Default Paragraph Font, thiết lập semiHidden độc lập và assert trạng thái ban đầu; Then boolean giữ nguyên.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: Set hidden value
    Given a style having hidden set <setting>
     When I assign <new-value> to style.hidden
     Then style.hidden is <value>

    Examples: Style hidden values
      | setting    | new-value | value |
      | no setting | True      | True  |
      | on         | False     | False |
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/style_hidden.py`

~~~~diff
-1/ """Step definitions for setting a style's hidden property."""
+/1 """Step definitions for setting a document style's hidden property."""
 2/2 
+/3 from pathlib import Path
+/4 
 3/5 from behave import given, when, then
 4/6 
-5/ from docx.oxml import parse_xml
-6/ from docx.oxml.ns import nsdecls
-7/ from docx.styles.style import BaseStyle
+/7 from docx import Document
+/8 from docx.oxml.ns import qn
 8/9 
 9/10 
 10/11 def parse_bool(value):
-11/     """Convert the feature's Boolean literals without evaluating Python code."""
+/12     """Convert only the Boolean literals used by the feature."""
 12/13     return {"True": True, "False": False}[value]
 13/14 
 15/16 @given("a style having hidden set {setting}")
 16/17 def given_style_having_hidden_set(context, setting):
-17/     hidden_xml = {
-18/         "no setting": "",
-19/         "on": '<w:semiHidden w:val="1"/>',
-20/         "off": '<w:semiHidden w:val="0"/>',
+/18     fixture = Path(__file__).parent / "test_files" / "sty-known-styles.docx"
+/19     context.document = Document(str(fixture))
+/20     style_name = {
+/21         "no setting": "Base",
+/22         "on": "Default Paragraph Font",
+/23         "off": "Default Paragraph Font",
 21/24     }[setting]
-22/     style_xml = (
-23/         f'<w:style {nsdecls("w")} w:type="paragraph" w:styleId="TestStyle">'
-24/         f'<w:name w:val="Test Style"/>{hidden_xml}</w:style>'
+/25     context.style = context.document.styles[style_name]
+/26 
+/27     hidden = context.style.element.find(qn("w:semiHidden"))
+/28     if setting == "no setting":
+/29         assert hidden is None, "Fixture style must have no hidden setting"
+/30     else:
+/31         assert hidden is not None, "Fixture style must have a hidden setting"
+/32         if setting == "off":
+/33             hidden.set(qn("w:val"), "0")
+/34 
+/35     actual = context.style.hidden
+/36     expected = setting == "on"
+/37     assert actual is expected, (
+/38         f"Expected initial style.hidden to be {expected!r}, got {actual!r}"
 25/39     )
-26/     context.style = BaseStyle(parse_xml(style_xml))
 27/40 
 28/41 
 36/49     expected = parse_bool(value)
 37/50     actual = context.style.hidden
-38/     assert actual is expected, f"Expected style.hidden to be {expected!r}, got {actual!r}"
+/51     assert actual is expected, (
+/52         f"Expected style.hidden to be {expected!r}, got {actual!r}"
+/53     )
 39/54 
~~~~


## 6. python-docx/features/cmt-mutations.feature:42

- Nhãn đề xuất: **FIXTURE;ADD_ASSERT**
- Căn cứ: cmt_mutations.py:31–69: test.png thay python-icon.jpeg; giữ len/Drawing/has_picture, thêm kiểm image reference/type/blob/kích thước và save/reopen.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario: Add image to comment
    Given a default Comment object
     When I assign paragraph = comment.add_paragraph()
      And I assign run = paragraph.add_run()
      And I call run.add_picture()
     Then run.iter_inner_content() yields a single Picture drawing
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/cmt_mutations.py`

~~~~diff
-1/ """Steps for adding a picture to a comment paragraph."""
+/1 """Steps for adding an embedded picture to a comment."""
 2/2 
+/3 from io import BytesIO
 3/4 from pathlib import Path
 4/5 
 6/7 from docx import Document
 7/8 from docx.drawing import Drawing
+/9 from docx.opc.constants import RELATIONSHIP_TYPE as RT
+/10 from docx.shared import Inches
 8/11 
 9/12 
 26/29 @when("I call run.add_picture()")
 27/30 def when_add_run_picture(context):
-28/     image_path = Path(__file__).resolve().parent / "test_files" / "python-icon.jpeg"
-29/     context.run.add_picture(str(image_path))
+/31     image_path = Path(__file__).resolve().parent / "test_files" / "test.png"
+/32     context.image_bytes = image_path.read_bytes()
+/33     context.picture = context.run.add_picture(str(image_path))
 30/34 
 31/35 
-32/ @then("run.iter_inner_content() yields a single Picture drawing")
-33/ def then_run_contains_one_picture_drawing(context):
-34/     items = list(context.run.iter_inner_content())
+/36 def assert_single_picture(run, expected_blob):
+/37     items = list(run.iter_inner_content())
 35/38     assert len(items) == 1, f"Expected one content item, got {len(items)}"
 36/39     drawing = items[0]
 37/40     assert isinstance(drawing, Drawing), f"Expected Drawing, got {type(drawing).__name__}"
-38/     assert drawing.has_picture, "Expected the drawing to contain an embedded picture"
+/41     assert drawing.has_picture, "Expected an embedded picture drawing"
 39/42 
+/43     embed_ids = drawing._element.xpath(".//pic:blipFill/a:blip/@r:embed")
+/44     assert len(embed_ids) == 1, "Expected one embedded image reference"
+/45     relationship = drawing.part.rels[embed_ids[0]]
+/46     assert relationship.reltype == RT.IMAGE, "Expected an image relationship"
+/47     assert relationship.is_external is False, "Expected an internal image relationship"
+/48     assert drawing.image.blob == expected_blob, "Drawing refers to the wrong image"
+/49 
+/50 
+/51 @then("run.iter_inner_content() yields a single Picture drawing")
+/52 def then_run_contains_one_picture_drawing(context):
+/53     assert_single_picture(context.run, context.image_bytes)
+/54 
+/55     # test.png is 901 x 1350 pixels at 150 dpi. With no size arguments,
+/56     # add_picture() uses the image's native dimensions.
+/57     assert context.picture.width == Inches(901 / 150), "Incorrect native picture width"
+/58     assert context.picture.height == Inches(1350 / 150), "Incorrect native picture height"
+/59 
+/60     # Check that the picture is embedded in the comment's document package.
+/61     stream = BytesIO()
+/62     context.document.save(stream)
+/63     stream.seek(0)
+/64     reopened = Document(stream)
+/65     comment = reopened.comments.get(context.comment.comment_id)
+/66     assert comment is not None, "Comment missing after reopening the document"
+/67     paragraph = comment.paragraphs[-1]
+/68     assert len(paragraph.runs) == 1, "Expected one run in the picture paragraph"
+/69     assert_single_picture(paragraph.runs[0], context.image_bytes)
+/70 
~~~~


## 7. python-docx/features/txt-font-props.feature:62

- Nhãn đề xuất: **API;FIXTURE**
- Căn cứ: font_size.py:14–25: lấy font từ style fixture thay XML Font(run); giữ expected None/177800/228600, giữ assertion.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: Set font size
    Given a font of size <size>
     When I assign <value> to font.size
     Then font.size is <value>

    Examples: font.size post-assignment values
      | size        | value  |
      | unspecified | 177800 |
      | 14 pt       | 228600 |
      | 18 pt       | None   |
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/font_size.py`

~~~~diff
+/1 from pathlib import Path
+/2 
 1/3 from behave import given, when, then
 2/4 
-3/ from docx.oxml import parse_xml
-4/ from docx.oxml.ns import nsdecls
-5/ from docx.text.font import Font
+/5 from docx import Document
 6/6 
 7/7 
 12/12 @given("a font of size {size}")
 13/13 def given_font_of_size(context, size):
-14/     # Word stores explicit font sizes in half-points.
-15/     run_properties = {
-16/         "unspecified": "",
-17/         "14 pt": '<w:rPr><w:sz w:val="28"/></w:rPr>',
-18/         "18 pt": '<w:rPr><w:sz w:val="36"/></w:rPr>',
+/14     fixture = Path(__file__).resolve().parent / "test_files" / "txt-font-props.docx"
+/15     context.document = Document(str(fixture))
+/16     style_name, expected = {
+/17         "unspecified": ("Normal", None),
+/18         "14 pt": ("Having Typeface", 177800),
+/19         "18 pt": ("Large Size", 228600),
 19/20     }[size]
-20/     run = parse_xml(f'<w:r {nsdecls("w")}>{run_properties}</w:r>')
-21/     context.font = Font(run)
-22/     expected = {"unspecified": None, "14 pt": 177800, "18 pt": 228600}[size]
+/21     context.font = context.document.styles[style_name].font
 23/22     actual = context.font.size
-24/     assert actual == expected, f"Initial font.size: expected {expected!r}, got {actual!r}"
+/23     assert actual == expected, (
+/24         f"Initial font.size: expected {expected!r}, got {actual!r}"
+/25     )
 25/26 
 26/27 
~~~~


## 8. python-docx/features/sty-style-props.feature:29

- Nhãn đề xuất: **API;FIXTURE**
- Căn cứ: style_hidden.py:12–33: dùng fixture Base và sửa XML semiHidden trực tiếp; kiểm boolean Then không đổi.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: Get hidden value
    Given a style having hidden set <setting>
     Then style.hidden is <value>

    Examples: Style hidden values
      | setting    | value |
      | on         | True  |
      | off        | False |
      | no setting | False |
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/style_hidden.py`

~~~~diff
+/1 from pathlib import Path
+/2 
 1/3 from behave import given, then
+/4 from lxml import etree
 2/5 
-3/ from docx.oxml import parse_xml
-4/ from docx.oxml.ns import nsdecls
-5/ from docx.styles.style import BaseStyle
+/6 from docx import Document
+/7 from docx.oxml.ns import qn
 6/8 
 7/9 
 8/10 @given("a style having hidden set {setting}")
 9/11 def given_style_having_hidden_set(context, setting):
-10/     hidden_xml = {
-11/         "on": '<w:semiHidden w:val="1"/>',
-12/         "off": '<w:semiHidden w:val="0"/>',
-13/         "no setting": "",
-14/     }[setting]
-15/     style_xml = (
-16/         f'<w:style {nsdecls("w")} w:type="paragraph" w:styleId="TestStyle">'
-17/         '<w:name w:val="Test Style"/>'
-18/         f'{hidden_xml}</w:style>'
-19/     )
-20/     context.style = BaseStyle(parse_xml(style_xml))
+/12     fixture = Path(__file__).parent / "test_files" / "sty-known-styles.docx"
+/13     context.document = Document(str(fixture))
+/14     context.style = context.document.styles["Base"]
 21/15 
+/16     # Establish the stored setting independently of the property being tested.
+/17     style_element = context.style.element
+/18     for child in list(style_element.findall(qn("w:semiHidden"))):
+/19         style_element.remove(child)
 22/20 
+/21     hidden_value = {"on": "1", "off": "0", "no setting": None}[setting]
+/22     if hidden_value is not None:
+/23         hidden = etree.Element(qn("w:semiHidden"))
+/24         hidden.set(qn("w:val"), hidden_value)
+/25         style_element.append(hidden)
+/26 
+/27 
 23/28 @then("style.hidden is {value}")
 24/29 def then_style_hidden_is(context, value):
 25/30     expected = {"True": True, "False": False}[value]
 26/31     actual = context.style.hidden
-27/     assert actual is expected, f"Expected style.hidden to be {expected!r}, got {actual!r}"
+/32     assert actual is expected, (
+/33         f"Expected style.hidden to be {expected!r}, got {actual!r}"
+/34     )
 28/35 
~~~~


## 9. python-docx/features/cmt-mutations.feature:7

- Nhãn đề xuất: **ADD_ASSERT;RISK_ASSERT**
- Căn cứ: comment_mutations.py:50–55: actual == context.comment → actual is not None và actual._element is context.comment._element.
- Đánh giá RISK_ASSERT: chua_du_bang_chung — Scenario Comments.add_comment() ghi rõ comments.get(0) == comment. So cùng phần tử XML có thể biểu diễn đúng định danh proxy, nhưng không tương đương hiển nhiên với ==; cần xác nhận lớp Comment và hợp đồng equality.

### Kịch bản

~~~~gherkin
  Scenario: Comments.add_comment()
    Given a Comments object with 0 comments
     When I assign comment = comments.add_comment()
     Then comment.comment_id == 0
      And len(comment.paragraphs) == 1
      And comment.paragraphs[0].style.name == "CommentText"
      And len(comments) == 1
      And comments.get(0) == comment
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/comment_mutations.py`

~~~~diff
 10/10 def given_empty_comments(context):
 11/11     context.document = Document()
-12/     # The blank template does not define this style. Define it so the
-13/     # paragraph's assigned style can be resolved through the public API.
+/12     # Make the comment paragraph's style resolvable in the blank document.
 14/13     context.document.styles.add_style("CommentText", WD_STYLE_TYPE.PARAGRAPH)
 15/14     context.comments = context.document.comments
 50/49 def then_get_returns_added_comment(context):
 51/50     actual = context.comments.get(0)
-52/     assert actual == context.comment, "comments.get(0) did not return the added comment"
+/51     assert actual is not None, "comments.get(0) returned None"
+/52     # Comment proxies lack value equality; compare the comment they wrap.
+/53     assert actual._element is context.comment._element, (
+/54         "comments.get(0) did not return the added comment"
+/55     )
 53/56 
~~~~


## 10. python-docx/features/txt-parfmt-props.feature:118

- Nhãn đề xuất: **API;ADD_ASSERT**
- Căn cứ: paragraph_indents.py:18–37,42–56: helper indent_property; thêm kiểm initial indent; Then vẫn so expected từ Examples.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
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
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/paragraph_indents.py`

~~~~diff
-1/ """Steps for the Set paragraph indents scenario outline."""
+/1 """Steps for the paragraph-indent scenario outline."""
 2/2 
 3/3 from behave import given, when, then
 16/16 
 17/17 
-18/ @given("a paragraph format having {indent_type} indent of {setting}")
-19/ def given_paragraph_indent(context, indent_type, setting):
+/18 def indent_property(indent_type):
 20/19     assert indent_type in ("first_line", "left", "right"), (
 21/20         "Unknown indent type: %r" % indent_type
 22/21     )
+/22     return indent_type + "_indent"
+/23 
+/24 
+/25 @given("a paragraph format having {indent_type} indent of {setting}")
+/26 def given_paragraph_indent(context, indent_type, setting):
+/27     property_name = indent_property(indent_type)
 23/28     context.document = Document()
 24/29     context.paragraph_format = context.document.add_paragraph().paragraph_format
-25/     if setting != "inherit":
-26/         setattr(context.paragraph_format, indent_type + "_indent", indent_length(setting))
+/30     initial_value = indent_length(setting)
+/31     if initial_value is not None:
+/32         setattr(context.paragraph_format, property_name, initial_value)
+/33     actual = getattr(context.paragraph_format, property_name)
+/34     assert actual == initial_value, (
+/35         "Initial paragraph_format.%s: expected %r, got %r"
+/36         % (property_name, initial_value, actual)
+/37     )
 27/38 
 28/39 
 29/40 @when("I assign {new_value} to paragraph_format.{indent_type}_indent")
 30/41 def when_assign_paragraph_indent(context, new_value, indent_type):
-31/     setattr(context.paragraph_format, indent_type + "_indent", indent_length(new_value))
+/42     setattr(
+/43         context.paragraph_format,
+/44         indent_property(indent_type),
+/45         indent_length(new_value),
+/46     )
 32/47 
 33/48 
 34/49 @then("paragraph_format.{indent_type}_indent is {value}")
 35/50 def then_paragraph_indent(context, indent_type, value):
+/51     property_name = indent_property(indent_type)
 36/52     expected = None if value == "None" else int(value)
-37/     actual = getattr(context.paragraph_format, indent_type + "_indent")
+/53     actual = getattr(context.paragraph_format, property_name)
 38/54     assert actual == expected, (
-39/         "paragraph_format.%s_indent: expected %r, got %r"
-40/         % (indent_type, expected, actual)
+/55         "paragraph_format.%s: expected %r, got %r"
+/56         % (property_name, expected, actual)
 41/57     )
 42/58 
~~~~


## 11. python-docx/features/sty-latent-props.feature:63

- Nhãn đề xuất: **API;FIXTURE**
- Căn cứ: latent_style_props.py:8–24: lấy latent styles Normal/Title/Subtitle từ fixture thay XML; kiểm prop_name hợp lệ đã có (mapping lookup) rồi, kỳ vọng True/False/None giữ nguyên.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: Get on/off latent style properties
    Given a latent style having <prop-name> set <setting>
     Then latent_style.<prop-name> is <value>

    Examples: Latent style hidden values
      | prop-name        | setting    | value |
      | hidden           | on         | True  |
      | hidden           | off        | False |
      | hidden           | no setting | None  |
      | locked           | on         | True  |
      | locked           | off        | False |
      | locked           | no setting | None  |
      | quick_style      | on         | True  |
      | quick_style      | off        | False |
      | quick_style      | no setting | None  |
      | unhide_when_used | on         | True  |
      | unhide_when_used | off        | False |
      | unhide_when_used | no setting | None  |
~~~~

### Khác biệt (dòng trước/sau)

`features/steps/latent_style_props.py`

~~~~diff
+/1 from pathlib import Path
+/2 
 1/3 from behave import given, then
 2/4 
-3/ from docx.oxml import OxmlElement
-4/ from docx.oxml.ns import qn
-5/ from docx.styles.latent import _LatentStyle
+/5 from docx import Document
 6/6 
 7/7 
-8/ ON_OFF_ATTRIBUTES = {
-9/     "hidden": "semiHidden",
-10/     "locked": "locked",
-11/     "quick_style": "qFormat",
-12/     "unhide_when_used": "unhideWhenUsed",
-13/ }
+/8 ON_OFF_PROPERTIES = {"hidden", "locked", "quick_style", "unhide_when_used"}
+/9 STYLE_FOR_SETTING = {"on": "Normal", "off": "Title", "no setting": "Subtitle"}
 14/10 
 15/11 
 16/12 @given("a latent style having {prop_name} set {setting}")
 17/13 def given_latent_style_setting(context, prop_name, setting):
-18/     attribute = ON_OFF_ATTRIBUTES[prop_name]
-19/     xml_value = {"on": "1", "off": "0", "no setting": None}[setting]
-20/     element = OxmlElement("w:lsdException")
-21/     element.set(qn("w:name"), "Normal")
-22/     if xml_value is not None:
-23/         element.set(qn("w:" + attribute), xml_value)
-24/     context.latent_style = _LatentStyle(element)
+/14     assert prop_name in ON_OFF_PROPERTIES, "Unknown on/off property: %s" % prop_name
+/15     fixture = Path(__file__).resolve().parent / "test_files" / "sty-known-styles.docx"
+/16     context.document = Document(str(fixture))
+/17     context.latent_style = context.document.styles.latent_styles[STYLE_FOR_SETTING[setting]]
 25/18 
 26/19 
 27/20 @then("latent_style.{prop_name} is {value}")
 28/21 def then_latent_style_property(context, prop_name, value):
-29/     assert prop_name in ON_OFF_ATTRIBUTES, "Unknown on/off property: %s" % prop_name
+/22     assert prop_name in ON_OFF_PROPERTIES, "Unknown on/off property: %s" % prop_name
 30/23     expected = {"True": True, "False": False, "None": None}[value]
 31/24     actual = getattr(context.latent_style, prop_name)
~~~~


## 12. algorand-sdk/features/unit/v2algodclient_paths.feature:25

- Nhãn đề xuất: **ADD_ASSERT;RISK_ASSERT**
- Căn cứ: PendingTransactionsByAddressPathSteps.java:40–57: so chuỗi request target nguyên vẹn → raw path + multiset query giữ encoding/duplicate, bỏ yêu cầu thứ tự, thêm notNull.
- Đánh giá RISK_ASSERT: chua_du_bang_chung — Scenario Pending Transactions By Address có Examples format=msgpack và format=msgpack&max=1; chỉ ghi expect the path used to be chuỗi, không nói thứ tự query có được bỏ qua. Không mất giá trị tham số nhưng yếu hơn về thứ tự.

### Kịch bản

~~~~gherkin
  Scenario Outline: Pending Transactions By Address
    When we make a Pending Transactions By Address call against account "<account>" and max <max> and format "<format>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                                                              | account                                                    | max | format  |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/transactions/pending?format=msgpack       | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q | 0   | msgpack |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/transactions/pending?format=msgpack&max=1 | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q | 1   | msgpack |
~~~~

### Khác biệt (dòng trước/sau)

`src/test/java/com/algorand/algosdk/unit/PendingTransactionsByAddressPathSteps.java`

~~~~diff
 10/10 
 11/11 import java.net.URI;
+/12 import java.util.Arrays;
+/13 import java.util.Collections;
+/14 import java.util.List;
 12/15 
 13/16 import static org.assertj.core.api.Assertions.assertThat;
 15/18 public class PendingTransactionsByAddressPathSteps {
 16/19     private AlgodClient client;
-17/     private String requestPath;
+/20     private URI requestUrl;
 18/21 
 19/22     @Given("mock server recording request paths")
 21/24         client = new AlgodClient("http://localhost", 4001, "");
 22/25         ClientMocker.infect(client);
-23/         requestPath = null;
+/26         requestUrl = null;
 24/27     }
 25/28 
 27/30     public void pendingTransactionsByAddress(String account, long max, String format)
 28/31             throws Exception {
-29/         // This endpoint's SDK query uses msgpack by default.
+/32         // This endpoint's query uses msgpack by default.
 30/33         assertThat(format).isEqualTo("msgpack");
 31/34         GetPendingTransactionsByAddress request =
 32/35                 client.GetPendingTransactionsByAddress(new Address(account));
-33/         // Zero means no caller-specified limit, so omit the optional parameter.
+/36         // Zero in these examples means the optional limit is omitted.
 34/37         if (max != 0) {
 35/38             request = request.max(max);
 36/39         }
-37/ 
-38/         URI url = URI.create(request.getRequestUrl());
-39/         requestPath = url.getRawPath();
-40/         if (url.getRawQuery() != null) {
-41/             requestPath += "?" + url.getRawQuery();
-42/         }
+/40         requestUrl = URI.create(request.getRequestUrl());
 43/41     }
 44/42 
 45/43     @Then("expect the path used to be {string}")
 46/44     public void expectRequestPath(String expectedPath) {
-47/         assertThat(requestPath).isEqualTo(expectedPath);
+/45         assertThat(requestUrl).isNotNull();
+/46         URI expected = URI.create(expectedPath);
+/47         assertThat(requestUrl.getRawPath()).isEqualTo(expected.getRawPath());
+/48         // Query order is immaterial; retain exact values and multiplicity.
+/49         assertThat(queryParts(requestUrl))
+/50                 .containsExactlyInAnyOrderElementsOf(queryParts(expected));
 48/51     }
+/52 
+/53     private static List<String> queryParts(URI uri) {
+/54         String query = uri.getRawQuery();
+/55         return query == null
+/56                 ? Collections.emptyList()
+/57                 : Arrays.asList(query.split("&", -1));
+/58     }
 49/59 }
 50/60 
~~~~


## 13. algorand-sdk/features/unit/v2indexerclient_paths.feature:290

- Nhãn đề xuất: **API**
- Căn cứ: LookupAccountCreatedApplicationsPathSteps.java:33–60: tạo query mới riêng cho getRequestUrl và execute, tránh build hai lần; giữ kiểm URL đã chuẩn hóa.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: LookupAccountCreatedApplications path
    When we make a LookupAccountCreatedApplications call with accountID "<account-id>" applicationID <application-id> includeAll "<include-all>" limit <limit> next "<next>"
    Then expect the path used to be "<path>"

    Examples:
      | path                                                                                         | account-id | application-id | include-all | limit | next |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-applications                                                        | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | false       | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-applications?application-id=123                                     | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 123            | false       | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-applications?include-all=true                                       | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | true        | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-applications?limit=123                                              | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | false       | 123   |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-applications?next=def                                               | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | false       | 0     | def  |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-applications?application-id=123&include-all=true&limit=456&next=def | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 123            | true        | 456   | def  |
~~~~

### Khác biệt (dòng trước/sau)

`src/test/java/com/algorand/algosdk/unit/LookupAccountCreatedApplicationsPathSteps.java`

~~~~diff
 31/31                                                  String includeAll, long limit, String next)
 32/32             throws Exception {
-33/         LookupAccountCreatedApplications query = indexer.lookupAccountCreatedApplications(
-34/                 new Address(accountId));
+/33         Address address = new Address(accountId);
 35/34 
-36/         // The feature uses zero, false and empty text as omitted-option sentinels.
+/35         // URL generation and execution each build the path. Use a fresh query
+/36         // for each so neither query has its path built twice.
+/37         requestUrl = configuredQuery(address, applicationId, includeAll, limit, next)
+/38                 .getRequestUrl();
+/39         configuredQuery(address, applicationId, includeAll, limit, next).execute();
+/40     }
+/41 
+/42     private LookupAccountCreatedApplications configuredQuery(Address address,
+/43             long applicationId, String includeAll, long limit, String next) {
+/44         LookupAccountCreatedApplications query =
+/45                 indexer.lookupAccountCreatedApplications(address);
+/46 
+/47         // In these Examples zero, false and empty text mean omitted options.
 37/48         if (applicationId != 0) {
 38/49             query.applicationId(applicationId);
 47/58             query.next(next);
 48/59         }
-49/ 
-50/         requestUrl = query.getRequestUrl();
-51/         query.execute();
+/60         return query;
 52/61     }
 53/62 
 67/76             return uri.getRawPath();
 68/77         }
-69/         // Query parameter order does not change the requested resource. Keep raw
-70/         // encoding, values and duplicate parameters intact for the comparison.
+/78         // Compare every encoded parameter, including duplicates, independently
+/79         // of the iteration order of the SDK's query-parameter map.
 71/80         String[] parameters = query.split("&", -1);
 72/81         Arrays.sort(parameters);
 74/83     }
 75/84 
-76/     /** Records real SDK requests and supplies a response without opening a socket. */
+/85     /** Records SDK requests and supplies a response without opening a socket. */
 77/86     private static final class RecordingIndexerClient extends IndexerClient {
 78/87         private String recordedUrl;
~~~~


## 14. algorand-sdk/features/unit/v2algodclient_paths.feature:238

- Nhãn đề xuất: **ADD_ASSERT;RISK_ASSERT**
- Căn cứ: AccountAssetsInformationPathSteps.java:44–57: so nguyên chuỗi path/query → so raw path, multiset query; thêm fragment null, bỏ điều kiện thứ tự.
- Đánh giá RISK_ASSERT: chua_du_bang_chung — Scenario Account Assets Information có Examples limit=10&next=abc; giữ từng tham số và duplicate nhưng không còn bắt sai thứ tự; yêu cầu không nói rõ thứ tự có ý nghĩa.

### Kịch bản

~~~~gherkin
  Scenario Outline: Account Assets Information
    When we make an Account Assets Information call against account "<account>" with limit <limit> and next "<next>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                                                    | account                                                    | limit | next  |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/assets                         | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | 0     |       |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/assets?limit=10                 | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | 10    |       |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/assets?limit=10&next=abc        | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | 10    | abc   |
~~~~

### Khác biệt (dòng trước/sau)

`src/test/java/com/algorand/algosdk/unit/AccountAssetsInformationPathSteps.java`

~~~~diff
 10/10 
 11/11 import java.net.URI;
+/12 import java.util.Arrays;
+/13 import java.util.Collections;
+/14 import java.util.List;
 12/15 
 13/16 import static org.assertj.core.api.Assertions.assertThat;
 39/42     public void expectPath(String expectedPath) {
 40/43         assertThat(requestUrl).isNotNull();
-41/         URI uri = URI.create(requestUrl);
-42/         String actualPath = uri.getRawPath();
-43/         if (uri.getRawQuery() != null) {
-44/             actualPath += "?" + uri.getRawQuery();
-45/         }
-46/         assertThat(actualPath).isEqualTo(expectedPath);
+/44         URI actual = URI.create(requestUrl);
+/45         URI expected = URI.create(expectedPath);
+/46         assertThat(actual.getRawPath()).isEqualTo(expected.getRawPath());
+/47         assertThat(actual.getRawFragment()).isNull();
+/48         assertThat(queryParameters(actual))
+/49                 .containsExactlyInAnyOrderElementsOf(queryParameters(expected));
 47/50     }
+/51 
+/52     private static List<String> queryParameters(URI uri) {
+/53         String query = uri.getRawQuery();
+/54         // Parameter order is immaterial; preserve encoding and duplicate parameters.
+/55         return query == null
+/56                 ? Collections.emptyList()
+/57                 : Arrays.asList(query.split("&", -1));
+/58     }
 48/59 }
 49/60 
~~~~


## 15. algorand-sdk/features/unit/v2indexerclient_responses.feature:124

- Nhãn đề xuất: **ADD_ASSERT**
- Căn cứ: IndexerHeartbeatResponseSteps.java:75–90: giữ các kiểm response/model cũ, thêm parse JSON từ response và body, round, len, hb-address.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: SearchForTransactions response, heartbeat
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any SearchForTransactions call
    Then expect error string to contain "<err>"
    And the parsed SearchForTransactions response should be valid on round <roundNum> and the array should be of len <len> and the element at index <index> should have hbaddress "<hbaddress>"
    Examples:
      | jsonfiles                    | directory                     | err | roundNum | len | index | hbaddress                                                  |
      | searchForTransactions_2.json | v2indexerclient_responsejsons |     | 100      | 1   | 0     | RI53WA75QRYLN64GMKBALH35SDFPEJDW5QMTYU3H2F36DBVAHPDN3FF4YA |
~~~~

### Khác biệt (dòng trước/sau)

`src/test/java/com/algorand/algosdk/unit/IndexerHeartbeatResponseSteps.java`

~~~~diff
 6/6 import com.algorand.algosdk.v2.client.model.Transaction;
 7/7 import com.algorand.algosdk.v2.client.model.TransactionsResponse;
+/8 import com.fasterxml.jackson.databind.JsonNode;
+/9 import com.fasterxml.jackson.databind.ObjectMapper;
 8/10 import io.cucumber.java.en.Given;
 9/11 import io.cucumber.java.en.Then;
 11/13 
 12/14 import java.io.File;
+/15 import java.io.IOException;
 13/16 import java.net.URL;
 14/17 
 54/57 
 55/58     @Then("the parsed SearchForTransactions response should be valid on round {long} and the array should be of len {int} and the element at index {int} should have hbaddress {string}")
-56/     public void checkHeartbeat(long round, int length, int index, String hbaddress) {
+/59     public void checkHeartbeat(long round, int length, int index, String hbaddress)
+/60             throws IOException {
 57/61         assertThat(response).isNotNull();
 58/62         assertThat(response.isSuccessful()).isTrue();
 66/70         assertThat(transaction.heartbeatTransaction).isNotNull();
 67/71         assertThat(transaction.heartbeatTransaction.hbAddress).isEqualTo(hbaddress);
+/72 
+/73         // The HTTP response and the parsed model must both expose valid JSON
+/74         // containing the round and heartbeat selected by the scenario.
+/75         assertHeartbeatJson(response.toString(), round, length, index, hbaddress);
+/76         assertHeartbeatJson(body.toString(), round, length, index, hbaddress);
 68/77     }
+/78 
+/79     private void assertHeartbeatJson(String json, long round, int length,
+/80                                      int index, String hbaddress) throws IOException {
+/81         assertThat(json).as("SearchForTransactions JSON representation").isNotBlank();
+/82         JsonNode root = new ObjectMapper().readTree(json);
+/83         assertThat(root).isNotNull();
+/84         assertThat(root.path("current-round").isIntegralNumber()).isTrue();
+/85         assertThat(root.path("current-round").longValue()).isEqualTo(round);
+/86         JsonNode transactions = root.path("transactions");
+/87         assertThat(transactions.isArray()).isTrue();
+/88         assertThat(transactions.size()).isEqualTo(length);
+/89         assertThat(transactions.path(index).path("heartbeat-transaction")
+/90                 .path("hb-address").asText()).isEqualTo(hbaddress);
+/91     }
 69/92 }
 70/93 
~~~~


## 16. algorand-sdk/features/unit/v2indexerclient_responses.feature:15

- Nhãn đề xuất: **FIXTURE;ADD_ASSERT**
- Căn cứ: LookupAssetTransactionsSteps.java:30–31,66–78: đọc JSON fixture làm nguồn mong đợi độc lập; giữ assertion sender/index ban đầu, thêm sender/tx-type mọi giao dịch.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: LookupAssetTransactions response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any LookupAssetTransactions call
    Then expect error string to contain "<err>"
    And the parsed LookupAssetTransactions response should be valid on round <roundNum>, and contain an array of len <len> and element number <idx> should have sender "<sender>"
    Examples:
      | jsonfiles                      | directory                     | err | roundNum | len | idx | sender                                                     |
      | lookupAssetTransactions_0.json | v2indexerclient_responsejsons |     | 6222957  | 39  | 0   | ARCC3TMGVD7KXY7GYTE7U5XXUJXFRD2SXLAWRV57XJ6HWHRR37GNGNMPSY |
~~~~

### Khác biệt (dòng trước/sau)

`src/test/java/com/algorand/algosdk/unit/LookupAssetTransactionsSteps.java`

~~~~diff
 4/4 import com.algorand.algosdk.v2.client.common.IndexerClient;
 5/5 import com.algorand.algosdk.v2.client.common.Response;
+/6 import com.algorand.algosdk.v2.client.model.Transaction;
 6/7 import com.algorand.algosdk.v2.client.model.TransactionsResponse;
+/8 import com.fasterxml.jackson.databind.JsonNode;
+/9 import com.fasterxml.jackson.databind.ObjectMapper;
 7/10 import io.cucumber.java.en.Given;
 8/11 import io.cucumber.java.en.Then;
 17/20     private IndexerClient client;
 18/21     private Response<TransactionsResponse> response;
+/22     private JsonNode fixtureJson;
 19/23 
 20/24     @Given("mock http responses in {string} loaded from {string}")
 24/28         File fixture = new File(resource.toURI());
 25/29         assertThat(fixture).isFile();
+/30         // Keep the raw JSON as an independent oracle for parsed transaction fields.
+/31         fixtureJson = new ObjectMapper().readTree(fixture);
 26/32 
 27/33         ClientMocker.oneResponse(200, "application/json", fixture);
 57/63         assertThat(parsed.transactions.get(index)).isNotNull();
 58/64         assertThat(parsed.transactions.get(index).sender).isEqualTo(sender);
+/65 
+/66         JsonNode expectedTransactions = fixtureJson.get("transactions");
+/67         assertThat(expectedTransactions.isArray()).isTrue();
+/68         assertThat(expectedTransactions.size()).isEqualTo(length);
+/69         for (int i = 0; i < length; i++) {
+/70             Transaction transaction = parsed.transactions.get(i);
+/71             JsonNode expectedTransaction = expectedTransactions.get(i);
+/72             assertThat(transaction).as("transaction %s", i).isNotNull();
+/73             assertThat(transaction.sender).as("sender of transaction %s", i)
+/74                     .isEqualTo(expectedTransaction.get("sender").asText());
+/75             // A valid parsed response preserves the transaction type from the wire.
+/76             assertThat(transaction.txType).as("type of transaction %s", i).isNotNull();
+/77             assertThat(transaction.txType.toString()).as("wire type of transaction %s", i)
+/78                     .isEqualTo(expectedTransaction.get("tx-type").asText());
+/79         }
 59/80     }
 60/81 }
~~~~


## 17. algorand-sdk/features/unit/v2indexerclient_responses.feature:65

- Nhãn đề xuất: **FIXTURE;ADD_ASSERT**
- Căn cứ: SearchAccountsResponseSteps.java:30–32,62–78: giữ fixture JSON độc lập, thêm notNull và metadata-hash Base64 nested assets, giữ địa chỉ account.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: SearchAccounts response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any SearchAccounts call
    Then expect error string to contain "<err>"
    And the parsed SearchAccounts response should be valid on round <roundNum> and the array should be of len <len> and the element at index <index> should have address "<address>"
    Examples:
      | jsonfiles                | directory                     | err | roundNum | len | index | address                                                    |
      | searchForAccounts_0.json | v2indexerclient_responsejsons |     | 6222956  | 1   | 0     | BZNKXBBXIVZ7GFAXHNC26ERYUD5TQWWV327IU2N4SKG6WLNFGMMCRQEFZE |
~~~~

### Khác biệt (dòng trước/sau)

`src/test/java/com/algorand/algosdk/unit/SearchAccountsResponseSteps.java`

~~~~diff
 4/4 import com.algorand.algosdk.v2.client.common.IndexerClient;
 5/5 import com.algorand.algosdk.v2.client.common.Response;
+/6 import com.algorand.algosdk.v2.client.model.Account;
 6/7 import com.algorand.algosdk.v2.client.model.AccountsResponse;
+/8 import com.algorand.algosdk.v2.client.model.Asset;
+/9 import com.fasterxml.jackson.databind.JsonNode;
+/10 import com.fasterxml.jackson.databind.ObjectMapper;
 7/11 import io.cucumber.java.en.Given;
 8/12 import io.cucumber.java.en.Then;
 11/15 import java.io.File;
 12/16 import java.net.URL;
+/17 import java.util.Base64;
 13/18 
 14/19 import static org.assertj.core.api.Assertions.assertThat;
 17/22     private IndexerClient client;
 18/23     private Response<AccountsResponse> response;
+/24     private JsonNode fixture;
 19/25 
 20/26     @Given("mock http responses in {string} loaded from {string}")
 22/28         URL resource = getClass().getClassLoader().getResource(directory + "/" + jsonFile);
 23/29         assertThat(resource).as("Response fixture %s/%s", directory, jsonFile).isNotNull();
-24/         ClientMocker.oneResponse(200, "application/json", new File(resource.toURI()));
+/30         File file = new File(resource.toURI());
+/31         fixture = new ObjectMapper().readTree(file);
+/32         ClientMocker.oneResponse(200, "application/json", file);
 25/33         client = new IndexerClient("http://localhost", 4001, "test-token");
 26/34         ClientMocker.infect(client);
 52/60         assertThat(body.accounts).hasSize(length);
 53/61         assertThat(index).isBetween(0, length - 1);
-54/         assertThat(body.accounts.get(index).address()).isEqualTo(address);
+/62         Account account = body.accounts.get(index);
+/63         assertThat(account).isNotNull();
+/64         assertThat(account.address()).isEqualTo(address);
+/65 
+/66         // Check that binary fields in this account's nested assets survived parsing.
+/67         // Decode the fixture independently of the SDK under test.
+/68         JsonNode expectedAssets = fixture.path("accounts").get(index).path("created-assets");
+/69         assertThat(account.createdAssets).hasSize(expectedAssets.size());
+/70         for (int i = 0; i < expectedAssets.size(); i++) {
+/71             JsonNode expectedHash = expectedAssets.get(i).path("params").get("metadata-hash");
+/72             if (expectedHash != null && !expectedHash.isNull()) {
+/73                 Asset asset = account.createdAssets.get(i);
+/74                 assertThat(asset).isNotNull();
+/75                 assertThat(asset.params).isNotNull();
+/76                 assertThat(asset.params.metadataHash)
+/77                         .as("created-assets[%s].params.metadata-hash", i)
+/78                         .isEqualTo(Base64.getDecoder().decode(expectedHash.asText()));
+/79             }
+/80         }
 55/81     }
 56/82 }
~~~~


## 18. algorand-sdk/features/unit/v2indexerclient_paths.feature:171

- Nhãn đề xuất: **API;FIXTURE;RISK_ASSERT**
- Căn cứ: IndexerAccountTransactionsPathSteps.java:25–26,60–67: HttpServer recording → ClientMocker; bỏ query.execute().isSuccessful và kiểm recordedPath; chỉ verifyPathUrls từ getRequestUrl.
- Đánh giá RISK_ASSERT: lech — Scenario LookupAccountTransactions path for rekey yêu cầu make ... call và expect the path used; Examples currency-greater-than=0&rekey-to=true. Chỉ kiểm URL được dựng, không chứng minh đường dẫn request thực sự được dùng hay execute thành công; cần Việt xác nhận semantics của step.

### Kịch bản

~~~~gherkin
  Scenario Outline: LookupAccountTransactions path for rekey
    When we make a Lookup Account Transactions call against account "<account>" with NotePrefix "<notePrefixB64>" TxType "<txType>" SigType "<sigType>" txid "<txid>" round <round> minRound <minRound> maxRound <maxRound> limit <limit> beforeTime "<beforeTime>" afterTime "<afterTime>" currencyGreaterThan <currencyGreaterThan> currencyLessThan <currencyLessThan> assetIndex <index> rekeyTo "<rekeyTo>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                                                                       | account                                                    | notePrefixB64 | txType | sigType | txid | round | minRound | maxRound | limit | beforeTime | afterTime | currencyGreaterThan | currencyLessThan | index | rekeyTo |
      | /v2/accounts/PNWOET7LLOWMBMLE4KOCELCX6X3D3Q4H2Q4QJASYIEOF7YIPPQBG3YQ5YI/transactions?currency-greater-than=0&rekey-to=true | PNWOET7LLOWMBMLE4KOCELCX6X3D3Q4H2Q4QJASYIEOF7YIPPQBG3YQ5YI |               |        |         |      | 0     | 0        | 0        | 0     |            |           | 0                   | 0                | 0     | true    |
~~~~

### Khác biệt (dòng trước/sau)

`src/test/java/com/algorand/algosdk/unit/IndexerAccountTransactionsPathSteps.java`

~~~~diff
 2/2 
 3/3 import com.algorand.algosdk.crypto.Address;
+/4 import com.algorand.algosdk.unit.utils.ClientMocker;
+/5 import com.algorand.algosdk.unit.utils.TestingUtils;
 4/6 import com.algorand.algosdk.v2.client.common.IndexerClient;
 5/7 import com.algorand.algosdk.v2.client.indexer.LookupAccountTransactions;
 6/8 import com.algorand.algosdk.v2.client.model.Enums;
-7/ import com.sun.net.httpserver.HttpServer;
-8/ import io.cucumber.java.After;
 9/9 import io.cucumber.java.en.Given;
 10/10 import io.cucumber.java.en.Then;
 11/11 import io.cucumber.java.en.When;
 12/12 
-13/ import java.net.InetSocketAddress;
-14/ import java.net.URI;
-15/ import java.nio.charset.StandardCharsets;
 16/13 import java.time.OffsetDateTime;
 17/14 import java.util.Base64;
 21/18 
 22/19 public class IndexerAccountTransactionsPathSteps {
-23/     private HttpServer server;
 24/20     private IndexerClient indexer;
 25/21     private String requestUrl;
-26/     private volatile String recordedPath;
 27/22 
 28/23     @Given("mock server recording request paths")
 29/24     public void mockServerRecordingRequestPaths() throws Exception {
-30/         recordedPath = null;
+/25         indexer = new IndexerClient("http://localhost", 4001, "");
+/26         ClientMocker.infect(indexer);
 31/27         requestUrl = null;
-32/         server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
-33/         server.createContext("/", exchange -> {
-34/             recordedPath = exchange.getRequestURI().toString();
-35/             byte[] response = "{\"current-round\":0,\"transactions\":[]}"
-36/                     .getBytes(StandardCharsets.UTF_8);
-37/             exchange.getResponseHeaders().set("Content-Type", "application/json");
-38/             exchange.sendResponseHeaders(200, response.length);
-39/             try {
-40/                 exchange.getResponseBody().write(response);
-41/             } finally {
-42/                 exchange.close();
-43/             }
-44/         });
-45/         server.start();
-46/         indexer = new IndexerClient("http://127.0.0.1", server.getAddress().getPort(), "");
 47/28     }
 48/29 
 55/36         LookupAccountTransactions query = indexer.lookupAccountTransactions(new Address(account));
 56/37 
-57/         // Zero is a supplied lower currency bound; the other numeric zeros are omitted.
+/38         // The example explicitly includes this lower bound even when it is zero.
 58/39         query.currencyGreaterThan(currencyGreaterThan);
 59/40         if (!notePrefixB64.isEmpty()) {
 60/41             query.notePrefix(Base64.getDecoder().decode(notePrefixB64));
 61/42         }
-62/         if (!txType.isEmpty()) {
-63/             query.txType(Enums.TxType.forValue(txType));
-64/         }
-65/         if (!sigType.isEmpty()) {
-66/             query.sigType(Enums.SigType.forValue(sigType));
-67/         }
-68/         if (!txid.isEmpty()) {
-69/             query.txid(txid);
-70/         }
+/43         if (!txType.isEmpty()) query.txType(Enums.TxType.forValue(txType));
+/44         if (!sigType.isEmpty()) query.sigType(Enums.SigType.forValue(sigType));
+/45         if (!txid.isEmpty()) query.txid(txid);
 71/46         if (round != 0) query.round(round);
 72/47         if (minRound != 0) query.minRound(minRound);
 81/56         if (currencyLessThan != 0) query.currencyLessThan(currencyLessThan);
 82/57         if (assetIndex != 0) query.assetId(assetIndex);
-83/         if (!rekeyTo.isEmpty()) {
-84/             query.rekeyTo(Boolean.valueOf(rekeyTo));
-85/         }
+/58         if (!rekeyTo.isEmpty()) query.rekeyTo(Boolean.valueOf(rekeyTo));
 86/59 
+/60         // Build once: executing this query as well would build its path again.
 87/61         requestUrl = query.getRequestUrl();
-88/         assertThat(query.execute().isSuccessful()).isTrue();
 89/62     }
 90/63 
 91/64     @Then("expect the path used to be {string}")
 92/65     public void expectPath(String expectedPath) {
-93/         assertThat(recordedPath).isEqualTo(expectedPath);
-94/         URI uri = URI.create(requestUrl);
-95/         String path = uri.getRawPath();
-96/         if (uri.getRawQuery() != null) {
-97/             path += "?" + uri.getRawQuery();
-98/         }
-99/         assertThat(path).isEqualTo(expectedPath);
-100/     }
-101/ 
-102/     @After
-103/     public void stopMockServer() {
-104/         if (server != null) {
-105/             server.stop(0);
-106/             server = null;
-107/         }
+/66         assertThat(requestUrl).isNotNull();
+/67         TestingUtils.verifyPathUrls(requestUrl, expectedPath);
 108/68     }
 109/69 }
~~~~


## 19. algorand-sdk/features/unit/v2algodclient_paths.feature:120

- Nhãn đề xuất: **FIXTURE;RISK_ASSERT**
- Căn cứ: AccountApplicationInformationPathSteps.java:33,43–45,57–58: so raw path trực tiếp → so full URL serverUrl+expectedPath, giữ recordedPaths exactly, dùng toASCIIString.
- Đánh giá RISK_ASSERT: phu_hop — Scenario Account Application Information mong path /v2/accounts/.../applications/123; vẫn kiểm recorded path theo chính Examples, bổ sung yêu cầu URL đầy đủ đúng host mock; đổi toán hạng không phải nới oracle path.

### Kịch bản

~~~~gherkin
  Scenario Outline: Account Application Information
    When we make an Account Application Information call against account "<account>" applicationID <application-id>
    Then expect the path used to be "<path>"
    Examples:
      | path                              | account | application-id |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/applications/123 | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU     | 123            |
~~~~

### Khác biệt (dòng trước/sau)

`src/test/java/com/algorand/algosdk/unit/AccountApplicationInformationPathSteps.java`

~~~~diff
 11/11 
 12/12 import java.net.InetSocketAddress;
-13/ import java.net.URI;
 14/13 import java.nio.charset.StandardCharsets;
 15/14 import java.util.List;
 22/21     private AlgodClient client;
 23/22     private Query query;
+/23     private String serverUrl;
 24/24     private final List<String> recordedPaths = new CopyOnWriteArrayList<>();
 25/25 
 31/31         server.createContext("/", exchange -> {
 32/32             try {
-33/                 recordedPaths.add(exchange.getRequestURI().getRawPath());
+/33                 recordedPaths.add(exchange.getRequestURI().toASCIIString());
 34/34                 byte[] response = "{}".getBytes(StandardCharsets.UTF_8);
 35/35                 exchange.getResponseHeaders().set("Content-Type", "application/json");
 41/41         });
 42/42         server.start();
-43/         client = new AlgodClient("http://127.0.0.1", server.getAddress().getPort(), "test-token");
+/43         int port = server.getAddress().getPort();
+/44         serverUrl = "http://127.0.0.1:" + port;
+/45         client = new AlgodClient("http://127.0.0.1", port, "test-token");
 44/46     }
 45/47 
 53/55     public void expectPath(String expectedPath) {
 54/56         assertThat(query).isNotNull();
-55/         assertThat(URI.create(query.getRequestUrl()).getRawPath()).isEqualTo(expectedPath);
+/57         assertThat(query.getRequestUrl()).isEqualTo(serverUrl + expectedPath);
 56/58         assertThat(recordedPaths).containsExactly(expectedPath);
 57/59     }
~~~~


## 20. algorand-sdk/features/unit/v2indexerclient_responses.feature:115

- Nhãn đề xuất: **FIXTURE;ADD_ASSERT**
- Căn cứ: IndexerRekeyResponseSteps.java:29–31,46–62: đọc fixture, thêm status 200/content-type, nonnull transaction, note decode đối chiếu JSON; giữ rekey-to.
- Đánh giá RISK_ASSERT: khong_ap_dung

### Kịch bản

~~~~gherkin
  Scenario Outline: SearchForTransactions response, rekey-to
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any SearchForTransactions call
    And the parsed SearchForTransactions response should be valid on round <roundNum> and the array should be of len <len> and the element at index <index> should have rekey-to "<rekeyto>"
    Examples:
      | jsonfiles                    | directory                     | err | roundNum | len | index | rekeyto                                                    |
      | searchForTransactions_1.json | v2indexerclient_responsejsons |     | 6222958  | 10  | 1     | PRIC4GIQTJFD2SZIEQGAYBV2KUJ7YQR3EV3KSOZKLOHPDNRDXXVWMHDAQA |
~~~~

### Khác biệt (dòng trước/sau)

`src/test/java/com/algorand/algosdk/unit/IndexerRekeyResponseSteps.java`

~~~~diff
 4/4 import com.algorand.algosdk.v2.client.common.IndexerClient;
 5/5 import com.algorand.algosdk.v2.client.common.Response;
+/6 import com.algorand.algosdk.v2.client.model.Transaction;
 6/7 import com.algorand.algosdk.v2.client.model.TransactionsResponse;
+/8 import com.fasterxml.jackson.databind.JsonNode;
+/9 import com.fasterxml.jackson.databind.ObjectMapper;
 7/10 import io.cucumber.java.en.Given;
-8/ import io.cucumber.java.en.When;
 9/11 import io.cucumber.java.en.Then;
+/12 import io.cucumber.java.en.When;
 10/13 
 11/14 import java.io.File;
 12/15 import java.net.URL;
+/16 import java.util.Base64;
 13/17 
 14/18 import static org.assertj.core.api.Assertions.assertThat;
 17/21     private IndexerClient client;
 18/22     private Response<TransactionsResponse> response;
+/23     private JsonNode fixtureBody;
 19/24 
 20/25     @Given("mock http responses in {string} loaded from {string}")
 22/27         URL fixture = getClass().getClassLoader().getResource(directory + "/" + jsonfiles);
 23/28         assertThat(fixture).as("response fixture %s/%s", directory, jsonfiles).isNotNull();
-24/         ClientMocker.oneResponse(200, "application/json", new File(fixture.toURI()));
+/29         File fixtureFile = new File(fixture.toURI());
+/30         fixtureBody = new ObjectMapper().readTree(fixtureFile);
+/31         ClientMocker.oneResponse(200, "application/json", fixtureFile);
 25/32         client = new IndexerClient("http://localhost", 4001, "test-token");
 26/33         ClientMocker.infect(client);
 37/44         assertThat(response).isNotNull();
 38/45         assertThat(response.isSuccessful()).as("SearchForTransactions succeeded").isTrue();
+/46         assertThat(response.code()).isEqualTo(200);
+/47         assertThat(response.getContentType()).isEqualTo("application/json");
 39/48         TransactionsResponse body = response.body();
 40/49         assertThat(body).isNotNull();
 42/51         assertThat(body.transactions).hasSize(len);
 43/52         assertThat(index).isBetween(0, body.transactions.size() - 1);
-44/         assertThat(body.transactions.get(index).rekeyTo()).isEqualTo(rekeyto);
+/53         Transaction transaction = body.transactions.get(index);
+/54         assertThat(transaction).isNotNull();
+/55         assertThat(transaction.rekeyTo()).isEqualTo(rekeyto);
+/56 
+/57         // A valid parsed transaction preserves the fixture's base64 note as bytes.
+/58         // Decode the expectation independently of the SDK decoder under test.
+/59         JsonNode expectedNote = fixtureBody.path("transactions").path(index).path("note");
+/60         assertThat(expectedNote.isTextual()).as("selected fixture transaction has a note").isTrue();
+/61         assertThat(transaction.note).as("selected transaction's decoded note")
+/62                 .isEqualTo(Base64.getDecoder().decode(expectedNote.asText()));
 45/63     }
 46/64 }
~~~~


## 21. algorand-sdk/features/unit/v2algodclient_paths.feature:177

- Nhãn đề xuất: **RISK_ASSERT**
- Căn cứ: GetSyncRoundPathSteps.java:34–39: so getRequestUrl đầy đủ → raw path+query, giữ method.
- Đánh giá RISK_ASSERT: phu_hop — Scenario GetSyncRound path ghi method get và path /v2/ledger/sync, không quy định scheme/host; tách request-target đúng yêu cầu. Không còn kiểm host, nhưng host không thuộc Examples.

### Kịch bản

~~~~gherkin
  Scenario Outline: GetSyncRound path
    When we make a GetSyncRound call
    Then expect the request to be "<method>" "<path>"
    Examples:
      | path            | method |
      | /v2/ledger/sync | get    |
~~~~

### Khác biệt (dòng trước/sau)

`src/test/java/com/algorand/algosdk/unit/GetSyncRoundPathSteps.java`

~~~~diff
 8/8 import io.cucumber.java.en.When;
 9/9 
+/10 import java.net.URI;
+/11 
 10/12 import static org.assertj.core.api.Assertions.assertThat;
 11/13 
 30/32         assertThat(request).isNotNull();
 31/33         assertThat(request.getRequestMethod()).isEqualTo(method);
-32/         assertThat(request.getRequestUrl()).isEqualTo(path);
+/34         URI url = URI.create(request.getRequestUrl());
+/35         String requestTarget = url.getRawPath();
+/36         if (url.getRawQuery() != null) {
+/37             requestTarget += "?" + url.getRawQuery();
+/38         }
+/39         assertThat(requestTarget).isEqualTo(path);
 33/40     }
 34/41 }
~~~~

