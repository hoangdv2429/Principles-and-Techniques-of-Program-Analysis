# Thử sửa tự động context.table: kết quả

Sinh bởi `sua_context_table.py tinh`. Cách làm ghi trước ở README (commit 9648801, 17:55 02/12). Chỉ mô tả.

## 1. 105 lượt được sửa

| Nhóm | Lượt sửa | Pass trước → sau | KillComplete trước → sau | Trượt→đạt | trong đó KillComplete | Đạt→trượt |
|---|---|---|---|---|---|---|
| E1 | 50 | 0 → 47 | 0 → 28 | 47 | 28/47 | 0 |
| A+ | 16 | 1 → 15 | 1 → 10 | 14 | 9/14 | 0 |
| y-kien-1-2 | 7 | 0 → 7 | 0 → 6 | 7 | 6/7 | 0 |
| y1-mo-rong | 32 | 1 → 31 | 0 → 20 | 30 | 20/30 | 0 |
| **Tổng** | 105 | 2 → 100 | 1 → 64 | 98 | 63/98 | 0 |

## 2. Cả nhóm thí nghiệm nếu thay 105 lượt bằng bản sửa (python-docx)

| Nhóm | Lượt python-docx | Pass trước → sau | KillComplete trước → sau |
|---|---|---|---|
| E1 | 492 | 441/492 = 89.6% → 488/492 = 99.2% | 257/492 = 52.2% → 285/492 = 57.9% |
| A+ | 54 | 39/54 = 72.2% → 53/54 = 98.1% | 23/54 = 42.6% → 32/54 = 59.3% |
| y-kien-1-2 | 85 | 78/85 = 91.8% → 85/85 = 100.0% | 46/85 = 54.1% → 52/85 = 61.2% |
| y1-mo-rong | 414 | 382/414 = 92.3% → 412/414 = 99.5% | 235/414 = 56.8% → 255/414 = 61.6% |

## 3. y1-mo-rong: M1 (bắt lỗi cài) của các lượt sửa

| Nhánh | Lượt sửa | M1 trước → sau |
|---|---|---|
| E2o | 16 | 0 → 14 |
| E2p | 16 | 1 → 16 |

## 4. Vẫn trượt sau sửa (5)

| Nhóm | Nguồn | instance | Bước trượt đầu |
|---|---|---|---|
| E1 | E1-B-python-docx-c03 | `python-docx/features/doc-add-table.feature:7` | Document does not contain the added table |
| E1 | E1r2-A-python-docx-c03 | `python-docx/features/doc-add-table.feature:7` | The added table is missing from the document |
| E1 | E1r2-B-python-docx-c03 | `python-docx/features/doc-add-table.feature:7` | The added table is missing from the document |
| A+ | Aplus2 | `python-docx/features/doc-add-table.feature:7` | The document does not contain the added table |
| y1-mo-rong | Y1MR-m2-E2o-python-docx | `python-docx/features/tbl-merge-cells.feature:18` | Expected row cell texts ['1', '2', '3', '4\n7\n8', '4\n7\n8', '6', '4\n7\n8', '4\n7\n8', '9'], got ['1', '2', '3', '4\n\ |
