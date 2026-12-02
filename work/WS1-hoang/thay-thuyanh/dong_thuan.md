# Đồng thuận mã hoá ca UT

Sinh bởi `dong_thuan.py`. Hoàng làm thay Việc 3–4 của Thuỳ Anh ngày 02/12/2026 (DECISIONS.md), AI máy chính viết script.
Người 1: Thuỳ Anh (`ut_codes.csv`, AI đề xuất, Thuỳ Anh duyệt). Người 2: mã hoá tay, không AI, không xem nhãn người 1.
Lưu ý: nhãn người 1 do AI đề xuất rồi người duyệt, nên kappa đo đồng thuận giữa (AI + người duyệt) và người mã hoá tay.

## Pilot (Aplus), người 2: Hiền

- Số ca: 10
- Tỷ lệ trùng: 90.0% (9/10)
- Đồng thuận do ngẫu nhiên (pe): 0.500
- Cohen's kappa: 0.800 (KTC 95% bootstrap theo ca: [0.29; 1.00])

Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: Hiền):

| | lap_examples | ca_bien | ca_loi | mau_thuan | khong_kiem_duoc |
|---|---|---|---|---|---|
| lap_examples | 5 | 0 | 0 | 0 | 1 |
| ca_bien | 0 | 0 | 0 | 0 | 0 |
| ca_loi | 0 | 0 | 0 | 0 | 0 |
| mau_thuan | 0 | 0 | 0 | 0 | 0 |
| khong_kiem_duoc | 0 | 0 | 0 | 0 | 4 |

Các ca lệch (1):

| thi_nghiem | feature | test_id | Thuỳ Anh | Hiền | Lý do của Thuỳ Anh |
|---|---|---|---|---|---|
| Aplus | txt-parfmt-props | TC-UT-0002 | lap_examples | khong_kiem_duoc | Gộp các dòng Examples của scenario Get tab stops (dòng 11); mọi đầu vào và kỳ vọng đều có sẵn, không thêm giá trị mới. |

## A+ mẫu vừa (Aplus2), người 2: Hoàng

- Số ca: 35
- Tỷ lệ trùng: 91.4% (32/35)
- Đồng thuận do ngẫu nhiên (pe): 0.623
- Cohen's kappa: 0.773 (KTC 95% bootstrap theo ca: [0.49; 1.00])

Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: Hoàng):

| | lap_examples | ca_bien | ca_loi | mau_thuan | khong_kiem_duoc |
|---|---|---|---|---|---|
| lap_examples | 25 | 1 | 0 | 0 | 2 |
| ca_bien | 0 | 0 | 0 | 0 | 0 |
| ca_loi | 0 | 0 | 0 | 0 | 0 |
| mau_thuan | 0 | 0 | 0 | 0 | 0 |
| khong_kiem_duoc | 0 | 0 | 0 | 0 | 7 |

Các ca lệch (3):

| thi_nghiem | feature | test_id | Thuỳ Anh | Hoàng | Lý do của Thuỳ Anh |
|---|---|---|---|---|---|
| Aplus2 | atomic_transaction_composer | TC-UT-0016 | lap_examples | khong_kiem_duoc | Ghép giao dịch với signer như bước "create a transaction with signer" của scenario "Method call with pay txn construction and signing" (dòng 67); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | doc-settings | TC-UT-0008 | lap_examples | ca_bien | Dòng with/without của scenario "Settings.odd_and_even_pages_header_footer getter" (dòng 22); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | hdr-header-footer | TC-UT-0011 | lap_examples | khong_kiem_duoc | Một trong 4 dòng của scenario "_Header.is_linked_to_previous setter" (dòng 21); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |

## Gộp hai phần

- Số ca: 45
- Tỷ lệ trùng: 91.1% (41/45)
- Đồng thuận do ngẫu nhiên (pe): 0.580
- Cohen's kappa: 0.788 (KTC 95% bootstrap theo ca: [0.58; 0.95])

Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: người 2):

| | lap_examples | ca_bien | ca_loi | mau_thuan | khong_kiem_duoc |
|---|---|---|---|---|---|
| lap_examples | 30 | 1 | 0 | 0 | 3 |
| ca_bien | 0 | 0 | 0 | 0 | 0 |
| ca_loi | 0 | 0 | 0 | 0 | 0 |
| mau_thuan | 0 | 0 | 0 | 0 | 0 |
| khong_kiem_duoc | 0 | 0 | 0 | 0 | 11 |

Các ca lệch (4):

| thi_nghiem | feature | test_id | Thuỳ Anh | người 2 | Lý do của Thuỳ Anh |
|---|---|---|---|---|---|
| Aplus | txt-parfmt-props | TC-UT-0002 | lap_examples | khong_kiem_duoc | Gộp các dòng Examples của scenario Get tab stops (dòng 11); mọi đầu vào và kỳ vọng đều có sẵn, không thêm giá trị mới. |
| Aplus2 | atomic_transaction_composer | TC-UT-0016 | lap_examples | khong_kiem_duoc | Ghép giao dịch với signer như bước "create a transaction with signer" của scenario "Method call with pay txn construction and signing" (dòng 67); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | doc-settings | TC-UT-0008 | lap_examples | ca_bien | Dòng with/without của scenario "Settings.odd_and_even_pages_header_footer getter" (dòng 22); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | hdr-header-footer | TC-UT-0011 | lap_examples | khong_kiem_duoc | Một trong 4 dòng của scenario "_Header.is_linked_to_previous setter" (dòng 21); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |

## Ca bị loại vì Thuỳ Anh chưa duyệt (6)

- A+ mẫu vừa (Aplus2): api-open-document · TC-UT-0001
- A+ mẫu vừa (Aplus2): atomic_transaction_composer · TC-UT-0001
- A+ mẫu vừa (Aplus2): atomic_transaction_composer · TC-UT-0003
- A+ mẫu vừa (Aplus2): atomic_transaction_composer · TC-UT-0005
- A+ mẫu vừa (Aplus2): cmt-mutations · TC-UT-0010
- A+ mẫu vừa (Aplus2): sct-section · TC-UT-0007
