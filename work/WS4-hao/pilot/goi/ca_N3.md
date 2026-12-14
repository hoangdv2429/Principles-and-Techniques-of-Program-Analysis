# Ca N3: cổng báo đúng nhưng sửa chưa được

- **Ca:** `python-docx/features/txt-parfmt-props.feature:118` (repo mã nguồn mở python-docx).
- **Nhóm:** N3: cả hai không đạt KC_ngoài, gates còn cảnh báo cổng 4. Nhóm có **2** ca trên 38 cặp; ca này được chọn theo quy tắc ghi trước khi có kết quả (SHA256(`BG10|<instance_id>`) nhỏ nhất trong nhóm), không chọn tay.
- **Kết quả cuối (KC_ngoài: test diệt mọi mutant ngoài mẫu cổng 4):** sinh một lần KHÔNG đạt; qua cổng KHÔNG đạt; cảnh báo cổng 4 trên test cuối của nhánh qua cổng: CÒN.

**Lưu ý khi đọc**

- KC_ngoài tính trên các mutant **ngoài mẫu feedback**: phiên sửa không nhận diff hay kết quả của các mutant này. Không có nghĩa là model chưa từng thấy đoạn mã đó.
- "Cảnh báo" của cổng 4 là theo benchmark: còn mutant sống trong 10 mutant đã khoá. Chưa xác định mutant sống có làm sai hợp đồng của kịch bản hay không (chưa có nhãn hợp đồng được duyệt).
- Hiệu đo được là của cả quy trình (cổng, một lượt sửa, thông tin mutant), không tách riêng từng cổng.
- "Báo đúng" ở nhóm này nghĩa là đúng theo benchmark (mutant vẫn sống), không phải đã chứng minh test bỏ sót một vi phạm hợp đồng.

## 1. Kịch bản (Gherkin)

```gherkin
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
```

## 2. Đặc tả UT do công cụ BA tạo sinh viết (phần của kịch bản này)

Công cụ viết từ file feature, không xem mã. Hai nhánh nhận cùng đặc tả.

- TC-UT-0001: precondition: A paragraph format is available. | input: Read paragraph_format.tab_stops. | steps: Invoke the public read operation with the paragraph format and property name tab_stops. | expected: The operation returns a TabStops object for the supplied paragraph format.
- TC-UT-0002: precondition: The paragraph format has inherited alignment. | input: Read paragraph_format.alignment. | steps: Invoke the public read operation with the paragraph format and property name alignment. | expected: The operation returns None.
- TC-UT-0005: precondition: The paragraph format has inherited alignment. | input: Assign WD_ALIGN_PARAGRAPH.CENTER to alignment. | steps: Invoke the public assignment operation with the paragraph format, property name alignment, and value WD_ALIGN_PARAGRAPH.CENTER.; Invoke the public read operation with the paragraph format and property name alignment. | expected: The subsequent read returns WD_ALIGN_PARAGRAPH.CENTER.
- TC-UT-0030: precondition: The paragraph format has inherited first_line_indent. | input: Read paragraph_format.first_line_indent. | steps: Read paragraph_format.first_line_indent. | expected: The read returns None.
- TC-UT-0031: precondition: The paragraph format has first_line_indent of 18 pt. | input: Read paragraph_format.first_line_indent. | steps: Read paragraph_format.first_line_indent. | expected: The read returns 228600.
- TC-UT-0032: precondition: The paragraph format has first_line_indent of -17.3 pt. | input: Read paragraph_format.first_line_indent. | steps: Read paragraph_format.first_line_indent. | expected: The read returns -219710.
- TC-UT-0033: precondition: The paragraph format has inherited first_line_indent. | input: Set first_line_indent to 18 pt. | steps: Set paragraph_format.first_line_indent to 18 pt.; Read paragraph_format.first_line_indent. | expected: The subsequent read returns 228600.
- TC-UT-0034: precondition: The paragraph format has first_line_indent of 18 pt. | input: Set first_line_indent to -18 pt. | steps: Set paragraph_format.first_line_indent to -18 pt.; Read paragraph_format.first_line_indent. | expected: The subsequent read returns -228600.
- TC-UT-0035: precondition: The paragraph format has first_line_indent of -17.3 pt. | input: Assign None to first_line_indent. | steps: Assign None to paragraph_format.first_line_indent.; Read paragraph_format.first_line_indent. | expected: The subsequent read returns None.
- TC-UT-0036: precondition: The paragraph format has inherited left_indent. | input: Read paragraph_format.left_indent. | steps: Read paragraph_format.left_indent. | expected: The read returns None.
- TC-UT-0037: precondition: The paragraph format has left_indent of 46.1 pt. | input: Read paragraph_format.left_indent. | steps: Read paragraph_format.left_indent. | expected: The read returns 585470.
- TC-UT-0038: precondition: The paragraph format has inherited left_indent. | input: Set left_indent to 36 pt. | steps: Set paragraph_format.left_indent to 36 pt.; Read paragraph_format.left_indent. | expected: The subsequent read returns 457200.
- TC-UT-0039: precondition: The paragraph format has left_indent of 46.1 pt. | input: Set left_indent to -12 pt. | steps: Set paragraph_format.left_indent to -12 pt.; Read paragraph_format.left_indent. | expected: The subsequent read returns -152400.
- TC-UT-0040: precondition: The paragraph format has left_indent of 46.1 pt. | input: Assign None to left_indent. | steps: Assign None to paragraph_format.left_indent.; Read paragraph_format.left_indent. | expected: The subsequent read returns None.
- TC-UT-0041: precondition: The paragraph format has inherited right_indent. | input: Read paragraph_format.right_indent. | steps: Read paragraph_format.right_indent. | expected: The read returns None.
- TC-UT-0042: precondition: The paragraph format has right_indent of 17.3 pt. | input: Read paragraph_format.right_indent. | steps: Read paragraph_format.right_indent. | expected: The read returns 219710.
- TC-UT-0043: precondition: The paragraph format has inherited right_indent. | input: Set right_indent to 24 pt. | steps: Set paragraph_format.right_indent to 24 pt.; Read paragraph_format.right_indent. | expected: The subsequent read returns 304800.
- TC-UT-0044: precondition: The paragraph format has right_indent of 17.3 pt. | input: Set right_indent to -6 pt. | steps: Set paragraph_format.right_indent to -6 pt.; Read paragraph_format.right_indent. | expected: The subsequent read returns -76200.
- TC-UT-0045: precondition: The paragraph format has right_indent of 17.3 pt. | input: Assign None to right_indent. | steps: Assign None to paragraph_format.right_indent.; Read paragraph_format.right_indent. | expected: The subsequent read returns None.

## 3. Báo cáo các cổng (nhánh qua cổng)

- Kiểm tĩnh (heuristic): không cảnh báo.
- **Cổng 2, test lần đầu:** chạy kịch bản và mọi dòng Examples trên mã đúng: **pass** (không có bước trượt).
- **Cổng 4, test lần đầu (đã qua cổng 2, không phải sửa):** chạy 10 mutant đã khoá: diệt **9**, sống **1** → CẢNH BÁO.

  Mutant sống (báo cáo cổng 4 gửi cho phiên sửa, một lần):

  - `src/docx/enum/base.py` dòng 66, phép ReturnValue:

    ```diff
    --- a/src/docx/enum/base.py:66
    +++ b/src/docx/enum/base.py:66
    -return member
    +return None
    ```

- **Cổng 2, sau sửa theo cổng 4:** chạy kịch bản và mọi dòng Examples trên mã đúng: **pass** (không có bước trượt).
- **Cổng 4, sau sửa theo cổng 4 (cùng 10 mutant):** chạy 10 mutant đã khoá: diệt **9**, sống **1** → CẢNH BÁO.

  Mutant còn sống sau lần sửa (kết quả kiểm lại; theo giao thức không có thêm phiên sửa):

  - `src/docx/enum/base.py` dòng 66, phép ReturnValue:

    ```diff
    --- a/src/docx/enum/base.py:66
    +++ b/src/docx/enum/base.py:66
    -return member
    +return None
    ```


## 4. Test sinh ra

### 4a. Nhánh sinh một lần (không qua cổng)

`features/steps/paragraph_indents.py`

```python
from behave import given, when, then

from docx import Document
from docx.shared import Pt


def indent_value(text):
    """Convert the feature's point values and inheritance markers."""
    if text in ("None", "inherit", "inherited"):
        return None
    assert text.endswith(" pt"), f"Unexpected indent value: {text!r}"
    return Pt(float(text[:-3]))


def indent_property(indent_type):
    assert indent_type in ("first_line", "left", "right"), (
        f"Unexpected indent type: {indent_type!r}"
    )
    return f"{indent_type}_indent"


@given("a paragraph format having {type} indent of {setting}")
def given_paragraph_format_with_indent(context, type, setting):
    context.document = Document()
    context.paragraph_format = context.document.add_paragraph().paragraph_format
    property_name = indent_property(type)
    initial_value = indent_value(setting)
    if initial_value is not None:
        setattr(context.paragraph_format, property_name, initial_value)
    actual = getattr(context.paragraph_format, property_name)
    assert actual == initial_value, (
        f"Initial {property_name}: expected {initial_value!r}, got {actual!r}"
    )


@when("I assign {new_value} to paragraph_format.{type}_indent")
def when_assign_paragraph_indent(context, new_value, type):
    setattr(context.paragraph_format, indent_property(type), indent_value(new_value))


@then("paragraph_format.{type}_indent is {value}")
def then_paragraph_indent_is(context, type, value):
    expected = None if value == "None" else int(value)
    property_name = indent_property(type)
    actual = getattr(context.paragraph_format, property_name)
    assert actual == expected, (
        f"{property_name}: expected {expected!r}, got {actual!r}"
    )
```

### 4b. Nhánh qua cổng: bản cuối (sau sửa)

`features/steps/paragraph_indents.py`

```python
"""Steps for the paragraph-indent scenario outline."""

from behave import given, when, then

from docx import Document
from docx.shared import Pt


def indent_length(text):
    """Convert a feature's point measurement or inherited value."""
    if text in ("inherit", "None"):
        return None
    number, unit = text.split()
    assert unit == "pt", "Expected a point measurement, got %r" % text
    return Pt(float(number))


def indent_property(indent_type):
    assert indent_type in ("first_line", "left", "right"), (
        "Unknown indent type: %r" % indent_type
    )
    return indent_type + "_indent"


@given("a paragraph format having {indent_type} indent of {setting}")
def given_paragraph_indent(context, indent_type, setting):
    property_name = indent_property(indent_type)
    context.document = Document()
    context.paragraph_format = context.document.add_paragraph().paragraph_format
    initial_value = indent_length(setting)
    if initial_value is not None:
        setattr(context.paragraph_format, property_name, initial_value)
    actual = getattr(context.paragraph_format, property_name)
    assert actual == initial_value, (
        "Initial paragraph_format.%s: expected %r, got %r"
        % (property_name, initial_value, actual)
    )


@when("I assign {new_value} to paragraph_format.{indent_type}_indent")
def when_assign_paragraph_indent(context, new_value, indent_type):
    setattr(
        context.paragraph_format,
        indent_property(indent_type),
        indent_length(new_value),
    )


@then("paragraph_format.{indent_type}_indent is {value}")
def then_paragraph_indent(context, indent_type, value):
    property_name = indent_property(indent_type)
    expected = None if value == "None" else int(value)
    actual = getattr(context.paragraph_format, property_name)
    assert actual == expected, (
        "paragraph_format.%s: expected %r, got %r"
        % (property_name, expected, actual)
    )
```

### 4c. Nhánh qua cổng: thay đổi từ bản đầu sang bản cuối

```diff
--- lần đầu
+++ bản cuối
@@ -1,4 +1,4 @@
-"""Steps for the Set paragraph indents scenario outline."""
+"""Steps for the paragraph-indent scenario outline."""
 
 from behave import given, when, then
 
@@ -15,27 +15,43 @@
     return Pt(float(number))
 
 
-@given("a paragraph format having {indent_type} indent of {setting}")
-def given_paragraph_indent(context, indent_type, setting):
+def indent_property(indent_type):
     assert indent_type in ("first_line", "left", "right"), (
         "Unknown indent type: %r" % indent_type
     )
+    return indent_type + "_indent"
+
+
+@given("a paragraph format having {indent_type} indent of {setting}")
+def given_paragraph_indent(context, indent_type, setting):
+    property_name = indent_property(indent_type)
     context.document = Document()
     context.paragraph_format = context.document.add_paragraph().paragraph_format
-    if setting != "inherit":
-        setattr(context.paragraph_format, indent_type + "_indent", indent_length(setting))
+    initial_value = indent_length(setting)
+    if initial_value is not None:
+        setattr(context.paragraph_format, property_name, initial_value)
+    actual = getattr(context.paragraph_format, property_name)
+    assert actual == initial_value, (
+        "Initial paragraph_format.%s: expected %r, got %r"
+        % (property_name, initial_value, actual)
+    )
 
 
 @when("I assign {new_value} to paragraph_format.{indent_type}_indent")
 def when_assign_paragraph_indent(context, new_value, indent_type):
-    setattr(context.paragraph_format, indent_type + "_indent", indent_length(new_value))
+    setattr(
+        context.paragraph_format,
+        indent_property(indent_type),
+        indent_length(new_value),
+    )
 
 
 @then("paragraph_format.{indent_type}_indent is {value}")
 def then_paragraph_indent(context, indent_type, value):
+    property_name = indent_property(indent_type)
     expected = None if value == "None" else int(value)
-    actual = getattr(context.paragraph_format, indent_type + "_indent")
+    actual = getattr(context.paragraph_format, property_name)
     assert actual == expected, (
-        "paragraph_format.%s_indent: expected %r, got %r"
-        % (indent_type, expected, actual)
+        "paragraph_format.%s: expected %r, got %r"
+        % (property_name, expected, actual)
     )
```

