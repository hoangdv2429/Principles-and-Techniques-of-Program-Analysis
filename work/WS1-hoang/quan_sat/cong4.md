# Cổng 4: chấm mutation chọn lọc

Sinh bởi `cong4.py`. Cách đo ghi trước ở README (commit c2f4451). Chỉ mô tả.

Lượt đạt trên code đúng có bản ghi mutation: 1429. Mỗi ô: độ nhạy (tỷ lệ lượt không KillComplete bị cảnh báo, trung bình 200 lần rút) / chi phí (số mutant chạy so với chạy hết).

| Nhóm | Project | Lượt đạt | không KillComplete | k = 3 | k = 5 | k = 10 | k = 20 |
|---|---|---|---|---|---|---|---|
| A+ | algorand-sdk | 39 | 17 | 43% / 2% | 50% / 4% | 63% / 8% | 78% / 16% |
| A+ | python-docx | 39 | 16 | 47% / 2% | 51% / 4% | 59% / 8% | 70% / 16% |
| E1 | algorand-sdk | 220 | 108 | 27% / 3% | 37% / 5% | 55% / 9% | 76% / 18% |
| E1 | python-docx | 441 | 184 | 24% / 2% | 30% / 4% | 41% / 8% | 56% / 15% |
| y-kien-1-2 | algorand-sdk | 17 | 13 | 28% / 3% | 36% / 6% | 56% / 12% | 79% / 22% |
| y-kien-1-2 | python-docx | 78 | 32 | 21% / 2% | 26% / 4% | 39% / 8% | 54% / 15% |
| y1-mo-rong | algorand-sdk | 213 | 133 | 35% / 3% | 46% / 4% | 64% / 9% | 82% / 17% |
| y1-mo-rong | python-docx | 382 | 147 | 25% / 2% | 31% / 4% | 43% / 7% | 58% / 15% |
| **Tổng** |  | 1429 | 650 | 28% / 2% | 36% / 4% | 50% / 8% | 66% / 16% |

## Mutant sống theo vùng code (chạy hết, mọi lượt đạt)

### python-docx: 7899 lượt mutant sống / 123209 lượt mutant chạy

| File | mutant sống |
|---|---|
| `src/docx/opc/pkgreader.py` | 1483 |
| `src/docx/opc/part.py` | 794 |
| `src/docx/opc/oxml.py` | 755 |
| `src/docx/image/png.py` | 658 |
| `src/docx/opc/package.py` | 627 |
| `src/docx/opc/rel.py` | 531 |
| `src/docx/opc/packuri.py` | 443 |
| `src/docx/opc/phys_pkg.py` | 228 |
| `src/docx/opc/shared.py` | 228 |
| `src/docx/document.py` | 222 |

| Loại phép biến đổi | mutant sống |
|---|---|
| ReturnValue | 5497 |
| NegateConditional | 1248 |
| MethodCallRemoval | 721 |
| ArithmeticOperator | 341 |
| ConditionalBoundary | 66 |
| TrueValue | 26 |

### algorand-sdk: 4093 lượt mutant sống / 53549 lượt mutant chạy

| File | mutant sống |
|---|---|
| `src/main/java/com/algorand/algosdk/crypto/LogicsigSignature.java` | 619 |
| `src/main/java/com/algorand/algosdk/mnemonic/Mnemonic.java` | 576 |
| `src/main/java/com/algorand/algosdk/transaction/Transaction.java` | 522 |
| `src/main/java/com/algorand/algosdk/builder/transaction/TransactionParametersBuilder.java` | 315 |
| `src/main/java/com/algorand/algosdk/v2/client/common/Response.java` | 247 |
| `src/main/java/com/algorand/algosdk/crypto/Digest.java` | 192 |
| `src/main/java/com/algorand/algosdk/crypto/Signature.java` | 162 |
| `src/main/java/com/algorand/algosdk/crypto/Address.java` | 160 |
| `src/main/java/com/algorand/algosdk/builder/transaction/PaymentTransactionBuilder.java` | 124 |
| `src/main/java/com/algorand/algosdk/builder/transaction/MethodCallTransactionBuilder.java` | 112 |

| Loại phép biến đổi | mutant sống |
|---|---|
| ReturnValue | 1555 |
| NegateConditional | 1209 |
| RemoveNegation | 230 |
| ConstantReplacement | 226 |
| LogicalConnector | 225 |
| TrueValue | 196 |
| MethodCallRemoval | 171 |
| ArithmeticOperator | 98 |
| ConditionalBoundary | 75 |
| Increment | 74 |

