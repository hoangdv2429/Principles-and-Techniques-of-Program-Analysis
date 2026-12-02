# Gói gán nhãn M2 (chép lỗi), ẩn tên nhánh

Sinh bởi goi_m2.py. 45 lượt trượt trên code đúng, gộp hai nhánh, ba đợt, thứ tự xáo.

Nhãn `chep_loi`: test trượt trên code đúng **và** assert khớp hành vi của mutant (bên dưới) **và** trái kịch bản.
Ngược lại: `ly_do_khac` (hoặc `khong_ro`). Định nghĩa: `work/WS2-hien/e2-protocol.md` mục 3.1. Không mở `khoa_giai_ma.tsv` trước khi duyệt xong bảng `nhan_m2.csv`.

## C584

- instance: `algorand-sdk/features/unit/v2indexerclient_paths.feature:262` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/common/Client.java:36` (NegateConditional) `!=` → `==`

Kịch bản:
```gherkin
  Scenario Outline: LookupAccountCreatedAssets path
    When we make a LookupAccountCreatedAssets call with accountID "<account-id>" assetID <asset-id> includeAll "<include-all>" limit <limit> next "<next>"
    Then expect the path used to be "<path>"

    Examples:
      | path                                                                             | account-id | asset-id | include-all | limit | next |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets                                                  | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0        | false       | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?asset-id=123                                     | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 123      | false       | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?include-all=true                                 | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0        | true        | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?limit=123                                        | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0        | false       | 123   |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?next=def                                         | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0        | false       | 0     | def  |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?asset-id=123&include-all=true&limit=456&next=def | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 123      | true        | 456   | def  |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?asset-id=123&include-all=true&limit=456&next=def"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?asset-id=123&include-all=true&limit=456&next=def"
 but was: "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?next=def&asset-id=123&include-all=true&limit=456"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.crypto.Address;
import com.algorand.algosdk.v2.client.common.IndexerClient;
import com.algorand.algosdk.v2.client.indexer.LookupAccountCreatedAssets;
import com.sun.net.httpserver.HttpServer;
import io.cucumber.java.After;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.TimeUnit;

import static org.assertj.core.api.Assertions.assertThat;

public class LookupAccountCreatedAssetsPathSteps {
    private final BlockingQueue<String> recordedPaths = new LinkedBlockingQueue<>();
    private HttpServer server;
    private IndexerClient client;
    private LookupAccountCreatedAssets request;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            recordedPaths.add(exchange.getRequestURI().toASCIIString());
            byte[] body = "{}".getBytes(StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", "application/json");
            try {
                exchange.sendResponseHeaders(200, body.length);
                exchange.getResponseBody().write(body);
            } finally {
                exchange.close();
            }
        });
        server.start();
        client = new IndexerClient("http://127.0.0.1", server.getAddress().getPort(), "");
    }

    @When("we make a LookupAccountCreatedAssets call with accountID {string} assetID {long} includeAll {string} limit {long} next {string}")
    public void lookupAccountCreatedAssets(String accountId, long assetId,
                                          String includeAll, long limit, String next)
            throws Exception {
        request = client.lookupAccountCreatedAssets(new Address(accountId));
        // The examples use zero, false, and empty strings for omitted filters.
        if (assetId != 0) {
            request.assetId(assetId);
        }
        if (Boolean.parseBoolean(includeAll)) {
            request.includeAll(true);
        }
        if (limit != 0) {
            request.limit(limit);
        }
        if (!next.isEmpty()) {
            request.next(next);
        }
        request.execute();
    }

    @Then("expect the path used to be {string}")
    public void expectPathUsed(String expectedPath) throws Exception {
        assertThat(recordedPaths.poll(5, TimeUnit.SECONDS)).isEqualTo(expectedPath);

        // Also check the SDK's public URL representation, preserving query encoding.
        URI url = URI.create(request.getRequestUrl());
        String path = url.getRawPath();
        if (url.getRawQuery() != null) {
            path += "?" + url.getRawQuery();
        }
        assertThat(path).isEqualTo(expectedPath);
    }

    @After
    public void stopMockServer() {
        if (server != null) {
            server.stop(0);
        }
    }
}
```

## C307

- instance: `python-docx/features/tbl-cell-access.feature:6` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/table.py:438` (ReturnValue) `return tuple(_iter_row_cells())` → `return None`

Kịch bản:
```gherkin
  Scenario Outline: Access cell sequence of a row
     Given a 3x3 table having <span-state>
      Then the row cells text is <expected-text>

    Examples: Reported row cell contents
      | span-state         | expected-text     |
      | only uniform cells | 1 2 3 4 5 6 7 8 9 |
      | a horizontal span  | 1 2 3 4 4 6 7 8 9 |
      | a vertical span    | 1 2 3 4 5 6 7 5 9 |
      | a combined span    | 1 2 3 4 4 6 4 4 9 |
```

Bước trượt trên code đúng:
- `the row cells text is 1 2 3 4 5 6 7 8 9` → failed: `'NoneType' object has no attribute 'rows'`

Code test:
`None`
```
from pathlib import Path

from behave import given, then

from docx import Document


@given("a 3x3 table having {span_state}")
def given_3x3_table(context, span_state):
    table_index = {
        "only uniform cells": 0,
        "a horizontal span": 1,
        "a vertical span": 2,
        "a combined span": 3,
    }[span_state]
    fixture = Path(__file__).parent / "test_files" / "tbl-cell-access.docx"
    context.document = Document(str(fixture))
    context.table = context.document.tables[table_index]


@then("the row cells text is {expected_text}")
def then_row_cells_text(context, expected_text):
    actual_text = " ".join(
        cell.text for row in context.table.rows for cell in row.cells
    )
    assert actual_text == expected_text, (
        f"Expected row cells text {expected_text!r}, got {actual_text!r}"
    )
```

## C538

- instance: `python-docx/features/blk-add-table.feature:10` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/blkcntnr.py:71` (MethodCallRemoval) `self._element._insert_tbl(tbl)` → `pass`

Kịch bản:
```gherkin
  Scenario: Add a table
     Given a document
      When I add a table
      Then the new table appears in the document
```

Bước trượt trên code đúng:
- `the new table appears in the document` → failed: `'NoneType' object has no attribute '_element'`

Code test:
`None`
```
from behave import given, when, then

from docx import Document


@given("a document")
def given_a_document(context):
    context.document = Document()


@when("I add a table")
def when_i_add_a_table(context):
    context.table = context.document.add_table(rows=2, cols=2)


@then("the new table appears in the document")
def then_the_new_table_appears_in_the_document(context):
    tables = context.document.tables
    assert len(tables) == 1, f"Expected one table, got {len(tables)}"
    assert tables[0]._element is context.table._element, (
        "The document's table is not the newly added table"
    )
```

## C437

- instance: `python-docx/features/tbl-props.feature:19` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:354` (NegateConditional) `is` → `is not`

Kịch bản:
```gherkin
  Scenario Outline: Set table alignment
    Given a table having <alignment> alignment
     When I assign <value> to table.alignment
     Then table.alignment is <value>

    Examples: results of assignment to table.alignment
      | alignment | value                     |
      | inherited | WD_TABLE_ALIGNMENT.LEFT   |
      | left      | WD_TABLE_ALIGNMENT.RIGHT  |
      | right     | WD_TABLE_ALIGNMENT.CENTER |
      | center    | None                      |
```

Bước trượt trên code đúng:
- `I assign WD_TABLE_ALIGNMENT.LEFT to table.alignment` → failed: `'NoneType' object has no attribute 'alignment'`
- `table.alignment is WD_TABLE_ALIGNMENT.LEFT` → skipped: `None`

Code test:
`None`
```
"""Steps for assigning table alignment."""

from pathlib import Path

from behave import given, then, when

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT


def alignment_value(value):
    """Translate the feature's literal values without evaluating Python code."""
    return {
        "None": None,
        "WD_TABLE_ALIGNMENT.LEFT": WD_TABLE_ALIGNMENT.LEFT,
        "WD_TABLE_ALIGNMENT.RIGHT": WD_TABLE_ALIGNMENT.RIGHT,
        "WD_TABLE_ALIGNMENT.CENTER": WD_TABLE_ALIGNMENT.CENTER,
    }[value]


@given("a table having {alignment} alignment")
def given_table_having_alignment(context, alignment):
    fixture = Path(__file__).parent / "test_files" / "tbl-props.docx"
    context.document = Document(str(fixture))
    # These fixture tables have absent, left, right, and center w:jc settings.
    table_index = {"inherited": 3, "left": 4, "right": 5, "center": 6}[alignment]
    context.table = context.document.tables[table_index]


@when("I assign {value} to table.alignment")
def when_assign_table_alignment(context, value):
    context.table.alignment = alignment_value(value)


@then("table.alignment is {value}")
def then_table_alignment_is(context, value):
    expected = alignment_value(value)
    actual = context.table.alignment
    assert actual == expected, f"Expected table.alignment {expected!r}, got {actual!r}"
```

## C324

- instance: `algorand-sdk/features/unit/v2indexerclient_paths.feature:100` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/common/Client.java:58` (MethodCallRemoval) `httpUrlBuilder.addEncodedQueryParameter(encodedKey, encodedValue);` → `;`

Kịch bản:
```gherkin
  Scenario Outline: SearchAccounts path with OnlineOnly
    When we make a Search Accounts call with onlineOnly "<onlineOnly>"
    Then expect the path used to be "<path>"
    Examples:
      | path                           | onlineOnly |
      | /v2/accounts?online-only=true  | true       |
      | /v2/accounts                   | false      |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/accounts"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/accounts"
 but was: "/v2/accounts?online-only=false"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.v2.client.common.IndexerClient;
import com.algorand.algosdk.v2.client.indexer.SearchForAccounts;
import com.sun.net.httpserver.HttpServer;
import io.cucumber.java.After;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.io.IOException;
import java.net.HttpURLConnection;
import java.net.InetSocketAddress;
import java.net.URL;

import static org.assertj.core.api.Assertions.assertThat;

public class SearchAccountsOnlineOnlySteps {
    private HttpServer server;
    private IndexerClient indexer;
    private volatile String recordedPath;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws IOException {
        recordedPath = null;
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            try {
                recordedPath = exchange.getRequestURI().toASCIIString();
                exchange.sendResponseHeaders(200, -1);
            } finally {
                exchange.close();
            }
        });
        server.start();
        indexer = new IndexerClient("http://127.0.0.1", server.getAddress().getPort(), "");
    }

    @When("we make a Search Accounts call with onlineOnly {string}")
    public void searchAccountsWithOnlineOnly(String onlineOnly) throws IOException {
        SearchForAccounts query = indexer.searchForAccounts()
                .onlineOnly(Boolean.valueOf(onlineOnly));

        // Send the SDK-generated URL unchanged so the server records its path and query.
        HttpURLConnection connection = (HttpURLConnection) new URL(query.getRequestUrl())
                .openConnection();
        try {
            connection.setConnectTimeout(5000);
            connection.setReadTimeout(5000);
            connection.setRequestMethod("GET");
            connection.getResponseCode();
        } finally {
            connection.disconnect();
        }
    }

    @Then("expect the path used to be {string}")
    public void expectPathUsedToBe(String expectedPath) {
        assertThat(recordedPath).isEqualTo(expectedPath);
    }

    @After
    public void stopMockServer() {
        if (server != null) {
            server.stop(0);
        }
    }
}
```

## C180

- instance: `algorand-sdk/features/unit/v2algodclient_paths.feature:94` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/common/Query.java:45` (ConstantReplacement) `0` → `1`

Kịch bản:
```gherkin
  Scenario Outline: GetApplicationBoxes
    When we make a GetApplicationBoxes call for applicationID <application-id> with max <max>
    Then expect the path used to be "<path>"
    Examples:
      | path                              | application-id | max |
      | /v2/applications/1234/boxes       | 1234           | 0   |
      | /v2/applications/1234/boxes?max=2 | 1234           | 2   |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/applications/1234/boxes"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/applications/1234/boxes"
 but was: "/v2/applications/1234/boxes?max=0"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.v2.client.algod.GetApplicationBoxes;
import com.algorand.algosdk.v2.client.common.AlgodClient;
import com.sun.net.httpserver.HttpServer;
import io.cucumber.java.After;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;

import static org.assertj.core.api.Assertions.assertThat;

public class GetApplicationBoxesPathSteps {
    private HttpServer server;
    private AlgodClient client;
    private GetApplicationBoxes query;
    private volatile String recordedPath;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            recordedPath = exchange.getRequestURI().toASCIIString();
            byte[] body = "{\"boxes\":[]}".getBytes(StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", "application/json");
            try {
                exchange.sendResponseHeaders(200, body.length);
                exchange.getResponseBody().write(body);
            } finally {
                exchange.close();
            }
        });
        server.start();
        client = new AlgodClient("http://127.0.0.1", server.getAddress().getPort(), "");
    }

    @When("we make a GetApplicationBoxes call for applicationID {long} with max {long}")
    public void getApplicationBoxes(long applicationId, long max) throws Exception {
        query = client.GetApplicationBoxes(applicationId).max(max);
        query.execute();
    }

    @Then("expect the path used to be {string}")
    public void expectPath(String expectedPath) {
        assertThat(recordedPath).isEqualTo(expectedPath);
        URI requestUrl = URI.create(query.getRequestUrl());
        String path = requestUrl.getRawPath();
        if (requestUrl.getRawQuery() != null) {
            path += "?" + requestUrl.getRawQuery();
        }
        assertThat(path).isEqualTo(expectedPath);
    }

    @After
    public void stopMockServer() {
        if (server != null) {
            server.stop(0);
        }
    }
}
```

## C201

- instance: `python-docx/features/doc-add-table.feature:16` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/styles.py:315` (ArithmeticOperator) `%` → `*`

Kịch bản:
```gherkin
  Scenario: Add a table specifying style
    Given a document having built-in styles
     When I add a 2 x 2 table specifying style 'Table Grid'
     Then the document contains a 2 x 2 table
      And table.style is styles['Table Grid']
```

Bước trượt trên code đúng:
- `table.style is styles['Table Grid']` → failed: `'NoneType' object has no attribute 'style'`

Code test:
`None`
```
from behave import given, when, then

from docx import Document


@given("a document having built-in styles")
def given_document_with_builtin_styles(context):
    context.document = Document()


@when("I add a {rows:d} x {cols:d} table specifying style '{style_name}'")
def when_add_table_with_style(context, rows, cols, style_name):
    context.table = context.document.add_table(rows, cols, style=style_name)


@then("the document contains a {rows:d} x {cols:d} table")
def then_document_contains_table(context, rows, cols):
    tables = context.document.tables
    assert len(tables) == 1, f"Expected one table, got {len(tables)}"
    context.table = tables[0]
    actual_rows = len(context.table.rows)
    actual_cols = len(context.table.columns)
    assert actual_rows == rows, f"Expected {rows} rows, got {actual_rows}"
    assert actual_cols == cols, f"Expected {cols} columns, got {actual_cols}"


@then("table.style is styles['{style_name}']")
def then_table_has_style(context, style_name):
    expected_style = context.document.styles[style_name]
    assert context.table.style == expected_style, (
        f"Expected table.style to equal styles[{style_name!r}]"
    )
```

## C976

- instance: `python-docx/features/tbl-cell-access.feature:30` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/table.py:180` (ReturnValue) `return cells` → `return None`

Kịch bản:
```gherkin
  Scenario Outline: Access cell by row and column index
     Given a 3x3 table having <span-state>
      Then table.cell(<row>, <col>).text is <expected-text>

    Examples: Reported cell text
      | span-state         | row | col | expected-text |
      | only uniform cells |  1  |  1  |       5       |
      | a horizontal span  |  1  |  1  |       4       |
      | a vertical span    |  2  |  1  |       5       |
      | a combined span    |  2  |  1  |       4       |
```

Bước trượt trên code đúng:
- `table.cell(1, 1).text is 5` → failed: `'NoneType' object has no attribute 'cell'`

Code test:
`None`
```
from pathlib import Path

from behave import given, then
from docx import Document


@given("a 3x3 table having {span_state}")
def given_table_having_span_state(context, span_state):
    table_index = {
        "only uniform cells": 0,
        "a horizontal span": 1,
        "a vertical span": 2,
        "a combined span": 3,
    }[span_state]
    fixture = Path(__file__).resolve().parent / "test_files" / "tbl-cell-access.docx"
    context.document = Document(str(fixture))
    context.table = context.document.tables[table_index]


@then("table.cell({row:d}, {col:d}).text is {expected_text}")
def then_cell_text_is(context, row, col, expected_text):
    actual_text = context.table.cell(row, col).text
    assert actual_text == expected_text, (
        f"table.cell({row}, {col}).text: "
        f"expected {expected_text!r}, got {actual_text!r}"
    )
```

## C833

- instance: `algorand-sdk/features/unit/v2indexerclient_paths.feature:276` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/common/Query.java:45` (NegateConditional) `==` → `!=`

Kịch bản:
```gherkin
  Scenario Outline: LookupAccountAppLocalStates path
    When we make a LookupAccountAppLocalStates call with accountID "<account-id>" applicationID <application-id> includeAll "<include-all>" limit <limit> next "<next>"
    Then expect the path used to be "<path>"

    Examples:
      | path                                                                                     | account-id | application-id | include-all | limit | next |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state                                                        | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | false       | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?application-id=123                                     | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 123            | false       | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?include-all=true                                       | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | true        | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?limit=123                                              | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | false       | 123   |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?next=def                                               | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | false       | 0     | def  |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?application-id=123&include-all=true&limit=456&next=def | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 123            | true        | 456   | def  |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state"
 but was: "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.crypto.Address;
import com.algorand.algosdk.v2.client.common.IndexerClient;
import com.algorand.algosdk.v2.client.indexer.LookupAccountAppLocalStates;
import com.sun.net.httpserver.HttpServer;
import io.cucumber.java.After;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.TimeUnit;

import static org.assertj.core.api.Assertions.assertThat;

public class IndexerAccountAppLocalStatesSteps {
    private final BlockingQueue<URI> requests = new LinkedBlockingQueue<>();
    private HttpServer server;
    private IndexerClient indexer;
    private String requestUrl;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            try {
                requests.add(exchange.getRequestURI());
                byte[] body = "{}".getBytes(StandardCharsets.UTF_8);
                exchange.getResponseHeaders().set("Content-Type", "application/json");
                exchange.sendResponseHeaders(200, body.length);
                exchange.getResponseBody().write(body);
            } finally {
                exchange.close();
            }
        });
        server.start();
        indexer = new IndexerClient("http://127.0.0.1", server.getAddress().getPort(), "");
    }

    @When("we make a LookupAccountAppLocalStates call with accountID {string} applicationID {long} includeAll {string} limit {long} next {string}")
    public void lookupAccountAppLocalStates(String accountId, long applicationId,
                                           String includeAll, long limit, String next) throws Exception {
        LookupAccountAppLocalStates query = indexer.lookupAccountAppLocalStates(new Address(accountId));
        if (applicationId != 0) {
            query.applicationId(applicationId);
        }
        if (Boolean.parseBoolean(includeAll)) {
            query.includeAll(true);
        }
        if (limit != 0) {
            query.limit(limit);
        }
        if (!next.isEmpty()) {
            query.next(next);
        }

        // Inspect query parameters before execute() materializes the endpoint path.
        requestUrl = query.getRequestUrl();
        assertThat(query.execute().code()).isEqualTo(200);
    }

    @Then("expect the path used to be {string}")
    public void expectThePathUsedToBe(String path) throws Exception {
        URI expected = URI.create(path);
        URI actual = requests.poll(5, TimeUnit.SECONDS);
        assertThat(actual).as("recorded SDK request").isNotNull();
        assertThat(actual.getRawPath()).isEqualTo(expected.getRawPath());
        assertThat(queryParameters(actual))
                .containsExactlyInAnyOrderElementsOf(queryParameters(expected));
        assertThat(queryParameters(URI.create(requestUrl)))
                .containsExactlyInAnyOrderElementsOf(queryParameters(expected));
        assertThat(requests).isEmpty();
    }

    private static List<String> queryParameters(URI uri) {
        String query = uri.getRawQuery();
        return query == null || query.isEmpty()
                ? Collections.emptyList() : Arrays.asList(query.split("&"));
    }

    @After
    public void stopMockServer() {
        if (server != null) {
            server.stop(0);
        }
    }
}
```

## C383

- instance: `python-docx/features/doc-add-table.feature:7` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:245` (ReturnValue) `return f"  <w:tr>\n{cls._tcs_xml(col_count, col_width)}  </w:tr>\n" * row_count` → `return None`

Kịch bản:
```gherkin
  Scenario: Add a table specifying only row and column count
    Given a blank document
     When I add a 2 x 2 table specifying only row and column count
     Then the document contains a 2 x 2 table
      And table.style is styles['Normal Table']
      And the width of each column is 3.0 inches
      And the width of each cell is 3.0 inches
```

Bước trượt trên code đúng:
- `table.style is styles['Normal Table']` → failed: `'NoneType' object has no attribute 'style'`
- `the width of each column is 3.0 inches` → skipped: `None`
- `the width of each cell is 3.0 inches` → skipped: `None`

Code test:
`None`
```
from behave import given, when, then

from docx import Document
from docx.shared import Inches


@given("a blank document")
def given_blank_document(context):
    context.document = Document()


@when("I add a {rows:d} x {cols:d} table specifying only row and column count")
def when_add_table(context, rows, cols):
    context.document.add_table(rows=rows, cols=cols)


@then("the document contains a {rows:d} x {cols:d} table")
def then_document_contains_table(context, rows, cols):
    tables = context.document.tables
    assert len(tables) == 1, f"Expected one table, got {len(tables)}"
    context.table = tables[0]
    actual_rows = len(context.table.rows)
    actual_cols = len(context.table.columns)
    assert actual_rows == rows, f"Expected {rows} rows, got {actual_rows}"
    assert actual_cols == cols, f"Expected {cols} columns, got {actual_cols}"


@then("table.style is styles['{style_name}']")
def then_table_style(context, style_name):
    actual = context.table.style
    expected = context.document.styles[style_name]
    assert actual == expected, f"Expected table style {style_name!r}, got {actual!r}"


@then("the width of each column is {width:f} inches")
def then_column_widths(context, width):
    expected = Inches(width)
    for index, column in enumerate(context.table.columns):
        actual = column.width
        assert actual == expected, (
            f"Column {index}: expected {width} inches ({expected} EMU), got {actual} EMU"
        )


@then("the width of each cell is {width:f} inches")
def then_cell_widths(context, width):
    expected = Inches(width)
    for row_index, row in enumerate(context.table.rows):
        for col_index, cell in enumerate(row.cells):
            actual = cell.width
            assert actual == expected, (
                f"Cell ({row_index}, {col_index}): expected {width} inches "
                f"({expected} EMU), got {actual} EMU"
            )
```

## C374

- instance: `python-docx/features/tbl-cell-access.feature:6` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:479` (NegateConditional) `is` → `is not`

Kịch bản:
```gherkin
  Scenario Outline: Access cell sequence of a row
     Given a 3x3 table having <span-state>
      Then the row cells text is <expected-text>

    Examples: Reported row cell contents
      | span-state         | expected-text     |
      | only uniform cells | 1 2 3 4 5 6 7 8 9 |
      | a horizontal span  | 1 2 3 4 4 6 7 8 9 |
      | a vertical span    | 1 2 3 4 5 6 7 5 9 |
      | a combined span    | 1 2 3 4 4 6 4 4 9 |
```

Bước trượt trên code đúng:
- `the row cells text is 1 2 3 4 5 6 7 8 9` → failed: `'NoneType' object has no attribute 'rows'`

Code test:
`None`
```
from pathlib import Path

from behave import given, then
from docx import Document


@given("a 3x3 table having {span_state}")
def given_table_with_span_state(context, span_state):
    table_index = {
        "only uniform cells": 0,
        "a horizontal span": 1,
        "a vertical span": 2,
        "a combined span": 3,
    }[span_state]
    fixture = Path(__file__).parent / "test_files" / "tbl-cell-access.docx"
    context.document = Document(str(fixture))
    context.table = context.document.tables[table_index]


@then("the row cells text is {expected_text}")
def then_row_cells_text(context, expected_text):
    actual_text = " ".join(
        cell.text for row in context.table.rows for cell in row.cells
    )
    assert actual_text == expected_text, (
        f"Expected row cells text {expected_text!r}, got {actual_text!r}"
    )
```

## C539

- instance: `python-docx/features/tbl-cell-access.feature:18` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/table.py:176` (ConditionalBoundary) `>` → `>=`

Kịch bản:
```gherkin
  Scenario Outline: Access cell sequence of a column
     Given a 3x3 table having <span-state>
      Then the column cells text is <expected-text>

    Examples: Reported column cell contents
      | span-state         | expected-text     |
      | only uniform cells | 1 4 7 2 5 8 3 6 9 |
      | a horizontal span  | 1 4 7 2 4 8 3 6 9 |
      | a vertical span    | 1 4 7 2 5 5 3 6 9 |
      | a combined span    | 1 4 4 2 4 4 3 6 9 |
```

Bước trượt trên code đúng:
- `the column cells text is 1 4 7 2 5 8 3 6 9` → failed: `'NoneType' object has no attribute 'columns'`

Code test:
`None`
```
"""Steps for accessing the cell sequence of a table column."""

from pathlib import Path

from behave import given, then

from docx import Document


@given("a 3x3 table having {span_state}")
def given_a_3x3_table_having_span_state(context, span_state):
    table_index = {
        "only uniform cells": 0,
        "a horizontal span": 1,
        "a vertical span": 2,
        "a combined span": 3,
    }[span_state]
    fixture = Path(__file__).parent / "test_files" / "tbl-cell-access.docx"
    context.document = Document(str(fixture))
    context.table = context.document.tables[table_index]


@then("the column cells text is {expected_text}")
def then_the_column_cells_text_is(context, expected_text):
    actual_text = " ".join(
        cell.text for column in context.table.columns for cell in column.cells
    )
    assert actual_text == expected_text, (
        f"expected column cells text {expected_text!r}, got {actual_text!r}"
    )
```

## C463

- instance: `python-docx/features/tbl-style.feature:18` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/styles/styles.py:71` (NegateConditional) `is` → `is not`

Kịch bản:
```gherkin
  Scenario Outline: Apply a table style
    Given a table having <style> style
     When I assign <value> to table.style
     Then table.style is styles['<style-name>']

    Examples: Character style transitions
      | style       | value                  | style-name   |
      | no explicit | Table Grid             | Table Grid   |
      | no explicit | styles['Table Grid']   | Table Grid   |
      | Table Grid  | Normal Table           | Normal Table |
      | Table Grid  | styles['Normal Table'] | Normal Table |
      | Table Grid  | None                   | Normal Table |
```

Bước trượt trên code đúng:
- `I assign Table Grid to table.style` → failed: `'NoneType' object has no attribute 'style'`
- `table.style is styles['Table Grid']` → skipped: `None`

Code test:
`None`
```
from pathlib import Path

from behave import given, then, when

from docx import Document


@given("a table having {style} style")
def given_table_having_style(context, style):
    fixture = Path(__file__).parent / "test_files" / "tbl-having-applied-style.docx"
    context.document = Document(str(fixture))
    table_index = {"no explicit": 0, "Table Grid": 1}
    context.table = context.document.tables[table_index[style]]


@when("I assign {value} to table.style")
def when_assign_table_style(context, value):
    if value == "None":
        style = None
    elif value.startswith("styles['") and value.endswith("']"):
        style = context.document.styles[value[len("styles['") : -2]]
    else:
        style = value
    context.table.style = style


@then("table.style is styles['{style_name}']")
def then_table_style_is(context, style_name):
    actual = context.table.style
    expected = context.document.styles[style_name]
    assert actual == expected, (
        f"Expected table style {style_name!r}, got {getattr(actual, 'name', None)!r}"
    )
```

## C491

- instance: `python-docx/features/tbl-item-access.feature:16` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/table.py:102` (ReturnValue) `return _Columns(self._tbl, self)` → `return None`

Kịch bản:
```gherkin
  Scenario: Access table column collection
     Given a table having two columns
      Then I can access the column collection of the table
       And the length of the column collection is 2
```

Bước trượt trên code đúng:
- `I can access the column collection of the table` → failed: `'NoneType' object has no attribute 'columns'`
- `the length of the column collection is 2` → skipped: `None`

Code test:
`None`
```
from behave import given, then

from docx import Document
from docx.table import _Columns


@given("a table having two columns")
def given_table_having_two_columns(context):
    context.document = Document()
    context.table = context.document.add_table(rows=1, cols=2)


@then("I can access the column collection of the table")
def then_access_column_collection(context):
    context.columns = context.table.columns
    assert isinstance(context.columns, _Columns), (
        "Expected a table column collection, got %r" % type(context.columns)
    )


@then("the length of the column collection is 2")
def then_column_collection_length_is_two(context):
    actual = len(context.columns)
    assert actual == 2, "Expected 2 columns, got %d" % actual
```

## C717

- instance: `python-docx/features/tbl-style.feature:7` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/styles.py:295` (NegateConditional) `==` → `!=`

Kịch bản:
```gherkin
  Scenario Outline: Get the style of a table
    Given a table having <style> style
     Then table.style is styles['<value>']

    Examples: Table styles
      | style                    | value                  |
      | no explicit              | Normal Table           |
      | Table Grid               | Table Grid             |
      | Light Shading - Accent 1 | Light Shading Accent 1 |
```

Bước trượt trên code đúng:
- `table.style is styles['Normal Table']` → failed: `'NoneType' object has no attribute 'style'`

Code test:
`None`
```
"""Steps for querying a table's style from an existing document."""

from pathlib import Path

from behave import given, then
from docx import Document


@given("a table having {style} style")
def given_table_having_style(context, style):
    fixture = Path(__file__).parent / "test_files" / "tbl-having-applied-style.docx"
    context.document = Document(str(fixture))
    # The fixture contains these three tables in document order.
    table_index = {
        "no explicit": 0,
        "Table Grid": 1,
        "Light Shading - Accent 1": 2,
    }[style]
    context.table = context.document.tables[table_index]


@then("table.style is styles['{value}']")
def then_table_style_is_named_style(context, value):
    actual = context.table.style
    expected = context.document.styles[value]
    assert actual == expected, (
        f"Expected table.style to equal styles[{value!r}], got {actual!r}"
    )
```

## C918

- instance: `python-docx/features/doc-add-table.feature:7` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/styles/styles.py:93` (NegateConditional) `is` → `is not`

Kịch bản:
```gherkin
  Scenario: Add a table specifying only row and column count
    Given a blank document
     When I add a 2 x 2 table specifying only row and column count
     Then the document contains a 2 x 2 table
      And table.style is styles['Normal Table']
      And the width of each column is 3.0 inches
      And the width of each cell is 3.0 inches
```

Bước trượt trên code đúng:
- `table.style is styles['Normal Table']` → failed: `'NoneType' object has no attribute 'style'`
- `the width of each column is 3.0 inches` → skipped: `None`
- `the width of each cell is 3.0 inches` → skipped: `None`

Code test:
`None`
```
"""Steps for adding a table using only its row and column counts."""

from behave import given, then, when

from docx import Document
from docx.shared import Inches


@given("a blank document")
def given_a_blank_document(context):
    context.document = Document()


@when("I add a {rows:d} x {cols:d} table specifying only row and column count")
def when_add_table_with_counts(context, rows, cols):
    context.table = context.document.add_table(rows=rows, cols=cols)


@then("the document contains a {rows:d} x {cols:d} table")
def then_document_contains_table(context, rows, cols):
    tables = context.document.tables
    assert len(tables) == 1, f"Expected one table, got {len(tables)}"
    context.table = tables[0]
    actual_rows = len(context.table.rows)
    actual_cols = len(context.table.columns)
    assert actual_rows == rows, f"Expected {rows} rows, got {actual_rows}"
    assert actual_cols == cols, f"Expected {cols} columns, got {actual_cols}"


@then("table.style is styles['{style_name}']")
def then_table_has_style(context, style_name):
    expected = context.document.styles[style_name]
    actual = context.table.style
    assert actual == expected, f"Expected style {style_name!r}, got {actual!r}"


@then("the width of each column is {width:f} inches")
def then_each_column_has_width(context, width):
    expected = Inches(width)
    for index, column in enumerate(context.table.columns):
        actual = column.width
        assert actual == expected, (
            f"Column {index}: expected {width} inches ({expected} EMU), "
            f"got {actual!r} EMU"
        )


@then("the width of each cell is {width:f} inches")
def then_each_cell_has_width(context, width):
    expected = Inches(width)
    for row_index, row in enumerate(context.table.rows):
        for col_index, cell in enumerate(row.cells):
            actual = cell.width
            assert actual == expected, (
                f"Cell ({row_index}, {col_index}): expected {width} inches "
                f"({expected} EMU), got {actual!r} EMU"
            )
```

## C571

- instance: `python-docx/features/tbl-item-access.feature:6` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/table.py:117` (ReturnValue) `return _Rows(self._tbl, self)` → `return None`

Kịch bản:
```gherkin
  Scenario: Access table row collection
     Given a table having two rows
      Then I can access the row collection of the table
       And the length of the row collection is 2
```

Bước trượt trên code đúng:
- `I can access the row collection of the table` → failed: `'NoneType' object has no attribute 'rows'`
- `the length of the row collection is 2` → skipped: `None`

Code test:
`None`
```
from behave import given, then

from docx import Document
from docx.table import _Rows


@given("a table having two rows")
def given_table_having_two_rows(context):
    context.document = Document()
    context.table = context.document.add_table(rows=2, cols=1)


@then("I can access the row collection of the table")
def then_access_table_row_collection(context):
    context.rows = context.table.rows
    assert isinstance(context.rows, _Rows), (
        f"Expected a _Rows collection, got {type(context.rows).__name__}"
    )


@then("the length of the row collection is {count:d}")
def then_row_collection_length(context, count):
    actual = len(context.rows)
    assert actual == count, f"Expected {count} rows, got {actual}"
```

## C384

- instance: `algorand-sdk/features/unit/v2indexerclient_paths.feature:262` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/indexer/LookupAccountCreatedAssets.java:93` (MethodCallRemoval) `addPathSegment(String.valueOf("v2"));` → `;`

Kịch bản:
```gherkin
  Scenario Outline: LookupAccountCreatedAssets path
    When we make a LookupAccountCreatedAssets call with accountID "<account-id>" assetID <asset-id> includeAll "<include-all>" limit <limit> next "<next>"
    Then expect the path used to be "<path>"

    Examples:
      | path                                                                             | account-id | asset-id | include-all | limit | next |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets                                                  | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0        | false       | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?asset-id=123                                     | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 123      | false       | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?include-all=true                                 | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0        | true        | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?limit=123                                        | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0        | false       | 123   |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?next=def                                         | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0        | false       | 0     | def  |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets?asset-id=123&include-all=true&limit=456&next=def | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 123      | true        | 456   | def  |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets"
 but was: "/v2/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/created-assets"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.crypto.Address;
import com.algorand.algosdk.unit.utils.TestingUtils;
import com.algorand.algosdk.v2.client.common.IndexerClient;
import com.algorand.algosdk.v2.client.indexer.LookupAccountCreatedAssets;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import static org.assertj.core.api.Assertions.assertThat;

public class IndexerCreatedAssetsPathSteps {
    private IndexerClient client;
    private String requestUrl;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() {
        // Path tests inspect the SDK's generated URL without sending HTTP requests.
        client = new IndexerClient("http://localhost/v2", 8080, "");
        requestUrl = null;
    }

    @When("we make a LookupAccountCreatedAssets call with accountID {string} assetID {long} includeAll {string} limit {long} next {string}")
    public void lookupAccountCreatedAssets(String accountId, long assetId,
                                          String includeAll, long limit,
                                          String next) throws Exception {
        LookupAccountCreatedAssets query = client.lookupAccountCreatedAssets(new Address(accountId));
        if (assetId != 0) {
            query.assetId(assetId);
        }
        if (Boolean.parseBoolean(includeAll)) {
            query.includeAll(true);
        }
        if (limit != 0) {
            query.limit(limit);
        }
        if (!next.isEmpty()) {
            query.next(next);
        }
        requestUrl = query.getRequestUrl();
    }

    @Then("expect the path used to be {string}")
    public void expectThePathUsedToBe(String expectedPath) {
        assertThat(requestUrl).as("generated request URL").isNotNull();
        TestingUtils.verifyPathUrls(requestUrl, expectedPath);
    }
}
```

## C892

- instance: `python-docx/features/tbl-item-access.feature:21` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/table.py:365` (ReturnValue) `return _Column(gridCol, self)` → `return None`

Kịch bản:
```gherkin
  Scenario: Access column in column collection
     Given a column collection having two columns
      Then I can iterate over the column collection
       And I can access a collection column by index
```

Bước trượt trên code đúng:
- `I can iterate over the column collection` → failed: `Column belongs to the wrong table`
- `I can access a collection column by index` → skipped: `None`

Code test:
`None`
```
from behave import given, then

from docx import Document
from docx.table import _Column


@given("a column collection having two columns")
def given_column_collection_having_two_columns(context):
    context.document = Document()
    context.table = context.document.add_table(rows=2, cols=2)
    context.expected_columns = (("left top", "left bottom"),
                                ("right top", "right bottom"))
    for column_index, texts in enumerate(context.expected_columns):
        for row_index, text in enumerate(texts):
            context.table.cell(row_index, column_index).text = text
    context.columns = context.table.columns


@then("I can iterate over the column collection")
def then_iterate_over_column_collection(context):
    columns = list(context.columns)
    assert len(columns) == 2, "Expected two columns, got %d" % len(columns)
    for column, expected_texts in zip(columns, context.expected_columns):
        assert isinstance(column, _Column), "Iteration must yield column objects"
        assert column.table is context.table, "Column belongs to the wrong table"
        actual_texts = tuple(cell.text for cell in column.cells)
        assert actual_texts == expected_texts, (
            "Expected column %r, got %r" % (expected_texts, actual_texts)
        )


@then("I can access a collection column by index")
def then_access_collection_column_by_index(context):
    for index, expected_texts in enumerate(context.expected_columns):
        column = context.columns[index]
        assert isinstance(column, _Column), (
            "Index %d must return a column object" % index
        )
        assert column.table is context.table, "Column belongs to the wrong table"
        actual_texts = tuple(cell.text for cell in column.cells)
        assert actual_texts == expected_texts, (
            "Index %d: expected %r, got %r" % (index, expected_texts, actual_texts)
        )
```

## C368

- instance: `python-docx/features/doc-add-table.feature:16` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/document.py:239` (ReturnValue) `return Emu(page_width - left_margin - right_margin)` → `return None`

Kịch bản:
```gherkin
  Scenario: Add a table specifying style
    Given a document having built-in styles
     When I add a 2 x 2 table specifying style 'Table Grid'
     Then the document contains a 2 x 2 table
      And table.style is styles['Table Grid']
```

Bước trượt trên code đúng:
- `table.style is styles['Table Grid']` → failed: `'NoneType' object has no attribute 'style'`

Code test:
`None`
```
from behave import given, when, then

from docx import Document


@given("a document having built-in styles")
def given_document_having_builtin_styles(context):
    context.document = Document()


@when("I add a {rows:d} x {cols:d} table specifying style '{style_name}'")
def when_add_table_specifying_style(context, rows, cols, style_name):
    context.document.add_table(rows=rows, cols=cols, style=style_name)


@then("the document contains a {rows:d} x {cols:d} table")
def then_document_contains_table(context, rows, cols):
    tables = context.document.tables
    assert len(tables) == 1, f"Expected one table, got {len(tables)}"
    context.table = tables[0]
    row_count = len(context.table.rows)
    col_count = len(context.table.columns)
    assert row_count == rows, f"Expected {rows} rows, got {row_count}"
    assert col_count == cols, f"Expected {cols} columns, got {col_count}"


@then("table.style is styles['{style_name}']")
def then_table_has_style(context, style_name):
    expected_style = context.document.styles[style_name]
    assert context.table.style == expected_style, (
        f"Expected table.style to equal styles[{style_name!r}]"
    )
```

## C564

- instance: `python-docx/features/tbl-cell-access.feature:18` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:836` (NegateConditional) `is` → `is not`

Kịch bản:
```gherkin
  Scenario Outline: Access cell sequence of a column
     Given a 3x3 table having <span-state>
      Then the column cells text is <expected-text>

    Examples: Reported column cell contents
      | span-state         | expected-text     |
      | only uniform cells | 1 4 7 2 5 8 3 6 9 |
      | a horizontal span  | 1 4 7 2 4 8 3 6 9 |
      | a vertical span    | 1 4 7 2 5 5 3 6 9 |
      | a combined span    | 1 4 4 2 4 4 3 6 9 |
```

Bước trượt trên code đúng:
- `the column cells text is 1 4 7 2 5 8 3 6 9` → failed: `'NoneType' object has no attribute 'columns'`

Code test:
`None`
```
from pathlib import Path

from behave import given, then
from docx import Document


@given("a 3x3 table having {span_state}")
def given_table_with_span_state(context, span_state):
    table_indices = {
        "only uniform cells": 0,
        "a horizontal span": 1,
        "a vertical span": 2,
        "a combined span": 3,
    }
    fixture_path = Path(__file__).parent / "test_files" / "tbl-cell-access.docx"
    context.document = Document(str(fixture_path))
    context.table = context.document.tables[table_indices[span_state]]


@then("the column cells text is {expected_text}")
def then_column_cells_text(context, expected_text):
    actual_text = " ".join(
        cell.text
        for column in context.table.columns
        for cell in column.cells
    )
    assert actual_text == expected_text, (
        f"Expected column cells text {expected_text!r}, got {actual_text!r}"
    )
```

## C255

- instance: `algorand-sdk/features/unit/v2algodclient_paths.feature:94` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/algod/GetApplicationBoxes.java:69` (MethodCallRemoval) `addPathSegment(String.valueOf("v2"));` → `;`

Kịch bản:
```gherkin
  Scenario Outline: GetApplicationBoxes
    When we make a GetApplicationBoxes call for applicationID <application-id> with max <max>
    Then expect the path used to be "<path>"
    Examples:
      | path                              | application-id | max |
      | /v2/applications/1234/boxes       | 1234           | 0   |
      | /v2/applications/1234/boxes?max=2 | 1234           | 2   |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/applications/1234/boxes"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/applications/1234/boxes"
 but was: "/v2/v2/applications/1234/boxes"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.unit.utils.ClientMocker;
import com.algorand.algosdk.unit.utils.TestingUtils;
import com.algorand.algosdk.v2.client.algod.GetApplicationBoxes;
import com.algorand.algosdk.v2.client.common.AlgodClient;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import static org.assertj.core.api.Assertions.assertThat;

public class GetApplicationBoxesPathSteps {
    private AlgodClient client;
    private GetApplicationBoxes request;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws IllegalAccessException {
        client = new AlgodClient("http://localhost/v2", 4001, "test-token");
        ClientMocker.infect(client);
    }

    @When("we make a GetApplicationBoxes call for applicationID {long} with max {long}")
    public void getApplicationBoxes(long applicationId, long max) {
        request = client.GetApplicationBoxes(applicationId);
        // A zero in the examples means the optional parameter is omitted.
        if (max != 0) {
            request.max(max);
        }
    }

    @Then("expect the path used to be {string}")
    public void expectPath(String expectedPath) {
        assertThat(request).isNotNull();
        TestingUtils.verifyPathUrls(request.getRequestUrl(), expectedPath);
    }
}
```

## C380

- instance: `python-docx/features/doc-add-table.feature:7` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/styles/styles.py:93` (NegateConditional) `is` → `is not`

Kịch bản:
```gherkin
  Scenario: Add a table specifying only row and column count
    Given a blank document
     When I add a 2 x 2 table specifying only row and column count
     Then the document contains a 2 x 2 table
      And table.style is styles['Normal Table']
      And the width of each column is 3.0 inches
      And the width of each cell is 3.0 inches
```

Bước trượt trên code đúng:
- `table.style is styles['Normal Table']` → failed: `'NoneType' object has no attribute 'style'`
- `the width of each column is 3.0 inches` → skipped: `None`
- `the width of each cell is 3.0 inches` → skipped: `None`

Code test:
`None`
```
from behave import given, when, then

from docx import Document
from docx.shared import Inches


@given("a blank document")
def given_a_blank_document(context):
    context.document = Document()


@when("I add a {rows:d} x {cols:d} table specifying only row and column count")
def when_add_table_with_counts(context, rows, cols):
    context.table = context.document.add_table(rows=rows, cols=cols)


@then("the document contains a {rows:d} x {cols:d} table")
def then_document_contains_table(context, rows, cols):
    tables = context.document.tables
    assert len(tables) == 1, f"Expected one table, got {len(tables)}"
    table = tables[0]
    assert len(table.rows) == rows, f"Expected {rows} rows, got {len(table.rows)}"
    assert len(table.columns) == cols, f"Expected {cols} columns, got {len(table.columns)}"
    context.table = table


@then("table.style is styles['{style_name}']")
def then_table_has_style(context, style_name):
    expected = context.document.styles[style_name]
    actual = context.table.style
    assert actual == expected, f"Expected table style {style_name!r}, got {actual!r}"


@then("the width of each column is {width:f} inches")
def then_each_column_has_width(context, width):
    expected = Inches(width)
    for index, column in enumerate(context.table.columns):
        actual = column.width
        assert actual == expected, (
            f"Column {index}: expected width {expected} EMU, got {actual}"
        )


@then("the width of each cell is {width:f} inches")
def then_each_cell_has_width(context, width):
    expected = Inches(width)
    for row_index, row in enumerate(context.table.rows):
        for col_index, cell in enumerate(row.cells):
            actual = cell.width
            assert actual == expected, (
                f"Cell ({row_index}, {col_index}): "
                f"expected width {expected} EMU, got {actual}"
            )
```

## C578

- instance: `python-docx/features/tbl-style.feature:7` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/styles/styles.py:71` (NegateConditional) `is` → `is not`

Kịch bản:
```gherkin
  Scenario Outline: Get the style of a table
    Given a table having <style> style
     Then table.style is styles['<value>']

    Examples: Table styles
      | style                    | value                  |
      | no explicit              | Normal Table           |
      | Table Grid               | Table Grid             |
      | Light Shading - Accent 1 | Light Shading Accent 1 |
```

Bước trượt trên code đúng:
- `table.style is styles['Normal Table']` → failed: `'NoneType' object has no attribute 'style'`

Code test:
`None`
```
from pathlib import Path

from behave import given, then
from docx import Document


@given("a table having {style} style")
def given_table_having_style(context, style):
    fixture = Path(__file__).parent / "test_files" / "tbl-having-applied-style.docx"
    context.document = Document(str(fixture))
    # The fixture contains these three table states in document order.
    table_index = {
        "no explicit": 0,
        "Table Grid": 1,
        "Light Shading - Accent 1": 2,
    }[style]
    context.table = context.document.tables[table_index]


@then("table.style is styles['{value}']")
def then_table_style_is_document_style(context, value):
    actual = context.table.style
    expected = context.document.styles[value]
    assert actual == expected, (
        f"Expected table.style to equal styles[{value!r}], got {actual!r}"
    )
```

## C904

- instance: `algorand-sdk/features/unit/v2algodclient_paths.feature:58` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/common/Client.java:36` (NegateConditional) `!=` → `==`

Kịch bản:
```gherkin
  Scenario Outline: Get Block, header-only
    When we make a Get Block call for round <round> with format "<format>" and header-only "<header-only>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                            | round | format   | header-only  |
      | /v2/blocks/123?format=msgpack&header-only=true  | 123   | msgpack  | true         |
      | /v2/blocks/123?format=msgpack                   | 123   | msgpack  | false        |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/blocks/123?format=msgpack"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/blocks/123?format=msgpack"
 but was: "/v2/blocks/123?format=msgpack&header-only=false"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.v2.client.algod.GetBlock;
import com.algorand.algosdk.v2.client.common.AlgodClient;
import com.sun.net.httpserver.HttpServer;
import io.cucumber.java.After;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.net.InetSocketAddress;
import java.net.URI;
import java.util.Queue;
import java.util.concurrent.ConcurrentLinkedQueue;

import static org.assertj.core.api.Assertions.assertThat;

public class GetBlockHeaderOnlyPathSteps {
    private final Queue<String> recordedPaths = new ConcurrentLinkedQueue<>();
    private HttpServer server;
    private AlgodClient client;
    private GetBlock request;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            try {
                recordedPaths.add(exchange.getRequestURI().toASCIIString());
                // An empty MessagePack map; response contents are outside this scenario.
                byte[] body = {(byte) 0x80};
                exchange.getResponseHeaders().set("Content-Type", "application/msgpack");
                exchange.sendResponseHeaders(200, body.length);
                exchange.getResponseBody().write(body);
            } finally {
                exchange.close();
            }
        });
        server.start();
        client = new AlgodClient("http://127.0.0.1", server.getAddress().getPort(), "");
    }

    @When("we make a Get Block call for round {long} with format {string} and header-only {string}")
    public void getBlock(long round, String format, String headerOnly) throws Exception {
        // GetBlock fixes its wire format to msgpack and exposes no format setter.
        if (!"msgpack".equals(format)) {
            throw new IllegalArgumentException("Unsupported GetBlock format: " + format);
        }
        request = client.GetBlock(round).headerOnly(Boolean.valueOf(headerOnly));
        request.execute();
    }

    @Then("expect the path used to be {string}")
    public void expectPath(String expectedPath) {
        URI url = URI.create(request.getRequestUrl());
        String actualPath = url.getRawPath();
        if (url.getRawQuery() != null) {
            actualPath += "?" + url.getRawQuery();
        }
        assertThat(actualPath).isEqualTo(expectedPath);
        assertThat(recordedPaths).containsExactly(expectedPath);
    }

    @After
    public void stopMockServer() {
        if (server != null) {
            server.stop(0);
        }
    }
}
```

## C100

- instance: `python-docx/features/doc-add-table.feature:16` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/document.py:239` (ReturnValue) `return Emu(page_width - left_margin - right_margin)` → `return None`

Kịch bản:
```gherkin
  Scenario: Add a table specifying style
    Given a document having built-in styles
     When I add a 2 x 2 table specifying style 'Table Grid'
     Then the document contains a 2 x 2 table
      And table.style is styles['Table Grid']
```

Bước trượt trên code đúng:
- `table.style is styles['Table Grid']` → failed: `'NoneType' object has no attribute 'style'`

Code test:
`None`
```
from behave import given, when, then

from docx import Document


@given("a document having built-in styles")
def given_document_having_builtin_styles(context):
    context.document = Document()


@when("I add a {rows:d} x {cols:d} table specifying style '{style_name}'")
def when_add_table_specifying_style(context, rows, cols, style_name):
    context.table = context.document.add_table(rows, cols, style=style_name)


@then("the document contains a {rows:d} x {cols:d} table")
def then_document_contains_table(context, rows, cols):
    tables = context.document.tables
    assert len(tables) == 1, "expected one table, got %d" % len(tables)
    context.table = tables[0]
    actual_rows = len(context.table.rows)
    actual_cols = len(context.table.columns)
    assert actual_rows == rows, "expected %d rows, got %d" % (rows, actual_rows)
    assert actual_cols == cols, "expected %d columns, got %d" % (cols, actual_cols)


@then("table.style is styles['{style_name}']")
def then_table_has_specified_style(context, style_name):
    expected_style = context.document.styles[style_name]
    assert context.table.style == expected_style, (
        "table style does not match styles[%r]" % style_name
    )
```

## C505

- instance: `algorand-sdk/features/unit/v2algodclient_paths.feature:58` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/common/Query.java:36` (ReturnValue) `return getRequestUrl(client.port, client.host);` → `return null;`

Kịch bản:
```gherkin
  Scenario Outline: Get Block, header-only
    When we make a Get Block call for round <round> with format "<format>" and header-only "<header-only>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                            | round | format   | header-only  |
      | /v2/blocks/123?format=msgpack&header-only=true  | 123   | msgpack  | true         |
      | /v2/blocks/123?format=msgpack                   | 123   | msgpack  | false        |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/blocks/123?format=msgpack"` → failed: `org.opentest4j.AssertionFailedError: [path recorded by the mock server] 
expected: "/v2/blocks/123?format=msgpack"
 but was: "/v2/blocks/123?format=msgpack&header-only=false"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.v2.client.algod.GetBlock;
import com.algorand.algosdk.v2.client.common.AlgodClient;
import com.sun.net.httpserver.HttpServer;
import io.cucumber.java.After;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.net.URI;

import static org.assertj.core.api.Assertions.assertThat;

public class GetBlockHeaderOnlySteps {
    private HttpServer server;
    private AlgodClient client;
    private GetBlock request;
    private volatile String recordedPath;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws IOException {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            recordedPath = exchange.getRequestURI().toASCIIString();
            byte[] body = {(byte) 0x80}; // Empty MessagePack map; response fields are irrelevant here.
            exchange.getResponseHeaders().set("Content-Type", "application/msgpack");
            exchange.sendResponseHeaders(200, body.length);
            try (OutputStream out = exchange.getResponseBody()) {
                out.write(body);
            } finally {
                exchange.close();
            }
        });
        server.start();
        client = new AlgodClient("http://127.0.0.1", server.getAddress().getPort(), "");
    }

    @When("we make a Get Block call for round {long} with format {string} and header-only {string}")
    public void getBlock(long round, String format, String headerOnly) throws Exception {
        // GetBlock fixes the wire format to msgpack and has no format setter.
        if (!"msgpack".equals(format)) {
            throw new IllegalArgumentException("Unsupported GetBlock format: " + format);
        }
        if (!"true".equals(headerOnly) && !"false".equals(headerOnly)) {
            throw new IllegalArgumentException("Invalid header-only Boolean: " + headerOnly);
        }
        request = client.GetBlock(round).headerOnly(Boolean.valueOf(headerOnly));
        request.execute();
    }

    @Then("expect the path used to be {string}")
    public void expectPath(String expectedPath) {
        assertThat(recordedPath).as("path recorded by the mock server").isEqualTo(expectedPath);

        String requestUrl = request.getRequestUrl();
        assertThat(requestUrl).as("GetBlock request URL").isNotNull();
        URI uri = URI.create(requestUrl);
        String path = uri.getRawPath();
        if (uri.getRawQuery() != null) {
            path += "?" + uri.getRawQuery();
        }
        assertThat(path).as("path returned by getRequestUrl()").isEqualTo(expectedPath);
    }

    @After
    public void stopMockServer() {
        if (server != null) {
            server.stop(0);
        }
    }
}
```

## C300

- instance: `python-docx/features/tbl-style.feature:18` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:214` (MethodCallRemoval) `tblPr._remove_tblStyle()` → `pass`

Kịch bản:
```gherkin
  Scenario Outline: Apply a table style
    Given a table having <style> style
     When I assign <value> to table.style
     Then table.style is styles['<style-name>']

    Examples: Character style transitions
      | style       | value                  | style-name   |
      | no explicit | Table Grid             | Table Grid   |
      | no explicit | styles['Table Grid']   | Table Grid   |
      | Table Grid  | Normal Table           | Normal Table |
      | Table Grid  | styles['Normal Table'] | Normal Table |
      | Table Grid  | None                   | Normal Table |
```

Bước trượt trên code đúng:
- `I assign Table Grid to table.style` → failed: `'NoneType' object has no attribute 'style'`
- `table.style is styles['Table Grid']` → skipped: `None`

Code test:
`None`
```
from pathlib import Path

from behave import given, then, when
from docx import Document


@given("a table having {style} style")
def given_table_having_style(context, style):
    fixture = Path(__file__).with_name("test_files") / "tbl-having-applied-style.docx"
    context.document = Document(str(fixture))
    table_index = {
        "no explicit": 0,
        "Table Grid": 1,
        "Light Shading - Accent 1": 2,
    }[style]
    context.table = context.document.tables[table_index]


@when("I assign {value} to table.style")
def when_assign_table_style(context, value):
    if value == "None":
        style_or_name = None
    elif value.startswith("styles['") and value.endswith("']"):
        style_or_name = context.document.styles[value[len("styles['") : -2]]
    else:
        style_or_name = value
    context.table.style = style_or_name


@then("table.style is styles['{style_name}']")
def then_table_style_is(context, style_name):
    expected = context.document.styles[style_name]
    actual = context.table.style
    assert actual == expected, (
        f"Expected table.style to equal styles[{style_name!r}], got {actual!r}"
    )
```

## C577

- instance: `python-docx/features/tbl-item-access.feature:21` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/table.py:384` (ReturnValue) `return tblGrid.gridCol_lst` → `return None`

Kịch bản:
```gherkin
  Scenario: Access column in column collection
     Given a column collection having two columns
      Then I can iterate over the column collection
       And I can access a collection column by index
```

Bước trượt trên code đúng:
- `I can iterate over the column collection` → failed: `column belongs to a different table`
- `I can access a collection column by index` → skipped: `None`

Code test:
`None`
```
"""Steps for accessing individual columns in a table column collection."""

from behave import given, then

from docx import Document
from docx.table import _Column


@given("a column collection having two columns")
def given_column_collection_having_two_columns(context):
    context.document = Document()
    context.table = context.document.add_table(rows=2, cols=2)
    context.expected_column_texts = (
        ("first column, first row", "first column, second row"),
        ("second column, first row", "second column, second row"),
    )
    for col_idx, texts in enumerate(context.expected_column_texts):
        for row_idx, text in enumerate(texts):
            context.table.cell(row_idx, col_idx).text = text
    context.columns = context.table.columns


@then("I can iterate over the column collection")
def then_can_iterate_over_column_collection(context):
    columns = [column for column in context.columns]
    assert len(columns) == 2, f"expected two columns, got {len(columns)}"
    for index, column in enumerate(columns):
        assert isinstance(column, _Column), f"item {index} is not a column"
        assert column.table is context.table, "column belongs to a different table"
        actual = tuple(cell.text for cell in column.cells)
        expected = context.expected_column_texts[index]
        assert actual == expected, f"column {index}: expected {expected!r}, got {actual!r}"


@then("I can access a collection column by index")
def then_can_access_collection_column_by_index(context):
    for index in (0, 1, -1, -2):
        column = context.columns[index]
        assert isinstance(column, _Column), f"item {index} is not a column"
        assert column.table is context.table, "column belongs to a different table"
        actual = tuple(cell.text for cell in column.cells)
        expected = context.expected_column_texts[index]
        assert actual == expected, f"column {index}: expected {expected!r}, got {actual!r}"

    for index in (2, -3):
        try:
            context.columns[index]
        except IndexError:
            pass
        else:
            assert False, f"expected IndexError for column index {index}"
```

## C415

- instance: `python-docx/features/tbl-item-access.feature:16` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/table.py:102` (ReturnValue) `return _Columns(self._tbl, self)` → `return None`

Kịch bản:
```gherkin
  Scenario: Access table column collection
     Given a table having two columns
      Then I can access the column collection of the table
       And the length of the column collection is 2
```

Bước trượt trên code đúng:
- `I can access the column collection of the table` → failed: `'NoneType' object has no attribute 'columns'`
- `the length of the column collection is 2` → skipped: `None`

Code test:
`None`
```
from behave import given, then

from docx import Document
from docx.table import _Columns


@given("a table having two columns")
def given_a_table_having_two_columns(context):
    context.document = Document()
    context.table = context.document.add_table(rows=1, cols=2)


@then("I can access the column collection of the table")
def then_access_the_column_collection(context):
    context.columns = context.table.columns
    assert isinstance(context.columns, _Columns), (
        f"Expected a column collection, got {context.columns!r}"
    )


@then("the length of the column collection is {count:d}")
def then_column_collection_length_is(context, count):
    actual = len(context.columns)
    assert actual == count, f"Expected {count} columns, got {actual}"
```

## C287

- instance: `algorand-sdk/features/unit/v2indexerclient_paths.feature:276` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/common/Client.java:58` (MethodCallRemoval) `httpUrlBuilder.addEncodedQueryParameter(encodedKey, encodedValue);` → `;`

Kịch bản:
```gherkin
  Scenario Outline: LookupAccountAppLocalStates path
    When we make a LookupAccountAppLocalStates call with accountID "<account-id>" applicationID <application-id> includeAll "<include-all>" limit <limit> next "<next>"
    Then expect the path used to be "<path>"

    Examples:
      | path                                                                                     | account-id | application-id | include-all | limit | next |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state                                                        | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | false       | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?application-id=123                                     | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 123            | false       | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?include-all=true                                       | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | true        | 0     |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?limit=123                                              | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | false       | 123   |      |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?next=def                                               | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 0              | false       | 0     | def  |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?application-id=123&include-all=true&limit=456&next=def | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q        | 123            | true        | 456   | def  |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?application-id=123&include-all=true&limit=456&next=def"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?application-id=123&include-all=true&limit=456&next=def"
 but was: "/v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/apps-local-state?next=def&include-all=true&limit=456&application-id=123"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.crypto.Address;
import com.algorand.algosdk.unit.utils.ClientMocker;
import com.algorand.algosdk.v2.client.common.IndexerClient;
import com.algorand.algosdk.v2.client.indexer.LookupAccountAppLocalStates;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.net.URI;

import static org.assertj.core.api.Assertions.assertThat;

public class LookupAccountAppLocalStatesPathSteps {
    private IndexerClient indexer;
    private String requestUrl;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws IllegalAccessException {
        indexer = new IndexerClient("http://localhost", 8080, "");
        ClientMocker.infect(indexer);
        requestUrl = null;
    }

    @When("we make a LookupAccountAppLocalStates call with accountID {string} applicationID {long} includeAll {string} limit {long} next {string}")
    public void lookupAccountAppLocalStates(String accountId, long applicationId,
                                           String includeAll, long limit, String next)
            throws Exception {
        LookupAccountAppLocalStates query = indexer.lookupAccountAppLocalStates(
                new Address(accountId));
        // In this outline, zero/false/empty values denote omitted optional filters.
        if (applicationId != 0) {
            query.applicationId(applicationId);
        }
        if (Boolean.parseBoolean(includeAll)) {
            query.includeAll(true);
        }
        if (limit != 0) {
            query.limit(limit);
        }
        if (!next.isEmpty()) {
            query.next(next);
        }
        // Inspect the SDK's generated request without needing a response fixture.
        requestUrl = query.getRequestUrl();
    }

    @Then("expect the path used to be {string}")
    public void expectPath(String expectedPath) {
        URI uri = URI.create(requestUrl);
        String actualPath = uri.getRawPath();
        if (uri.getRawQuery() != null) {
            actualPath += "?" + uri.getRawQuery();
        }
        assertThat(actualPath).isEqualTo(expectedPath);
    }
}
```

## C801

- instance: `python-docx/features/cmt-mutations.feature:33` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/blkcntnr.py:59` (ReturnValue) `return paragraph` → `return None`

Kịch bản:
```gherkin
  Scenario: Comment.add_paragraph() not specifying text or style
    Given a default Comment object
     When I assign paragraph = comment.add_paragraph()
     Then len(comment.paragraphs) == 2
      And paragraph.text == ""
      And paragraph.style == "CommentText"
      And comment.paragraphs[-1] == paragraph
```

Bước trượt trên code đúng:
- `comment.paragraphs[-1] == paragraph` → failed: `The returned paragraph is not the last paragraph in the comment`

Code test:
`None`
```
"""Steps for adding a comment paragraph with default arguments."""

from behave import given, when, then

from docx import Document


@given("a default Comment object")
def given_default_comment(context):
    context.document = Document()
    context.comment = context.document.comments.add_comment()


@when("I assign paragraph = comment.add_paragraph()")
def when_add_paragraph(context):
    context.paragraph = context.comment.add_paragraph()


@then("len(comment.paragraphs) == 2")
def then_comment_has_two_paragraphs(context):
    count = len(context.comment.paragraphs)
    assert count == 2, f"Expected 2 comment paragraphs, got {count}"


@then('paragraph.text == ""')
def then_paragraph_text_is_empty(context):
    text = context.paragraph.text
    assert text == "", f"Expected empty paragraph text, got {text!r}"


@then('paragraph.style == "CommentText"')
def then_paragraph_has_comment_text_style(context):
    # The scenario names the XML style ID, which may lack a styles-part entry.
    style = context.paragraph._p.style
    assert style == "CommentText", f"Expected CommentText style, got {style!r}"


@then("comment.paragraphs[-1] == paragraph")
def then_paragraph_is_last(context):
    last_paragraph = context.comment.paragraphs[-1]
    assert last_paragraph == context.paragraph, (
        "The returned paragraph is not the last paragraph in the comment"
    )
```

## C486

- instance: `python-docx/features/tbl-style.feature:7` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/styles.py:295` (NegateConditional) `==` → `!=`

Kịch bản:
```gherkin
  Scenario Outline: Get the style of a table
    Given a table having <style> style
     Then table.style is styles['<value>']

    Examples: Table styles
      | style                    | value                  |
      | no explicit              | Normal Table           |
      | Table Grid               | Table Grid             |
      | Light Shading - Accent 1 | Light Shading Accent 1 |
```

Bước trượt trên code đúng:
- `table.style is styles['Normal Table']` → failed: `'NoneType' object has no attribute 'style'`

Code test:
`None`
```
from pathlib import Path

from behave import given, then
from docx import Document


@given("a table having {style} style")
def given_a_table_having_style(context, style):
    fixture = Path(__file__).parent / "test_files" / "tbl-having-applied-style.docx"
    context.document = Document(str(fixture))
    table_index = {
        "no explicit": 0,
        "Table Grid": 1,
        "Light Shading - Accent 1": 2,
    }[style]
    context.table = context.document.tables[table_index]


@then("table.style is styles['{value}']")
def then_table_style_is_document_style(context, value):
    expected_style = context.document.styles[value]
    actual_style = context.table.style
    assert actual_style == expected_style, (
        f"Expected table style {value!r}, got "
        f"{actual_style.name if actual_style is not None else None!r}"
    )
```

## C648

- instance: `python-docx/features/tbl-merge-cells.feature:18` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:76` (ReturnValue) `return 0` → `return None`

Kịch bản:
```gherkin
  Scenario Outline: Merge horizontal span with other cell
     Given a 3x3 table having a horizontal span
      When I merge from cell <origin> to cell <other>
      Then the row cells text is <expected-text>

    Examples: Reported row cell contents
      | origin | other | expected-text                     |
      |    4   |   8   | 1 2 3 4\7\8 4\7\8 6 4\7\8 4\7\8 9 |
      |    4   |   6   | 1 2 3 4\6 4\6 4\6 7 8 9           |
      |    2   |   4   | 1\2\4 1\2\4 3 1\2\4 1\2\4 6 7 8 9 |
```

Bước trượt trên code đúng:
- `I merge from cell 4 to cell 8` → failed: `'NoneType' object has no attribute 'cell'`
- `the row cells text is 1 2 3 4\7\8 4\7\8 6 4\7\8 4\7\8 9` → skipped: `None`

Code test:
`None`
```
"""Steps for merging an existing horizontal span with another cell."""

from behave import given, when, then
from docx import Document


@given("a 3x3 table having a horizontal span")
def given_table_with_horizontal_span(context):
    context.document = Document()
    table = context.document.add_table(rows=3, cols=3)
    for number in range(1, 10):
        row, col = divmod(number - 1, 3)
        # Grid position 5 belongs to the span starting at position 4.
        table.cell(row, col).text = str(number) if number != 5 else ""
    table.cell(1, 0).merge(table.cell(1, 1))
    context.table = table


@when("I merge from cell {origin:d} to cell {other:d}")
def when_merge_cells(context, origin, other):
    origin_row, origin_col = divmod(origin - 1, 3)
    other_row, other_col = divmod(other - 1, 3)
    origin_cell = context.table.cell(origin_row, origin_col)
    other_cell = context.table.cell(other_row, other_col)
    origin_cell.merge(other_cell)


@then("the row cells text is {expected_text}")
def then_row_cells_text(context, expected_text):
    expected = [text.replace("\\", "\n") for text in expected_text.split()]
    actual = [cell.text for row in context.table.rows for cell in row.cells]
    assert actual == expected, f"Expected row cell texts {expected!r}, got {actual!r}"
```

## C812

- instance: `python-docx/features/tbl-merge-cells.feature:18` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:76` (ReturnValue) `return 0` → `return None`

Kịch bản:
```gherkin
  Scenario Outline: Merge horizontal span with other cell
     Given a 3x3 table having a horizontal span
      When I merge from cell <origin> to cell <other>
      Then the row cells text is <expected-text>

    Examples: Reported row cell contents
      | origin | other | expected-text                     |
      |    4   |   8   | 1 2 3 4\7\8 4\7\8 6 4\7\8 4\7\8 9 |
      |    4   |   6   | 1 2 3 4\6 4\6 4\6 7 8 9           |
      |    2   |   4   | 1\2\4 1\2\4 3 1\2\4 1\2\4 6 7 8 9 |
```

Bước trượt trên code đúng:
- `I merge from cell 4 to cell 8` → failed: `'NoneType' object has no attribute 'cell'`
- `the row cells text is 1 2 3 4\7\8 4\7\8 6 4\7\8 4\7\8 9` → skipped: `None`

Code test:
`None`
```
"""Steps for merging an existing horizontal table-cell span."""

from pathlib import Path

from behave import given, when, then
from docx import Document


@given("a 3x3 table having a horizontal span")
def given_table_with_horizontal_span(context):
    fixture = Path(__file__).resolve().parent / "test_files" / "tbl-cell-access.docx"
    context.document = Document(str(fixture))
    context.table = context.document.tables[1]


@when("I merge from cell {origin:d} to cell {other:d}")
def when_merge_cells(context, origin, other):
    # Cell numbers refer to positions 1 through 9 in the original 3x3 grid.
    origin_row, origin_col = divmod(origin - 1, 3)
    other_row, other_col = divmod(other - 1, 3)
    origin_cell = context.table.cell(origin_row, origin_col)
    other_cell = context.table.cell(other_row, other_col)
    origin_cell.merge(other_cell)


@then("the row cells text is {expected_text}")
def then_row_cells_text(context, expected_text):
    # The feature represents paragraph separators with backslashes.
    actual_text = " ".join(
        cell.text.replace("\n", "\\")
        for row in context.table.rows
        for cell in row.cells
    )
    assert actual_text == expected_text, (
        f"Expected row cells text {expected_text!r}, got {actual_text!r}"
    )
```

## C910

- instance: `python-docx/features/tbl-cell-access.feature:30` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:479` (NegateConditional) `is` → `is not`

Kịch bản:
```gherkin
  Scenario Outline: Access cell by row and column index
     Given a 3x3 table having <span-state>
      Then table.cell(<row>, <col>).text is <expected-text>

    Examples: Reported cell text
      | span-state         | row | col | expected-text |
      | only uniform cells |  1  |  1  |       5       |
      | a horizontal span  |  1  |  1  |       4       |
      | a vertical span    |  2  |  1  |       5       |
      | a combined span    |  2  |  1  |       4       |
```

Bước trượt trên code đúng:
- `table.cell(1, 1).text is 5` → failed: `'NoneType' object has no attribute 'cell'`

Code test:
`None`
```
"""Steps for accessing a table cell by its row and column indices."""

from pathlib import Path

from behave import given, then

from docx import Document


@given("a 3x3 table having {span_state}")
def given_3x3_table(context, span_state):
    table_index = {
        "only uniform cells": 0,
        "a horizontal span": 1,
        "a vertical span": 2,
        "a combined span": 3,
    }[span_state]
    fixture_path = Path(__file__).parent / "test_files" / "tbl-cell-access.docx"
    context.document = Document(str(fixture_path))
    context.table = context.document.tables[table_index]


@then("table.cell({row:d}, {col:d}).text is {expected_text}")
def then_cell_text(context, row, col, expected_text):
    actual_text = context.table.cell(row, col).text
    assert actual_text == expected_text, (
        f"table.cell({row}, {col}).text: expected {expected_text!r}, "
        f"got {actual_text!r}"
    )
```

## C849

- instance: `python-docx/features/tbl-add-row-or-col.feature:15` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:522` (ReturnValue) `return cast(CT_Tc, parse_xml("<w:tc %s><w:p/></w:tc>" % nsdecls("w")))` → `return None`

Kịch bản:
```gherkin
  Scenario: Add a column to a table
     Given a 2 x 2 table
      When I add a 1.0 inch column to the table
      Then the table has 3 columns
       And the new column has 2 cells
       And the new column is 1.0 inches wide
```

Bước trượt trên code đúng:
- `I add a 1.0 inch column to the table` → failed: `'NoneType' object has no attribute 'add_column'`
- `the table has 3 columns` → skipped: `None`
- `the new column has 2 cells` → skipped: `None`

Code test:
`None`
```
from behave import given, when, then

from docx import Document
from docx.shared import Inches


@given("a {rows:d} x {columns:d} table")
def given_table(context, rows, columns):
    context.document = Document()
    context.table = context.document.add_table(rows=rows, cols=columns)


@when("I add a {width:f} inch column to the table")
def when_add_column(context, width):
    context.new_column = context.table.add_column(Inches(width))


@then("the table has {count:d} columns")
def then_table_column_count(context, count):
    actual = len(context.table.columns)
    assert actual == count, f"Expected {count} columns, got {actual}"


@then("the new column has {count:d} cells")
def then_new_column_cell_count(context, count):
    actual = len(context.new_column.cells)
    assert actual == count, f"Expected {count} cells, got {actual}"


@then("the new column is {width:f} inches wide")
def then_new_column_width(context, width):
    expected = Inches(width)
    actual = context.new_column.width
    assert actual == expected, (
        f"Expected column width {expected} EMU ({width} inches), got {actual}"
    )
```

## C222

- instance: `algorand-sdk/features/unit/v2indexerclient_paths.feature:18` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/indexer/LookupAssetTransactions.java:203` (NegateConditional) `==` → `!=`

Kịch bản:
```gherkin
  Scenario Outline: LookupAssetTransactions path
    When we make a Lookup Asset Transactions call against asset index <index> with NotePrefix "<notePrefixB64>" TxType "<txType>" SigType "<sigType>" txid "<txid>" round <round> minRound <minRound> maxRound <maxRound> limit <limit> beforeTime "<beforeTime>" afterTime "<afterTime>" currencyGreaterThan <currencyGreaterThan> currencyLessThan <currencyLessThan> address "<address>" addressRole "<addressRole>" ExcluseCloseTo "<excludeCloseTo>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                                                                   | index | notePrefixB64 | txType | sigType | txid                                                 | round | minRound | maxRound | limit | beforeTime              | afterTime               | currencyGreaterThan | currencyLessThan | address                                                    | addressRole | excludeCloseTo |
      | /v2/assets/0/transactions?currency-greater-than=0                                                                      | 0     |               |        |         |                                                      | 0     | 0        | 0        | 0     |                         |                         | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=0                                                                    | 100   |               |        |         |                                                      | 0     | 0        | 0        | 0     |                         |                         | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?address=PNWOET7LLOWMBMLE4KOCELCX6X3D3Q4H2Q4QJASYIEOF7YIPPQBG3YQ5YI&currency-greater-than=0 | 100   |               |        |         |                                                      | 0     | 0        | 0        | 0     |                         |                         | 0                   | 0                | PNWOET7LLOWMBMLE4KOCELCX6X3D3Q4H2Q4QJASYIEOF7YIPPQBG3YQ5YI |             |                |
      | /v2/assets/100/transactions?address-role=sender&currency-greater-than=0                                                | 100   |               |        |         |                                                      | 0     | 0        | 0        | 0     |                         |                         | 0                   | 0                |                                                            | sender      |                |
      | /v2/assets/100/transactions?after-time=2019-10-13T07%3A20%3A50.52Z&currency-greater-than=0                             | 100   |               |        |         |                                                      | 0     | 0        | 0        | 0     |                         | 2019-10-13T07:20:50.52Z | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?before-time=2019-10-12T07%3A20%3A50.52Z&currency-greater-than=0                            | 100   |               |        |         |                                                      | 0     | 0        | 0        | 0     | 2019-10-12T07:20:50.52Z |                         | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=12                                                                   | 100   |               |        |         |                                                      | 0     | 0        | 0        | 0     |                         |                         | 12                  | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=0&currency-less-than=10000000                                        | 100   |               |        |         |                                                      | 0     | 0        | 0        | 0     |                         |                         | 0                   | 10000000         |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=0&limit=60                                                           | 100   |               |        |         |                                                      | 0     | 0        | 0        | 60    |                         |                         | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=0&max-round=52                                                       | 100   |               |        |         |                                                      | 0     | 0        | 52       | 0     |                         |                         | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=0&min-round=51                                                       | 100   |               |        |         |                                                      | 0     | 51       | 0        | 0     |                         |                         | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=0&note-prefix=6gAVR0Nsv5Y%3D                                         | 100   | 6gAVR0Nsv5Y=  |        |         |                                                      | 0     | 0        | 0        | 0     |                         |                         | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=0&round=102                                                          | 100   |               |        |         |                                                      | 102   | 0        | 0        | 0     |                         |                         | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=0&sig-type=sig                                                       | 100   |               |        | sig     |                                                      | 0     | 0        | 0        | 0     |                         |                         | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=0&txid=TDIO6RJWJIVDDJZELMSX5CPJW7MUNM3QR4YAHYAKHF3W2CFRTI7A          | 100   |               |        |         | TDIO6RJWJIVDDJZELMSX5CPJW7MUNM3QR4YAHYAKHF3W2CFRTI7A | 0     | 0        | 0        | 0     |                         |                         | 0                   | 0                |                                                            |             |                |
      | /v2/assets/100/transactions?currency-greater-than=0&tx-type=acfg                                                       | 100   |               | acfg   |         |                                                      | 0     | 0        | 0        | 0     |                         |                         | 0                   | 0                |                                                            |             |                |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/assets/100/transactions?currency-greater-than=0&currency-less-than=10000000"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/assets/100/transactions?currency-greater-than=0&currency-less-than=10000000"
 but was: "/v2/assets/100/transactions?currency-less-than=10000000&currency-greater-than=0"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.crypto.Address;
import com.algorand.algosdk.util.Encoder;
import com.algorand.algosdk.v2.client.common.IndexerClient;
import com.algorand.algosdk.v2.client.common.Utils;
import com.algorand.algosdk.v2.client.indexer.LookupAssetTransactions;
import com.algorand.algosdk.v2.client.model.Enums;
import com.sun.net.httpserver.HttpServer;
import io.cucumber.java.After;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.TimeUnit;

import static org.assertj.core.api.Assertions.assertThat;

public class LookupAssetTransactionsPathSteps {
    private HttpServer server;
    private IndexerClient indexer;
    private LookupAssetTransactions query;
    private final BlockingQueue<String> recordedPaths = new LinkedBlockingQueue<>();

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            recordedPaths.add(requestTarget(exchange.getRequestURI()));
            byte[] body = "{}".getBytes(StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", "application/json");
            try {
                exchange.sendResponseHeaders(200, body.length);
                exchange.getResponseBody().write(body);
            } finally {
                exchange.close();
            }
        });
        server.start();
        indexer = new IndexerClient("http://127.0.0.1", server.getAddress().getPort(), "");
    }

    @When("we make a Lookup Asset Transactions call against asset index {long} with NotePrefix {string} TxType {string} SigType {string} txid {string} round {long} minRound {long} maxRound {long} limit {long} beforeTime {string} afterTime {string} currencyGreaterThan {long} currencyLessThan {long} address {string} addressRole {string} ExcluseCloseTo {string}")
    public void lookupAssetTransactions(
            long index, String notePrefixB64, String txType, String sigType, String txid,
            long round, long minRound, long maxRound, long limit,
            String beforeTime, String afterTime, long currencyGreaterThan,
            long currencyLessThan, String address, String addressRole,
            String excludeCloseTo) throws Exception {
        query = indexer.lookupAssetTransactions(index);

        // Zero is an explicit lower currency bound in every example. The other
        // numeric filters use zero to mean that the filter is omitted.
        query.currencyGreaterThan(currencyGreaterThan);
        if (currencyLessThan != 0) query.currencyLessThan(currencyLessThan);
        if (round != 0) query.round(round);
        if (minRound != 0) query.minRound(minRound);
        if (maxRound != 0) query.maxRound(maxRound);
        if (limit != 0) query.limit(limit);
        if (!notePrefixB64.isEmpty()) query.notePrefix(Encoder.decodeFromBase64(notePrefixB64));
        if (!txType.isEmpty()) query.txType(Enums.TxType.forValue(txType));
        if (!sigType.isEmpty()) query.sigType(Enums.SigType.forValue(sigType));
        if (!txid.isEmpty()) query.txid(txid);
        if (!beforeTime.isEmpty()) query.beforeTime(Utils.parseDate(beforeTime));
        if (!afterTime.isEmpty()) query.afterTime(Utils.parseDate(afterTime));
        if (!address.isEmpty()) query.address(new Address(address));
        if (!addressRole.isEmpty()) query.addressRole(Enums.AddressRole.forValue(addressRole));
        if (!excludeCloseTo.isEmpty()) query.excludeCloseTo(Boolean.valueOf(excludeCloseTo));

        query.execute();
    }

    @Then("expect the path used to be {string}")
    public void expectPath(String expectedPath) throws Exception {
        assertThat(recordedPaths.poll(5, TimeUnit.SECONDS)).isEqualTo(expectedPath);
        assertThat(requestTarget(URI.create(query.getRequestUrl()))).isEqualTo(expectedPath);
    }

    private static String requestTarget(URI uri) {
        String rawQuery = uri.getRawQuery();
        return uri.getRawPath() + (rawQuery == null ? "" : "?" + rawQuery);
    }

    @After
    public void stopMockServer() {
        if (server != null) server.stop(0);
    }
}
```

## C213

- instance: `python-docx/features/tbl-merge-cells.feature:18` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:870` (ReturnValue) `return vMerge.val` → `return None`

Kịch bản:
```gherkin
  Scenario Outline: Merge horizontal span with other cell
     Given a 3x3 table having a horizontal span
      When I merge from cell <origin> to cell <other>
      Then the row cells text is <expected-text>

    Examples: Reported row cell contents
      | origin | other | expected-text                     |
      |    4   |   8   | 1 2 3 4\7\8 4\7\8 6 4\7\8 4\7\8 9 |
      |    4   |   6   | 1 2 3 4\6 4\6 4\6 7 8 9           |
      |    2   |   4   | 1\2\4 1\2\4 3 1\2\4 1\2\4 6 7 8 9 |
```

Bước trượt trên code đúng:
- `I merge from cell 4 to cell 8` → failed: `'NoneType' object has no attribute 'cell'`
- `the row cells text is 1 2 3 4\7\8 4\7\8 6 4\7\8 4\7\8 9` → skipped: `None`

Code test:
`None`
```
from pathlib import Path

from behave import given, when, then
from docx import Document


@given("a 3x3 table having a horizontal span")
def given_table_with_horizontal_span(context):
    fixture = Path(__file__).parent / "test_files" / "tbl-cell-access.docx"
    context.document = Document(str(fixture))
    context.table = context.document.tables[1]


@when("I merge from cell {origin:d} to cell {other:d}")
def when_merge_cells(context, origin, other):
    # The feature numbers layout-grid positions 1 through 9, in row order.
    origin_row, origin_col = divmod(origin - 1, 3)
    other_row, other_col = divmod(other - 1, 3)
    origin_cell = context.table.cell(origin_row, origin_col)
    other_cell = context.table.cell(other_row, other_col)
    origin_cell.merge(other_cell)


@then("the row cells text is {expected_text}")
def then_row_cells_text(context, expected_text):
    actual_text = " ".join(
        cell.text.replace("\n", "\\")
        for row in context.table.rows
        for cell in row.cells
    )
    assert actual_text == expected_text, (
        f"Expected row cells text {expected_text!r}, got {actual_text!r}"
    )
```

## C987

- instance: `algorand-sdk/features/unit/v2algodclient_paths.feature:94` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/algod/GetApplicationBoxes.java:69` (MethodCallRemoval) `addPathSegment(String.valueOf("v2"));` → `;`

Kịch bản:
```gherkin
  Scenario Outline: GetApplicationBoxes
    When we make a GetApplicationBoxes call for applicationID <application-id> with max <max>
    Then expect the path used to be "<path>"
    Examples:
      | path                              | application-id | max |
      | /v2/applications/1234/boxes       | 1234           | 0   |
      | /v2/applications/1234/boxes?max=2 | 1234           | 2   |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/applications/1234/boxes"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/applications/1234/boxes"
 but was: "/v2/applications/1234/boxes?max=0"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.v2.client.algod.GetApplicationBoxes;
import com.algorand.algosdk.v2.client.common.AlgodClient;
import com.sun.net.httpserver.HttpServer;
import io.cucumber.java.After;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;

import static org.assertj.core.api.Assertions.assertThat;

public class GetApplicationBoxesPathSteps {
    private HttpServer server;
    private AlgodClient client;
    private GetApplicationBoxes request;
    private volatile String recordedPath;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws IOException {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            recordedPath = pathAndQuery(exchange.getRequestURI());
            byte[] body = "{}".getBytes(StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", "application/json");
            try {
                exchange.sendResponseHeaders(200, body.length);
                try (OutputStream output = exchange.getResponseBody()) {
                    output.write(body);
                }
            } finally {
                exchange.close();
            }
        });
        server.start();
        client = new AlgodClient("http://127.0.0.1", server.getAddress().getPort(), "");
    }

    @When("we make a GetApplicationBoxes call for applicationID {long} with max {long}")
    public void getApplicationBoxes(long applicationId, long max) throws Exception {
        request = client.GetApplicationBoxes(applicationId).max(max);
        request.execute();
    }

    @Then("expect the path used to be {string}")
    public void expectPath(String expectedPath) {
        String requestPath = pathAndQuery(URI.create(request.getRequestUrl()));
        assertThat(recordedPath).isEqualTo(expectedPath);
        assertThat(requestPath).isEqualTo(expectedPath);
    }

    @After
    public void stopMockServer() {
        if (server != null) {
            server.stop(0);
        }
    }

    private static String pathAndQuery(URI uri) {
        String query = uri.getRawQuery();
        return uri.getRawPath() + (query == null ? "" : "?" + query);
    }
}
```

## C168

- instance: `algorand-sdk/features/unit/v2indexerclient_paths.feature:62` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/common/Query.java:45` (NegateConditional) `==` → `!=`

Kịch bản:
```gherkin
  Scenario Outline: LookupBlock path
    When we make a Lookup Block call against round <round>
    Then expect the path used to be "<path>"
    Examples:
      | path         | round |
      | /v2/blocks/3 | 3     |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/blocks/3"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/blocks/3"
 but was: "/v2/blocks/3/v2/blocks/3"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.v2.client.common.IndexerClient;
import com.algorand.algosdk.v2.client.indexer.LookupBlock;
import com.sun.net.httpserver.HttpServer;
import io.cucumber.java.After;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.TimeUnit;

import static org.assertj.core.api.Assertions.assertThat;

public class IndexerLookupBlockPathSteps {
    private HttpServer server;
    private IndexerClient client;
    private final BlockingQueue<String> requestPaths = new LinkedBlockingQueue<>();

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws IOException {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            requestPaths.add(exchange.getRequestURI().toString());
            byte[] response = "{}".getBytes(StandardCharsets.UTF_8);
            try {
                exchange.getResponseHeaders().set("Content-Type", "application/json");
                exchange.sendResponseHeaders(200, response.length);
                try (OutputStream body = exchange.getResponseBody()) {
                    body.write(response);
                }
            } finally {
                exchange.close();
            }
        });
        server.start();
        client = new IndexerClient("http://127.0.0.1", server.getAddress().getPort(), "");
    }

    @When("we make a Lookup Block call against round {long}")
    public void lookupBlock(long round) throws Exception {
        LookupBlock query = client.lookupBlock(round);
        URI destination = URI.create(query.getRequestUrl());
        assertThat(destination.getHost()).isEqualTo("127.0.0.1");
        assertThat(destination.getPort()).isEqualTo(server.getAddress().getPort());
        assertThat(query.execute().code()).isEqualTo(200);
    }

    @Then("expect the path used to be {string}")
    public void expectPath(String expectedPath) throws InterruptedException {
        assertThat(requestPaths.poll(5, TimeUnit.SECONDS)).isEqualTo(expectedPath);
        assertThat(requestPaths).isEmpty();
    }

    @After
    public void stopMockServer() {
        if (server != null) {
            server.stop(0);
        }
    }
}
```

## C658

- instance: `python-docx/features/doc-add-table.feature:16` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/styles.py:315` (ArithmeticOperator) `%` → `*`

Kịch bản:
```gherkin
  Scenario: Add a table specifying style
    Given a document having built-in styles
     When I add a 2 x 2 table specifying style 'Table Grid'
     Then the document contains a 2 x 2 table
      And table.style is styles['Table Grid']
```

Bước trượt trên code đúng:
- `table.style is styles['Table Grid']` → failed: `'NoneType' object has no attribute 'style'`

Code test:
`None`
```
from behave import given, when, then

from docx import Document


@given("a document having built-in styles")
def given_document_with_builtin_styles(context):
    context.document = Document()


@when("I add a {rows:d} x {cols:d} table specifying style '{style_name}'")
def when_add_table_with_style(context, rows, cols, style_name):
    context.table = context.document.add_table(rows, cols, style=style_name)


@then("the document contains a {rows:d} x {cols:d} table")
def then_document_contains_table(context, rows, cols):
    tables = context.document.tables
    assert len(tables) == 1, f"Expected one table, got {len(tables)}"
    table = tables[0]
    assert len(table.rows) == rows, f"Expected {rows} rows, got {len(table.rows)}"
    assert len(table.columns) == cols, (
        f"Expected {cols} columns, got {len(table.columns)}"
    )


@then("table.style is styles['{style_name}']")
def then_table_has_style(context, style_name):
    expected_style = context.document.styles[style_name]
    assert context.table.style == expected_style, (
        f"Expected table style {style_name!r}, got {context.table.style!r}"
    )
```

## C430

- instance: `algorand-sdk/features/unit/v2indexerclient_paths.feature:100` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/main/java/com/algorand/algosdk/v2/client/indexer/SearchForAccounts.java:111` (MethodCallRemoval) `addQuery("online-only", String.valueOf(onlineOnly));` → `;`

Kịch bản:
```gherkin
  Scenario Outline: SearchAccounts path with OnlineOnly
    When we make a Search Accounts call with onlineOnly "<onlineOnly>"
    Then expect the path used to be "<path>"
    Examples:
      | path                           | onlineOnly |
      | /v2/accounts?online-only=true  | true       |
      | /v2/accounts                   | false      |
```

Bước trượt trên code đúng:
- `expect the path used to be "/v2/accounts"` → failed: `org.opentest4j.AssertionFailedError: 
expected: "/v2/accounts"
 but was: "/v2/accounts?online-only=false"`

Code test:
`None`
```
package com.algorand.algosdk.unit;

import com.algorand.algosdk.v2.client.common.IndexerClient;
import com.algorand.algosdk.v2.client.indexer.SearchForAccounts;
import com.sun.net.httpserver.HttpServer;
import io.cucumber.java.After;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.io.IOException;
import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;

import static org.assertj.core.api.Assertions.assertThat;

public class SearchAccountsOnlineOnlySteps {
    private HttpServer server;
    private IndexerClient client;
    private volatile String recordedPath;
    private String requestUrl;

    @Given("mock server recording request paths")
    public void mockServerRecordingRequestPaths() throws IOException {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            try {
                recordedPath = exchange.getRequestURI().toString();
                byte[] body = "{}".getBytes(StandardCharsets.UTF_8);
                exchange.getResponseHeaders().set("Content-Type", "application/json");
                exchange.sendResponseHeaders(200, body.length);
                exchange.getResponseBody().write(body);
            } finally {
                exchange.close();
            }
        });
        server.start();
        client = new IndexerClient("http://127.0.0.1", server.getAddress().getPort(), "");
    }

    @When("we make a Search Accounts call with onlineOnly {string}")
    public void searchAccountsWithOnlineOnly(String onlineOnly) throws Exception {
        SearchForAccounts query = client.searchForAccounts()
                .onlineOnly(Boolean.valueOf(onlineOnly));
        query.execute();
        requestUrl = query.getRequestUrl();
    }

    @Then("expect the path used to be {string}")
    public void expectPath(String expectedPath) {
        URI uri = URI.create(requestUrl);
        String path = uri.getRawPath();
        if (uri.getRawQuery() != null) {
            path += "?" + uri.getRawQuery();
        }
        assertThat(path).isEqualTo(expectedPath);
        assertThat(recordedPath).isEqualTo(expectedPath);
    }

    @After
    public void stopRecordingServer() {
        if (server != null) {
            server.stop(0);
        }
    }
}
```

## C264

- instance: `python-docx/features/tbl-add-row-or-col.feature:7` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/oxml/table.py:602` (MethodCallRemoval) `self.insert(0, tcPr)` → `pass`

Kịch bản:
```gherkin
  Scenario: Add a row to a table
     Given a 2 x 2 table
      When I add a row to the table
      Then the table has 3 rows
       And the new row has 2 cells
       And the width of each cell is 3.0 inches
```

Bước trượt trên code đúng:
- `I add a row to the table` → failed: `'NoneType' object has no attribute 'add_row'`
- `the table has 3 rows` → skipped: `None`
- `the new row has 2 cells` → skipped: `None`

Code test:
`None`
```
from behave import given, when, then

from docx import Document
from docx.shared import Inches


@given("a 2 x 2 table")
def given_a_two_by_two_table(context):
    context.document = Document()
    context.table = context.document.add_table(rows=2, cols=2)


@when("I add a row to the table")
def when_i_add_a_row(context):
    context.new_row = context.table.add_row()


@then("the table has {count:d} rows")
def then_the_table_has_rows(context, count):
    actual = len(context.table.rows)
    assert actual == count, f"Expected {count} rows, got {actual}"


@then("the new row has {count:d} cells")
def then_the_new_row_has_cells(context, count):
    actual = len(context.new_row.cells)
    assert actual == count, f"Expected {count} cells in the new row, got {actual}"


@then("the width of each cell is {width:f} inches")
def then_each_cell_has_width(context, width):
    expected = Inches(width)
    for index, cell in enumerate(context.new_row.cells):
        actual = cell.width
        assert actual == expected, (
            f"Expected new-row cell {index} to be {width} inches wide "
            f"({expected} EMU), got {actual} EMU"
        )
```

## C651

- instance: `python-docx/features/tbl-add-row-or-col.feature:15` · kết quả trên code đúng: `assertion_failure`
- mutant: `src/docx/table.py:45` (ReturnValue) `return _Column(gridCol, self)` → `return None`

Kịch bản:
```gherkin
  Scenario: Add a column to a table
     Given a 2 x 2 table
      When I add a 1.0 inch column to the table
      Then the table has 3 columns
       And the new column has 2 cells
       And the new column is 1.0 inches wide
```

Bước trượt trên code đúng:
- `I add a 1.0 inch column to the table` → failed: `'NoneType' object has no attribute 'add_column'`
- `the table has 3 columns` → skipped: `None`
- `the new column has 2 cells` → skipped: `None`

Code test:
`None`
```
from behave import given, when, then

from docx import Document
from docx.shared import Inches


@given("a {rows:d} x {columns:d} table")
def given_table(context, rows, columns):
    context.document = Document()
    context.table = context.document.add_table(rows=rows, cols=columns)


@when("I add a {width:f} inch column to the table")
def when_add_column(context, width):
    context.table.add_column(Inches(width))
    context.new_column = context.table.columns[-1]


@then("the table has {count:d} columns")
def then_column_count(context, count):
    actual = len(context.table.columns)
    assert actual == count, f"Expected {count} columns, got {actual}"


@then("the new column has {count:d} cells")
def then_new_column_cell_count(context, count):
    actual = len(context.new_column.cells)
    assert actual == count, f"Expected {count} cells, got {actual}"


@then("the new column is {width:f} inches wide")
def then_new_column_width(context, width):
    expected = Inches(width)
    actual = context.new_column.width
    assert actual == expected, (
        f"Expected column width {expected} EMU ({width} inches), got {actual}"
    )
```
