# Ca N1: cổng giúp

- **Ca:** `python-docx/features/txt-font-props.feature:62` (repo mã nguồn mở python-docx).
- **Nhóm:** N1: gates đạt KC_ngoài, control không. Nhóm có **9** ca trên 38 cặp; ca này được chọn theo quy tắc ghi trước khi có kết quả (SHA256(`BG10|<instance_id>`) nhỏ nhất trong nhóm), không chọn tay.
- **Kết quả cuối (KC_ngoài: test diệt mọi mutant ngoài mẫu cổng 4):** sinh một lần KHÔNG đạt; qua cổng ĐẠT; cảnh báo cổng 4 trên test cuối của nhánh qua cổng: không.

**Lưu ý khi đọc**

- KC_ngoài tính trên các mutant **ngoài mẫu feedback**: phiên sửa không nhận diff hay kết quả của các mutant này. Không có nghĩa là model chưa từng thấy đoạn mã đó.
- "Cảnh báo" của cổng 4 là theo benchmark: còn mutant sống trong 10 mutant đã khoá. Chưa xác định mutant sống có làm sai hợp đồng của kịch bản hay không (chưa có nhãn hợp đồng được duyệt).
- Hiệu đo được là của cả quy trình (cổng, một lượt sửa, thông tin mutant), không tách riêng từng cổng.
- Ở ca này, bản sửa đổi cách dựng dữ liệu thử (mở file DOCX và lấy font của style, thay cho dựng phần tử XML trực tiếp), và nhiều mutant sống lúc đầu nằm trên đường đọc package và style. KC_ngoài tăng có thể đến từ đường thực thi rộng hơn; điều đó không tự chứng minh assertion kiểm nghiệp vụ chặt hơn.

## 1. Kịch bản (Gherkin)

```gherkin
  Scenario Outline: Set font size
    Given a font of size <size>
     When I assign <value> to font.size
     Then font.size is <value>

    Examples: font.size post-assignment values
      | size        | value  |
      | unspecified | 177800 |
      | 14 pt       | 228600 |
      | 18 pt       | None   |
```

## 2. Đặc tả UT do công cụ BA tạo sinh viết (phần của kịch bản này)

Công cụ viết từ file feature, không xem mã. Hai nhánh nhận cùng đặc tả.

- TC-UT-0005: precondition: One font has an unspecified size; another has a size of 14 pt. | input: Read requests for Font.size on both fixtures. | steps: Read Font.size on the fixture with an unspecified size.; Read Font.size on the fixture with a size of 14 pt. | expected: The respective results are None and 177800.
- TC-UT-0006: precondition: Each parameter row uses an independent font initialized to the stated size. | input: Rows (initial size, assigned value, expected subsequent read): (unspecified, 177800, 177800); (14 pt, 228600, 228600); (18 pt, None, None). | steps: For each row, assign the specified value to the fixture's Font.size.; For each row, read the fixture's Font.size. | expected: Every subsequent read equals its row's expected value. Assigning None to the 18 pt fixture clears the size and the subsequent read is None.

## 3. Báo cáo các cổng (nhánh qua cổng)

- Kiểm tĩnh (heuristic): không cảnh báo.
- **Cổng 2, test lần đầu:** chạy kịch bản và mọi dòng Examples trên mã đúng: **pass** (không có bước trượt).
- **Cổng 4, test lần đầu:** chạy 10 mutant đã khoá: diệt **2**, sống **8** → CẢNH BÁO.

  Mutant sống (báo cáo cổng 4 gửi cho phiên sửa, một lần):

  - `src/docx/opc/package.py` dòng 137, phép ReturnValue:

    ```diff
    --- a/src/docx/opc/package.py:137
    +++ b/src/docx/opc/package.py:137
    -return self.rels.part_with_reltype(reltype)
    +return None
    ```
  - `src/docx/opc/oxml.py` dòng 103, phép ReturnValue:

    ```diff
    --- a/src/docx/opc/oxml.py:103
    +++ b/src/docx/opc/oxml.py:103
    -return self.get("Extension")
    +return None
    ```
  - `src/docx/opc/oxml.py` dòng 137, phép ReturnValue:

    ```diff
    --- a/src/docx/opc/oxml.py:137
    +++ b/src/docx/opc/oxml.py:137
    -return self.get("PartName")
    +return None
    ```
  - `src/docx/oxml/styles.py` dòng 316, phép ReturnValue:

    ```diff
    --- a/src/docx/oxml/styles.py:316
    +++ b/src/docx/oxml/styles.py:316
    -return next(iter(self.xpath(xpath)), None)
    +return None
    ```
  - `src/docx/styles/style.py` dòng 24, phép ReturnValue:

    ```diff
    --- a/src/docx/styles/style.py:24
    +++ b/src/docx/styles/style.py:24
    -return style_cls(style_elm)
    +return None
    ```
  - `src/docx/parts/settings.py` dòng 25, phép MethodCallRemoval:

    ```diff
    --- a/src/docx/parts/settings.py:25
    +++ b/src/docx/parts/settings.py:25
    -super().__init__(partname, content_type, element, package)
    +pass
    ```
  - `src/docx/opc/package.py` dòng 128, phép MethodCallRemoval:

    ```diff
    --- a/src/docx/opc/package.py:128
    +++ b/src/docx/opc/package.py:128
    -Unmarshaller.unmarshal(pkg_reader, package, PartFactory)
    +pass
    ```
  - `src/docx/opc/part.py` dòng 227, phép ReturnValue:

    ```diff
    --- a/src/docx/opc/part.py:227
    +++ b/src/docx/opc/part.py:227
    -return self._element
    +return None
    ```

- **Cổng 2, sau sửa theo cổng 4:** chạy kịch bản và mọi dòng Examples trên mã đúng: **pass** (không có bước trượt).
- **Cổng 4, sau sửa theo cổng 4 (cùng 10 mutant):** chạy 10 mutant đã khoá: diệt **10**, sống **0** → không cảnh báo.

## 4. Test sinh ra

### 4a. Nhánh sinh một lần (không qua cổng)

`features/steps/font_size.py`

```python
"""Steps for the Set font size scenario outline."""

from behave import given, when, then

from docx import Document
from docx.shared import Pt


def size_value(value):
    """Convert the feature's EMU value or None to a property value."""
    return None if value == "None" else int(value)


@given("a font of size {size}")
def given_font_of_size(context, size):
    context.document = Document()
    context.font = context.document.add_paragraph().add_run().font
    initial_size = None if size == "unspecified" else Pt(float(size.removesuffix(" pt")))
    context.font.size = initial_size
    actual = context.font.size
    assert actual == initial_size, f"Expected initial size {initial_size!r}, got {actual!r}"


@when("I assign {value} to font.size")
def when_assign_font_size(context, value):
    context.font.size = size_value(value)


@then("font.size is {value}")
def then_font_size_is(context, value):
    expected = size_value(value)
    actual = context.font.size
    assert actual == expected, f"Expected font.size {expected!r}, got {actual!r}"
```

### 4b. Nhánh qua cổng: bản cuối (sau sửa)

`features/steps/font_size.py`

```python
from pathlib import Path

from behave import given, when, then

from docx import Document


def optional_emu(value):
    return None if value == "None" else int(value)


@given("a font of size {size}")
def given_font_of_size(context, size):
    fixture = Path(__file__).resolve().parent / "test_files" / "txt-font-props.docx"
    context.document = Document(str(fixture))
    style_name, expected = {
        "unspecified": ("Normal", None),
        "14 pt": ("Having Typeface", 177800),
        "18 pt": ("Large Size", 228600),
    }[size]
    context.font = context.document.styles[style_name].font
    actual = context.font.size
    assert actual == expected, (
        f"Initial font.size: expected {expected!r}, got {actual!r}"
    )


@when("I assign {value} to font.size")
def when_assign_font_size(context, value):
    context.font.size = optional_emu(value)


@then("font.size is {value}")
def then_font_size_is(context, value):
    expected = optional_emu(value)
    actual = context.font.size
    assert actual == expected, f"Expected font.size {expected!r}, got {actual!r}"
```

### 4c. Nhánh qua cổng: thay đổi từ bản đầu sang bản cuối

```diff
--- lần đầu
+++ bản cuối
@@ -1,8 +1,8 @@
+from pathlib import Path
+
 from behave import given, when, then
 
-from docx.oxml import parse_xml
-from docx.oxml.ns import nsdecls
-from docx.text.font import Font
+from docx import Document
 
 
 def optional_emu(value):
@@ -11,17 +11,18 @@
 
 @given("a font of size {size}")
 def given_font_of_size(context, size):
-    # Word stores explicit font sizes in half-points.
-    run_properties = {
-        "unspecified": "",
-        "14 pt": '<w:rPr><w:sz w:val="28"/></w:rPr>',
-        "18 pt": '<w:rPr><w:sz w:val="36"/></w:rPr>',
+    fixture = Path(__file__).resolve().parent / "test_files" / "txt-font-props.docx"
+    context.document = Document(str(fixture))
+    style_name, expected = {
+        "unspecified": ("Normal", None),
+        "14 pt": ("Having Typeface", 177800),
+        "18 pt": ("Large Size", 228600),
     }[size]
-    run = parse_xml(f'<w:r {nsdecls("w")}>{run_properties}</w:r>')
-    context.font = Font(run)
-    expected = {"unspecified": None, "14 pt": 177800, "18 pt": 228600}[size]
+    context.font = context.document.styles[style_name].font
     actual = context.font.size
-    assert actual == expected, f"Initial font.size: expected {expected!r}, got {actual!r}"
+    assert actual == expected, (
+        f"Initial font.size: expected {expected!r}, got {actual!r}"
+    )
 
 
 @when("I assign {value} to font.size")
```

