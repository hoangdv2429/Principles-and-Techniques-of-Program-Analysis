# Phiếu mã hoá lại 41 ca UT Aplus2

Không có nhãn nào trong phiếu. Làm tay, không dùng AI, không mở `work/WS3-thuyanh/ut_codes.csv` hay `review_*.md`.
Ghi nhãn vào cột `nhan` của `ut_recode_Aplus2.csv` (cùng thư mục). Định nghĩa đầy đủ: `work/WS3-thuyanh/codebook.md`.

Với mỗi ca, hỏi lần lượt; câu đầu tiên trả lời **có** cho ra nhãn (codebook mục 2):

1. Ca **không biến được thành phép kiểm cụ thể** cho đúng điều bước `Then` kiểm (kiểm thứ khác, hoặc kỳ vọng mơ hồ)? → `khong_kiem_duoc`
2. Kỳ vọng của ca **ngược** với kết quả kịch bản ghi? → `mau_thuan`
3. Ca dùng **đầu vào sai** và mong **báo lỗi**, mà kịch bản chưa có lỗi đó? → `ca_loi`
4. Ca dùng **đầu vào đúng nhưng mới**, có thể làm chương trình chạy khác (rỗng, 0, mép, trạng thái mới, tổ hợp tuỳ chọn mới)? → `ca_bien`
   (chỉ thay một giá trị cùng loại, ví dụ đổi tên người, thì không tính: đi tiếp câu 5)
5. Còn lại: ca chỉ **nói lại** đầu vào và kết quả đã có trong kịch bản. → `lap_examples`

Ca hợp lệ khác cần nhớ (codebook mục 4): ca gộp hoặc tách dòng Examples, ca kiểm lỗi đã có trong kịch bản, ca dùng test double để ép lại lỗi đã có, đều là `lap_examples`.

Chỉ đọc `precondition`, `input`, `steps`, `expected` của ca và kịch bản gốc bên dưới (cả file, mọi scenario). Không xem code sản phẩm, test sinh ra hay kết quả chạy.

## Mục lục

- api-open-document: TC-UT-0001
- atomic_transaction_composer: TC-UT-0001, TC-UT-0003, TC-UT-0005, TC-UT-0016
- blk-add-table: TC-UT-0002
- cmt-mutations: TC-UT-0010, TC-UT-0011
- doc-add-table: TC-UT-0004
- doc-settings: TC-UT-0008, TC-UT-0013
- hdr-header-footer: TC-UT-0001, TC-UT-0011, TC-UT-0014, TC-UT-0015
- run-enum-props: TC-UT-0002, TC-UT-0012, TC-UT-0018
- sct-section: TC-UT-0001, TC-UT-0007, TC-UT-0014, TC-UT-0018, TC-UT-0023
- tbl-add-row-or-col: TC-UT-0002
- tbl-cell-props: TC-UT-0005, TC-UT-0007, TC-UT-0013
- tbl-merge-cells: TC-UT-0004, TC-UT-0008, TC-UT-0019
- tealsign: TC-UT-0004
- v2algodclient_paths: TC-UT-0004, TC-UT-0012, TC-UT-0014, TC-UT-0030, TC-UT-0055, TC-UT-0058, TC-UT-0064
- v2algodclient_responses: TC-UT-0009, TC-UT-0018, TC-UT-0020

---

## api-open-document (1 ca)

### Kịch bản gốc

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

### api-open-document · TC-UT-0001

- **precondition:** A valid .docx document with identifiable content is available and can be opened successfully.
- **input:** The developer's specified .docx document.
- **steps:**
  1. Invoke the module's public operation to open the specified .docx document.
  2. Check the identity and content of the opened document.
- **expected:** The document opened for the developer is the specified .docx document, with its identifiable content.

Nhãn: `khong_kiem_duoc`
Note: 'document is a Document object' is missing from the case. What is `its identifiable content` be ?

---

## atomic_transaction_composer (4 ca)

### Kịch bản gốc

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

### atomic_transaction_composer · TC-UT-0001

- **precondition:** An isolated composer and test doubles for signing inputs are available. Argument-count validation succeeds.
- **input:** Signature boolArgs(bool[])void; ordered arguments [AAqswA==]; suggested parameters: fee 1234, flat-fee true, first-valid 9000, last-valid 9010, genesis hash Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=, genesis ID cucumbernet.
- **steps:**
  1. Invoke Construct and add method call with the stated inputs.
  2. Inspect the returned method call.
  3. Inspect the call added to the composer.
- **expected:** The returned call is the call added to the composer, conforms to boolArgs(bool[])void, contains AAqswA== as its sole argument, and uses all six stated suggested parameter values.

Nhãn: `khong_kiem_duoc`
Note: eventhough we can see six stated suggested parameter values in input. This can pass eventhough composer build it wrong, sign wrong or create transactions different from example.

### atomic_transaction_composer · TC-UT-0003

- **precondition:** An isolated composer and signing-input doubles are available. The argument-count validator records its input and returns success.
- **input:** Signature boolArgs(bool[])void; ordered arguments [AAqswA==]; suggested parameters: fee 1234, flat-fee true, first-valid 9000, last-valid 9010, genesis hash Mf0h6zjkEIEZPtNM3zsrg+iHQFS0fZxhgr7w35I464M=, genesis ID cucumbernet.
- **steps:**
  1. Execute Construct and add method call processing.
  2. Inspect the argument-count validator invocation.
  3. Inspect the constructed call in the composer.
  4. Inspect the processing output.
- **expected:** Validation receives the supplied signature and argument list before addition. The added call conforms to the signature, retains AAqswA== as its sole argument, and uses the stated suggested parameters. Processing outputs the added call.

Nhãn: `khong_kiem_duoc`
Note: This one also doesn't mention the status of the composer at all.

### atomic_transaction_composer · TC-UT-0005

- **precondition:** Construct encoded argument examples is isolated with a recording Construct and add method call double that returns a distinguishable call object.
- **input:** The empty()void example with an empty argument list.
- **steps:**
  1. Invoke Construct encoded argument examples.
  2. Inspect the construction collaborator invocation.
  3. Inspect the returned object.
- **expected:** The collaborator receives signature empty()void and zero method arguments. The operation returns the collaborator's constructed call.

Nhãn: `khong_kiem_duoc`
Note: this `expected` doesn't retain any details informations that we have like `Then I add a method call with the signing account, the current application, suggested params, on complete "noop", current transaction signer, current method arguments; any resulting exception has key "<none-or-exception-key>".` especially the key part.

### atomic_transaction_composer · TC-UT-0016

- **precondition:** A distinguishable transaction double T and signer double S are available.
- **input:** Current transaction T and signer S.
- **steps:**
  1. Invoke the transaction-and-signer pairing operation.
  2. Inspect the returned pair.
- **expected:** The returned pair contains transaction T and signer S.

Nhãn: `khong_kiem_duoc`
Note: Ca chỉ kiểm cặp kết quả giữ đúng T và S. Ghép transaction với signer là bước chuẩn bị trong kịch bản, còn kết quả được kiểm là trạng thái composer và giao dịch đã ký.

---

## blk-add-table (1 ca)

### Kịch bản gốc

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/blk-add-table.feature` of the product's acceptance suite):

```gherkin
Feature: Add a table
  In order to fulfill a requirement for a table in a document
  As a developer using python-docx
  I need the ability to add a table

  Scenario: Access a table
     Given a document containing a table
      Then I can access the table

  Scenario: Add a table
     Given a document
      When I add a table
      Then the new table appears in the document
```

### blk-add-table · TC-UT-0002

- **precondition:** The processing step is isolated with a document fixture containing a uniquely identified existing table. The document and identification satisfy the implementation's accepted input conditions.
- **input:** The document fixture and identification matching that existing table.
- **steps:**
  1. Execute Access an Existing Table Processing with the document and identification.
  2. Inspect the table accessible through the processing output.
- **expected:** The existing-table branch returns access to the table matching the supplied identification within the supplied document.

Nhãn: `lap_examples`
Note: Scenario yêu cầu truy cập được bảng đã có trong tài liệu. Định danh của fixture giúp xác nhận đã truy cập đúng bảng đó.

---

## cmt-mutations (2 ca)

### Kịch bản gốc

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/cmt-mutations.feature` of the product's acceptance suite):

```gherkin
Feature: Comment mutations
  In order to add and modify the content of a comment
  As a developer using python-docx
  I need mutation methods on Comment objects


  Scenario: Comments.add_comment()
    Given a Comments object with 0 comments
     When I assign comment = comments.add_comment()
     Then comment.comment_id == 0
      And len(comment.paragraphs) == 1
      And comment.paragraphs[0].style.name == "CommentText"
      And len(comments) == 1
      And comments.get(0) == comment


  Scenario: Comments.add_comment() specifying author and initials
    Given a Comments object with 0 comments
     When I assign comment = comments.add_comment(author="John Doe", initials="JD")
     Then comment.author == "John Doe"
      And comment.initials == "JD"


  Scenario: Comment.add_paragraph() specifying text and style
    Given a default Comment object
     When I assign paragraph = comment.add_paragraph(text, style)
     Then len(comment.paragraphs) == 2
      And paragraph.text == text
      And paragraph.style == style
      And comment.paragraphs[-1] == paragraph


  Scenario: Comment.add_paragraph() not specifying text or style
    Given a default Comment object
     When I assign paragraph = comment.add_paragraph()
     Then len(comment.paragraphs) == 2
      And paragraph.text == ""
      And paragraph.style == "CommentText"
      And comment.paragraphs[-1] == paragraph


  Scenario: Add image to comment
    Given a default Comment object
     When I assign paragraph = comment.add_paragraph()
      And I assign run = paragraph.add_run()
      And I call run.add_picture()
     Then run.iter_inner_content() yields a single Picture drawing


  Scenario: update Comment.author
    Given a Comment object
     When I assign "Jane Smith" to comment.author
     Then comment.author == "Jane Smith"


  Scenario: update Comment.initials
    Given a Comment object
     When I assign "JS" to comment.initials
     Then comment.initials == "JS"
```

### cmt-mutations · TC-UT-0010

- **precondition:** An existing comment contains two paragraphs whose identities and order are known.
- **input:** The existing comment; text and style omitted.
- **steps:**
  1. Add a paragraph to the comment without specifying text or style.
- **expected:** The newly added paragraph follows both existing paragraphs as the last paragraph, has empty text, and uses the CommentText style. The operation provides access to that newly added paragraph.

Nhãn: `ca_bien`
Note: Ca bắt đầu với hai đoạn có sẵn thay vì comment mặc định có một đoạn. Nó kiểm đoạn mới vẫn đứng cuối, sau cả hai đoạn cũ, với nội dung rỗng và style CommentText.

### cmt-mutations · TC-UT-0011

- **precondition:** A newly added paragraph of a default comment contains a text run without existing content. A developer-supplied image is available.
- **input:** The empty text run and the supplied image.
- **steps:**
  1. Add the supplied image within the text run.
- **expected:** The run's content consists of exactly one picture drawing representing the supplied image.

Nhãn: `lap_examples`
Note: Thêm ảnh vào run mới trong đoạn vừa tạo và quan sát đúng một Picture. Run trống cụ thể hóa trạng thái của run vừa tạo trong scenario.

---

## doc-add-table (1 ca)

### Kịch bản gốc

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/doc-add-table.feature` of the product's acceptance suite):

```gherkin
Feature: Add a table
  In order to include tablular information in a document
  As a developer using python-docx
  I need a way to add a table


  Scenario: Add a table specifying only row and column count
    Given a blank document
     When I add a 2 x 2 table specifying only row and column count
     Then the document contains a 2 x 2 table
      And table.style is styles['Normal Table']
      And the width of each column is 3.0 inches
      And the width of each cell is 3.0 inches


  Scenario: Add a table specifying style
    Given a document having built-in styles
     When I add a 2 x 2 table specifying style 'Table Grid'
     Then the document contains a 2 x 2 table
      And table.style is styles['Table Grid']
```

### doc-add-table · TC-UT-0004

- **precondition:** The target document has built-in styles, including 'Table Grid'.
- **input:** The target document, row count 2, column count 2 and specified style 'Table Grid'.
- **steps:**
  1. Execute the specified-style table addition processing step with the supplied inputs.
- **expected:** The registration step adds a table to the target document with exactly 2 rows and 2 columns and style 'Table Grid'.

Nhãn: `lap_examples`
Note: Kịch bản đã có đúng bảng 2 × 2 và style Table Grid. Hai đặc điểm này đều xuất hiện trong expected của ca.

---

## doc-settings (2 ca)

### Kịch bản gốc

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

### doc-settings · TC-UT-0008

- **precondition:** The supplied settings contain the odd and even page headers setting in the disabled state.
- **input:** The document's settings.
- **steps:**
  1. Execute the odd and even page headers state determination processing.
- **expected:** The setting-present, disabled branch returns disabled.

Nhãn: `ca_bien`
Note: Có trường hợp đúng và có trường hợp sai. Đề xuất ca_bien. Đã thống nhất tách việc setting hiện diện khỏi giá trị của setting. Getter chưa nêu riêng trạng thái hiện diện và tắt.

### doc-settings · TC-UT-0013

- **precondition:** The target document's odd and even page headers and footers setting is present and enabled.
- **input:** A developer request identifying the target document and requesting disablement.
- **steps:**
  1. Invoke the odd and even page headers and footers disablement operation.
- **expected:** The target document's odd and even page headers and footers setting becomes disabled.

Nhãn: `lap_examples`
Note: Setter đã có dòng with + gán False → False. Ca bắt đầu từ trạng thái đang bật và kiểm trạng thái của chính setting sau yêu cầu tắt.

---

## hdr-header-footer (4 ca)

### Kịch bản gốc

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

### hdr-header-footer · TC-UT-0001

- **precondition:** The input header has its own definition and has a preceding header.
- **input:** The input header.
- **steps:**
  1. Invoke the module's determine linkage operation.
- **expected:** The operation returns independent.

Nhãn: `lap_examples`
Note: Header có definition riêng tương ứng is_linked_to_previous == False. Kết quả independent diễn đạt đúng giá trị getter.

### hdr-header-footer · TC-UT-0011

- **precondition:** The input header has its own definition and has a preceding header.
- **input:** A developer request to disable linkage for the input header.
- **steps:**
  1. Execute the header linkage processing step with the disable request.
- **expected:** The disable branch returns the disabled linkage state.

Nhãn: `khong_kiem_duoc`
Note: Then kiểm thuộc tính của header sau khi gán False. Expected của ca chỉ nói nhánh xử lý trả về disabled. Một giá trị trả về cố định vẫn qua được phép kiểm này. Chờ chốt. Đọc header.is_linked_to_previous == False trên chính header sau yêu cầu disable là đủ cho dòng with a / False (lap_examples). Chỉ kiểm giá trị trả về của nhánh thì giữ khong_kiem_duoc. Scenario setter không yêu cầu đọc thêm thuộc tính khác.

### hdr-header-footer · TC-UT-0014

- **precondition:** A preceding header has its own definition and an existing first paragraph. The immediately following header has no own definition.
- **input:** A linkage determination request for the following header, without a linkage change request.
- **steps:**
  1. Execute the header linkage processing step with the determination request.
  2. Read the following header's first-paragraph text.
- **expected:** The following header's first-paragraph text is exactly equal to the preceding header's first-paragraph text.

Nhãn: `lap_examples`
Note: Header sau thiếu definition riêng. So sánh văn bản đoạn đầu của nó với header trước chính là một kết quả nêu rõ trong scenario kế thừa.

### hdr-header-footer · TC-UT-0015

- **precondition:** The target header has its own definition and a first paragraph whose style is not Normal.
- **input:** A developer request identifying the target header for first paragraph style application.
- **steps:**
  1. Invoke the module's apply first paragraph style operation.
- **expected:** The resulting header's first paragraph has the Normal style.

Nhãn: `lap_examples`
Note: Gán Normal cho đoạn đầu của header rồi kiểm style Normal đúng với scenario. Style ban đầu khác Normal giúp nhìn thấy tác dụng của phép gán.

---

## run-enum-props (3 ca)

### Kịch bản gốc

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/run-enum-props.feature` of the product's acceptance suite):

```gherkin
Feature: Query or apply enumerated run property
  In order to query or change an enumerated font property of a word or phrase
  As a python-docx developer
  I need a way to query and set the enumerated properties on a run


  Scenario Outline: Get underline value of a run
    Given a run having <underline-type> underline
     Then the run underline property value is <underline-value>

    Examples: underline property values
      | underline-type | underline-value     |
      | inherited      | None                |
      | no             | False               |
      | single         | True                |
      | double         | WD_UNDERLINE.DOUBLE |


  Scenario Outline: Change underline setting for a run
    Given a run having <underline-type> underline
     When I set the run underline to <new-underline-value>
     Then the run underline property value is <expected-underline-value>

    Examples: underline property values
      | underline-type | new-underline-value | expected-underline-value |
      | inherited      | True                | True                     |
      | inherited      | False               | False                    |
      | inherited      | None                | None                     |
      | inherited      | WD_UNDERLINE.SINGLE | True                     |
      | inherited      | WD_UNDERLINE.DOUBLE | WD_UNDERLINE.DOUBLE      |
      | single         | None                | None                     |
      | single         | True                | True                     |
      | single         | False               | False                    |
      | single         | WD_UNDERLINE.SINGLE | True                     |
      | single         | WD_UNDERLINE.DOUBLE | WD_UNDERLINE.DOUBLE      |
```

### run-enum-props · TC-UT-0002

- **precondition:** The input run has no underline.
- **input:** The run.
- **steps:**
  1. Invoke Read run underline property with the run.
- **expected:** The operation returns the boolean False.

Nhãn: `lap_examples`
Note: Getter đã có dòng no underline → False, phân biệt rõ với inherited → None.

### run-enum-props · TC-UT-0012

- **precondition:** The run initially has inherited underline. Read run underline property is verified separately.
- **input:** The run and WD_UNDERLINE.SINGLE.
- **steps:**
  1. Invoke Set run underline property with the run and WD_UNDERLINE.SINGLE.
  2. Read the run using Read run underline property.
- **expected:** The subsequent read returns the boolean True.

Nhãn: `lap_examples`
Note: Setter có đúng dòng inherited + WD_UNDERLINE.SINGLE → True.

### run-enum-props · TC-UT-0018

- **precondition:** The run initially has single underline. Read run underline property is verified separately.
- **input:** The run and WD_UNDERLINE.DOUBLE.
- **steps:**
  1. Invoke Set run underline property with the run and WD_UNDERLINE.DOUBLE.
  2. Read the run using Read run underline property.
- **expected:** The subsequent read returns WD_UNDERLINE.DOUBLE.

Nhãn: `lap_examples`
Note: Setter có đúng dòng single + WD_UNDERLINE.DOUBLE → WD_UNDERLINE.DOUBLE.

---

## sct-section (5 ca)

### Kịch bản gốc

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

### sct-section · TC-UT-0001

- **precondition:** The selected section has distinct first-page headers and footers disabled.
- **input:** Read the selected section's distinct first-page setting.
- **steps:**
  1. Invoke read for the selected section.
- **expected:** The reported setting is disabled.

Nhãn: `lap_examples`
Note: Getter đã có trạng thái without a distinct first-page header → False. Ca đọc trạng thái tắt của cùng thuộc tính.

### sct-section · TC-UT-0007

- **precondition:** An isolated fixture supplies distinguishable, available headers and footers for sections A and B without depending on a distinct first-page setting.
- **input:** Selected section B; requested even-page footer.
- **steps:**
  1. Invoke access for section B's even-page footer.
- **expected:** The returned access targets section B's even-page footer.

Nhãn: `khong_kiem_duoc`
Note: Then yêu cầu section.even_page_footer là một đối tượng _Footer. Ca kiểm truy cập trỏ đúng footer của B. Một handle trỏ đúng vẫn có thể không mang kiểu _Footer.

### sct-section · TC-UT-0014

- **precondition:** A multi-section fixture contains table A1 in section A and tables B1 and B2 in section B.
- **input:** Selected section B.
- **steps:**
  1. Invoke access tables for section B.
- **expected:** The returned access provides section B's tables B1 and B2 and excludes section A's table A1; table order is not evaluated.

Nhãn: `lap_examples`
Note: lap_examples vì không kiểm tra đầu vào. Đã thống nhất chấm theo kết quả nghiệp vụ. Ca cụ thể hóa cùng đầu vào là section trong tài liệu nhiều section, kiểm phần bảng thuộc section được chọn. Ca không đủ để xác nhận đã chạy trực tiếp iter_inner_content().

### sct-section · TC-UT-0018

- **precondition:** The selected section starts on an even page.
- **input:** Read the selected section's start behavior.
- **steps:**
  1. Invoke the start behavior read operation.
- **expected:** The reported start behavior is starting on an even page.

Nhãn: `lap_examples`
Note: EVEN_PAGE xuất hiện trong Examples của getter start type. Ca đọc lại đúng giá trị đó.

### sct-section · TC-UT-0023

- **precondition:** The acceptance fixture's selected section has known page width 8.5 inches and page height 11 inches before changes.
- **input:** Read page width.
- **steps:**
  1. Invoke the dimension read operation for page width.
- **expected:** The reported page width is 8.5 inches.

Nhãn: `lap_examples`
Note: Then có phép kiểm độc lập cho chiều rộng 8.5 inch. Ca kiểm đúng phép đó, còn chiều cao 11 inch nằm ngoài phạm vi ca.

---

## tbl-add-row-or-col (1 ca)

### Kịch bản gốc

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/tbl-add-row-or-col.feature` of the product's acceptance suite):

```gherkin
Feature: Add a row or column to a table
  In order to extend an existing table
  As a developer using python-docx
  I need methods to add a row or column


  Scenario: Add a row to a table
     Given a 2 x 2 table
      When I add a row to the table
      Then the table has 3 rows
       And the new row has 2 cells
       And the width of each cell is 3.0 inches


  Scenario: Add a column to a table
     Given a 2 x 2 table
      When I add a 1.0 inch column to the table
      Then the table has 3 columns
       And the new column has 2 cells
       And the new column is 1.0 inches wide
```

### tbl-add-row-or-col · TC-UT-0002

- **precondition:** The Add-row processing step is available for isolated invocation.
- **input:** A 2 × 2 table and a logical request to add a row; no concrete request structure or encoding is prescribed.
- **steps:**
  1. Invoke the Add-row processing step with the logical inputs.
- **expected:** The step returns a resulting table with three rows and two cells in the added row.

Nhãn: `lap_examples`
Note: Từ bảng 2 × 2, thêm một hàng được 3 hàng và hàng mới có 2 ô. Hai kỳ vọng khớp. Case chỉ bỏ phép kiểm độ rộng 3.0 inch.

---

## tbl-cell-props (3 ca)

### Kịch bản gốc

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/tbl-cell-props.feature` of the product's acceptance suite):

```gherkin
Feature: Get and set table cell properties
  In order to format a table cell to my requirements
  As a developer using python-docx
  I need a way to get and set the properties of a table cell


  Scenario Outline: Get _Cell.grid_span
    Given a _Cell object spanning <count> layout-grid cells
     Then cell.grid_span is <count>

    Examples: Cell.grid_span value cases
      | count |
      | 1     |
      | 2     |
      | 4     |


  Scenario Outline: Get _Cell.vertical_alignment
    Given a _Cell object with <state> vertical alignment as cell
     Then cell.vertical_alignment is <value>

    Examples: Cell.vertical_alignment value cases
      | state     | value                    |
      | inherited | None                     |
      | bottom    | WD_ALIGN_VERTICAL.BOTTOM |
      | center    | WD_ALIGN_VERTICAL.CENTER |


  Scenario Outline: Set Cell.vertical_alignment
    Given a _Cell object with <state> vertical alignment as cell
     When I assign <value> to cell.vertical_alignment
     Then cell.vertical_alignment is <value>

    Examples: Cell.vertical_alignment assignment cases
      | state     | value                    |
      | inherited | WD_ALIGN_VERTICAL.BOTTOM |
      | bottom    | WD_ALIGN_VERTICAL.CENTER |
      | center    | None                     |
      | inherited | None                     |


  Scenario Outline: Get cell width
    Given a table cell having a width of <width-setting>
     Then the reported width of the cell is <reported-width>

    Examples: Table cell width settings
      | width-setting       | reported-width |
      | no explicit setting | None           |
      | 1 inch              | 1 inch         |


  Scenario Outline: Set cell width
    Given a table cell having a width of <width-setting>
     When I set the cell width to <new-setting>
     Then the reported width of the cell is <reported-width>

    Examples: table column width values
      | width-setting       | new-setting | reported-width |
      | no explicit setting | 1 inch      | 1 inch         |
      | 2 inches            | 1 inch      | 1 inch         |
```

### tbl-cell-props · TC-UT-0005

- **precondition:** The supplied cell reports a layout-grid span of 2.
- **input:** The prepared table cell.
- **steps:**
  1. Execute Obtain table cell layout-grid span processing.
- **expected:** The span-2 branch returns 2.

Nhãn: `lap_examples`
Note: Getter grid_span có dòng count = 2 → 2.

### tbl-cell-props · TC-UT-0007

- **precondition:** A table cell has inherited vertical alignment; its state is captured.
- **input:** The prepared table cell.
- **steps:**
  1. Invoke Identify table cell vertical alignment.
  2. Compare the cell with its captured state.
- **expected:** The operation returns inherited without substituting an effective alignment and leaves the cell unchanged.

Nhãn: `lap_examples`
Note: Đọc inherited tương ứng None trong Examples. Ca còn kiểm thao tác đọc giữ nguyên ô. Điều kiện phụ này không tạo trạng thái đầu vào mới.

### tbl-cell-props · TC-UT-0013

- **precondition:** A table cell has inherited vertical alignment.
- **input:** The cell and a developer request to change its vertical alignment to bottom.
- **steps:**
  1. Invoke Change table cell vertical alignment.
  2. Inspect the cell's vertical alignment.
- **expected:** The supplied cell's vertical alignment is updated to bottom.

Nhãn: `lap_examples`
Note: Setter có đúng dòng inherited + WD_ALIGN_VERTICAL.BOTTOM và Then yêu cầu thuộc tính sau gán có giá trị đó.

---

## tbl-merge-cells (3 ca)

### Kịch bản gốc

Product: python-docx, a Python library for reading and writing Word .docx files.
Requirement (Gherkin feature file `features/tbl-merge-cells.feature` of the product's acceptance suite):

```gherkin
Feature: Merge table cells
  In order to form a table cell spanning multiple rows and/or columns
  As a developer using python-docx
  I need a way to merge a range of cells

  Scenario Outline: Merge cells
     Given a 3x3 table having only uniform cells
      When I merge from cell <origin> to cell <other>
      Then the row cells text is <expected-text>

    Examples: Reported row cell contents
      | origin | other | expected-text                             |
      |    1   |   2   | 1\2 1\2 3 4 5 6 7 8 9                     |
      |    2   |   5   | 1 2\5 3 4 2\5 6 7 8 9                     |
      |    5   |   9   | 1 2 3 4 5\6\8\9 5\6\8\9 7 5\6\8\9 5\6\8\9 |


  Scenario Outline: Merge horizontal span with other cell
     Given a 3x3 table having a horizontal span
      When I merge from cell <origin> to cell <other>
      Then the row cells text is <expected-text>

    Examples: Reported row cell contents
      | origin | other | expected-text                     |
      |    4   |   8   | 1 2 3 4\7\8 4\7\8 6 4\7\8 4\7\8 9 |
      |    4   |   6   | 1 2 3 4\6 4\6 4\6 7 8 9           |
      |    2   |   4   | 1\2\4 1\2\4 3 1\2\4 1\2\4 6 7 8 9 |


  Scenario Outline: Merge vertical span with other cell
     Given a 3x3 table having a vertical span
      When I merge from cell <origin> to cell <other>
      Then the row cells text is <expected-text>

    Examples: Reported row cell contents
      | origin | other | expected-text                     |
      |    5   |   9   | 1 2 3 4 5\6\9 5\6\9 7 5\6\9 5\6\9 |
      |    2   |   5   | 1 2\5 3 4 2\5 6 7 2\5 9           |
      |    7   |   5   | 1 2 3 4\5\7 4\5\7 6 4\5\7 4\5\7 9 |


  Scenario Outline: Horizontal span adds cell widths
     Given a 3x3 table having <span-state>
      When I merge from cell <origin> to cell <other>
      Then the width of cell <merged> is <width> inches

    Examples: Reported row cell contents
      | span-state         | origin | other | merged | width |
      | only uniform cells |    1   |   2   |    1   |  2.0  |
      | only uniform cells |    1   |   5   |    1   |  2.0  |
      | a horizontal span  |    4   |   6   |    4   |  3.0  |
      | a vertical span    |    5   |   2   |    2   |  1.0  |
      | a vertical span    |    5   |   7   |    5   |  2.0  |
```

### tbl-merge-cells · TC-UT-0004

- **precondition:** Isolate the Uniform-cell table merge module using a stub for its processing collaborator.
- **input:** A uniform-cell 3×3 table and the specified pair: cell 1 with cell 5.
- **steps:**
  1. Configure the collaborator to return cell 1 width 2.0 inches.
  2. Invoke the module's merge operation with the table and specified pair.
- **expected:** The module produces 2.0 inches as cell 1's width. No reported row cell text assertion is made for this operation.

Nhãn: `lap_examples`
Note: Scenario chiều rộng có đúng dòng uniform, merge 1 → 5, ô 1 rộng 2.0 inch. Stub chỉ làm hẹp phần hành vi được kiểm trực tiếp.

### tbl-merge-cells · TC-UT-0008

- **precondition:** Exercise Uniform-cell table merge processing in isolation. Execution requires the customer-defined uniform-cell fixture; its definition remains open.
- **input:** The uniform-cell 3×3 fixture and the specified pair: cell 1 with cell 5.
- **steps:**
  1. Execute the processing step with the fixture and specified pair.
- **expected:** Cell 1's width is exactly 2.0 inches. No reported row cell text assertion is made for this operation.

Nhãn: `lap_examples`
Note: Cùng dòng uniform, 1 → 5, ô 1 rộng 2.0 inch. Cần hoàn thiện fixture để chạy, nhưng cặp ô, ô được đo và giá trị kỳ vọng đều xác định.

### tbl-merge-cells · TC-UT-0019

- **precondition:** Isolate the Vertical-span table merge module using a stub for its processing collaborator.
- **input:** A 3×3 table having a vertical span and the specified pair: cell 5 with cell 7.
- **steps:**
  1. Configure the collaborator to return cell 5 width 2.0 inches for this specified operation.
  2. Invoke the module's merge operation with the table and specified pair.
- **expected:** The module produces 2.0 inches as cell 5's width. No reported row cell text assertion is made for this operation.

Nhãn: `lap_examples`
Note: Dòng vertical span, merge 5 → 7, ô 5 rộng 2.0 inch khớp cả hướng merge. Phép kiểm text ở scenario khác dùng cặp theo hướng 7 → 5.

---

## tealsign (1 ca)

### Kịch bản gốc

Product: the Algorand Java SDK (Maven, JDK 11), a Java client library for the Algorand blockchain (algod and indexer REST clients, transactions, accounts).
Requirement (Gherkin feature file `unit/tealsign.feature` of the product's acceptance suite):

```gherkin
@unit.tealsign
@unit
Feature: Tealsign
  Scenario Outline: Tealsign data using contract address and mnemonic
    Given base64 encoded data to sign "<data>"
    And program hash "<hash>"
    And mnemonic for private key "<mn>"
    When I perform tealsign
    Then the signature should be equal to "<golden>"

    Examples:
      | data                 | hash                                                       | mn                                                                                                                                                             | golden                                                                                   |
      | Ux8jntyBJQarjKGF8A== | 6Z3C3LDVWGMX23BMSYMANACQOSINPFIRF77H7N3AWJZYV6OH6GWTJKVMXY | wish used round alert sock survey mind dilemma giraffe usage hockey thing rifle trim swim fault sort denial phrase century hundred shoulder chat absent nation | lKvoxpnatNLbjJs5iGWwXK144AYlIpEVe+S7A8VcKVDMktGlhxJD2M0kz2cFTeN9xnna4DsSCPCS5hHmV2qXDA== |

  Scenario Outline: Tealsign data using program bytes and mnemonic
    Given base64 encoded data to sign "<data>"
    And base64 encoded program "<program>"
    And mnemonic for private key "<mn>"
    When I perform tealsign
    Then the signature should be equal to "<golden>"

    Examples:
      | data                 | program  | mn                                                                                                                                                             | golden                                                                                   |
      | Ux8jntyBJQarjKGF8A== | ASABASI= | wish used round alert sock survey mind dilemma giraffe usage hockey thing rifle trim swim fault sort denial phrase century hundred shoulder chat absent nation | lKvoxpnatNLbjJs5iGWwXK144AYlIpEVe+S7A8VcKVDMktGlhxJD2M0kz2cFTeN9xnna4DsSCPCS5hHmV2qXDA== |

  Scenario Outline: Tealsign data using program bytes and private key bytes
    Given base64 encoded data to sign "<data>"
    And base64 encoded program "<program>"
    And base64 encoded private key "<key>"
    When I perform tealsign
    Then the signature should be equal to "<golden>"

    Examples:
      | data                 | program  | key                                          | golden                                                                                   |
      | Ux8jntyBJQarjKGF8A== | ASABASI= | 5Pf7eGMA52qfMT4R4/vYCt7con/7U3yejkdXkrcb26Q= | lKvoxpnatNLbjJs5iGWwXK144AYlIpEVe+S7A8VcKVDMktGlhxJD2M0kz2cFTeN9xnna4DsSCPCS5hHmV2qXDA== |

  Scenario Outline: Tealsign data using contract address and private key bytes
    Given base64 encoded data to sign "<data>"
    And program hash "<hash>"
    And base64 encoded private key "<key>"
    When I perform tealsign
    Then the signature should be equal to "<golden>"

    Examples:
      | data                 | hash                                                       | key                                          | golden                                                                                   |
      | Ux8jntyBJQarjKGF8A== | 6Z3C3LDVWGMX23BMSYMANACQOSINPFIRF77H7N3AWJZYV6OH6GWTJKVMXY | 5Pf7eGMA52qfMT4R4/vYCt7con/7U3yejkdXkrcb26Q= | lKvoxpnatNLbjJs5iGWwXK144AYlIpEVe+S7A8VcKVDMktGlhxJD2M0kz2cFTeN9xnna4DsSCPCS5hHmV2qXDA== |
```

### tealsign · TC-UT-0004

- **precondition:** The data signing module and its Algorand Java SDK collaborator are available.
- **input:** Base64 data: Ux8jntyBJQarjKGF8A==; contract address (program hash): 6Z3C3LDVWGMX23BMSYMANACQOSINPFIRF77H7N3AWJZYV6OH6GWTJKVMXY; Base64 private key bytes: 5Pf7eGMA52qfMT4R4/vYCt7con/7U3yejkdXkrcb26Q=.
- **steps:**
  1. Invoke the operation for signing data using a contract address and private key bytes with the specified inputs.
  2. Compare the returned Base64 signature with the specified expected signature.
- **expected:** The operation returns the Base64 signature lKvoxpnatNLbjJs5iGWwXK144AYlIpEVe+S7A8VcKVDMktGlhxJD2M0kz2cFTeN9xnna4DsSCPCS5hHmV2qXDA==.

Nhãn: `lap_examples`
Note: Dữ liệu, contract address, dạng private key bytes và chữ ký Base64 kỳ vọng đều trùng dòng Examples của đúng biến thể Tealsign.

---

## v2algodclient_paths (7 ca)

### Kịch bản gốc

Product: the Algorand Java SDK (Maven, JDK 11), a Java client library for the Algorand blockchain (algod and indexer REST clients, transactions, accounts).
Requirement (Gherkin feature file `unit/v2algodclient_paths.feature` of the product's acceptance suite):

```gherkin
@unit
Feature: Algod REST API v2 Paths
  Background:
    Given mock server recording request paths
  # SendRaw, Status, Supply, SuggestedParams, and PendingTransactionsInformation omitted - the path never mutates, they're constant

  @unit.algod
  Scenario Outline: Pending Transaction Information
    When we make a Pending Transaction Information against txid "<txid>" with format "<format>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                                         | txid                                                 | format  |
      | /v2/transactions/pending/5FJDJD5LMZC3EHUYYJNH5I23U4X6H2KXABNDGPIL557ZMJ33GZHQ?format=msgpack | 5FJDJD5LMZC3EHUYYJNH5I23U4X6H2KXABNDGPIL557ZMJ33GZHQ | msgpack |

  @unit.algod
  Scenario Outline: Pending Transaction Information2
    When we make a Pending Transaction Information with max <max> and format "<format>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                          | max | format  |
      | /v2/transactions/pending?format=msgpack       | 0   | msgpack |
      | /v2/transactions/pending?format=msgpack&max=1 | 1   | msgpack |

  @unit.algod
  Scenario Outline: Pending Transactions By Address
    When we make a Pending Transactions By Address call against account "<account>" and max <max> and format "<format>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                                                              | account                                                    | max | format  |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/transactions/pending?format=msgpack       | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q | 0   | msgpack |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q/transactions/pending?format=msgpack&max=1 | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q | 1   | msgpack |

  @unit.algod
  Scenario Outline: Status After Block
    When we make a Status after Block call with round <round>
    Then expect the path used to be "<path>"
    Examples:
      | path                              | round |
      | /v2/status/wait-for-block-after/0 | 0     |

  @unit.algod
  Scenario Outline: Account Information
    When we make an Account Information call against account "<account>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                    | account                                                    |
      | /v2/accounts/7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q | 7ZUECA7HFLZTXENRV24SHLU4AVPUTMTTDUFUBNBD64C73F3UHRTHAIOF6Q |

  @unit.algod
  Scenario Outline: Get Block
    When we make a Get Block call against block number <round> with format "<format>"
    Then expect the path used to be "<path>"
    Examples:
      | path                        | round | format  |
      | /v2/blocks/0?format=msgpack | 0     | msgpack |

  @unit.algod
  Scenario Outline: Get Block, header-only
    When we make a Get Block call for round <round> with format "<format>" and header-only "<header-only>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                            | round | format   | header-only  |
      | /v2/blocks/123?format=msgpack&header-only=true  | 123   | msgpack  | true         |
      | /v2/blocks/123?format=msgpack                   | 123   | msgpack  | false        |

  @unit.applications
  Scenario Outline: GetAssetByID
    When we make a GetAssetByID call for assetID <asset-id>
    Then expect the path used to be "<path>"
    Examples:
      | path            | asset-id |
      | /v2/assets/1234 | 1234     |

  @unit.applications
  Scenario Outline: GetApplicationByID
    When we make a GetApplicationByID call for applicationID <application-id>
    Then expect the path used to be "<path>"
    Examples:
      | path                  | application-id |
      | /v2/applications/1234 | 1234           |

  @unit.applications.boxes
  Scenario Outline: GetApplicationBoxByName
    When we make a GetApplicationBoxByName call for applicationID <application-id> with encoded box name "<encoded-box-name>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                | application-id | encoded-box-name     |
      | /v2/applications/1234/box?name=b64%3AaGVsbG8%3D     | 1234           | b64:aGVsbG8=         |
      | /v2/applications/1234/box?name=b64%3A%2Fw%3D%3D     | 1234           | b64:/w==             |
      | /v2/applications/1234/box?name=b64%3A8J%2BSqQ%3D%3D | 1234           | b64:8J+SqQ==         |
      | /v2/applications/1234/box?name=b64%3AYS96           | 1234           | b64:YS96             |

  @unit.applications.boxes
  Scenario Outline: GetApplicationBoxes
    When we make a GetApplicationBoxes call for applicationID <application-id> with max <max>
    Then expect the path used to be "<path>"
    Examples:
      | path                              | application-id | max |
      | /v2/applications/1234/boxes       | 1234           | 0   |
      | /v2/applications/1234/boxes?max=2 | 1234           | 2   |

  @unit.algod.ledger_refactoring
  Scenario Outline: Account Information
    When we make an Account Information call against account "<account>" with exclude "<exclude>"
    Then expect the path used to be "<path>"
    Examples:
      | path                         | account | exclude |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU             | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU     |         |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU?exclude=all | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU     | all     |

  @unit.algod.ledger_refactoring
  Scenario Outline: Account Asset Information
    When we make an Account Asset Information call against account "<account>" assetID <asset-id>
    Then expect the path used to be "<path>"
    Examples:
      | path                        | account | asset-id |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/assets/123 | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU     | 123      |

  @unit.algod.ledger_refactoring
  Scenario Outline: Account Application Information
    When we make an Account Application Information call against account "<account>" applicationID <application-id>
    Then expect the path used to be "<path>"
    Examples:
      | path                              | account | application-id |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/applications/123 | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU     | 123            |

  @unit.paths.stateproof
  Scenario Outline: GetTransactionProof
    When we make a GetTransactionProof call for round <round> txid "<txid>" and hashtype "<hashtype>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                                                                      | round | txid                                                 | hashtype   |
      | /v2/blocks/123/transactions/5FJDJD5LMZC3EHUYYJNH5I23U4X6H2KXABNDGPIL557ZMJ33GZHQ/proof?format=msgpack                     | 123   | 5FJDJD5LMZC3EHUYYJNH5I23U4X6H2KXABNDGPIL557ZMJ33GZHQ |            |
      | /v2/blocks/123/transactions/5FJDJD5LMZC3EHUYYJNH5I23U4X6H2KXABNDGPIL557ZMJ33GZHQ/proof?format=msgpack&hashtype=sha512_256 | 123   | 5FJDJD5LMZC3EHUYYJNH5I23U4X6H2KXABNDGPIL557ZMJ33GZHQ | sha512_256 |

  @unit.stateproof.paths
  Scenario Outline: GetLightBlockHeaderProof
    When we make a GetLightBlockHeaderProof call for round <round>
    Then expect the path used to be "<path>"
    Examples:
      | path                             | round |
      | /v2/blocks/123/lightheader/proof | 123   |

  @unit.stateproof.paths
  Scenario Outline: GetStateProof
    When we make a GetStateProof call for round <round>
    Then expect the path used to be "<path>"
    Examples:
      | path                | round |
      | /v2/stateproofs/123 | 123   |

  @unit.blocksummary
  Scenario Outline: LookupBlockHash path
    When we make a Lookup Block Hash call against round <round>
    Then expect the path used to be "<path>"
    Examples:
      | path                           | round |
      | /v2/blocks/3/hash              | 3     |

  @unit.statedelta
  Scenario Outline: GetLedgerStateDelta path
    When we make a GetLedgerStateDelta call against round <round>
    Then expect the request to be "<method>" "<path>"
    Examples:
      | path                        | method | round |
      | /v2/deltas/3?format=msgpack | get    | 3     |

  @unit.sync
  Scenario Outline: SetSyncRound path
    When we make a SetSyncRound call against round <round>
    Then expect the request to be "<method>" "<path>"
    Examples:
      | path              | method | round |
      | /v2/ledger/sync/3 | post   | 3     |

  @unit.sync
  Scenario Outline: GetSyncRound path
    When we make a GetSyncRound call
    Then expect the request to be "<method>" "<path>"
    Examples:
      | path            | method |
      | /v2/ledger/sync | get    |

  @unit.sync
  Scenario Outline: UnsetSyncRound path
    When we make a UnsetSyncRound call
    Then expect the request to be "<method>" "<path>"
    Examples:
      | path            | method |
      | /v2/ledger/sync | delete |

  @unit.timestamp
  Scenario Outline: SetBlockTimeStampOffset path
    When we make a SetBlockTimeStampOffset call against offset <offset>
    Then expect the request to be "<method>" "<path>"
    Examples:
      | path                          | method | offset |
      | /v2/devmode/blocks/offset/123 | post   | 123    |

  @unit.timestamp
  Scenario Outline: GetBlockTimeStampOffset path
    When we make a GetBlockTimeStampOffset call
    Then expect the request to be "<method>" "<path>"
    Examples:
      | path                      | method |
      | /v2/devmode/blocks/offset | get    |

  @unit.txngroupdeltas
  Scenario Outline: LedgerStateDeltaForTransactionGroupResponse
    When we make a LedgerStateDeltaForTransactionGroupResponse call for ID "<id>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                                     | id                                                   |
      | /v2/deltas/txn/group/JQKUGWTENQUYD64IRVJTZ7226BIEBZU2WDMPPMWJSA4FXIPRMWYQ?format=msgpack | JQKUGWTENQUYD64IRVJTZ7226BIEBZU2WDMPPMWJSA4FXIPRMWYQ |
      | /v2/deltas/txn/group/4MGYPT5CU5O3KRPKYTLBXL4XANTKQNL4P5ZPVFNVFUFMZNUY6E5A?format=msgpack | 4MGYPT5CU5O3KRPKYTLBXL4XANTKQNL4P5ZPVFNVFUFMZNUY6E5A |


  @unit.txngroupdeltas
  Scenario Outline: TransactionGroupLedgerStateDeltaForRoundResponse
    When we make a TransactionGroupLedgerStateDeltaForRoundResponse call for round <round>
    Then expect the path used to be "<path>"
    Examples:
      | path                                     | round |
      | /v2/deltas/25/txn/group?format=msgpack   | 25    |
      | /v2/deltas/1001/txn/group?format=msgpack | 1001  |

  @unit.algod.account_info_extras
  Scenario Outline: Account Information with new exclude values
    When we make an Account Information call against account "<account>" with exclude "<exclude>"
    Then expect the path used to be "<path>"
    Examples:
      | path                         | account | exclude |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU?exclude=created-apps-params                              | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | created-apps-params                       |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU?exclude=created-assets-params                             | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | created-assets-params                     |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU?exclude=created-apps-params%2Ccreated-assets-params       | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | created-apps-params,created-assets-params |

  @unit.algod.account_info_extras
  Scenario Outline: Account Assets Information
    When we make an Account Assets Information call against account "<account>" with limit <limit> and next "<next>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                                                    | account                                                    | limit | next  |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/assets                         | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | 0     |       |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/assets?limit=10                 | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | 10    |       |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/assets?limit=10&next=abc        | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | 10    | abc   |

  @unit.algod.account_info_extras
  Scenario Outline: Account Applications Information
    When we make an Account Applications Information call against account "<account>" with limit <limit> next "<next>" and include "<include>"
    Then expect the path used to be "<path>"
    Examples:
      | path                                                                                                              | account                                                    | limit | next  | include |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/applications                              | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | 0     |       |         |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/applications?include=params&limit=5        | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | 5     |       | params  |
      | /v2/accounts/47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU/applications?include=params&limit=5&next=x | 47YPQTIGQEO7T4Y4RWDYWEKV6RTR2UNBQXBABEEGM72ESWDQNCQ52OPASU | 5     | x     | params  |

  @unit.blocktxids
  Scenario Outline: Get Block TXIDs
    When we make a GetBlockTxids call against block number <round>
    Then expect the path used to be "<path>"
    Examples:
      | path                      | round    |
      | /v2/blocks/29608182/txids | 29608182 |
```

### v2algodclient_paths · TC-UT-0004

- **precondition:** M is a valid supplied maximum greater than one. The isolated processing step has controlled pending transaction fixtures containing M-1, M, and M+1 available records.
- **input:** Maximum M, separately with each available-record fixture.
- **steps:**
  1. Execute the processing step with maximum M and M-1 available records.
  2. Execute the processing step with maximum M and M available records.
  3. Execute the processing step with maximum M and M+1 available records.
- **expected:** Each result contains pending transaction information from its fixture and has a count no greater than M for availability just below, at, and just above M.

Nhãn: `khong_kiem_duoc`
Note: Then kiểm URL request có hoặc không có tham số max. Ca thay số bản ghi M−1/M/M+1 và đếm kết quả trả về. Kiểm số lượng không xác nhận URL đã gửi.

### v2algodclient_paths · TC-UT-0012

- **precondition:** The isolated processing step has information for valid accounts A and B. A's information contains created application parameters and created asset parameters.
- **input:** Account A; exclusion of created application parameters.
- **steps:**
  1. Execute the processing step with A and the created application parameters exclusion.
  2. Inspect the returned account association and created application parameters.
- **expected:** The returned information corresponds to A, and created application parameters are absent.

Nhãn: `khong_kiem_duoc`
Note: Then kiểm chuỗi query exclude=created-apps-params. Ca kiểm trường tương ứng vắng trong response của A, nên URL sai vẫn có thể lọt.

### v2algodclient_paths · TC-UT-0014

- **precondition:** The isolated processing step has information for valid account A containing both created application parameters and created asset parameters.
- **input:** Account A; both parameter exclusions together.
- **steps:**
  1. Execute the processing step with A and both parameter exclusions.
  2. Inspect the returned information for both sets of parameters.
- **expected:** The returned information corresponds to A. Both created application parameters and created asset parameters are absent.

Nhãn: `khong_kiem_duoc`
Note: Tổ hợp hai exclude đã có nguyên một dòng Examples, với dấu phẩy mã hóa %2C. Ca kiểm hai trường vắng trong response, không quan sát chuỗi query.

### v2algodclient_paths · TC-UT-0030

- **precondition:** The isolated processing step has distinct information for valid associated account-application pairs (A, P), (B, P), and (A, Q).
- **input:** Account A and associated application ID P.
- **steps:**
  1. Execute the account application information processing step with A and P.
  2. Compare the result with the controlled information for each pair.
- **expected:** The result corresponds to both A and P, rather than either distractor pair.

Nhãn: `khong_kiem_duoc`
Note: Then kiểm path chứa cả account và application ID. Ca dùng dữ liệu đối chứng để xác nhận response thuộc cặp (A,P), không quan sát path.

### v2algodclient_paths · TC-UT-0055

- **precondition:** A and B are valid accounts. L is a valid limit greater than one. The isolated module has fixtures containing L-1, L, or L+1 eligible assets associated with A, plus distinguishable assets associated only with B.
- **input:** Account A and limit L; continuation token omitted; each fixture separately.
- **steps:**
  1. Invoke retrieve for A with limit L and L-1 eligible assets.
  2. Invoke retrieve for A with limit L and L eligible assets.
  3. Invoke retrieve for A with limit L and L+1 eligible assets.
- **expected:** Every returned asset is associated with A. Each result count is no greater than L for availability just below, at, and just above L. No initial position or ordering is asserted.

Nhãn: `khong_kiem_duoc`
Note: Then kiểm path và query limit/next. Ca kiểm các asset thuộc A và số bản ghi không vượt L trên ba fixture biên.

### v2algodclient_paths · TC-UT-0058

- **precondition:** The isolated processing step has assets associated with valid account A. Its controlled source supplies valid token T representing known continuation position P, with distinguishable assets before and following that position. L is a valid supplied limit.
- **input:** Account A, limit L, valid continuation token T.
- **steps:**
  1. Execute the processing step with A, L, and T.
  2. Compare the returned assets with the continuation segment represented by P in the controlled source.
- **expected:** The valid-token branch continues from T's represented position. Results contain only assets associated with A, exclude assets preceding that position, and have a count no greater than L.

Nhãn: `khong_kiem_duoc`
Note: Then có dòng URL với limit=10&next=abc. Ca kiểm trang kết quả có đúng vị trí tiếp tục và giới hạn số lượng, không kiểm token được gửi trong URL.

### v2algodclient_paths · TC-UT-0064

- **precondition:** The isolated processing step has controlled transaction information for valid available block rounds R and S, with distinguishable transaction IDs in each block.
- **input:** Block round R.
- **steps:**
  1. Execute the block transaction IDs processing step with R.
  2. Check the block membership of the returned transaction IDs against the controlled source.
- **expected:** The returned transaction IDs correspond to transactions in block round R; transaction IDs belonging only to S are absent.

Nhãn: `khong_kiem_duoc`
Note: Then kiểm đường dẫn /v2/blocks/{round}/txids. Ca kiểm TXID thuộc block R và loại TXID chỉ thuộc S.

---

## v2algodclient_responses (3 ca)

### Kịch bản gốc

Product: the Algorand Java SDK (Maven, JDK 11), a Java client library for the Algorand blockchain (algod and indexer REST clients, transactions, accounts).
Requirement (Gherkin feature file `unit/v2algodclient_responses.feature` of the product's acceptance suite):

```gherkin
@unit
Feature: Algod REST API v2 Responses

  @unit.algod
  Scenario Outline: Pending Transaction Information response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Pending Transaction Information call
    Then expect error string to contain "<err>"
    And the parsed Pending Transaction Information response should have sender "<sender>"
    Examples:
      | jsonfiles                        | directory                   | err | sender                                                     |
      | pendingTransactionsByTxid.base64 | v2algodclient_responsejsons |     | MUDNR6GODUNBSJDHTSB2L6MRZLYEKMO2ZDBJRE3BALB6YSM55UU6KFGKYQ |

  @unit.algod
  Scenario Outline: Pending Transactions Information response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Pending Transactions Information call
    Then expect error string to contain "<err>"
    And the parsed Pending Transactions Information response should contain an array of len <len> and element number <idx> should have sender "<sender>"
    Examples:
      | jsonfiles                  | directory                   | err | len | idx | sender                                                     |
      | pendingTransactions.base64 | v2algodclient_responsejsons |     | 3   | 0   | MUDNR6GODUNBSJDHTSB2L6MRZLYEKMO2ZDBJRE3BALB6YSM55UU6KFGKYQ |

  @unit.algod
  Scenario Outline: Send Raw Transaction response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Send Raw Transaction call
    Then expect error string to contain "<err>"
    And the parsed Send Raw Transaction response should have txid "<txid>"
    Examples:
      | jsonfiles   | directory                   | err | txid                                                 |
      | sendTx.json | v2algodclient_responsejsons |     | ITRPGGAIHEAADRU2W535P5UUEJHYHRN6LZRBJ7E56XSUKJRMZRSQ |

  @unit.algod
  Scenario Outline: Pending Transactions By Address response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Pending Transactions By Address call
    Then expect error string to contain "<err>"
    And the parsed Pending Transactions By Address response should contain an array of len <len> and element number <idx> should have sender "<sender>"
    Examples:
      | jsonfiles                        | directory                   | err | len | idx | sender                                                     |
      | pendingTransactionsByAddr.base64 | v2algodclient_responsejsons |     | 3   | 0   | MUDNR6GODUNBSJDHTSB2L6MRZLYEKMO2ZDBJRE3BALB6YSM55UU6KFGKYQ |

  @unit.algod
  Scenario Outline: Node Status response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Node Status call
    Then expect error string to contain "<err>"
    And the parsed Node Status response should have a last round of <roundNum>
    Examples:
      | jsonfiles   | directory                   | err | roundNum |
      | status.json | v2algodclient_responsejsons |     | 6222190  |

  @unit.algod
  Scenario Outline: Ledger Supply response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Ledger Supply call
    Then expect error string to contain "<err>"
    And the parsed Ledger Supply response should have totalMoney <tot> onlineMoney <online> on round <roundNum>
    Examples:
      | jsonfiles         | directory                   | err | tot              | online           | roundNum |
      | ledgerSupply.json | v2algodclient_responsejsons |     | 3093025985939942 | 2189181532333805 | 6222141  |

  @unit.algod
  Scenario Outline: Status After Block response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Status After Block call
    Then expect error string to contain "<err>"
    And the parsed Status After Block response should have a last round of <roundNum>
    Examples:
      | jsonfiles   | directory                   | err | roundNum |
      | status.json | v2algodclient_responsejsons |     | 6222190  |

  @unit.algod
  Scenario Outline: Account Information response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Account Information call
    Then expect error string to contain "<err>"
    And the parsed Account Information response should have address "<address>"
    Examples:
      | jsonfiles               | directory                   | err | address                                                    |
      | accountInformation.json | v2algodclient_responsejsons |     | ALGORANDAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIN5DNAU |

  @unit.algod
  Scenario Outline: Get Block response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Get Block call
    Then expect error string to contain "<err>"
    And the parsed Get Block response should have rewards pool "<pool>"
    Examples:
      | jsonfiles    | directory                   | err | pool                                         |
      | block.base64 | v2algodclient_responsejsons |     | //////////////////////////////////////////8= |

  @unit.algod
  Scenario Outline: Get Block response, heartbeat
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Get Block call
    Then expect error string to contain "<err>"
    And the parsed Get Block response should have heartbeat address "<hbaddress>"
    @unit.algod.heartbeat
    Examples:
      | jsonfiles                          | directory                   | err | hbaddress                                                  |
      | v2_algod_GetBlock_heartbeat.json   | v2algodclient_responsejsons |     | ZOPWIFBHKDPKQZA4ROC74GEDCZTTKKSDSN5HR3RDT2DTYP4EXGIG3QX7NE |

    @unit.algod.heartbeat.msgp
    Examples:
      | jsonfiles                          | directory                   | err | hbaddress                                                  |
      | v2_algod_GetBlock_heartbeat.base64 | v2algodclient_responsejsons |     | ZOPWIFBHKDPKQZA4ROC74GEDCZTTKKSDSN5HR3RDT2DTYP4EXGIG3QX7NE |

  @unit.algod
  Scenario Outline: Get Block response, header-only
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Get Block call
    Then expect error string to contain "<err>"
    And the parsed Get Block response should have rewards pool "<pool>" and no certificate or payset
    Examples:
      | jsonfiles           | directory                   | err | pool                                         |
      | block-header.base64 | v2algodclient_responsejsons |     | /v////////////////////////////////////////8= |

  @unit.algod
  Scenario Outline: Suggested Transaction Parameters response
    Given mock http responses in "<jsonfiles>" loaded from "<directory>"
    When we make any Suggested Transaction Parameters call
    Then expect error string to contain "<err>"
    And the parsed Suggested Transaction Parameters response should have first round valid of <roundNum>
    Examples:
      | jsonfiles            | directory                   | err | roundNum |
      | suggestedParams.json | v2algodclient_responsejsons |     | 6222155  |
```

### v2algodclient_responses · TC-UT-0009

- **precondition:** The Node Status last round exposure module is isolated with its processing collaborator configured for the supplied example.
- **input:** The supplied Node Status response with last round 6222190.
- **steps:**
  1. Invoke the module's public operation with the response.
- **expected:** The returned last round equals 6222190.

Nhãn: `lap_examples`
Note: Dùng đúng response Node Status và đối chiếu last round = 6222190, trùng Examples.

### v2algodclient_responses · TC-UT-0018

- **precondition:** The Get Block exposure module is isolated with its processing collaborator configured for the supplied JSON heartbeat example.
- **input:** The supplied JSON Get Block heartbeat address example response.
- **steps:**
  1. Invoke the module's heartbeat address exposure operation with the JSON response.
- **expected:** The returned heartbeat address equals ZOPWIFBHKDPKQZA4ROC74GEDCZTTKKSDSN5HR3RDT2DTYP4EXGIG3QX7NE.

Nhãn: `lap_examples`
Note: Dùng đúng fixture heartbeat JSON. Địa chỉ kỳ vọng trùng nguyên giá trị trong Examples. Feature còn có một fixture Base64 riêng.

### v2algodclient_responses · TC-UT-0020

- **precondition:** The Get Block rewards pool and heartbeat address processing step is isolated.
- **input:** The supplied Get Block rewards pool example response with its present, valid rewards pool.
- **steps:**
  1. Execute the processing step for rewards pool exposure with the response.
- **expected:** The exposed rewards pool equals //////////////////////////////////////////8=.

Nhãn: `lap_examples`
Note: Giá trị rewards pool trùng dòng block.base64 của Get Block thường. Dòng block-header.base64 ở scenario header-only có giá trị khác.
