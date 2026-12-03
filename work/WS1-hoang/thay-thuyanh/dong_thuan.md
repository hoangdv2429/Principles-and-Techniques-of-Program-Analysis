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

- Số ca: 41
- Tỷ lệ trùng: 80.5% (33/41)
- Đồng thuận do ngẫu nhiên (pe): 0.537
- Cohen's kappa: 0.579 (KTC 95% bootstrap theo ca: [0.34; 0.81])

Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: Hoàng):

| | lap_examples | ca_bien | ca_loi | mau_thuan | khong_kiem_duoc |
|---|---|---|---|---|---|
| lap_examples | 25 | 1 | 0 | 0 | 6 |
| ca_bien | 0 | 1 | 0 | 0 | 1 |
| ca_loi | 0 | 0 | 0 | 0 | 0 |
| mau_thuan | 0 | 0 | 0 | 0 | 0 |
| khong_kiem_duoc | 0 | 0 | 0 | 0 | 7 |

Các ca lệch (8):

| thi_nghiem | feature | test_id | Thuỳ Anh | Hoàng | Lý do của Thuỳ Anh |
|---|---|---|---|---|---|
| Aplus2 | api-open-document | TC-UT-0001 | lap_examples | khong_kiem_duoc | [ranh giới] Khớp scenario "Open a specified document" (dòng 11): mở file .docx chỉ định. Kỳ vọng nói "có nội dung nhận diện được" thay cho "là Document object"; không thêm đầu vào mới. Scenario mở tài liệu mặc định không có ca. |
| Aplus2 | atomic_transaction_composer | TC-UT-0001 | lap_examples | khong_kiem_duoc | [ranh giới] Dòng boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0003 | lap_examples | khong_kiem_duoc | [ranh giới] Dòng boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0005 | lap_examples | khong_kiem_duoc | [ranh giới] Dòng empty()/boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0016 | lap_examples | khong_kiem_duoc | Ghép giao dịch với signer như bước "create a transaction with signer" của scenario "Method call with pay txn construction and signing" (dòng 67); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | doc-settings | TC-UT-0008 | lap_examples | ca_bien | Dòng with/without của scenario "Settings.odd_and_even_pages_header_footer getter" (dòng 22); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | hdr-header-footer | TC-UT-0011 | lap_examples | khong_kiem_duoc | Một trong 4 dòng của scenario "_Header.is_linked_to_previous setter" (dòng 21); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | sct-section | TC-UT-0007 | ca_bien | khong_kiem_duoc | [ranh giới] Thêm tài liệu 2 section A, B và kiểm lấy đúng của B; scenario "Section.even_page_footer" (dòng 34) chỉ có "a Section object" và kiểm kiểu đối tượng (phần tử gần giống để phân biệt, mục 4.2). |

## Gộp hai phần

- Số ca: 51
- Tỷ lệ trùng: 82.4% (42/51)
- Đồng thuận do ngẫu nhiên (pe): 0.520
- Cohen's kappa: 0.632 (KTC 95% bootstrap theo ca: [0.43; 0.83])

Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: người 2):

| | lap_examples | ca_bien | ca_loi | mau_thuan | khong_kiem_duoc |
|---|---|---|---|---|---|
| lap_examples | 30 | 1 | 0 | 0 | 7 |
| ca_bien | 0 | 1 | 0 | 0 | 1 |
| ca_loi | 0 | 0 | 0 | 0 | 0 |
| mau_thuan | 0 | 0 | 0 | 0 | 0 |
| khong_kiem_duoc | 0 | 0 | 0 | 0 | 11 |

Các ca lệch (9):

| thi_nghiem | feature | test_id | Thuỳ Anh | người 2 | Lý do của Thuỳ Anh |
|---|---|---|---|---|---|
| Aplus | txt-parfmt-props | TC-UT-0002 | lap_examples | khong_kiem_duoc | Gộp các dòng Examples của scenario Get tab stops (dòng 11); mọi đầu vào và kỳ vọng đều có sẵn, không thêm giá trị mới. |
| Aplus2 | api-open-document | TC-UT-0001 | lap_examples | khong_kiem_duoc | [ranh giới] Khớp scenario "Open a specified document" (dòng 11): mở file .docx chỉ định. Kỳ vọng nói "có nội dung nhận diện được" thay cho "là Document object"; không thêm đầu vào mới. Scenario mở tài liệu mặc định không có ca. |
| Aplus2 | atomic_transaction_composer | TC-UT-0001 | lap_examples | khong_kiem_duoc | [ranh giới] Dòng boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0003 | lap_examples | khong_kiem_duoc | [ranh giới] Dòng boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0005 | lap_examples | khong_kiem_duoc | [ranh giới] Dòng empty()/boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0016 | lap_examples | khong_kiem_duoc | Ghép giao dịch với signer như bước "create a transaction with signer" của scenario "Method call with pay txn construction and signing" (dòng 67); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | doc-settings | TC-UT-0008 | lap_examples | ca_bien | Dòng with/without của scenario "Settings.odd_and_even_pages_header_footer getter" (dòng 22); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | hdr-header-footer | TC-UT-0011 | lap_examples | khong_kiem_duoc | Một trong 4 dòng của scenario "_Header.is_linked_to_previous setter" (dòng 21); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | sct-section | TC-UT-0007 | ca_bien | khong_kiem_duoc | [ranh giới] Thêm tài liệu 2 section A, B và kiểm lấy đúng của B; scenario "Section.even_page_footer" (dòng 34) chỉ có "a Section object" và kiểm kiểu đối tượng (phần tử gần giống để phân biệt, mục 4.2). |

## Ca bị loại vì Thuỳ Anh chưa duyệt (0)

Không có.
