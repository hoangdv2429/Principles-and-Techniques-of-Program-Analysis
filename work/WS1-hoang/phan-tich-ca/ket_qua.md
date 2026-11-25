# Kết quả phân tích ca (sinh từ các script trong thư mục này)

Tạo lại ngày 25/11/2026 trên commit `ea62383` bằng `tao_ket_qua.py`. Mỗi mục dưới đây là nguyên văn đầu ra của một script; sửa số thì chạy lại script, không sửa tay.

---

# E1, A+: nguyên nhân lượt trượt (`e1_luot_truot.py`)

### Nguyên nhân lượt trượt theo lượt chạy

| Lượt | Số lượt chạy | Trượt | context.table | url | khác |
|---|---|---|---|---|---|
| A1 | 180 | 22 | 18 | 4 | 0 |
| A2 | 180 | 21 | 16 | 3 | 2 |
| B1 | 180 | 7 | 7 | 0 | 0 |
| B2 | 180 | 9 | 9 | 0 | 0 |
| A+pilot | 13 | 6 | 3 | 3 | 0 |
| A+1 | 45 | 8 | 6 | 2 | 0 |
| A+2 | 45 | 11 | 6 | 4 | 1 |

### Lượt trượt thuộc nhóm khác

- A2 `unit/atomic_transaction_composer.feature:7`: java.lang.IllegalArgumentException: cannot add method call in AtomicTransactionComposer: ForeignArray arg type not matching
- A2 `doc-coreprops.feature:7`: created: expected datetime.datetime(2014, 12, 13, 22, 2), got datetime.datetime(2014, 12, 13, 22, 2, tzinfo=datetime.timezone.utc)
- A+2 `unit/atomic_transaction_composer.feature:175`: org.opentest4j.AssertionFailedError:  Expecting message to be:   "zero group size error" but was:   "should not build transaction group with 0 transaction in co

### Đối chứng: test python-docx có gán context.table thì đạt hay trượt

| Lượt | Gán context.table: đạt / trượt | Không gán: đạt / trượt |
|---|---|---|
| A1 | 0 / 18 | 105 / 0 |
| A2 | 0 / 16 | 106 / 1 |
| B1 | 0 / 7 | 116 / 0 |
| B2 | 0 / 9 | 114 / 0 |
| A+pilot | 0 / 3 | 3 / 0 |
| A+1 | 0 / 6 | 18 / 0 |
| A+2 | 1 / 6 | 17 / 0 |

### Lượt trượt do context.table: thông báo lỗi và cảnh báo của behave

Cảnh báo `ContextMaskWarning` chỉ thấy được khi nó còn trong `stdout_tail` (phần cuối đầu ra) của exec.jsonl.

| Lượt | Trượt do context.table | Lỗi 'NoneType' | ASSERT FAILED | Có ContextMaskWarning trong stdout_tail |
|---|---|---|---|---|
| A1 | 18 | 17 | 1 | 9 |
| A2 | 16 | 15 | 1 | 7 |
| B1 | 7 | 5 | 2 | 5 |
| B2 | 9 | 8 | 1 | 4 |
| A+pilot | 3 | 3 | 0 | 0 |
| A+1 | 6 | 5 | 1 | 5 |
| A+2 | 6 | 6 | 0 | 4 |

Lượt không thấy cảnh báo: 31; trong đó 31 lượt có stdout_tail dài đúng mức tối đa 2000 ký tự (đầu ra bị cắt).

Lượt trượt do context.table mà thông báo không phải 'NoneType':

- A1 `tbl-item-access.feature:21`: column belongs to a different table
- A2 `doc-add-table.feature:7`: The added table is missing from the document
- B1 `doc-add-table.feature:7`: Document does not contain the added table
- B1 `tbl-item-access.feature:21`: each column should belong to the original table
- B2 `doc-add-table.feature:7`: The added table is missing from the document
- A+1 `doc-add-table.feature:7`: The document does not contain the added table

---

# E1: đạt nhưng chưa KC (`e1_dat_chua_kc.py`)

### 1. Test đạt nhưng chưa KC

| Lượt | Số test | Recall trung vị | recall ≥ 0,9 | 0,5–0,9 | < 0,5 | Mutant sống, trung vị |
|---|---|---|---|---|---|---|
| A1 | 72 | 0.95 | 53 | 7 | 12 | 4.0 |
| A2 | 69 | 0.95 | 51 | 9 | 9 | 5 |
| B1 | 79 | 0.95 | 60 | 11 | 8 | 3 |
| B2 | 72 | 0.94 | 53 | 10 | 9 | 4.5 |

Instance đạt nhưng chưa KC ở cả 4 lượt: 60

### 1b. A so với B theo cặp, trong cùng một lượt

| Cặp lượt | Cả hai đạt | KC của A / B trên cặp cùng đạt | Chỉ A KC / chỉ B KC | Chỉ B đạt (trong đó KC) | Chỉ A đạt |
|---|---|---|---|---|---|
| A1–B1 | 158 | 86 / 86 | 5 / 5 | 15 (8) | 0 |
| A2–B2 | 159 | 90 / 91 | 5 / 6 | 12 (8) | 0 |

### 2. python-docx: mở tài liệu mẫu hay tự dựng tài liệu (test đã đạt)

| Lượt | Mở tài liệu mẫu: KC / đạt | Tự dựng: KC / đạt |
|---|---|---|
| A1 | 34/42 (81%) | 27/63 (43%) |
| A2 | 36/45 (80%) | 25/61 (41%) |
| B1 | 38/47 (81%) | 29/69 (42%) |
| B2 | 38/44 (86%) | 30/70 (43%) |
| Gộp | 146/178 (82%) | 111/263 (42%) |

Ví dụ `par-access-inner-content.feature:7`:

- A1: mở tài liệu mẫu, đạt KC, 0 mutant sống
- A2: mở tài liệu mẫu, đạt KC, 0 mutant sống
- B1: tự dựng tài liệu, đạt, chưa KC, 6 mutant sống
- B2: tự dựng tài liệu, đạt, chưa KC, 6 mutant sống

### 3. Mutant sống của test đạt chưa KC: test có chạy qua dòng của mutant không

| Nhóm | Không chạy tới | Chạy tới mà không bị kiểm |
|---|---|---|
| tự dựng tài liệu | 3351 (94%) | 214 (6%) |
| mở tài liệu mẫu | 43 (61%) | 28 (39%) |
| algorand-sdk | 887 (68%) | 422 (32%) |
| python-docx, gộp hai nhóm | 3394/3636 (93.3%) | 242 (6.7%) |

algorand-sdk theo loại mutant (không chạy tới / chạy tới):

- ReturnValue: 392 / 226
- NegateConditional: 243 / 148
- RemoveNegation: 76 / 0
- LogicalConnector: 72 / 3
- TrueValue: 72 / 0
- MethodCallRemoval: 9 / 38
- ConstantReplacement: 5 / 7
- FalseValue: 12 / 0
- ConditionalBoundary: 4 / 0
- ArithmeticOperator: 2 / 0

File có nhiều mutant sống nhất (python-docx): `pkgreader.py` 682, `part.py` 370, `oxml.py` 349, `package.py` 286, `png.py` 276, `rel.py` 249

File có nhiều mutant sống nhất (algorand-sdk): `LogicsigSignature.java` 216, `Transaction.java` 160, `TransactionParametersBuilder.java` 155, `Response.java` 104, `Digest.java` 72, `PaymentTransactionBuilder.java` 65

---

# algorand-sdk *_paths: gửi request thật (`paths_execute.py`)

Instance: 13 (v2indexerclient_paths của pilot A+, v2algodclient_paths của A+ mẫu vừa)

| Lượt | Gửi request: đạt / trượt | Không gửi: đạt / trượt |
|---|---|---|
| A1 | 1 / 2 | 8 / 2 |
| A2 | 0 / 1 | 10 / 2 |
| B1 | 3 / 0 | 10 / 0 |
| B2 | 3 / 0 | 10 / 0 |
| A+pilot | 1 / 3 | 3 / 0 |
| A+1 | 0 / 1 | 4 / 1 |
| A+2 | 0 / 3 | 2 / 1 |

Không thấy code (A, A+): gửi request thì trượt 10/12; không gửi thì trượt 6/33; Fisher p = 0.00012
Tỷ lệ gửi request: A+ 8/19, A 4/26; Fisher p = 0.086
Thấy code (B): gửi request 6 lần, trượt 0

Lượt trượt KHÔNG gửi request (A, A+):

- A1 `unit/v2algodclient_paths.feature:58`: thừa tham số mặc định header-only=false
- A1 `unit/v2indexerclient_paths.feature:276`: cùng tham số, khác thứ tự (so URL như chuỗi)
- A2 `unit/v2algodclient_paths.feature:58`: thừa tham số mặc định header-only=false
- A2 `unit/v2indexerclient_paths.feature:262`: cùng tham số, khác thứ tự (so URL như chuỗi)
- A+1 `unit/v2algodclient_paths.feature:58`: thừa tham số mặc định header-only=false
- A+2 `unit/v2algodclient_paths.feature:58`: thừa tham số mặc định header-only=false

Lượt trượt CÓ gửi request (A, A+):

- A1 `unit/v2indexerclient_paths.feature:100`: lặp đường dẫn
- A1 `unit/v2indexerclient_paths.feature:238`: lặp đường dẫn
- A2 `unit/v2indexerclient_paths.feature:100`: URL khác kịch bản
- A+pilot `unit/v2indexerclient_paths.feature:100`: lặp đường dẫn
- A+pilot `unit/v2indexerclient_paths.feature:262`: lặp đường dẫn
- A+pilot `unit/v2indexerclient_paths.feature:62`: lặp đường dẫn
- A+1 `unit/v2algodclient_paths.feature:34`: lặp đường dẫn
- A+2 `unit/v2algodclient_paths.feature:50`: lặp đường dẫn
- A+2 `unit/v2algodclient_paths.feature:83`: lặp đường dẫn
- A+2 `unit/v2algodclient_paths.feature:94`: lặp đường dẫn

Tỷ lệ gửi request tách theo feature (pilot A+ chỉ có indexer, A+ mẫu vừa chỉ có algod):

| Feature | A | A+ | Fisher p |
|---|---|---|---|
| v2indexerclient_paths | 4/14 | 4/7 | 0.346 |
| v2algodclient_paths | 0/12 | 4/12 | 0.093 |

Các lượt không độc lập (cùng instance lặp qua nhiều lượt, nhiều nhánh): giá trị p ở đây lạc quan hơn thực tế.

Step Then “expect the path used to be” có so đường dẫn hay URL không:

| Lượt | So đường dẫn | Không so | Không tìm thấy step |
|---|---|---|---|
| A1 | 13 | 0 | 0 |
| A2 | 13 | 0 | 0 |
| B1 | 13 | 0 | 0 |
| B2 | 13 | 0 | 0 |
| A+pilot | 7 | 0 | 0 |
| A+1 | 6 | 0 | 0 |
| A+2 | 6 | 0 | 0 |

---

# E2: test lượt có lỗi khác lượt đối chứng (`e2_chinh_test.py`)

| Instance | Lỗi đã cài | Diệt lỗi: có lỗi / đối chứng | KC: có lỗi / đối chứng | Recall: có lỗi / đối chứng |
|---|---|---|---|---|
| `unit/algodclient_paths.feature:7` | NegateConditional `Client.java:36` `!=` → `==` | có / có | False / True | 0.93 / 1.00 |
| `unit/feetest.feature:7` | ConstantReplacement `ApplicationCreateTransactionBuilder.java:71` `0` → `1` | KHÔNG / có | False / False | 0.92 / 0.95 |
| `unit/program_sanity_check.feature:3` | ReturnValue `LogicsigSignature.java:53` `return isBreakLine \|\| isStdPrintable;` → `return false;` | KHÔNG / có | False / True | 0.62 / 1.00 |
| `unit/transactions.feature:45` | LogicalConnector `Transaction.java:427` `&&` → `\|\|` | KHÔNG / có | False / False | 0.84 / 0.98 |
| `unit/v2algodclient_paths.feature:94` | NegateConditional `GetApplicationBoxes.java:66` `==` → `!=` | có / có | False / True | 0.90 / 1.00 |
| `blk-iter-inner-content.feature:17` | ReturnValue `section.py:48` `return self.xpath("./w:p \| ./w:tbl")` → `return None` | có / có | False / True | 0.99 / 1.00 |
| `run-access-inner-content.feature:23` | ReturnValue `run.py:188` `return "\n" if self.type == "textWrappin` → `return None` | KHÔNG / có | False / True | 0.71 / 1.00 |

Không diệt lỗi đã cài ở lượt có lỗi: 4/30

### `unit/feetest.feature:7`: diff test đối chứng → test lượt có lỗi

```diff
--- doi_chung
+++ co_loi
@@ -16,3 +16,2 @@
 
-import java.io.ByteArrayOutputStream;
 import java.io.IOException;
@@ -20,2 +19,3 @@
 import java.nio.charset.StandardCharsets;
+import java.security.GeneralSecurityException;
 import java.util.ArrayList;
@@ -26,3 +26,2 @@
 
-/** Scenario state is kept on the glue instance, which Cucumber creates per scenario. */
 public class ApplicationFeeSteps {
@@ -34,3 +33,3 @@
     @Given("a signing account with address {string} and mnemonic {string}")
-    public void signingAccount(String address, String mnemonic) throws Exception {
+    public void signingAccount(String address, String mnemonic) throws GeneralSecurityException {
         signingAccount = new Account(mnemonic);
@@ -44,12 +43,9 @@
             + "last-valid {long}, genesis-hash {string}, extra-pages {long}, boxes {string}")
-    public void buildApplicationTransaction(
-            String operation, Long applicationId, String sender,
-            String approvalProgram, String clearProgram,
-            Long globalBytes, Long globalInts, Long localBytes, Long localInts,
-            String appArgs, String foreignApps, String foreignAssets, String appAccounts,
-            Long fee, Long firstValid, Long lastValid, String genesisHash,
-            Long extraPages, String boxes) throws Exception {
-        // This outline supplies no box references.
+    public void buildApplicationTransaction(String operation, Long applicationId, String sender,
+            String approvalFile, String clearFile, Long globalBytes, Long globalInts,
+            Long localBytes, Long localInts, String appArgs, String foreignApps,
+            String foreignAssets, String appAccounts, Long fee, Long firstValid,
+            Long lastValid, String genesisHash, Long extraPages, String boxes) throws Exception {
+        // This fee outline supplies no box references.
         assertThat(boxes).isEmpty();
-
         ApplicationBaseTransactionBuilder<?> builder;
@@ -61,3 +57,6 @@
                 create.localStateSchema(new StateSchema(localInts, localBytes));
-                create.extraPages(extraPages);
+                // Zero is the default; the setter accepts only additional pages (1..3).
+                if (extraPages != 0L) {
+                    create.extraPages(extraPages);
+                }
                 builder = create;
@@ -86,17 +85,21 @@
 
-        // The create builder also inherits these program setters.
         if (builder instanceof ApplicationUpdateTransactionBuilder) {
-            ApplicationUpdateTransactionBuilder<?> programs =
+            ApplicationUpdateTransactionBuilder<?> update =
                     (ApplicationUpdateTransactionBuilder<?>) builder;
-            programs.approvalProgram(readProgram(approvalProgram));
-            programs.clearStateProgram(readProgram(clearProgram));
+            update.approvalProgram(readProgram(approvalFile));
+            update.clearStateProgram(readProgram(clearFile));
         }
 
+        List<Address> accounts = new ArrayList<>();
+        if (!appAccounts.isEmpty()) {
+            for (String address : appAccounts.split(",")) {
+                accounts.add(new Address(address.trim()));
+            }
+        }
         builder.applicationId(applicationId);
-        builder.args(parseArguments(appArgs));
-        builder.foreignApps(parseIds(foreignApps));
-        builder.foreignAssets(parseIds(foreignAssets));
-        builder.accounts(parseAccounts(appAccounts));
+        builder.args(stringArguments(appArgs));
+        builder.foreignApps(longList(foreignApps));
+        builder.foreignAssets(longList(foreignAssets));
+        builder.accounts(accounts);
         builder.sender(sender);
-        // A per-byte fee would replace zero with the minimum transaction fee.
         builder.flatFee(fee);
@@ -111,4 +114,3 @@
     @When("sign the transaction")
-    public void signTransaction() throws Exception {
-        assertThat(signingAccount).isNotNull();
+    public void signTransaction() throws GeneralSecurityException {
         assertThat(transaction).isNotNull();
@@ -118,5 +120,5 @@
     @Then("fee field is in txn")
-    public void feeIsPresent() throws Exception {
+    public void feeFieldIsPresent() throws IOException {
         Map<?, ?> txn = encodedTransaction();
-        assertThat(txn.containsKey("fee")).isTrue();
+        assertThat(txn.containsKey("fee")).as("signed txn contains fee").isTrue();
         assertThat(txn.get("fee")).isInstanceOf(Number.class);
@@ -126,5 +128,5 @@
     @Then("fee field not in txn")
-    public void feeIsAbsent() throws Exception {
-        assertThat(expectedFee).isZero();
-        assertThat(encodedTransaction().containsKey("fee")).isFalse();
+    public void feeFieldIsAbsent() throws IOException {
+        assertThat(encodedTransaction().containsKey("fee"))
+                .as("signed txn omits a zero fee").isFalse();
     }
@@ -133,6 +135,6 @@
         assertThat(signedTransaction).isNotNull();
-        byte[] bytes = Encoder.encodeToMsgPack(signedTransaction);
-        Map<?, ?> envelope = Encoder.decodeFromMsgPack(bytes, Map.class);
-        assertThat(envelope.get("txn")).isInstanceOf(Map.class);
-        return (Map<?, ?>) envelope.get("txn");
+        Map<?, ?> signed = Encoder.decodeFromMsgPack(
+                Encoder.encodeToMsgPack(signedTransaction), Map.class);
+        assertThat(signed.get("txn")).isInstanceOf(Map.class);
+        return (Map<?, ?>) signed.get("txn");
     }
@@ -143,5 +145,5 @@
             if (input == null) {
-                throw new IOException("Missing compiled TEAL fixture: " + resource);
+                throw new IOException("Missing program fixture: " + resource);
             }
-            ByteArrayOutputStream output = new ByteArrayOutputStream();
+            java.io.ByteArrayOutputStream bytes = new java.io.ByteArrayOutputStream();
             byte[] buffer = new byte[4096];
@@ -149,5 +151,5 @@
             while ((count = input.read(buffer)) != -1) {
-                output.write(buffer, 0, count);
+                bytes.write(buffer, 0, count);
             }
-            return new TEALProgram(output.toByteArray());
+            return new TEALProgram(bytes.toByteArray());
         }
@@ -155,33 +157,23 @@
 
-    private static List<Long> parseIds(String text) {
-        List<Long> ids = new ArrayList<>();
-        if (!text.trim().isEmpty()) {
-            for (String id : text.split(",")) {
-                ids.add(Long.valueOf(id.trim()));
+    private static List<Long> longList(String values) {
+        List<Long> result = new ArrayList<>();
+        if (!values.isEmpty()) {
+            for (String value : values.split(",")) {
+                result.add(Long.valueOf(value.trim()));
             }
         }
-        return ids;
+        return result;
     }
 
-    private static List<Address> parseAccounts(String text) throws Exception {
-        List<Address> accounts = new ArrayList<>();
-        if (!text.trim().isEmpty()) {
-            for (String address : text.split(",")) {
-                accounts.add(new Address(address.trim()));
+    private static List<byte[]> stringArguments(String values) {
+        List<byte[]> result = new ArrayList<>();
+        if (!values.isEmpty()) {
+            for (String value : values.split(",")) {
+                if (!value.startsWith("str:")) {
+                    throw new IllegalArgumentException("Expected str: application argument: " + value);
+                }
+                result.add(value.substring(4).getBytes(StandardCharsets.UTF_8));
             }
         }
-        return accounts;
-    }
-
-    private static List<byte[]> parseArguments(String text) {
-        List<byte[]> args = new ArrayList<>();
-        if (!text.isEmpty()) {
-            for (String argument : text.split(",")) {
-                if (!argument.startsWith("str:")) {
-                    throw new IllegalArgumentException("Expected str: application argument: " + argument);
-                }
-                args.add(argument.substring(4).getBytes(StandardCharsets.UTF_8));
-            }
-        }
-        return args;
+        return result;
     }
```

### `unit/program_sanity_check.feature:3`: diff test đối chứng → test lượt có lỗi

```diff
--- doi_chung
+++ co_loi
@@ -3,3 +3,2 @@
 import com.algorand.algosdk.crypto.LogicsigSignature;
-import com.algorand.algosdk.util.Encoder;
 import io.cucumber.java.en.Given;
@@ -7,2 +6,4 @@
 import io.cucumber.java.en.When;
+
+import java.util.Base64;
 
@@ -16,3 +17,3 @@
     public void givenProgramBytes(String encodedProgram) {
-        program = Encoder.decodeFromBase64(encodedProgram);
+        program = Base64.getDecoder().decode(encodedProgram);
         sanityCheckError = null;
@@ -31,7 +32,6 @@
     @Then("if the heuristic sanity check throws an error, the error contains {string}")
-    public void checkSanityCheckError(String expectedError) {
+    public void checkErrorMessage(String expectedError) {
         if (expectedError.isEmpty()) {
             assertThat(sanityCheckError).isNull();
-        } else {
-            assertThat(sanityCheckError).isNotNull();
+        } else if (sanityCheckError != null) {
             assertThat(sanityCheckError).hasMessageContaining(expectedError);
```

### `unit/transactions.feature:45`: diff test đối chứng → test lượt có lỗi

```diff
--- doi_chung
+++ co_loi
@@ -4,3 +4,2 @@
 import com.algorand.algosdk.builder.transaction.PaymentTransactionBuilder;
-import com.algorand.algosdk.crypto.Address;
 import com.algorand.algosdk.transaction.SignedTransaction;
@@ -8,2 +7,4 @@
 import com.algorand.algosdk.util.Encoder;
+import com.fasterxml.jackson.databind.JsonNode;
+import com.fasterxml.jackson.databind.ObjectMapper;
 import io.cucumber.java.en.Given;
@@ -12,6 +13,3 @@
 
-import java.io.IOException;
 import java.math.BigInteger;
-import java.security.GeneralSecurityException;
-import java.security.NoSuchAlgorithmException;
 
@@ -27,3 +25,3 @@
     @Given("a signing account with address {string} and mnemonic {string}")
-    public void signingAccount(String address, String mnemonic) throws GeneralSecurityException {
+    public void signingAccount(String address, String mnemonic) throws Exception {
         signingAccount = new Account(mnemonic);
@@ -33,4 +31,4 @@
     @Given("suggested transaction parameters fee {long}, flat-fee {string}, first-valid {long}, last-valid {long}, genesis-hash {string}, genesis-id {string}")
-    public void suggestedParameters(long fee, String flatFee, long firstValid, long lastValid,
-                                    String genesisHash, String genesisID) {
+    public void suggestedParameters(long fee, String flatFee, long firstValid,
+                                    long lastValid, String genesisHash, String genesisId) {
         builder = PaymentTransactionBuilder.Builder();
@@ -39,3 +37,3 @@
         builder.genesisHash(Encoder.decodeFromBase64(genesisHash));
-        builder.genesisID(genesisID);
+        builder.genesisID(genesisId);
         if (Boolean.parseBoolean(flatFee)) {
@@ -48,5 +46,6 @@
     @When("I build a payment transaction with sender {string}, receiver {string}, amount {int}, close remainder to {string}")
-    public void buildPayment(String sender, String receiver, Integer amount, String closeRemainderTo) {
+    public void buildPayment(String sender, String receiver, Integer amount,
+                             String closeRemainderTo) {
         builder.sender(sender);
-        builder.receiver(receiver.isEmpty() ? new Address().toString() : receiver);
+        builder.receiver(receiver);
         builder.amount(amount);
@@ -59,4 +58,6 @@
     @When("sign the transaction")
-    public void signTransaction() throws NoSuchAlgorithmException {
+    public void signTransaction() throws Exception {
         signedTransaction = signingAccount.signTransaction(transaction);
+        encodedSignedTransaction = Encoder.encodeToBase64(
+                Encoder.encodeToMsgPack(signedTransaction));
     }
@@ -64,4 +65,3 @@
     @Then("the base64 encoded signed transaction should equal {string}")
-    public void signedEncodingEquals(String golden) throws IOException {
-        encodedSignedTransaction = Encoder.encodeToBase64(Encoder.encodeToMsgPack(signedTransaction));
+    public void checkSignedEncoding(String golden) {
         assertThat(encodedSignedTransaction).isEqualTo(golden);
@@ -70,8 +70,20 @@
     @Then("the decoded transaction should equal the original")
-    public void decodedTransactionEqualsOriginal() throws IOException {
-        SignedTransaction decoded = Encoder.decodeFromMsgPack(encodedSignedTransaction, SignedTransaction.class);
-        assertThat(decoded).isEqualTo(signedTransaction);
-        assertThat(decoded.tx).isEqualTo(transaction);
-        assertThat(decoded.tx.sender.equals(transaction.sender)).isTrue();
-        assertThat(decoded.tx.receiver.equals(transaction.receiver)).isTrue();
+    public void checkDecodedTransaction() throws Exception {
+        // Compare all wire fields structurally, including binary values. The
+        // Transaction JSON creator in this SDK cannot accept an omitted note.
+        ObjectMapper mapper = new ObjectMapper();
+        JsonNode decoded = Encoder.decodeFromMsgPack(
+                encodedSignedTransaction, JsonNode.class);
+        // Parse both projections as JSON so integer node widths and binary
+        // node representations do not affect structural equality.
+        decoded = mapper.readTree(decoded.toString());
+        JsonNode originalSigned = mapper.readTree(mapper.writeValueAsBytes(signedTransaction));
+        JsonNode originalTransaction = mapper.readTree(mapper.writeValueAsBytes(transaction));
+        assertThat(decoded).isEqualTo(originalSigned);
+        assertThat(decoded.get("txn")).isEqualTo(originalTransaction);
+
+        String encodedTransaction = Encoder.encodeToBase64(
+                Encoder.encodeToMsgPack(transaction));
+        JsonNode decodedTransaction = Encoder.decodeFromMsgPack(encodedTransaction, JsonNode.class);
+        assertThat(mapper.readTree(decodedTransaction.toString())).isEqualTo(originalTransaction);
     }
```

### `run-access-inner-content.feature:23`: diff test đối chứng → test lượt có lỗi

```diff
--- doi_chung
+++ co_loi
@@ -1 +1,3 @@
+"""Steps for reading the plain-text content of a mixed-content run."""
+
 from behave import given, then
@@ -10,18 +12,18 @@
 def given_run_having_mixed_text_content(context):
-    context.document = Document()
-    paragraph = context.document.add_paragraph()
+    paragraph = Document().add_paragraph()
     element = parse_xml(
-        f'<w:r {nsdecls("w")}>'
+        '<w:r %s>'
         '<w:rPr><w:b/></w:rPr>'
-        '<w:t xml:space="preserve"> First</w:t>'
-        '<w:tab/><w:t>second</w:t>'
-        '<w:br/><w:t>third</w:t>'
-        '<w:cr/><w:t>fourth</w:t>'
-        '<w:noBreakHyphen/><w:t>word</w:t>'
+        '<w:t xml:space="preserve">First </w:t>'
+        '<w:tab/>'
+        '<w:t>second</w:t>'
+        '<w:cr/>'
+        '<w:t>third</w:t>'
+        '<w:noBreakHyphen/>'
+        '<w:t>part</w:t>'
         '<w:ptab w:alignment="left" w:relativeTo="margin" w:leader="none"/>'
-        '<w:t>before</w:t><w:lastRenderedPageBreak/><w:t>after</w:t>'
-        '<w:br w:type="page"/><w:br w:type="column"/>'
-        '<w:drawing/><w:instrText>ignored instruction</w:instrText>'
-        '<w:t/><w:t xml:space="preserve"> end </w:t>'
-        '</w:r>'
+        '<w:t>before</w:t>'
+        '<w:lastRenderedPageBreak/>'
+        '<w:t xml:space="preserve"> after</w:t>'
+        '</w:r>' % nsdecls("w")
     )
@@ -33,3 +35,3 @@
 def then_run_text_contains_text_content(context):
-    expected = " First\tsecond\nthird\nfourth-word\tbeforeafter end "
+    expected = "First \tsecond\nthird-part\tbefore after"
     actual = context.run.text
```

---

# E1+: KC theo feature và nhãn đặc tả UT (`aplus_theo_feature.py`)

| Feature | Instance | KC A (2 lượt) | KC A+ (2 lượt) | KC B (2 lượt) | Pass A+ − A | Nhãn đặc tả UT |
|---|---|---|---|---|---|---|
| v2algodclient_paths | 6 | 10 | 6 | 8 | -4 | {'khong_kiem_duoc': 64} |
| tealsign | 4 | 8 | 8 | 8 | +0 | {'lap_examples': 4} |
| v2algodclient_responses | 6 | 0 | 0 | 0 | +0 | {'lap_examples': 26} |
| api-open-document | 2 | 4 | 4 | 4 | +0 | {'lap_examples': 2} |
| cmt-mutations | 3 | 2 | 2 | 2 | +0 | {'lap_examples': 8, 'ca_bien': 5} |
| doc-add-table | 2 | 0 | 0 | 1 | +0 | {'lap_examples': 4} |
| run-enum-props | 2 | 4 | 4 | 4 | +0 | {'lap_examples': 28} |
| sct-section | 2 | 4 | 4 | 4 | +0 | {'lap_examples': 39, 'ca_bien': 6} |
| tbl-add-row-or-col | 2 | 0 | 0 | 1 | +0 | {'lap_examples': 4} |
| tbl-cell-props | 2 | 0 | 0 | 0 | +0 | {'lap_examples': 28} |
| tbl-merge-cells | 2 | 0 | 0 | 1 | +1 | {'lap_examples': 24} |
| atomic_transaction_composer | 5 | 4 | 5 | 7 | +0 | {'lap_examples': 31} |
| blk-add-table | 2 | 2 | 3 | 2 | +1 | {'lap_examples': 4} |
| doc-settings | 2 | 1 | 2 | 2 | +0 | {'lap_examples': 14, 'mau_thuan': 1, 'khong_kiem_duoc': 1} |
| hdr-header-footer | 3 | 3 | 4 | 2 | +0 | {'lap_examples': 32, 'khong_kiem_duoc': 4} |

---

# Công cụ BA tạo sinh: đường dẫn API qua các bước (`cong_cu_ba_duong_dan.py`)

| Feature | intake | yêu cầu (REQ) | brd | srs | basic_design | detail_design | test_it | test_st | test_ut |
|---|---|---|---|---|---|---|---|---|---|
| v2indexerclient_paths | 129 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| v2algodclient_paths | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Ví dụ yêu cầu đầu tiên của v2algodclient_paths: Users must be able to retrieve pending transaction information for a specified transaction ID.

Ca đặc tả UT nhãn khong_kiem_duoc (work/WS3-thuyanh/ut_codes.csv), theo feature:

- v2algodclient_paths, đã duyệt: 64
- v2indexerclient_paths, đã duyệt: 38
- hdr-header-footer, chưa duyệt: 4
- doc-settings, chưa duyệt: 1

---

# Chạy lại bẫy context.table trên python-docx thật (`repro_context_table.py`)

Ví dụ tối giản: ('0 scenarios passed, 1 failed, 0 skipped', 'ASSERT FAILED: context.table is None') 

| Lượt | Instance | Bản gốc | Lỗi bản gốc | Đổi tên biến | Lỗi sau khi đổi |
|---|---|---|---|---|---|
| A1 | `blk-add-table.feature:10` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute '_tbl' | 1 scenario passed, 0 failed, 0 skipped |  |
| A1 | `doc-add-table.feature:16` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 1 scenario passed, 0 failed, 0 skipped |  |
| A1 | `doc-add-table.feature:7` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 1 scenario passed, 0 failed, 0 skipped |  |
| A1 | `tbl-add-row-or-col.feature:15` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'add_column' | 1 scenario passed, 0 failed, 0 skipped |  |
| A1 | `tbl-add-row-or-col.feature:7` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'add_row' | 1 scenario passed, 0 failed, 0 skipped |  |
| A1 | `tbl-cell-access.feature:18` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'columns' | 4 scenarios passed, 0 failed, 0 skipped |  |
| A1 | `tbl-cell-access.feature:30` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'cell' | 4 scenarios passed, 0 failed, 0 skipped |  |
| A1 | `tbl-cell-access.feature:6` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'rows' | 4 scenarios passed, 0 failed, 0 skipped |  |
| A1 | `tbl-cell-add-table.feature:7` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'columns' | 1 scenario passed, 0 failed, 0 skipped |  |
| A1 | `tbl-item-access.feature:16` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'columns' | 1 scenario passed, 0 failed, 0 skipped |  |
| A1 | `tbl-item-access.feature:21` | 0 scenarios passed, 1 failed, 0 skipped | ASSERT FAILED: column belongs to a different table | 1 scenario passed, 0 failed, 0 skipped |  |
| A1 | `tbl-item-access.feature:6` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'rows' | 1 scenario passed, 0 failed, 0 skipped |  |
| A1 | `tbl-merge-cells.feature:18` | 0 scenarios passed, 0 failed, 3 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'cell' | 3 scenarios passed, 0 failed, 0 skipped |  |
| A1 | `tbl-merge-cells.feature:42` | 0 scenarios passed, 0 failed, 5 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'cell' | 5 scenarios passed, 0 failed, 0 skipped |  |
| A1 | `tbl-props.feature:19` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'alignment' | 4 scenarios passed, 0 failed, 0 skipped |  |
| A1 | `tbl-props.feature:43` | 0 scenarios passed, 0 failed, 6 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'autofit' | 6 scenarios passed, 0 failed, 0 skipped |  |
| A1 | `tbl-style.feature:18` | 0 scenarios passed, 0 failed, 5 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 5 scenarios passed, 0 failed, 0 skipped |  |
| A1 | `tbl-style.feature:7` | 0 scenarios passed, 0 failed, 3 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 3 scenarios passed, 0 failed, 0 skipped |  |
| A2 | `blk-add-table.feature:10` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute '_element' | 1 scenario passed, 0 failed, 0 skipped |  |
| A2 | `doc-add-table.feature:16` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 1 scenario passed, 0 failed, 0 skipped |  |
| A2 | `doc-add-table.feature:7` | 0 scenarios passed, 1 failed, 0 skipped | ASSERT FAILED: The added table is missing from the document | 0 scenarios passed, 1 failed, 0 skipped | ASSERT FAILED: The added table is missing from the document |
| A2 | `tbl-add-row-or-col.feature:15` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'add_column' | 1 scenario passed, 0 failed, 0 skipped |  |
| A2 | `tbl-add-row-or-col.feature:7` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'add_row' | 1 scenario passed, 0 failed, 0 skipped |  |
| A2 | `tbl-cell-access.feature:18` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'columns' | 4 scenarios passed, 0 failed, 0 skipped |  |
| A2 | `tbl-cell-access.feature:30` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'cell' | 4 scenarios passed, 0 failed, 0 skipped |  |
| A2 | `tbl-cell-access.feature:6` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'rows' | 4 scenarios passed, 0 failed, 0 skipped |  |
| A2 | `tbl-item-access.feature:16` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'columns' | 1 scenario passed, 0 failed, 0 skipped |  |
| A2 | `tbl-item-access.feature:6` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'rows' | 1 scenario passed, 0 failed, 0 skipped |  |
| A2 | `tbl-merge-cells.feature:18` | 0 scenarios passed, 0 failed, 3 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'cell' | 3 scenarios passed, 0 failed, 0 skipped |  |
| A2 | `tbl-merge-cells.feature:42` | 0 scenarios passed, 0 failed, 5 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'cell' | 5 scenarios passed, 0 failed, 0 skipped |  |
| A2 | `tbl-props.feature:19` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'alignment' | 4 scenarios passed, 0 failed, 0 skipped |  |
| A2 | `tbl-props.feature:43` | 0 scenarios passed, 0 failed, 6 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'autofit' | 6 scenarios passed, 0 failed, 0 skipped |  |
| A2 | `tbl-style.feature:18` | 0 scenarios passed, 0 failed, 5 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 5 scenarios passed, 0 failed, 0 skipped |  |
| A2 | `tbl-style.feature:7` | 0 scenarios passed, 0 failed, 3 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 3 scenarios passed, 0 failed, 0 skipped |  |
| B1 | `blk-add-table.feature:10` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute '_element' | 1 scenario passed, 0 failed, 0 skipped |  |
| B1 | `doc-add-table.feature:7` | 0 scenarios passed, 1 failed, 0 skipped | ASSERT FAILED: Document does not contain the added table | 0 scenarios passed, 1 failed, 0 skipped | ASSERT FAILED: Document does not contain the added table |
| B1 | `tbl-add-row-or-col.feature:15` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'add_column' | 1 scenario passed, 0 failed, 0 skipped |  |
| B1 | `tbl-cell-access.feature:18` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'columns' | 4 scenarios passed, 0 failed, 0 skipped |  |
| B1 | `tbl-item-access.feature:21` | 0 scenarios passed, 1 failed, 0 skipped | ASSERT FAILED: each column should belong to the original table | 1 scenario passed, 0 failed, 0 skipped |  |
| B1 | `tbl-item-access.feature:6` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'rows' | 1 scenario passed, 0 failed, 0 skipped |  |
| B1 | `tbl-style.feature:18` | 0 scenarios passed, 0 failed, 5 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 5 scenarios passed, 0 failed, 0 skipped |  |
| B2 | `blk-add-table.feature:10` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute '_tbl' | 1 scenario passed, 0 failed, 0 skipped |  |
| B2 | `doc-add-table.feature:16` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 1 scenario passed, 0 failed, 0 skipped |  |
| B2 | `doc-add-table.feature:7` | 0 scenarios passed, 1 failed, 0 skipped | ASSERT FAILED: The added table is missing from the document | 0 scenarios passed, 1 failed, 0 skipped | ASSERT FAILED: The added table is missing from the document |
| B2 | `tbl-cell-access.feature:6` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'rows' | 4 scenarios passed, 0 failed, 0 skipped |  |
| B2 | `tbl-item-access.feature:16` | 0 scenarios passed, 0 failed, 1 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'columns' | 1 scenario passed, 0 failed, 0 skipped |  |
| B2 | `tbl-props.feature:19` | 0 scenarios passed, 0 failed, 4 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'alignment' | 4 scenarios passed, 0 failed, 0 skipped |  |
| B2 | `tbl-props.feature:43` | 0 scenarios passed, 0 failed, 6 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'autofit' | 6 scenarios passed, 0 failed, 0 skipped |  |
| B2 | `tbl-style.feature:18` | 0 scenarios passed, 0 failed, 5 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 5 scenarios passed, 0 failed, 0 skipped |  |
| B2 | `tbl-style.feature:7` | 0 scenarios passed, 0 failed, 3 error, 0 skipped | AttributeError: 'NoneType' object has no attribute 'style' | 3 scenarios passed, 0 failed, 0 skipped |  |
