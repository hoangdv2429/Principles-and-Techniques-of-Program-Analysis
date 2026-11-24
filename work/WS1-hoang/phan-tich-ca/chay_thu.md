# E1: phiên sinh test có chạy thử test không

Sinh bởi `chay_thu.py dem` từ `phien_chay_thu.tsv` và `results/E1*/runs/*/*/th/instances.jsonl`. Không sửa tay.
Gộp E1 và E1r2. Định nghĩa "chạy được" và "thử chạy": xem đầu file `chay_thu.py`.

| Nhánh | Project | Lượt | Chạy được: đạt / tổng | Không chạy: đạt / tổng | Có thử chạy |
|---|---|---|---|---|---|
| A | python-docx | 246 | 0 / 0 | 211 / 246 | 13 |
| A | algorand-sdk | 114 | 5 / 5 | 101 / 109 | 57 |
| B | python-docx | 246 | 122 / 122 | 108 / 124 | 122 |
| B | algorand-sdk | 114 | 96 / 96 | 18 / 18 | 114 |

Số dùng trên slide:
- Nhánh B, phiên có chạy được test: 218/218 đạt khi chấm.
- Nhánh B, lượt trượt: 16/16 là phiên không chạy được test.
- Nhánh A, python-docx: 0/246 phiên chạy được test.
- Nhánh A, algorand-sdk: 5/114 phiên chạy được test.

Đọc: đây là quan sát, không phải thí nghiệm. Phiên tự chọn có chạy thử hay không, nên không suy ra quan hệ nhân quả.
