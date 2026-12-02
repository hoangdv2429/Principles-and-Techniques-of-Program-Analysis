# Đồng thuận mã hoá ca UT (Việc 3)

Sinh bởi `agreement.py`. Nhãn của Thuỳ Anh: `ut_codes.csv` (mọi ca trong mẫu đều đã duyệt). Nhãn mã hoá lại: làm tay, độc lập, không xem `ut_codes.csv`. Pilot do Hiền làm; A+ mẫu vừa do anh Hoàng làm thay Hiền (ghi ở `DECISIONS.md`, 02/12).

Giới hạn: nhãn của Thuỳ Anh do AI đề xuất rồi Thuỳ Anh duyệt, nên kappa đo đồng thuận giữa (AI + người duyệt) và người mã hoá tay. Anh Hoàng đã góp ý codebook ngày 23/11, nên phần Aplus2 không hoàn toàn độc lập với người viết codebook.

| Phần | Người mã hoá lại | Số ca | Trùng | Tỷ lệ trùng | pe | Cohen's kappa | KTC 95% |
|---|---|---|---|---|---|---|---|
| Pilot (Aplus) | Hiền | 10 | 9 | 90.0% | 0.500 | 0.800 | [0.40; 1.00] |
| A+ mẫu vừa (Aplus2) | anh Hoàng | 41 | 33 | 80.5% | 0.537 | 0.579 | [0.33; 0.80] |
| Gộp | cả hai | 51 | 42 | 82.4% | 0.520 | 0.632 | [0.42; 0.83] |

## Pilot (Aplus)

- Người mã hoá lại: Hiền (`work/WS2-hien/ut_recode.csv`)
- Số ca: 10
- Tỷ lệ trùng: 90.0% (9/10)
- Đồng thuận do ngẫu nhiên (pe): 0.500
- Cohen's kappa: 0.800 (KTC 95% bootstrap theo ca: [0.40; 1.00])

Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: người mã hoá lại):

| | lap_examples | ca_bien | ca_loi | mau_thuan | khong_kiem_duoc |
|---|---|---|---|---|---|
| lap_examples | 5 | 0 | 0 | 0 | 1 |
| ca_bien | 0 | 0 | 0 | 0 | 0 |
| ca_loi | 0 | 0 | 0 | 0 | 0 |
| mau_thuan | 0 | 0 | 0 | 0 | 0 |
| khong_kiem_duoc | 0 | 0 | 0 | 0 | 4 |

Các ca lệch (1):

| thi_nghiem | feature | test_id | Thuỳ Anh | Mã hoá lại | Người mã hoá lại | Lý do của Thuỳ Anh |
|---|---|---|---|---|---|---|
| Aplus | txt-parfmt-props | TC-UT-0002 | lap_examples | khong_kiem_duoc | Hiền | Gộp các dòng Examples của scenario Get tab stops (dòng 11); mọi đầu vào và kỳ vọng đều có sẵn, không thêm giá trị mới. |

## A+ mẫu vừa (Aplus2)

- Người mã hoá lại: anh Hoàng (`work/WS1-hoang/recode_Aplus2/ut_recode_Aplus2.csv`)
- Số ca: 41
- Tỷ lệ trùng: 80.5% (33/41)
- Đồng thuận do ngẫu nhiên (pe): 0.537
- Cohen's kappa: 0.579 (KTC 95% bootstrap theo ca: [0.33; 0.80])

Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: người mã hoá lại):

| | lap_examples | ca_bien | ca_loi | mau_thuan | khong_kiem_duoc |
|---|---|---|---|---|---|
| lap_examples | 25 | 1 | 0 | 0 | 6 |
| ca_bien | 0 | 1 | 0 | 0 | 1 |
| ca_loi | 0 | 0 | 0 | 0 | 0 |
| mau_thuan | 0 | 0 | 0 | 0 | 0 |
| khong_kiem_duoc | 0 | 0 | 0 | 0 | 7 |

Các ca lệch (8):

| thi_nghiem | feature | test_id | Thuỳ Anh | Mã hoá lại | Người mã hoá lại | Lý do của Thuỳ Anh |
|---|---|---|---|---|---|---|
| Aplus2 | api-open-document | TC-UT-0001 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Khớp scenario "Open a specified document" (dòng 11): mở file .docx chỉ định. Kỳ vọng nói "có nội dung nhận diện được" thay cho "là Document object"; không thêm đầu vào mới. Scenario mở tài liệu mặc định không có ca. |
| Aplus2 | atomic_transaction_composer | TC-UT-0001 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Dòng boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0003 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Dòng boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0005 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Dòng empty()/boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0016 | lap_examples | khong_kiem_duoc | anh Hoàng | Ghép giao dịch với signer như bước "create a transaction with signer" của scenario "Method call with pay txn construction and signing" (dòng 67); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | doc-settings | TC-UT-0008 | lap_examples | ca_bien | anh Hoàng | Dòng with/without của scenario "Settings.odd_and_even_pages_header_footer getter" (dòng 22); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | hdr-header-footer | TC-UT-0011 | lap_examples | khong_kiem_duoc | anh Hoàng | Một trong 4 dòng của scenario "_Header.is_linked_to_previous setter" (dòng 21); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | sct-section | TC-UT-0007 | ca_bien | khong_kiem_duoc | anh Hoàng | [ranh giới] Thêm tài liệu 2 section A, B và kiểm lấy đúng của B; scenario "Section.even_page_footer" (dòng 34) chỉ có "a Section object" và kiểm kiểu đối tượng (phần tử gần giống để phân biệt, mục 4.2). |

## Gộp pilot và A+ mẫu vừa

- Người mã hoá lại: Hiền và anh Hoàng
- Số ca: 51
- Tỷ lệ trùng: 82.4% (42/51)
- Đồng thuận do ngẫu nhiên (pe): 0.520
- Cohen's kappa: 0.632 (KTC 95% bootstrap theo ca: [0.42; 0.83])

Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: người mã hoá lại):

| | lap_examples | ca_bien | ca_loi | mau_thuan | khong_kiem_duoc |
|---|---|---|---|---|---|
| lap_examples | 30 | 1 | 0 | 0 | 7 |
| ca_bien | 0 | 1 | 0 | 0 | 1 |
| ca_loi | 0 | 0 | 0 | 0 | 0 |
| mau_thuan | 0 | 0 | 0 | 0 | 0 |
| khong_kiem_duoc | 0 | 0 | 0 | 0 | 11 |

Các ca lệch (9):

| thi_nghiem | feature | test_id | Thuỳ Anh | Mã hoá lại | Người mã hoá lại | Lý do của Thuỳ Anh |
|---|---|---|---|---|---|---|
| Aplus | txt-parfmt-props | TC-UT-0002 | lap_examples | khong_kiem_duoc | Hiền | Gộp các dòng Examples của scenario Get tab stops (dòng 11); mọi đầu vào và kỳ vọng đều có sẵn, không thêm giá trị mới. |
| Aplus2 | api-open-document | TC-UT-0001 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Khớp scenario "Open a specified document" (dòng 11): mở file .docx chỉ định. Kỳ vọng nói "có nội dung nhận diện được" thay cho "là Document object"; không thêm đầu vào mới. Scenario mở tài liệu mặc định không có ca. |
| Aplus2 | atomic_transaction_composer | TC-UT-0001 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Dòng boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0003 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Dòng boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0005 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Dòng empty()/boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0016 | lap_examples | khong_kiem_duoc | anh Hoàng | Ghép giao dịch với signer như bước "create a transaction with signer" của scenario "Method call with pay txn construction and signing" (dòng 67); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | doc-settings | TC-UT-0008 | lap_examples | ca_bien | anh Hoàng | Dòng with/without của scenario "Settings.odd_and_even_pages_header_footer getter" (dòng 22); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | hdr-header-footer | TC-UT-0011 | lap_examples | khong_kiem_duoc | anh Hoàng | Một trong 4 dòng của scenario "_Header.is_linked_to_previous setter" (dòng 21); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | sct-section | TC-UT-0007 | ca_bien | khong_kiem_duoc | anh Hoàng | [ranh giới] Thêm tài liệu 2 section A, B và kiểm lấy đúng của B; scenario "Section.even_page_footer" (dòng 34) chỉ có "a Section object" và kiểm kiểu đối tượng (phần tử gần giống để phân biệt, mục 4.2). |
