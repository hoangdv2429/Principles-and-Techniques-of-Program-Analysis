# Phiếu mã hoá lại 41 ca UT Aplus2 (không có nhãn)

Làm tay theo `work/WS3-thuyanh/codebook.md`, hỏi câu 1→5, câu đầu tiên "có" quyết định nhãn.
Căn cứ: toàn bộ `results/Aplus2/intake/<feature>.md`. Không dùng AI, không mở `work/WS3-thuyanh/ut_codes.csv` hay `review_*.md`.
Ghi nhãn vào cột `nhan` của `ut_recode_Aplus2.csv`.

## api-open-document · TC-UT-0001

Intake: `results/Aplus2/intake/api-open-document.md`

- **precondition:** A valid .docx document with identifiable content is available and can be opened successfully.
- **input:** The developer's specified .docx document.
- **steps:**
  - Invoke the module's public operation to open the specified .docx document.
  - Check the identity and content of the opened document.
- **expected:** The document opened for the developer is the specified .docx document, with its identifiable content.

## atomic_transaction_composer · TC-UT-0001

Intake: `results/Aplus2/intake/atomic_transaction_composer.md`

- **precondition:** An isolated composer and test doubles for signing inputs are available. Argument-count validation succeeds.
- **input:** Signature boolArgs(bool[])void; ordered arguments [AAqswA==]; suggested parameters: fee 1234, flat-fee true, first-valid 9000, last-valid 9010, genesis hash Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=, genesis ID cucumbernet.
- **steps:**
  - Invoke Construct and add method call with the stated inputs.
  - Inspect the returned method call.
  - Inspect the call added to the composer.
- **expected:** The returned call is the call added to the composer, conforms to boolArgs(bool[])void, contains AAqswA== as its sole argument, and uses all six stated suggested parameter values.

## atomic_transaction_composer · TC-UT-0003

Intake: `results/Aplus2/intake/atomic_transaction_composer.md`

- **precondition:** An isolated composer and signing-input doubles are available. The argument-count validator records its input and returns success.
- **input:** Signature boolArgs(bool[])void; ordered arguments [AAqswA==]; suggested parameters: fee 1234, flat-fee true, first-valid 9000, last-valid 9010, genesis hash Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=, genesis ID cucumbernet.
- **steps:**
  - Execute Construct and add method call processing.
  - Inspect the argument-count validator invocation.
  - Inspect the constructed call in the composer.
  - Inspect the processing output.
- **expected:** Validation receives the supplied signature and argument list before addition. The added call conforms to the signature, retains AAqswA== as its sole argument, and uses the stated suggested parameters. Processing outputs the added call.

## atomic_transaction_composer · TC-UT-0005

Intake: `results/Aplus2/intake/atomic_transaction_composer.md`

- **precondition:** Construct encoded argument examples is isolated with a recording Construct and add method call double that returns a distinguishable call object.
- **input:** The empty()void example with an empty argument list.
- **steps:**
  - Invoke Construct encoded argument examples.
  - Inspect the construction collaborator invocation.
  - Inspect the returned object.
- **expected:** The collaborator receives signature empty()void and zero method arguments. The operation returns the collaborator's constructed call.

## atomic_transaction_composer · TC-UT-0016

Intake: `results/Aplus2/intake/atomic_transaction_composer.md`

- **precondition:** A distinguishable transaction double T and signer double S are available.
- **input:** Current transaction T and signer S.
- **steps:**
  - Invoke the transaction-and-signer pairing operation.
  - Inspect the returned pair.
- **expected:** The returned pair contains transaction T and signer S.

## blk-add-table · TC-UT-0002

Intake: `results/Aplus2/intake/blk-add-table.md`

- **precondition:** The processing step is isolated with a document fixture containing a uniquely identified existing table. The document and identification satisfy the implementation's accepted input conditions.
- **input:** The document fixture and identification matching that existing table.
- **steps:**
  - Execute Access an Existing Table Processing with the document and identification.
  - Inspect the table accessible through the processing output.
- **expected:** The existing-table branch returns access to the table matching the supplied identification within the supplied document.

## cmt-mutations · TC-UT-0010

Intake: `results/Aplus2/intake/cmt-mutations.md`

- **precondition:** An existing comment contains two paragraphs whose identities and order are known.
- **input:** The existing comment; text and style omitted.
- **steps:**
  - Add a paragraph to the comment without specifying text or style.
- **expected:** The newly added paragraph follows both existing paragraphs as the last paragraph, has empty text, and uses the CommentText style. The operation provides access to that newly added paragraph.

## cmt-mutations · TC-UT-0011

Intake: `results/Aplus2/intake/cmt-mutations.md`

- **precondition:** A newly added paragraph of a default comment contains a text run without existing content. A developer-supplied image is available.
- **input:** The empty text run and the supplied image.
- **steps:**
  - Add the supplied image within the text run.
- **expected:** The run's content consists of exactly one picture drawing representing the supplied image.

## doc-add-table · TC-UT-0004

Intake: `results/Aplus2/intake/doc-add-table.md`

- **precondition:** The target document has built-in styles, including 'Table Grid'.
- **input:** The target document, row count 2, column count 2 and specified style 'Table Grid'.
- **steps:**
  - Execute the specified-style table addition processing step with the supplied inputs.
- **expected:** The registration step adds a table to the target document with exactly 2 rows and 2 columns and style 'Table Grid'.

## doc-settings · TC-UT-0008

Intake: `results/Aplus2/intake/doc-settings.md`

- **precondition:** The supplied settings contain the odd and even page headers setting in the disabled state.
- **input:** The document's settings.
- **steps:**
  - Execute the odd and even page headers state determination processing.
- **expected:** The setting-present, disabled branch returns disabled.

## doc-settings · TC-UT-0013

Intake: `results/Aplus2/intake/doc-settings.md`

- **precondition:** The target document's odd and even page headers and footers setting is present and enabled.
- **input:** A developer request identifying the target document and requesting disablement.
- **steps:**
  - Invoke the odd and even page headers and footers disablement operation.
- **expected:** The target document's odd and even page headers and footers setting becomes disabled.

## hdr-header-footer · TC-UT-0001

Intake: `results/Aplus2/intake/hdr-header-footer.md`

- **precondition:** The input header has its own definition and has a preceding header.
- **input:** The input header.
- **steps:**
  - Invoke the module's determine linkage operation.
- **expected:** The operation returns independent.

## hdr-header-footer · TC-UT-0011

Intake: `results/Aplus2/intake/hdr-header-footer.md`

- **precondition:** The input header has its own definition and has a preceding header.
- **input:** A developer request to disable linkage for the input header.
- **steps:**
  - Execute the header linkage processing step with the disable request.
- **expected:** The disable branch returns the disabled linkage state.

## hdr-header-footer · TC-UT-0014

Intake: `results/Aplus2/intake/hdr-header-footer.md`

- **precondition:** A preceding header has its own definition and an existing first paragraph. The immediately following header has no own definition.
- **input:** A linkage determination request for the following header, without a linkage change request.
- **steps:**
  - Execute the header linkage processing step with the determination request.
  - Read the following header's first-paragraph text.
- **expected:** The following header's first-paragraph text is exactly equal to the preceding header's first-paragraph text.

## hdr-header-footer · TC-UT-0015

Intake: `results/Aplus2/intake/hdr-header-footer.md`

- **precondition:** The target header has its own definition and a first paragraph whose style is not Normal.
- **input:** A developer request identifying the target header for first paragraph style application.
- **steps:**
  - Invoke the module's apply first paragraph style operation.
- **expected:** The resulting header's first paragraph has the Normal style.

## run-enum-props · TC-UT-0002

Intake: `results/Aplus2/intake/run-enum-props.md`

- **precondition:** The input run has no underline.
- **input:** The run.
- **steps:**
  - Invoke Read run underline property with the run.
- **expected:** The operation returns the boolean False.

## run-enum-props · TC-UT-0012

Intake: `results/Aplus2/intake/run-enum-props.md`

- **precondition:** The run initially has inherited underline. Read run underline property is verified separately.
- **input:** The run and WD_UNDERLINE.SINGLE.
- **steps:**
  - Invoke Set run underline property with the run and WD_UNDERLINE.SINGLE.
  - Read the run using Read run underline property.
- **expected:** The subsequent read returns the boolean True.

## run-enum-props · TC-UT-0018

Intake: `results/Aplus2/intake/run-enum-props.md`

- **precondition:** The run initially has single underline. Read run underline property is verified separately.
- **input:** The run and WD_UNDERLINE.DOUBLE.
- **steps:**
  - Invoke Set run underline property with the run and WD_UNDERLINE.DOUBLE.
  - Read the run using Read run underline property.
- **expected:** The subsequent read returns WD_UNDERLINE.DOUBLE.

## sct-section · TC-UT-0001

Intake: `results/Aplus2/intake/sct-section.md`

- **precondition:** The selected section has distinct first-page headers and footers disabled.
- **input:** Read the selected section's distinct first-page setting.
- **steps:**
  - Invoke read for the selected section.
- **expected:** The reported setting is disabled.

## sct-section · TC-UT-0007

Intake: `results/Aplus2/intake/sct-section.md`

- **precondition:** An isolated fixture supplies distinguishable, available headers and footers for sections A and B without depending on a distinct first-page setting.
- **input:** Selected section B; requested even-page footer.
- **steps:**
  - Invoke access for section B's even-page footer.
- **expected:** The returned access targets section B's even-page footer.

## sct-section · TC-UT-0014

Intake: `results/Aplus2/intake/sct-section.md`

- **precondition:** A multi-section fixture contains table A1 in section A and tables B1 and B2 in section B.
- **input:** Selected section B.
- **steps:**
  - Invoke access tables for section B.
- **expected:** The returned access provides section B's tables B1 and B2 and excludes section A's table A1; table order is not evaluated.

## sct-section · TC-UT-0018

Intake: `results/Aplus2/intake/sct-section.md`

- **precondition:** The selected section starts on an even page.
- **input:** Read the selected section's start behavior.
- **steps:**
  - Invoke the start behavior read operation.
- **expected:** The reported start behavior is starting on an even page.

## sct-section · TC-UT-0023

Intake: `results/Aplus2/intake/sct-section.md`

- **precondition:** The acceptance fixture's selected section has known page width 8.5 inches and page height 11 inches before changes.
- **input:** Read page width.
- **steps:**
  - Invoke the dimension read operation for page width.
- **expected:** The reported page width is 8.5 inches.

## tbl-add-row-or-col · TC-UT-0002

Intake: `results/Aplus2/intake/tbl-add-row-or-col.md`

- **precondition:** The Add-row processing step is available for isolated invocation.
- **input:** A 2 × 2 table and a logical request to add a row; no concrete request structure or encoding is prescribed.
- **steps:**
  - Invoke the Add-row processing step with the logical inputs.
- **expected:** The step returns a resulting table with three rows and two cells in the added row.

## tbl-cell-props · TC-UT-0005

Intake: `results/Aplus2/intake/tbl-cell-props.md`

- **precondition:** The supplied cell reports a layout-grid span of 2.
- **input:** The prepared table cell.
- **steps:**
  - Execute Obtain table cell layout-grid span processing.
- **expected:** The span-2 branch returns 2.

## tbl-cell-props · TC-UT-0007

Intake: `results/Aplus2/intake/tbl-cell-props.md`

- **precondition:** A table cell has inherited vertical alignment; its state is captured.
- **input:** The prepared table cell.
- **steps:**
  - Invoke Identify table cell vertical alignment.
  - Compare the cell with its captured state.
- **expected:** The operation returns inherited without substituting an effective alignment and leaves the cell unchanged.

## tbl-cell-props · TC-UT-0013

Intake: `results/Aplus2/intake/tbl-cell-props.md`

- **precondition:** A table cell has inherited vertical alignment.
- **input:** The cell and a developer request to change its vertical alignment to bottom.
- **steps:**
  - Invoke Change table cell vertical alignment.
  - Inspect the cell's vertical alignment.
- **expected:** The supplied cell's vertical alignment is updated to bottom.

## tbl-merge-cells · TC-UT-0004

Intake: `results/Aplus2/intake/tbl-merge-cells.md`

- **precondition:** Isolate the Uniform-cell table merge module using a stub for its processing collaborator.
- **input:** A uniform-cell 3×3 table and the specified pair: cell 1 with cell 5.
- **steps:**
  - Configure the collaborator to return cell 1 width 2.0 inches.
  - Invoke the module's merge operation with the table and specified pair.
- **expected:** The module produces 2.0 inches as cell 1's width. No reported row cell text assertion is made for this operation.

## tbl-merge-cells · TC-UT-0008

Intake: `results/Aplus2/intake/tbl-merge-cells.md`

- **precondition:** Exercise Uniform-cell table merge processing in isolation. Execution requires the customer-defined uniform-cell fixture; its definition remains open.
- **input:** The uniform-cell 3×3 fixture and the specified pair: cell 1 with cell 5.
- **steps:**
  - Execute the processing step with the fixture and specified pair.
- **expected:** Cell 1's width is exactly 2.0 inches. No reported row cell text assertion is made for this operation.

## tbl-merge-cells · TC-UT-0019

Intake: `results/Aplus2/intake/tbl-merge-cells.md`

- **precondition:** Isolate the Vertical-span table merge module using a stub for its processing collaborator.
- **input:** A 3×3 table having a vertical span and the specified pair: cell 5 with cell 7.
- **steps:**
  - Configure the collaborator to return cell 5 width 2.0 inches for this specified operation.
  - Invoke the module's merge operation with the table and specified pair.
- **expected:** The module produces 2.0 inches as cell 5's width. No reported row cell text assertion is made for this operation.

## tealsign · TC-UT-0004

Intake: `results/Aplus2/intake/tealsign.md`

- **precondition:** The data signing module and its Algorand Java SDK collaborator are available.
- **input:** Base64 data: Ux8jntyBJQarjKGF8A==; contract address (program hash): 6Z3C3LDVWGMX23BMSYMANACQOSINPFIRF77H7N3AWJZYV6OH6GWTJKVMXY; Base64 private key bytes: 5Pf7eGMA52qfMT4R4/vYCt7con/7U3yejkdXkrcb26Q=.
- **steps:**
  - Invoke the operation for signing data using a contract address and private key bytes with the specified inputs.
  - Compare the returned Base64 signature with the specified expected signature.
- **expected:** The operation returns the Base64 signature lKvoxpnatNLbjJs5iGWwXK144AYlIpEVe+S7A8VcKVDMktGlhxJD2M0kz2cFTeN9xnna4DsSCPCS5hHmV2qXDA==.

## v2algodclient_paths · TC-UT-0004

Intake: `results/Aplus2/intake/v2algodclient_paths.md`

- **precondition:** M is a valid supplied maximum greater than one. The isolated processing step has controlled pending transaction fixtures containing M-1, M, and M+1 available records.
- **input:** Maximum M, separately with each available-record fixture.
- **steps:**
  - Execute the processing step with maximum M and M-1 available records.
  - Execute the processing step with maximum M and M available records.
  - Execute the processing step with maximum M and M+1 available records.
- **expected:** Each result contains pending transaction information from its fixture and has a count no greater than M for availability just below, at, and just above M.

## v2algodclient_paths · TC-UT-0012

Intake: `results/Aplus2/intake/v2algodclient_paths.md`

- **precondition:** The isolated processing step has information for valid accounts A and B. A's information contains created application parameters and created asset parameters.
- **input:** Account A; exclusion of created application parameters.
- **steps:**
  - Execute the processing step with A and the created application parameters exclusion.
  - Inspect the returned account association and created application parameters.
- **expected:** The returned information corresponds to A, and created application parameters are absent.

## v2algodclient_paths · TC-UT-0014

Intake: `results/Aplus2/intake/v2algodclient_paths.md`

- **precondition:** The isolated processing step has information for valid account A containing both created application parameters and created asset parameters.
- **input:** Account A; both parameter exclusions together.
- **steps:**
  - Execute the processing step with A and both parameter exclusions.
  - Inspect the returned information for both sets of parameters.
- **expected:** The returned information corresponds to A. Both created application parameters and created asset parameters are absent.

## v2algodclient_paths · TC-UT-0030

Intake: `results/Aplus2/intake/v2algodclient_paths.md`

- **precondition:** The isolated processing step has distinct information for valid associated account-application pairs (A, P), (B, P), and (A, Q).
- **input:** Account A and associated application ID P.
- **steps:**
  - Execute the account application information processing step with A and P.
  - Compare the result with the controlled information for each pair.
- **expected:** The result corresponds to both A and P, rather than either distractor pair.

## v2algodclient_paths · TC-UT-0055

Intake: `results/Aplus2/intake/v2algodclient_paths.md`

- **precondition:** A and B are valid accounts. L is a valid limit greater than one. The isolated module has fixtures containing L-1, L, or L+1 eligible assets associated with A, plus distinguishable assets associated only with B.
- **input:** Account A and limit L; continuation token omitted; each fixture separately.
- **steps:**
  - Invoke retrieve for A with limit L and L-1 eligible assets.
  - Invoke retrieve for A with limit L and L eligible assets.
  - Invoke retrieve for A with limit L and L+1 eligible assets.
- **expected:** Every returned asset is associated with A. Each result count is no greater than L for availability just below, at, and just above L. No initial position or ordering is asserted.

## v2algodclient_paths · TC-UT-0058

Intake: `results/Aplus2/intake/v2algodclient_paths.md`

- **precondition:** The isolated processing step has assets associated with valid account A. Its controlled source supplies valid token T representing known continuation position P, with distinguishable assets before and following that position. L is a valid supplied limit.
- **input:** Account A, limit L, valid continuation token T.
- **steps:**
  - Execute the processing step with A, L, and T.
  - Compare the returned assets with the continuation segment represented by P in the controlled source.
- **expected:** The valid-token branch continues from T's represented position. Results contain only assets associated with A, exclude assets preceding that position, and have a count no greater than L.

## v2algodclient_paths · TC-UT-0064

Intake: `results/Aplus2/intake/v2algodclient_paths.md`

- **precondition:** The isolated processing step has controlled transaction information for valid available block rounds R and S, with distinguishable transaction IDs in each block.
- **input:** Block round R.
- **steps:**
  - Execute the block transaction IDs processing step with R.
  - Check the block membership of the returned transaction IDs against the controlled source.
- **expected:** The returned transaction IDs correspond to transactions in block round R; transaction IDs belonging only to S are absent.

## v2algodclient_responses · TC-UT-0009

Intake: `results/Aplus2/intake/v2algodclient_responses.md`

- **precondition:** The Node Status last round exposure module is isolated with its processing collaborator configured for the supplied example.
- **input:** The supplied Node Status response with last round 6222190.
- **steps:**
  - Invoke the module's public operation with the response.
- **expected:** The returned last round equals 6222190.

## v2algodclient_responses · TC-UT-0018

Intake: `results/Aplus2/intake/v2algodclient_responses.md`

- **precondition:** The Get Block exposure module is isolated with its processing collaborator configured for the supplied JSON heartbeat example.
- **input:** The supplied JSON Get Block heartbeat address example response.
- **steps:**
  - Invoke the module's heartbeat address exposure operation with the JSON response.
- **expected:** The returned heartbeat address equals ZOPWIFBHKDPKQZA4ROC74GEDCZTTKKSDSN5HR3RDT2DTYP4EXGIG3QX7NE.

## v2algodclient_responses · TC-UT-0020

Intake: `results/Aplus2/intake/v2algodclient_responses.md`

- **precondition:** The Get Block rewards pool and heartbeat address processing step is isolated.
- **input:** The supplied Get Block rewards pool example response with its present, valid rewards pool.
- **steps:**
  - Execute the processing step for rewards pool exposure with the response.
- **expected:** The exposed rewards pool equals //////////////////////////////////////////8=.
