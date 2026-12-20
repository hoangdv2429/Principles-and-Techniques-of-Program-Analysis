# Bảng duyệt 109 ca UT (đo lại UTQ-01 trên hai feature `*_paths`, bước 2)

Sinh bởi `lam_bang_duyet.py`. Nhãn theo `work/WS3-thuyanh/codebook.md`, nhất là luật 4.5 (kiểm lệch đối tượng). AI đề xuất nhãn; Thuỳ Anh đọc **từng ca**, đồng ý hoặc sửa. Ca đánh dấu ⚠ là ca gần ranh giới: ca có nói tới request hoặc tiêu chí truy vấn, cần đọc kỹ hơn. Chưa chạy UTQ-01 trên 109 ca này.

## v2algodclient_paths (algorand-sdk): 71 ca

Kịch bản gốc có 30 bước `Then`, bước nào cũng kiểm đường dẫn hoặc request (số dòng tính trong khối gherkin):

```
 11| Then expect the path used to be "<path>"
 19| Then expect the path used to be "<path>"
 28| Then expect the path used to be "<path>"
 37| Then expect the path used to be "<path>"
 45| Then expect the path used to be "<path>"
 53| Then expect the path used to be "<path>"
 61| Then expect the path used to be "<path>"
 70| Then expect the path used to be "<path>"
 78| Then expect the path used to be "<path>"
 86| Then expect the path used to be "<path>"
 97| Then expect the path used to be "<path>"
106| Then expect the path used to be "<path>"
115| Then expect the path used to be "<path>"
123| Then expect the path used to be "<path>"
131| Then expect the path used to be "<path>"
140| Then expect the path used to be "<path>"
148| Then expect the path used to be "<path>"
156| Then expect the path used to be "<path>"
164| Then expect the request to be "<method>" "<path>"
172| Then expect the request to be "<method>" "<path>"
180| Then expect the request to be "<method>" "<path>"
188| Then expect the request to be "<method>" "<path>"
196| Then expect the request to be "<method>" "<path>"
204| Then expect the request to be "<method>" "<path>"
212| Then expect the path used to be "<path>"
222| Then expect the path used to be "<path>"
231| Then expect the path used to be "<path>"
241| Then expect the path used to be "<path>"
251| Then expect the path used to be "<path>"
261| Then expect the path used to be "<path>"
```

### Ca 1 · `TC-UT-0001`

- **precondition:** A valid transaction ID T has available pending transaction information P. A different transaction has distinguishable information.
- **input:** Transaction ID T.
- **steps:** Invoke the module's pending transaction information retrieval operation with T. → Compare the returned information with the fixture associated with T.
- **expected:** The returned pending transaction information corresponds to T and matches P.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 2 · `TC-UT-0002`

- **precondition:** The processing step is isolated with pending transaction information P available for valid transaction ID T.
- **input:** Transaction ID T.
- **steps:** Execute the processing step with T. → Compare the returned information with P.
- **expected:** The information-available branch returns P corresponding to T.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 3 · `TC-UT-0003`

- **precondition:** M is a supported maximum greater than one. Independent fixtures contain M-1, M and M+1 pending transactions. All information is available.
- **input:** Maximum M; no account specified; each fixture in turn.
- **steps:** Invoke the module's pending transactions retrieval operation with maximum M against each fixture independently. → Check the membership and count of each result.
- **expected:** Each result contains pending transactions from its fixture and has at most M entries, including when M+1 transactions are available. No account restriction is required.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 4 · `TC-UT-0004`

- **precondition:** M is a supported maximum greater than one. Fixtures contain respectively M-1, M and M+1 pending transactions for valid account A, plus distinguishable pending transactions for account B.
- **input:** Maximum M; account A; each fixture in turn.
- **steps:** Invoke the module's pending transactions retrieval operation with M and A against each fixture independently. → Check the account association and count of each result.
- **expected:** Every returned transaction belongs to A, and every result contains at most M transactions.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 5 · `TC-UT-0005`

- **precondition:** The processing step is isolated. M is a supported maximum greater than one. Independent fixtures contain M-1, M and M+1 available pending transactions from multiple accounts.
- **input:** Maximum M; account unspecified; each fixture in turn.
- **steps:** Execute the processing step without an account against each fixture independently. → Inspect the selection restriction and each returned count.
- **expected:** The account-unspecified branch applies no caller-specified account restriction. Every returned transaction is pending, and every returned count is at most M.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 6 · `TC-UT-0006`

- **precondition:** The processing step is isolated. M is a supported maximum greater than one. Fixtures contain respectively M-1, M and M+1 pending transactions for A, plus transactions for B.
- **input:** Maximum M; valid account A; each fixture in turn.
- **steps:** Execute the processing step with M and A against each fixture independently. → Check the account association and count of each result.
- **expected:** The account-specified branch returns only pending transactions belonging to A, and each returned count is at most M.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 7 · `TC-UT-0007`

- **precondition:** R and R+1 are valid rounds. Status S for round R+1 is available.
- **input:** Specified round R.
- **steps:** Invoke the module's blockchain status operation with R. → Check the round associated with the returned status.
- **expected:** The operation returns available status corresponding to a round strictly greater than R; S at R+1 satisfies the requirement.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 8 · `TC-UT-0008`

- **precondition:** R-1, R and R+1 are valid rounds. Distinguishable statuses exist for these rounds, and a later status is available.
- **input:** Specified round R.
- **steps:** Invoke the module's blockchain status operation with R. → Compare the returned status's round with R.
- **expected:** The returned status corresponds to a round greater than R. Statuses at R and R-1 are not returned as the requested later status.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 9 · `TC-UT-0009`

- **precondition:** The processing step is isolated. R-1, R and R+1 are valid rounds with distinguishable statuses; status S at R+1 is available as a later status.
- **input:** Specified round R.
- **steps:** Execute the processing step with R. → Inspect the returned status and its associated round.
- **expected:** The later-status-available branch returns a status for a round strictly greater than R. S at R+1 is eligible; statuses at R and R-1 are ineligible.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 10 · `TC-UT-0010`

- **precondition:** Valid account A has available information containing created application parameters and created asset parameters.
- **input:** Account A; exclusion of created application parameters.
- **steps:** Invoke the module's account information operation with A and the specified exclusion. → Inspect the account association and excluded category in the result.
- **expected:** The result corresponds to A and contains no created application parameters.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 11 · `TC-UT-0011`

- **precondition:** Valid account A has available information containing both named parameter categories.
- **input:** Account A; exclusion of created asset parameters.
- **steps:** Invoke the module's account information operation with A and the specified exclusion. → Inspect the account association and excluded category in the result.
- **expected:** The result corresponds to A and contains no created asset parameters.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 12 · `TC-UT-0012`

- **precondition:** Valid account A has available information containing both named parameter categories.
- **input:** Account A; exclusion of both created application parameters and created asset parameters.
- **steps:** Invoke the module's account information operation with A and both exclusions. → Inspect the account association and both excluded categories.
- **expected:** The result corresponds to A and contains neither created application parameters nor created asset parameters.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 13 · `TC-UT-0013`

- **precondition:** Valid account A has available, distinguishable account information.
- **input:** Account A; neither named exclusion requested.
- **steps:** Invoke the module's account information operation with A and neither named exclusion. → Check the account associated with the result.
- **expected:** The returned information corresponds to A. Presence or absence of either named parameter category is not assessed.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 14 · `TC-UT-0014`

- **precondition:** The processing step is isolated with information for valid account A containing both named parameter categories.
- **input:** Account A; exclusion of created application parameters.
- **steps:** Execute the processing step with A and the application parameter exclusion. → Inspect the returned account information.
- **expected:** The result corresponds to A and omits created application parameters.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 15 · `TC-UT-0015`

- **precondition:** The processing step is isolated with information for valid account A containing both named parameter categories.
- **input:** Account A; exclusion of created asset parameters.
- **steps:** Execute the processing step with A and the asset parameter exclusion. → Inspect the returned account information.
- **expected:** The result corresponds to A and omits created asset parameters.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 16 · `TC-UT-0016`

- **precondition:** The processing step is isolated with information for valid account A containing both named parameter categories.
- **input:** Account A; both named exclusions.
- **steps:** Execute the processing step with A and both named exclusions. → Inspect the returned account information.
- **expected:** The result corresponds to A and omits both created application parameters and created asset parameters.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 17 · `TC-UT-0017`

- **precondition:** The processing step is isolated with distinguishable information available for valid account A.
- **input:** Account A; neither named exclusion requested.
- **steps:** Execute the processing step with A and neither named exclusion. → Check the account associated with the returned information.
- **expected:** The returned information corresponds to A. No presence or absence assertion is made for either named parameter category.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 18 · `TC-UT-0018`

- **precondition:** Valid round R has available block B with header H and distinguishable non-header contents.
- **input:** Round R; explicit block selection.
- **steps:** Invoke the module's block retrieval operation with R and block selection. → Compare the result with B.
- **expected:** The result is block B corresponding to R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 19 · `TC-UT-0019`

- **precondition:** Valid round R has available block B with header H and distinguishable non-header contents.
- **input:** Round R; explicit header-only selection.
- **steps:** Invoke the module's block retrieval operation with R and header-only selection. → Inspect the returned header and any non-header contents.
- **expected:** The result contains H corresponding to R and none of the rest of B.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 20 · `TC-UT-0020`

- **precondition:** The processing step is isolated with block B available for valid round R.
- **input:** Round R; explicit block selection.
- **steps:** Execute the processing step with R and block selection. → Compare the returned block with B.
- **expected:** The block branch returns B corresponding to R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 21 · `TC-UT-0021`

- **precondition:** The processing step is isolated with block B, header H and distinguishable non-header contents available for valid round R.
- **input:** Round R; explicit header-only selection.
- **steps:** Execute the processing step with R and header-only selection. → Inspect the returned contents.
- **expected:** The header-only branch returns H without the rest of B.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 22 · `TC-UT-0022`

- **precondition:** Valid asset identifier A identifies available asset X. Another asset is distinguishable from X.
- **input:** Asset identifier A.
- **steps:** Invoke the module's asset retrieval operation with A. → Compare the result with X.
- **expected:** The returned asset is X corresponding to A.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 23 · `TC-UT-0023`

- **precondition:** The processing step is isolated with asset X available for valid identifier A.
- **input:** Asset identifier A.
- **steps:** Execute the processing step with A. → Compare the result with X.
- **expected:** The asset-available branch returns X corresponding to A.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 24 · `TC-UT-0024`

- **precondition:** Valid application identifier A identifies available application X. Another application is distinguishable from X.
- **input:** Application identifier A.
- **steps:** Invoke the module's application retrieval operation with A. → Compare the result with X.
- **expected:** The returned application is X corresponding to A.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 25 · `TC-UT-0025`

- **precondition:** The processing step is isolated with application X available for valid identifier A.
- **input:** Application identifier A.
- **steps:** Execute the processing step with A. → Compare the result with X.
- **expected:** The application-available branch returns X corresponding to A.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 26 · `TC-UT-0026`

- **precondition:** Valid application A and valid box name N identify available box X. Distinguishable boxes also exist for application A with another name and for another application with name N.
- **input:** Application A; box name N.
- **steps:** Invoke the module's application box retrieval operation with A and N. → Compare the returned box with the three fixture boxes.
- **expected:** The result is X matching both A and N. Neither box matching only one input is returned.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 27 · `TC-UT-0027`

- **precondition:** The processing step is isolated with box X matching valid application A and box name N, plus distinguishable boxes matching only A or only N.
- **input:** Application A; box name N.
- **steps:** Execute the processing step with A and N. → Check both associations of the returned box.
- **expected:** The matching-box-available branch returns X matching both A and N.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 28 · `TC-UT-0028`

- **precondition:** M is a supported maximum greater than one. Fixtures contain respectively M-1, M and M+1 available boxes for valid application A, plus boxes belonging to another application.
- **input:** Application A; maximum M; each fixture in turn.
- **steps:** Invoke the module's application boxes listing operation with A and M against each fixture independently. → Check the application association and count of each result.
- **expected:** Every returned box belongs to A, and each result contains at most M boxes.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 29 · `TC-UT-0029`

- **precondition:** The processing step is isolated. M is a supported maximum greater than one. Fixtures contain respectively M-1, M and M+1 available boxes for valid application A, plus boxes for another application.
- **input:** Application A; maximum M; each fixture in turn.
- **steps:** Execute the processing step with A and M against each fixture independently. → Check the application association and count of each result.
- **expected:** Selection returns only boxes belonging to A, and each returned count is at most M.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 30 · `TC-UT-0030`

- **precondition:** Information X is available for valid account A and asset identifier S. Distinguishable information exists for A with another asset and for another account with S.
- **input:** Account A; asset identifier S.
- **steps:** Invoke the module's specified account asset information operation with A and S. → Compare the result with the fixture information.
- **expected:** The result is X associated with both A and S, rather than information matching only one input.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 31 · `TC-UT-0031`

- **precondition:** The processing step is isolated with information X available for valid account A and asset S, plus distinguishable single-input matches.
- **input:** Account A; asset identifier S.
- **steps:** Execute the processing step with A and S. → Check both associations of the returned information.
- **expected:** The corresponding-information-available branch returns X for account A and asset S together.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 32 · `TC-UT-0032`

- **precondition:** Information X is available for valid account A and application identifier P. Distinguishable information exists for A with another application and for another account with P.
- **input:** Account A; application identifier P.
- **steps:** Invoke the module's specified account application information operation with A and P. → Compare the result with the fixture information.
- **expected:** The result is X associated with both A and P, rather than information matching only one input.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 33 · `TC-UT-0033`

- **precondition:** The processing step is isolated with information X available for valid account A and application P, plus distinguishable single-input matches.
- **input:** Account A; application identifier P.
- **steps:** Execute the processing step with A and P. → Check both associations of the returned information.
- **expected:** The corresponding-information-available branch returns X for account A and application P together.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 34 · `TC-UT-0034`

- **precondition:** R and T are valid round and transaction inputs. H is a supported hash type. Proof P is available for the request. Distinguishable proofs exist for other round or transaction associations.
- **input:** Round R; transaction ID T; explicit supported hash type H.
- **steps:** Invoke the module's transaction proof retrieval operation with R, T and H. → Check the round and transaction associations of the returned proof.
- **expected:** The operation accepts explicit H and returns a proof corresponding to both R and T.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 35 · `TC-UT-0035`

- **precondition:** Valid round R and transaction ID T have a proof available for a request without an explicit hash type.
- **input:** Round R; transaction ID T; hash type omitted.
- **steps:** Invoke the module's transaction proof retrieval operation with R and T while omitting hash type. → Check the associations of the returned proof.
- **expected:** Omission is accepted, and the returned proof corresponds to both R and T. No particular hash selection is asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 36 · `TC-UT-0036` ⚠

- **precondition:** The processing step is isolated with proof P available for valid round R, transaction ID T and supported hash type H. The proof request can be inspected.
- **input:** Round R; transaction ID T; explicit hash type H.
- **steps:** Execute the processing step with R, T and H. → Inspect the proof request. → Check the associations of the returned proof.
- **expected:** The proof request retains supplied hash type H. The proof-available branch returns a proof corresponding to both R and T.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: kịch bản (scenario GetTransactionProof) kiểm đường dẫn có hashtype=sha512_256; ca chỉ nói request giữ hash type H, không nêu tên tham số hay chuỗi đường dẫn, phần còn lại kiểm nội dung trả về.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 37 · `TC-UT-0037`

- **precondition:** The processing step is isolated with a proof available for valid round R and transaction ID T when hash type is omitted.
- **input:** Round R; transaction ID T; hash type omitted.
- **steps:** Execute the processing step with R and T while omitting hash type. → Check the associations of the returned proof.
- **expected:** The omitted-hash-type branch accepts omission, and the proof-available branch returns a proof corresponding to both R and T. No hash selection behavior is asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 38 · `TC-UT-0038`

- **precondition:** Light block header proof P is available for valid round R. Another round has a distinguishable proof.
- **input:** Round R.
- **steps:** Invoke the module's light block header proof retrieval operation with R. → Compare the result with P.
- **expected:** The returned light block header proof is P corresponding to R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 39 · `TC-UT-0039`

- **precondition:** The processing step is isolated with light block header proof P available for valid round R.
- **input:** Round R.
- **steps:** Execute the processing step with R. → Compare the returned proof with P.
- **expected:** The proof-available branch returns light block header proof P corresponding to R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 40 · `TC-UT-0040`

- **precondition:** State proof P is available for valid round R. Another round has a distinguishable proof.
- **input:** Round R.
- **steps:** Invoke the module's state proof retrieval operation with R. → Compare the result with P.
- **expected:** The returned state proof is P corresponding to R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 41 · `TC-UT-0041`

- **precondition:** The processing step is isolated with state proof P available for valid round R.
- **input:** Round R.
- **steps:** Execute the processing step with R. → Compare the returned proof with P.
- **expected:** The proof-available branch returns state proof P corresponding to R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 42 · `TC-UT-0042`

- **precondition:** The block at valid round R has available hash H. Another round has a distinguishable block hash.
- **input:** Round R.
- **steps:** Invoke the module's block hash retrieval operation with R. → Compare the result with H.
- **expected:** The returned hash equals H for the block at R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 43 · `TC-UT-0043`

- **precondition:** The processing step is isolated with hash H available for the block at valid round R.
- **input:** Round R.
- **steps:** Execute the processing step with R. → Compare the returned hash with H.
- **expected:** The block-hash-available branch returns H for the block at R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 44 · `TC-UT-0044`

- **precondition:** Ledger state delta D is available for valid round R. Another round has a distinguishable delta.
- **input:** Round R.
- **steps:** Invoke the module's ledger state delta retrieval operation with R. → Compare the result with D.
- **expected:** The returned ledger state delta is D corresponding to R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 45 · `TC-UT-0045`

- **precondition:** The processing step is isolated with ledger state delta D available for valid round R.
- **input:** Round R.
- **steps:** Execute the processing step with R. → Compare the returned delta with D.
- **expected:** The delta-available branch returns D corresponding to R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 46 · `TC-UT-0046`

- **precondition:** R is a valid synchronization round. The state holder is isolated within one operation scope, and a successful update is available.
- **input:** Set synchronization round to R.
- **steps:** Invoke the module's set synchronization round operation with R. → Inspect the current synchronization round in the isolated state holder.
- **expected:** After successful setting, the current synchronization round equals R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 47 · `TC-UT-0047`

- **precondition:** The isolated synchronization round state holder has a previously set valid round R.
- **input:** Retrieve synchronization round.
- **steps:** Invoke the module's retrieve synchronization round operation. → Compare the returned value with R.
- **expected:** Retrieval returns current synchronization round R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 48 · `TC-UT-0048`

- **precondition:** The isolated state holder has a previously set synchronization round, and successful removal is available.
- **input:** Unset synchronization round.
- **steps:** Invoke the module's unset synchronization round operation. → Inspect whether the isolated state holder still has a synchronization round set.
- **expected:** After successful unsetting, the synchronization round is no longer set. No particular unset response representation is asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 49 · `TC-UT-0049`

- **precondition:** The processing step and state holder are isolated. R is a valid synchronization round, and a successful update is available.
- **input:** Operation set; round R.
- **steps:** Execute the processing step with the set operation and R. → Inspect the current synchronization round in the state holder.
- **expected:** The set branch updates the current synchronization round to R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 50 · `TC-UT-0050`

- **precondition:** The processing step is isolated with current synchronization round R already set.
- **input:** Operation retrieve.
- **steps:** Execute the processing step with the retrieve operation. → Compare the returned round with R.
- **expected:** The retrieve branch returns the currently set value R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 51 · `TC-UT-0051`

- **precondition:** The processing step is isolated with a previously set synchronization round and successful state removal available.
- **input:** Operation unset.
- **steps:** Execute the processing step with the unset operation. → Inspect whether the state holder has a synchronization round set.
- **expected:** The unset branch removes the setting, leaving no synchronization round set.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 52 · `TC-UT-0052`

- **precondition:** O is a valid offset. The module uses an isolated state holder within one scope, and a successful update is available.
- **input:** Set block timestamp offset to O.
- **steps:** Invoke the module's set block timestamp offset operation with O. → Inspect the current offset in the isolated state holder.
- **expected:** The current block timestamp offset equals the supplied value O after successful setting.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 53 · `TC-UT-0053`

- **precondition:** The isolated state holder contains valid offset O following a successful setting.
- **input:** Retrieve block timestamp offset.
- **steps:** Invoke the module's retrieve block timestamp offset operation. → Compare the returned value with O.
- **expected:** Retrieval returns O.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 54 · `TC-UT-0054`

- **precondition:** The processing step and state holder are isolated. O is a valid offset, and a successful update is available.
- **input:** Operation set; offset O.
- **steps:** Execute the processing step with the set operation and O. → Inspect the current offset in the state holder.
- **expected:** The set branch updates the current offset to O.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 55 · `TC-UT-0055`

- **precondition:** The processing step is isolated with current offset O established by a successful setting.
- **input:** Operation retrieve.
- **steps:** Execute the processing step with the retrieve operation. → Compare the returned offset with O.
- **expected:** The retrieve branch returns current offset O.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 56 · `TC-UT-0056`

- **precondition:** Ledger state delta D is available for valid transaction group identifier G. Another group has a distinguishable delta.
- **input:** Transaction group identifier G.
- **steps:** Invoke the module's transaction group ledger state delta retrieval operation with G. → Compare the result with D.
- **expected:** The returned ledger state delta is D corresponding to G.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 57 · `TC-UT-0057`

- **precondition:** The processing step is isolated with ledger state delta D available for valid transaction group identifier G.
- **input:** Transaction group identifier G.
- **steps:** Execute the processing step with G. → Compare the returned delta with D.
- **expected:** The delta-available branch returns D corresponding to G.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 58 · `TC-UT-0058`

- **precondition:** Transaction group ledger state deltas are available for valid round R. Deltas for another round are distinguishable.
- **input:** Round R.
- **steps:** Invoke the module's round transaction group ledger state deltas retrieval operation with R. → Check the round associations of the returned deltas.
- **expected:** The returned transaction group ledger state deltas correspond to R; deltas belonging solely to another round are not returned.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 59 · `TC-UT-0059`

- **precondition:** The processing step is isolated with transaction group ledger state deltas available for valid round R and distinguishable deltas for another round.
- **input:** Round R.
- **steps:** Execute the processing step with R. → Check the round associations of the returned deltas.
- **expected:** The deltas-available branch returns transaction group ledger state deltas corresponding to R.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 60 · `TC-UT-0060`

- **precondition:** L is a supported result limit greater than one. Independent fixtures have L-1, L and L+1 available account asset information entries. No end-of-results behavior is under test.
- **input:** Result limit L; no continuation token; each fixture in turn.
- **steps:** Invoke the module's account asset pagination operation without continuation against each fixture independently. → Check the type of information and result count in each page.
- **expected:** Each returned page contains account asset information and at most L results.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 61 · `TC-UT-0061`

- **precondition:** L is a supported result limit. A valid continuation token T is supplied as a fixture with a known corresponding subsequent page of available account asset information. Another continuation has distinguishable entries.
- **input:** Result limit L; valid continuation token T.
- **steps:** Invoke the module's account asset pagination operation with L and T. → Check the returned entries against T's corresponding subsequent page. → Count the returned entries.
- **expected:** The result is a subsequent page corresponding to T and contains at most L entries.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 62 · `TC-UT-0062`

- **precondition:** The processing step is isolated. L is a supported limit greater than one. Independent fixtures have L-1, L and L+1 available account asset information entries.
- **input:** Result limit L; no continuation token; each fixture in turn.
- **steps:** Execute the processing step without continuation against each fixture independently. → Check each returned page's information type and count.
- **expected:** The retrieval-without-continuation branch returns a page of account asset information containing no more than L results.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 63 · `TC-UT-0063`

- **precondition:** The processing step is isolated. Valid token T selects a known subsequent page of account asset information. L is a supported limit.
- **input:** Result limit L; valid continuation token T.
- **steps:** Execute the processing step with L and T. → Check the returned entries against the continuation fixture. → Count the returned entries.
- **expected:** The valid-continuation branch returns a subsequent page corresponding to T with no more than L results.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 64 · `TC-UT-0064`

- **precondition:** L is a supported limit greater than one. Independent fixtures contain L-1, L and L+1 available account application information entries with corresponding application parameters.
- **input:** Result limit L; no continuation token; application parameter inclusion requested; each fixture in turn.
- **steps:** Invoke the module's account application pagination operation with inclusion requested against each fixture independently. → Count each page's entries. → Check the application parameters associated with each returned entry.
- **expected:** Each page contains at most L account application information entries. Corresponding application parameters are present for every returned entry.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 65 · `TC-UT-0065`

- **precondition:** L is a supported limit. Valid continuation token T has a known subsequent page of account application information with corresponding application parameters.
- **input:** Result limit L; token T; application parameter inclusion requested.
- **steps:** Invoke the module's account application pagination operation with L, T and inclusion requested. → Check the page's correspondence to T. → Count the returned entries. → Check the parameters associated with each returned entry.
- **expected:** The page corresponds to continuation T, contains no more than L entries, and includes application parameters corresponding to every returned entry.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 66 · `TC-UT-0066`

- **precondition:** L is a supported limit. Account application information is available without continuation and for a fixture-supplied valid continuation token T.
- **input:** Result limit L; inclusion not requested; independently without a token and with T.
- **steps:** Invoke the module's account application pagination operation without a token and without inclusion requested. → Invoke the same operation independently with T and without inclusion requested. → Check each page's result count and the continued page's correspondence to T.
- **expected:** Both calls return account application information pages with at most L entries. The continued page corresponds to T. Presence or absence of application parameters is not assessed.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 67 · `TC-UT-0067`

- **precondition:** The processing step is isolated. L is a supported limit greater than one. Independent fixtures contain L-1, L and L+1 available account application information entries with corresponding parameters.
- **input:** Result limit L; no continuation token; inclusion requested; each fixture in turn.
- **steps:** Execute the processing step without continuation and with inclusion requested against each fixture independently. → Count each page's entries. → Check the parameters associated with each returned entry.
- **expected:** The retrieval-without-continuation branch returns a page with at most L entries. The inclusion-requested branch includes application parameters corresponding to every returned entry.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 68 · `TC-UT-0068`

- **precondition:** The processing step is isolated. L is a supported limit. Valid token T selects a known subsequent page with available account application information and corresponding parameters.
- **input:** Result limit L; token T; inclusion requested.
- **steps:** Execute the processing step with L, T and inclusion requested. → Check the page's correspondence to T. → Count the returned entries. → Check the parameters associated with each returned entry.
- **expected:** The valid-continuation branch returns a page corresponding to T with at most L entries. Application parameters are included for every corresponding returned entry.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 69 · `TC-UT-0069`

- **precondition:** The processing step is isolated. L is a supported limit. Account application information is available without continuation and for fixture-supplied valid token T.
- **input:** Result limit L; inclusion not requested; independently without a token and with T.
- **steps:** Execute the processing step without continuation and without inclusion requested. → Execute the processing step independently with T and without inclusion requested. → Check both returned counts and the continued page's correspondence to T.
- **expected:** Both retrieval branches return account application information pages containing at most L entries. The valid-continuation result corresponds to T. No assertion is made about application parameter presence.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 70 · `TC-UT-0070`

- **precondition:** The block at valid round R is available and contains transactions with known identifiers. Another round has distinguishable transaction identifiers.
- **input:** Block round R.
- **steps:** Invoke the module's block transaction identifiers retrieval operation with R. → Check the returned identifiers against transactions in the block at R.
- **expected:** Returned identifiers correspond to transactions in the block at R; identifiers belonging solely to another block are not returned. No ordering is asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 71 · `TC-UT-0071`

- **precondition:** The processing step is isolated with an available block at valid round R containing transactions with known identifiers and distinguishable identifiers for another block.
- **input:** Block round R.
- **steps:** Execute the processing step with R. → Check the returned identifiers against transactions in the block at R.
- **expected:** The block-available branch returns transaction identifiers corresponding to transactions in the block at R. No ordering is asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (Then expect the path used to be …, expect the request to be …), còn ca kiểm nội dung trả về; không nhắc tới đường dẫn nào.

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

## v2indexerclient_paths (algorand-sdk): 38 ca

Kịch bản gốc có 28 bước `Then`, bước nào cũng kiểm đường dẫn hoặc request (số dòng tính trong khối gherkin):

```
 10| Then expect the path used to be "<path>"
 21| Then expect the path used to be "<path>"
 44| Then expect the path used to be "<path>"
 65| Then expect the path used to be "<path>"
 73| Then expect the path used to be "<path>"
 82| Then expect the path used to be "<path>"
 90| Then expect the path used to be "<path>"
103| Then expect the path used to be "<path>"
112| Then expect the path used to be "<path>"
137| Then expect the path used to be "<path>"
153| Then expect the path used to be "<path>"
166| Then expect the path used to be "<path>"
174| Then expect the path used to be "<path>"
182| Then expect the path used to be "<path>"
190| Then expect the path used to be "<path>"
198| Then expect the path used to be "<path>"
207| Then expect the path used to be "<path>"
216| Then expect the path used to be "<path>"
228| Then expect the path used to be "<path>"
241| Then expect the path used to be "<path>"
251| Then expect the path used to be "<path>"
265| Then expect the path used to be "<path>"
279| Then expect the path used to be "<path>"
293| Then expect the path used to be "<path>"
307| Then expect the path used to be "<path>"
317| Then expect the path used to be "<path>"
327| Then expect the path used to be "<path>"
336| Then expect the path used to be "<path>"
```

### Ca 72 · `TC-UT-0001` ⚠

- **precondition:** The asset balance module is isolated using an inspectable logical balance data substitute. Fixtures distinguish assets A and B and contain valid amounts immediately below, at and immediately above bound c. Valid limit 2 is available.
- **input:** Independent requests for A: lower bound c; upper bound c; limit 2 with 1, 2 and 3 eligible balances.
- **steps:** Configure the balance data substitute for the current request. → Invoke the asset balance lookup module. → Inspect the mapped asset and supplied criterion. → Compare the results with the matching fixture balances.
- **expected:** Each request maps A and its supplied bound or limit to the corresponding selections. Lower-bound results exclude the amount below c and retain c and the amount above; upper-bound results retain below and c and exclude above. Limited results contain no more than 2 balances. Matching balances map to results, and all returned balances belong to A. No ordering is asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 73 · `TC-UT-0002` ⚠

- **precondition:** The balance processing step is isolated using an inspectable logical balance data substitute. Fixtures distinguish assets A and B and provide valid amounts immediately outside, at and immediately inside compatible bounds l and u. Valid limit 2 is available.
- **input:** Independent A requests with lower bound c, upper bound c, compatible lower l and upper u together, or limit 2 with 1, 2 and 3 eligible balances. Single-bound fixtures contain amounts immediately below, at and immediately above c.
- **steps:** Configure the balance data substitute for the current request. → Execute the asset balance processing step. → Inspect the mapped asset and supplied criteria. → Compare the results with the matching fixture balances.
- **expected:** A and every supplied criterion reach their corresponding logical selections. Amounts outside either supplied bound are excluded; equality and immediately inside values remain eligible. Single-bound runs retain equality and the inside adjacent value and exclude the outside adjacent value. Limited results contain no more than 2 balances. Matching balances for A map to results without an asserted order or concrete representation.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 74 · `TC-UT-0003` ⚠

- **precondition:** The asset transaction module is isolated using an inspectable logical transaction data substitute. Valid fixtures distinguish A from another asset and provide positive and negative matches for every stated filter. Boundary fixtures contain values immediately below, at and immediately above valid round r, time t and amount c.
- **input:** Independent A requests with existing transaction identifier, note prefix, transaction type, signature type, exact round r, minimum round r, maximum round r, before-time t, after-time t, lower amount c, upper amount c, address or selected rekey restriction. Another request supplies address with sender role. Limit requests supply valid limit 2 with 1, 2 and 3 eligible transactions.
- **steps:** Configure the transaction data substitute for the current request. → Invoke the asset transaction lookup module. → Inspect the mapped asset scope and supplied selections. → Compare the results with the matching fixture transactions.
- **expected:** A and every supplied criterion map to their corresponding selections, and matching transactions map to results. Identifier selects its transaction within A. Prefix, type, signature and address retain their stated matches. Exact round retains only r; minimum round retains r and above; maximum round retains r and below. Before-time retains only times below t; after-time retains only times above t, excluding equality in both cases. Lower amount retains c and above; upper amount retains c and below. Sender role excludes matches occurring only in other roles. Selected rekey restriction excludes non-rekeying transactions. Each limited result contains at most 2 transactions. Transactions outside A are excluded. No unresolved filter interactions or prefix comparison rules are asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 75 · `TC-UT-0004` ⚠

- **precondition:** The asset transaction processing step is isolated using an inspectable logical transaction data substitute. Valid fixtures distinguish assets and positive and negative filter matches. Fixtures contain adjacent values below, at and above valid round r, time t and amount c.
- **input:** Independent A requests with existing transaction identifier, known note prefix, transaction type, signature type, exact round r, minimum round r, maximum round r, before-time t, after-time t, lower amount c, upper amount c, address, address with sender role, selected rekey restriction, or valid limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the transaction data substitute for the current run. → Execute the asset transaction processing step. → Inspect the mapped scope and supplied criteria. → Compare the results with the matching fixture transactions.
- **expected:** A and each supplied criterion map to their corresponding logical scope, filter or limit. Identifier returns its transaction within A. Prefix, type, signature and address retain matching transactions. Exact round retains only r. Minimum round excludes below and includes r and above; maximum round includes below and r and excludes above. Before-time retains only before t; after-time retains only after t; both exclude equality. Lower amount excludes below c and includes c and above; upper amount includes below and c and excludes above. Sender selection requires a sender match. Rekey selection retains only rekeying transactions. Limited results contain no more than 2 transactions. Matching data map to results, excluding transactions outside A.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 76 · `TC-UT-0005` ⚠

- **precondition:** The account transaction module is isolated using an inspectable logical transaction data substitute. Valid fixtures distinguish account A from another account and provide matches and nonmatches for every stated filter. Adjacent valid round, time and amount boundary values are available.
- **input:** Independent A requests with existing transaction identifier, note prefix, transaction type, signature type, asset, exact round r, minimum round r, maximum round r, before-time t, after-time t, lower amount c, upper amount c or selected rekey restriction. Limit requests supply valid limit 2 with 1, 2 and 3 eligible transactions.
- **steps:** Configure the transaction data substitute for the current request. → Invoke the account transaction lookup module. → Inspect the mapped account scope and supplied selections. → Compare the results with the matching fixture transactions.
- **expected:** A and every supplied criterion reach their corresponding selections. Matching transactions within A map to results. Identifier retains its matching transaction; prefix, type, signature and asset retain their respective matches. Exact round retains only r. Minimum and maximum rounds include equality and the inside adjacent value and exclude the outside adjacent value. Before-time and after-time exclude equality and retain only the respective earlier or later values. Currency bounds include equality and the inside adjacent value and exclude the outside adjacent value. Rekey selection excludes non-rekeying transactions. Limited results contain at most 2 transactions. No unresolved filter interactions or ordering are asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 77 · `TC-UT-0006` ⚠

- **precondition:** The account transaction processing step is isolated using an inspectable logical transaction data substitute. Valid fixtures distinguish accounts and positive and negative filter matches and contain values immediately below, at and above valid round r, time t and amount c.
- **input:** Independent A requests with existing transaction identifier, note prefix, transaction type, signature type, asset, exact round r, minimum round r, maximum round r, before-time t, after-time t, lower amount c, upper amount c or selected rekey restriction. Limit requests supply valid limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the transaction data substitute for the current run. → Execute the account transaction processing step. → Inspect the mapped account scope and supplied criteria. → Compare the results with the matching fixture transactions.
- **expected:** A and supplied criteria map to corresponding selections, and matching data map to results. Identifier returns its transaction within A. Prefix, transaction type, signature type and asset retain their matches. Exact round retains only r; minimum round retains r and above; maximum round retains r and below. Before-time retains only below t; after-time retains only above t. Lower amount retains c and above; upper amount retains c and below. Selected rekey restriction retains only rekeying transactions. Each limited result contains at most 2 transactions. Transactions outside A are excluded.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 78 · `TC-UT-0007` ⚠

- **precondition:** The block lookup module is isolated using an inspectable logical retrieval substitute. Existing valid round r has a block with distinguishable header and non-header content.
- **input:** Independent requests for r with header-only explicitly selected and explicitly disabled.
- **steps:** Configure the retrieval substitute for the current content selection. → Invoke the block lookup module. → Inspect the mapped round and content selection. → Compare the result with the selected content.
- **expected:** Both requests select r and propagate the explicit option. Header-only selected returns the header without other block content. Header-only explicitly disabled maps the retrieved full block to the result. No omitted-option default is asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 79 · `TC-UT-0008` ⚠

- **precondition:** The block processing step is isolated using an inspectable logical retrieval substitute. Existing valid round r has distinguishable header and remaining block content.
- **input:** Independent requests for r with header-only explicitly selected and explicitly disabled.
- **steps:** Configure the retrieval substitute for the current content selection. → Execute the block lookup processing step. → Inspect the mapped round and propagated option. → Compare the result with the selected content.
- **expected:** The step maps r to round selection and propagates the supplied option. Header-only selected returns only the header. Explicitly disabled header-only returns the retrieved full block. No omitted-option default is asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 80 · `TC-UT-0009` ⚠

- **precondition:** The account lookup module is isolated using an inspectable logical retrieval substitute. Existing account A has distinguishable content in all four excludable categories. Available historical information at valid round r differs from information at another round.
- **input:** Independent A requests with supplied round r, asset holdings excluded alone, created assets excluded alone, application local states excluded alone or created applications excluded alone.
- **steps:** Configure the retrieval substitute for the current request. → Invoke the account lookup module. → Inspect the mapped account and supplied historical selection or omission. → Compare the result with the selected account information.
- **expected:** Every request selects A. Supplied r maps to historical selection and returns information as of r. Each individual exclusion maps to its corresponding category omission and that category is absent from the result. Retrieved account information maps to the result with the specified omission. No exclusion combinations or default round are asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 81 · `TC-UT-0010` ⚠

- **precondition:** The account lookup processing step is isolated using an inspectable logical retrieval substitute. A exists, historical information at valid round r is available, and each individually excludable category contains identifiable content.
- **input:** Independent A requests with supplied round r or one individual exclusion: asset holdings, created assets, application local states or created applications.
- **steps:** Configure the retrieval substitute for the current request. → Execute the account lookup processing step. → Inspect the mapped account and supplied round or omission. → Compare the result with the selected account information.
- **expected:** A maps to account selection. Supplied r maps to historical selection and its historical information maps to the result. Each individually selected exclusion maps to its corresponding omission and that category is absent from the result. No required exclusion combinations or default round are asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 82 · `TC-UT-0011` ⚠

- **precondition:** The asset lookup module is isolated using an inspectable logical information substitute. Valid existing assets A and B have distinguishable information.
- **input:** Asset A.
- **steps:** Configure the substitute to return A's matching information for selection A. → Invoke the asset lookup module for A. → Inspect the mapped asset selection. → Compare the result with A's information.
- **expected:** A maps to asset selection. The result represents A's matching information and does not substitute B's information.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 83 · `TC-UT-0012` ⚠

- **precondition:** The asset lookup processing step is isolated using an inspectable logical information substitute. Valid asset A exists and its information differs from another asset's information.
- **input:** Asset A.
- **steps:** Configure the substitute to return matching information for A. → Execute the asset lookup processing step. → Inspect the mapped asset selection. → Compare the result with A's information.
- **expected:** A maps to the asset information operation's asset selection. A's matching information maps to the returned lookup result.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 84 · `TC-UT-0013` ⚠

- **precondition:** The account search module is isolated using an inspectable logical account data substitute. Fixtures distinguish asset and authenticating-address matches, online and offline accounts, historical information and all four excludable categories. Valid amounts immediately below, at and above c and valid limit 2 are available.
- **input:** Independent searches with no numeric filter, asset, authenticating address, lower amount c, upper amount c, round r, online restriction enabled, online restriction disabled, each individual exclusion separately, or limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the account data substitute for the current search. → Invoke the account search module. → Inspect the mapped supplied criteria. → Compare the results with the matching account information.
- **expected:** The search without a numeric filter is accepted. Each supplied criterion maps to its corresponding filter, limit, historical selection, restriction setting or omission. Asset and authenticating-address filters retain only matches. Lower amount excludes below c and retains c and above; upper amount retains below and c and excludes above. Supplied r returns information as of r. Enabled online restriction excludes offline accounts; disabled restriction retains otherwise matching offline accounts. Each individual exclusion omits its corresponding category. Limited results contain at most 2 accounts. Matching account information maps to results.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 85 · `TC-UT-0014` ⚠

- **precondition:** The account search processing step is isolated using an inspectable logical account data substitute. Fixtures provide asset and authenticating-address matches and nonmatches, online and offline accounts, available historical information and identifiable content in each excludable category. Adjacent valid amount values and valid limit 2 are available.
- **input:** Independent searches with no numeric filter, asset, authenticating address, lower amount c, upper amount c, supplied round r, online restriction enabled, online restriction disabled, each individual exclusion separately, or limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the account data substitute for the current run. → Execute the account search processing step. → Inspect the mapped supplied criteria. → Compare the results with the matching account information.
- **expected:** A search without a nonzero numeric filter is accepted. Supplied criteria map to their corresponding logical selections. Asset and authenticating address retain matches. Both amount bounds include equality and the inside adjacent value and exclude the outside adjacent value. Round r selects information as of r. Enabled restriction retains only online accounts; disabled restriction does not remove otherwise matching offline accounts. Each individual exclusion removes its category. Limited results contain at most 2 accounts. Matching information maps to results with the specified omissions.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 86 · `TC-UT-0015` ⚠

- **precondition:** The transaction search module is isolated using an inspectable logical transaction data substitute. Valid fixtures distinguish every stated individual filter, sender and other address roles, close-to-only matches, group membership and rekey status. Boundary fixtures contain adjacent valid round, time and amount values.
- **input:** Independent searches with neither account nor asset, account, asset, existing transaction identifier, note prefix, transaction type, signature type, exact round r, minimum round r, maximum round r, before-time t, after-time t, lower amount c, upper amount c, account with sender role, account with close-to exclusion selected, group identifier, selected rekey restriction, or valid limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the transaction data substitute for the current search. → Invoke the transaction search module. → Inspect the mapped supplied criteria. → Compare the results with the matching fixture transactions.
- **expected:** The search without account and asset is accepted. Each supplied criterion maps to its corresponding filter or limit. Account, asset, identifier, prefix, type, signature and group retain their stated matches. Exact round retains only r. Minimum and maximum rounds include equality and the inside adjacent value and exclude the outside adjacent value. Before-time and after-time exclude equality and retain only the respective earlier or later values. Currency bounds include equality and the inside adjacent value and exclude the outside adjacent value. Sender role requires the account address in the sender role. Close-to exclusion removes close-to-only matches while retaining otherwise matching transactions with a non-close-to match. Rekey restriction removes non-rekeying transactions. Limited results contain at most 2 transactions. Matching transactions map to results.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 87 · `TC-UT-0016` ⚠

- **precondition:** The transaction search processing step is isolated using an inspectable logical transaction data substitute. Valid fixtures provide matches and nonmatches for each stated branch, distinguish sender, close-to-only, group and rekey conditions, and contain values immediately below, at and above round r, time t and amount c.
- **input:** Independent searches with neither account nor asset, account only, asset only, existing transaction identifier, known note prefix, transaction type, signature type, exact round r, minimum round r, maximum round r, before-time t, after-time t, lower amount c, upper amount c, account with sender role, account with selected close-to exclusion, group identifier, selected rekey restriction, or valid limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the transaction data substitute for the current run. → Execute the transaction search processing step. → Inspect the mapped supplied criteria. → Compare the results with the matching fixture transactions.
- **expected:** The no-account/no-asset branch is accepted. Supplied criteria map to corresponding filters or limit. Account and asset retain matches; identifier returns its transaction; prefix, type, signature and group retain their stated matches. Exact round retains only r. Minimum round retains r and above and excludes below; maximum round retains below and r and excludes above. Before-time retains only before t; after-time retains only after t; equality is excluded. Lower amount retains c and above; upper amount retains c and below. Sender role requires a sender match. Close-to exclusion omits close-to-only matches and retains otherwise matching transactions with another matching role. Rekey restriction retains only rekeying transactions. Limited results contain at most 2 transactions. Matching data map to results.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 88 · `TC-UT-0017` ⚠

- **precondition:** The block header search module is isolated using an inspectable logical header data substitute. Fixtures contain adjacent valid round and time boundary values, distinct nonempty address lists, an established valid continuation token K and valid limit 2.
- **input:** Independent searches with minimum round r, maximum round r, before-time t, after-time t, proposer list P, expired-address list E, absent-address list A, valid token K, no token with matching headers, or limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the header data substitute for the current search. → Invoke the block header search module. → Inspect the mapped criteria and propagated lists or token. → Compare the results with the matching headers or continuation.
- **expected:** Bounds and limit map to corresponding criteria. Minimum round includes r and above and excludes below; maximum round includes below and r and excludes above. Before-time and after-time exclude equality and retain only respective earlier or later headers. Each list propagates unchanged to its corresponding proposer, expired-address or absent-address selection; designated matching headers map to results without asserting list matching semantics. K propagates to continuation input and its returned continuation maps to results. Without a token, matching headers map to results. Limited results contain at most 2 headers.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 89 · `TC-UT-0018` ⚠

- **precondition:** The block header search processing step is isolated using an inspectable logical header data substitute. Fixtures contain values immediately below, at and above valid round r and time t, distinct nonempty address lists, established valid token K and valid limit 2.
- **input:** Independent searches with minimum round r, maximum round r, before-time t, after-time t, each address list individually, valid token K, no token with matching headers, or limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the header data substitute for the current run. → Execute the block header search processing step. → Inspect the mapped criteria and propagated lists or token. → Compare the results with the matching headers or continuation.
- **expected:** Each supplied round bound, time bound and limit reaches its corresponding criterion. Round equality and the inside adjacent value remain eligible; the outside adjacent value is excluded. Time equality is excluded, with only strictly earlier or later values eligible respectively. Each list reaches its corresponding selection unchanged, without asserting list matching semantics. Valid K propagates and obtains continuation of that search. Without a token, matching headers map to results. Limited results contain at most 2 headers.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 90 · `TC-UT-0019` ⚠

- **precondition:** The asset search module is isolated using an inspectable logical asset data substitute. Valid fixtures distinguish creator C and asset A from nonmatches. The substitute provides designated matching assets for name and unit-name selections without specifying how matches are determined. Valid limit 2 is available.
- **input:** Independent searches with no criteria, creator C, asset identifier A, name N, unit name U, or limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the asset data substitute for the current search. → Invoke the asset search module. → Inspect the mapped supplied selections. → Compare the results with the substitute's designated matching assets.
- **expected:** The no-criteria search is accepted and matching data map to results. Each supplied criterion maps to its corresponding selection. Creator C retains only assets created by C; identifier A retains only A. N reaches the name selection unchanged and U reaches the unit-name selection unchanged. For those selections, the substitute's designated matching assets map to results. Limited results contain at most 2 assets. No expected match depends on exact versus partial matching or case sensitivity.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 91 · `TC-UT-0020` ⚠

- **precondition:** The asset search processing step is isolated using an inspectable logical asset data substitute. Valid fixtures distinguish creator and asset-identifier matches. The substitute provides designated results for name and unit-name selections without defining their comparison rules. Valid limit 2 is available.
- **input:** Independent searches with no criteria, creator C, asset identifier A, name N, unit name U, or limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the asset data substitute for the current run. → Execute the asset search processing step. → Inspect the mapped supplied selections. → Compare the results with the substitute's designated matching assets.
- **expected:** The no-criteria branch is accepted. Each supplied limit, creator, name, unit name or identifier maps to its corresponding selection. Creator selection excludes other creators' assets; identifier selection retains only its asset. N propagates unchanged to name selection and U propagates unchanged to unit-name selection. Designated matching data map to results without asserting exact versus partial matching or case sensitivity. Limited results contain at most 2 assets.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 92 · `TC-UT-0021` ⚠

- **precondition:** The application search module is isolated using an inspectable logical application data substitute. Valid fixtures distinguish application A and creator C from other identifiers and creators.
- **input:** Independent searches with application identifier A alone and creator C alone.
- **steps:** Configure the application data substitute for the current search. → Invoke the application search module. → Inspect the mapped identifier or creator selection. → Compare the results with the matching applications.
- **expected:** A maps to application selection and results contain only A. C maps to creator selection and results contain only applications created by C. Matching applications map to results in both branches. Neither both-filter nor neither-filter behavior is asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 93 · `TC-UT-0022` ⚠

- **precondition:** The application search processing step is isolated using an inspectable logical application data substitute. Valid fixtures contain existing application A and applications created by C and another creator.
- **input:** Independent requests with identifier A only and creator C only.
- **steps:** Configure the application data substitute for the current request. → Execute the application search processing step. → Inspect the mapped selection. → Compare the results with the matching applications.
- **expected:** The identifier branch maps A to application selection and retains only A. The creator branch maps C to creator selection and retains only applications created by C. Both branches map matching applications to returned results. No behavior for both filters or neither filter is asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 94 · `TC-UT-0023` ⚠

- **precondition:** The application lookup module is isolated using an inspectable logical retrieval substitute. Valid existing applications A and B have distinguishable information.
- **input:** Application A.
- **steps:** Configure the retrieval substitute to return A's information for selection A. → Invoke the application lookup module. → Inspect the mapped application selection. → Compare the result with A's matching information.
- **expected:** A maps to application selection. The result represents A's matching information rather than B's information.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 95 · `TC-UT-0024` ⚠

- **precondition:** The application lookup processing step is isolated using an inspectable logical retrieval substitute. Valid application A exists and has identifiable information.
- **input:** Application A.
- **steps:** Configure the retrieval substitute to return A's matching information. → Execute the application lookup processing step. → Inspect the mapped application selection. → Compare the result with A's information.
- **expected:** The step selects A in the retrieval operation and maps A's matching information to the returned lookup result.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 96 · `TC-UT-0025` ⚠

- **precondition:** The application box lookup module is isolated using an inspectable logical retrieval substitute. Valid fixtures contain box N in application A, box N in application B and another box in A, all with distinguishable content.
- **input:** Application A and box name N.
- **steps:** Configure the retrieval substitute to return the box jointly selected by A and N. → Invoke the application box lookup module. → Inspect the joint selection. → Compare the result with the box belonging to A and named N.
- **expected:** A and N propagate together as the joint box selection. The result maps the box selected by that pair and does not substitute the same-named box from B or another box in A.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 97 · `TC-UT-0026` ⚠

- **precondition:** The application box lookup processing step is isolated using an inspectable logical retrieval substitute. The valid pair A and N identifies an existing box distinguishable from boxes sharing only one selection value.
- **input:** Application A and box name N.
- **steps:** Configure the retrieval substitute with the matching box for A and N. → Execute the application box lookup processing step. → Inspect the joint selection. → Compare the result with the matching box.
- **expected:** A and N propagate together as joint box selection. The matching box maps to the result. A box sharing only the application or only the name is not substituted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 98 · `TC-UT-0027` ⚠

- **precondition:** The application box search module is isolated using an inspectable logical box data substitute. Valid fixtures distinguish boxes for A and B. Valid maximum 2 and an established valid continuation token K for A's search are available.
- **input:** Independent A requests without a token using maximum 2 and eligible counts 1, 2 and 3; a request with valid K and maximum 2.
- **steps:** Configure the box data substitute for the current request. → Invoke the application box search module. → Inspect the mapped application scope, count constraint and token. → Compare the results with the matching boxes or continuation.
- **expected:** A maps to application scope and 2 to the result count constraint. Without a token, matching boxes map to results. K maps to continuation input and its returned continuation maps to results. All returned boxes belong to A and every result contains at most 2 boxes.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 99 · `TC-UT-0028` ⚠

- **precondition:** The application box search processing step is isolated using an inspectable logical box data substitute. Valid fixtures distinguish boxes for A and another application. Valid maximum 2 and valid token K for A's search are available.
- **input:** Independent A requests without a token using maximum 2 and eligible counts 1, 2 and 3; a continuation request with K and maximum 2.
- **steps:** Configure the box data substitute for the current run. → Execute the application box search processing step. → Inspect the mapped scope, count constraint and token. → Compare the results with the matching boxes or continuation.
- **expected:** A maps to application scope and maximum 2 to the count constraint. Without a token, the step obtains matching boxes. With K, it propagates K and obtains continuation of that search. Matching boxes or continuation map to results containing only A's boxes and no more than 2 boxes.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 100 · `TC-UT-0029` ⚠

- **precondition:** The application log lookup module is isolated using an inspectable logical log data substitute. Valid fixtures distinguish application A, sender S and transaction T from nonmatches. Compatible bounds l and u have adjacent valid values outside and inside each bound. Valid limit 2 and valid token K for this lookup are available.
- **input:** No-token requests supply A, S, T, minimum l, maximum u and limit 2 together. Boundary runs cover immediately below, at and immediately inside l and immediately inside, at and immediately above u. Count runs provide 1, 2 and 3 eligible logs. A continuation request supplies all criteria together with K.
- **steps:** Configure the log data substitute for the current request. → Invoke the application log lookup module. → Inspect the scope and complete set of supplied criteria. → Compare the results with logs satisfying every supplied criterion.
- **expected:** A, 2, l, u, S and T map together to application scope, count constraint, inclusive round bounds, sender selection and transaction selection. K, when supplied, maps to continuation input without dropping another criterion. Matching logs or valid-token continuation map to results. Logs at l and u and immediately inside remain eligible; immediately outside logs are excluded. Returned logs belong to A and are associated with both S and T; fixtures failing any selection are excluded. Every result contains at most 2 logs.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 101 · `TC-UT-0030` ⚠

- **precondition:** The application log processing step is isolated using an inspectable logical log data substitute. Fixtures provide compatible valid bounds l and u, adjacent inside and outside values, and matching and nonmatching application, sender and transaction values. Valid limit 2 and valid continuation token K for the same lookup are available.
- **input:** No-token requests supply A, S, T, minimum l, maximum u and limit 2 together. Boundary runs cover equality and adjacent values on both sides of each bound. Count runs use 1, 2 and 3 eligible logs. A valid-token request supplies the same criteria with K.
- **steps:** Configure the log data substitute for the current run. → Execute the application log lookup processing step. → Inspect the scope and complete set of mapped criteria. → Compare the results with logs satisfying every supplied criterion.
- **expected:** Every supplied value maps to its corresponding criterion and is preserved together with the others. Without a token, matching logs are obtained. With K, continuation is obtained while preserving A, S, T, both bounds and the limit. Results contain only A's logs associated with S and T and within the inclusive bounds. Equality and adjacent inside values remain eligible; adjacent outside values are excluded. Every result contains at most 2 logs.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 102 · `TC-UT-0031` ⚠

- **precondition:** The account asset holdings module is isolated using an inspectable logical holdings data substitute. Valid fixtures distinguish account A and asset X from nonmatches. Valid limit 2 and valid token K for the lookup are available. Include-all propagation can be inspected without assigning additional-record semantics.
- **input:** Requests supply A, X, include-all selected and limit 2 together, with and without K. Repeat those requests with include-all explicitly unselected. Separate count requests omit X and use limit 2 with eligible counts 1, 2 and 3.
- **steps:** Configure the holdings data substitute for the current request. → Invoke the account asset holdings lookup module. → Inspect the scope and all supplied criteria. → Compare the results with the matching holdings or continuation.
- **expected:** A, supplied X, 2 and supplied K map to account scope, asset selection, count constraint and continuation input. Each explicit include-all value propagates together with every other supplied criterion. Without a token, matching holdings map to results; valid K obtains the lookup continuation and maps it to results. Returned holdings belong to A, match X when supplied and number at most 2. No additional-record behavior is asserted for include-all.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 103 · `TC-UT-0032` ⚠

- **precondition:** The holdings processing step is isolated using an inspectable logical holdings data substitute. Valid fixtures distinguish account A and asset X from other accounts and assets. Valid limit 2 and valid token K are available. Count fixtures without asset selection contain 1, 2 and 3 eligible holdings.
- **input:** Requests supply A, X, include-all selected and limit 2 together, with and without K. Repeat with include-all explicitly unselected. Count requests supply A and limit 2 without X.
- **steps:** Configure the holdings data substitute for the current request. → Execute the account asset holdings processing step. → Inspect the mapped criteria and explicit include-all value. → Compare the results with the matching holdings or continuation.
- **expected:** A maps to account scope, supplied X to asset selection, 2 to count constraint and supplied K to continuation input. Each explicit include-all value propagates with all other supplied criteria. Without a token, matching holdings are obtained; with K, continuation is obtained. Results contain only A's holdings, only X holdings when selected and at most 2 holdings. Include-all's additional-record semantics are not asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 104 · `TC-UT-0033` ⚠

- **precondition:** The account created asset module is isolated using an inspectable logical created-asset data substitute. Valid fixtures distinguish creator A, another creator and asset X. Valid limit 2 and valid continuation token K are available.
- **input:** Requests supply A, X, include-all selected and limit 2 together, with and without K. Repeat with include-all explicitly unselected. Count requests omit X and use limit 2 with 1, 2 and 3 eligible created assets.
- **steps:** Configure the created-asset data substitute for the current request. → Invoke the account created asset lookup module. → Inspect the creator scope and all supplied criteria. → Compare the results with the matching created assets or continuation.
- **expected:** A maps to creator scope, supplied X to asset selection, 2 to count constraint and supplied K to continuation input. Each explicit include-all value propagates with all other supplied criteria. Without a token, matching created assets map to results; K obtains the lookup continuation and maps it to results. Results contain only assets created by A, only X when selected and at most 2 assets. No additional-record semantics are assigned to include-all.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 105 · `TC-UT-0034` ⚠

- **precondition:** The created-asset processing step is isolated using an inspectable logical data substitute. Valid fixtures include account A, asset X created by A and distinguishable nonmatching assets. Valid limit 2 and valid continuation token K are available.
- **input:** Requests supply A, X, include-all selected and limit 2 together, with and without K. Repeat with include-all explicitly unselected. Count requests omit X and use limit 2 with 1, 2 and 3 eligible created assets.
- **steps:** Configure the created-asset data substitute for the current run. → Execute the account created asset processing step. → Inspect the mapped scope and all supplied criteria. → Compare the results with the matching created assets or continuation.
- **expected:** A maps to creator scope. Supplied X, 2 and K map to asset selection, count constraint and continuation input. Each explicit include-all value propagates with every other supplied criterion. Without K, matching created assets are obtained; with K, continuation is obtained. Results contain only assets created by A, only X when selected and at most 2 assets. Include-all's additional-record semantics are not asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 106 · `TC-UT-0035` ⚠

- **precondition:** The account application local state module is isolated using an inspectable logical local-state data substitute. Valid fixtures distinguish account A and application X from nonmatches. Valid limit 2 and valid continuation token K are available.
- **input:** Requests supply A, X, include-all selected and limit 2 together, with and without K. Repeat with include-all explicitly unselected. Count requests omit X and use limit 2 with 1, 2 and 3 eligible local states.
- **steps:** Configure the local-state data substitute for the current request. → Invoke the account application local state lookup module. → Inspect the account scope and all supplied criteria. → Compare the results with the matching local states or continuation.
- **expected:** A maps to account scope, supplied X to application selection, 2 to count constraint and supplied K to continuation input. Each explicit include-all value propagates with all other supplied criteria. Without a token, matching local states map to results; K obtains the lookup continuation and maps it to results. Returned states belong to A, match X when selected and number at most 2. No additional-record semantics are assigned to include-all.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 107 · `TC-UT-0036` ⚠

- **precondition:** The local-state processing step is isolated using an inspectable logical data substitute. Valid fixtures distinguish account A and application X from other accounts and applications. Valid limit 2 and valid continuation token K are available.
- **input:** Requests supply A, X, include-all selected and limit 2 together, with and without K. Repeat with include-all explicitly unselected. Count requests omit X and use limit 2 with 1, 2 and 3 eligible local states.
- **steps:** Configure the local-state data substitute for the current request. → Execute the account application local state processing step. → Inspect the mapped scope and all supplied criteria. → Compare the results with the matching local states or continuation.
- **expected:** A maps to account scope, supplied X to application selection, 2 to count constraint and supplied K to continuation input. Each explicit include-all value propagates with every other supplied criterion. Without a token, matching states are obtained; with K, continuation is obtained. Results contain only A's local states, only states matching X when selected and at most 2 states. Include-all's additional-record semantics are not asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 108 · `TC-UT-0037` ⚠

- **precondition:** The account created application module is isolated using an inspectable logical created-application data substitute. Valid fixtures distinguish creator A and application X from nonmatches. Valid limit 2 and valid continuation token K are available.
- **input:** Requests supply A, X, include-all selected and limit 2 together, with and without K. Repeat with include-all explicitly unselected. Count requests omit X and use limit 2 with 1, 2 and 3 eligible created applications.
- **steps:** Configure the created-application data substitute for the current request. → Invoke the account created application lookup module. → Inspect the creator scope and all supplied criteria. → Compare the results with the matching created applications or continuation.
- **expected:** A maps to creator scope, supplied X to application selection, 2 to count constraint and supplied K to continuation input. Each explicit include-all value propagates with all other supplied criteria. Without a token, matching applications map to results; K obtains the lookup continuation and maps it to results. Results contain only applications created by A, only X when selected and at most 2 applications. No additional-record semantics are assigned to include-all.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______

### Ca 109 · `TC-UT-0038` ⚠

- **precondition:** The created-application processing step is isolated using an inspectable logical data substitute. Valid fixtures distinguish creator A and application X and provide eligible counts 1, 2 and 3 without identifier selection. Valid limit 2 and valid continuation token K are available.
- **input:** Requests supply A, X, include-all selected and limit 2 together, with and without K. Repeat with include-all explicitly unselected. Count requests omit X and supply A and limit 2.
- **steps:** Configure the created-application data substitute for the current run. → Execute the account created application processing step. → Inspect the mapped creator scope and all supplied criteria. → Compare the results with the matching created applications or continuation.
- **expected:** A maps to creator scope. Supplied X, 2 and K map to application selection, count constraint and continuation input. Each explicit include-all value propagates with every other supplied criterion. Without a token, matching applications are obtained; with K, continuation is obtained. Results contain only applications created by A, only X when selected and at most 2 applications. Include-all's additional-record semantics are not asserted.

**AI đề xuất:** `khong_kiem_duoc` · Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn URL (Then expect the path used to be …); ca kiểm tiêu chí được ánh xạ vào phép chọn logic của bộ dữ liệu giả và nội dung trả về, không nêu đường dẫn, tên tham số hay chuỗi truy vấn, nên không suy ra được đường dẫn kịch bản cần (ví dụ currency-greater-than=0 mặc định).

**Thuỳ Anh:** ☐ Đồng ý ☐ Sửa thành: ______
