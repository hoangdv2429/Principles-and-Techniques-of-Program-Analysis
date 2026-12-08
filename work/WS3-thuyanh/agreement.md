# Đồng thuận mã hoá ca UT (Việc 3)

Sinh bởi `agreement.py`. Nhãn của Thuỳ Anh trước thống nhất: `ut_codes.csv`, riêng 9 ca đã đổi sau thống nhất lấy nhãn cũ ở cột `nhan_thuy_anh` của `agreement_thong_nhat.csv` (mọi ca trong mẫu đều đã duyệt). Nhãn mã hoá lại: làm tay, độc lập, không xem `ut_codes.csv`. Pilot do Hiền làm; A+ mẫu vừa do anh Hoàng làm thay Hiền (ghi ở `DECISIONS.md`, 02/12).

Giới hạn: nhãn của Thuỳ Anh do AI đề xuất rồi Thuỳ Anh duyệt, nên kappa đo đồng thuận giữa (AI + người duyệt) và người mã hoá tay. Anh Hoàng đã góp ý codebook ngày 23/11, nên phần Aplus2 không hoàn toàn độc lập với người viết codebook.

Cách đọc: kappa gộp ở mức **vừa phải** (phần Aplus2 0,4–0,6 là vừa phải theo Landis–Koch; số gộp chỉ vừa qua ngưỡng 0,6). Loại bằng chứng: mẫu chọn trước bằng `sample.py` (seed 20261118); kappa đo **trước** khi bàn các ca lệch và không tính lại sau khi thống nhất.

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
| Aplus | txt-parfmt-props | TC-UT-0002 | lap_examples | khong_kiem_duoc | Hiền | Luật 4.5 (23/11): scenario Get tab stops (dòng 11–13) không có Examples, Then chỉ đòi 'là TabStops object'; ca kiểm trả về đúng TabStops được cấp, mạnh hơn và bao luôn Then, không thêm đầu vào (sửa lý do 08/12 theo góp ý Hiền). |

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
| Aplus2 | api-open-document | TC-UT-0001 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Luật 4.5 (23/11): scenario Open a specified document (dòng 11) không có Examples, Then chỉ đòi 'là Document object'; ca kiểm đúng tài liệu chỉ định và nội dung, mạnh hơn và bao luôn Then, không thêm đầu vào (sửa lý do 08/12 theo góp ý Hiền). |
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
| Aplus | txt-parfmt-props | TC-UT-0002 | lap_examples | khong_kiem_duoc | Hiền | Luật 4.5 (23/11): scenario Get tab stops (dòng 11–13) không có Examples, Then chỉ đòi 'là TabStops object'; ca kiểm trả về đúng TabStops được cấp, mạnh hơn và bao luôn Then, không thêm đầu vào (sửa lý do 08/12 theo góp ý Hiền). |
| Aplus2 | api-open-document | TC-UT-0001 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Luật 4.5 (23/11): scenario Open a specified document (dòng 11) không có Examples, Then chỉ đòi 'là Document object'; ca kiểm đúng tài liệu chỉ định và nội dung, mạnh hơn và bao luôn Then, không thêm đầu vào (sửa lý do 08/12 theo góp ý Hiền). |
| Aplus2 | atomic_transaction_composer | TC-UT-0001 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Dòng boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0003 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Dòng boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0005 | lap_examples | khong_kiem_duoc | anh Hoàng | [ranh giới] Dòng empty()/boolArgs của scenario "Method call construction and signing" (dòng 11); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0016 | lap_examples | khong_kiem_duoc | anh Hoàng | Ghép giao dịch với signer như bước "create a transaction with signer" của scenario "Method call with pay txn construction and signing" (dòng 67); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | doc-settings | TC-UT-0008 | lap_examples | ca_bien | anh Hoàng | Dòng with/without của scenario "Settings.odd_and_even_pages_header_footer getter" (dòng 22); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | hdr-header-footer | TC-UT-0011 | lap_examples | khong_kiem_duoc | anh Hoàng | Một trong 4 dòng của scenario "_Header.is_linked_to_previous setter" (dòng 21); mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới. |
| Aplus2 | sct-section | TC-UT-0007 | ca_bien | khong_kiem_duoc | anh Hoàng | [ranh giới] Thêm tài liệu 2 section A, B và kiểm lấy đúng của B; scenario "Section.even_page_footer" (dòng 34) chỉ có "a Section object" và kiểm kiểu đối tượng (phần tử gần giống để phân biệt, mục 4.2). |

## Thống nhất các ca lệch (BG-16)

Từ `agreement_thong_nhat.csv`. Kappa ở bảng đầu là số đo **trước** thống nhất và là số dùng trong báo cáo.

| | Số ca lệch | Cohen's kappa (51 ca) |
|---|---|---|
| Trước thống nhất | 9 | 0.632 |
| Sau thống nhất | 0 | 1.000 |

Thuỳ Anh đã đề xuất nhãn chốt cho 9/9 ca (đổi nhãn 0 ca); Hiền xét lại theo BG-16 (`bg16_gui_hien.md`, ý kiến ở `bg16_y_kien_hien.csv`) và đồng ý 9/9 ca. Ca chưa có đồng ý vẫn tính là lệch. Với 8 ca Aplus2, người mã hoá lại là anh Hoàng; theo BAN_GIAO, Hiền là người thống nhất cùng Thuỳ Anh, nên đây là thống nhất giữa hai người, không phải người mã hoá lại đổi nhãn. Kappa sau thống nhất cao do cách tính (hai bên đã bàn với nhau), không phải độ tin cậy độc lập.

| thi_nghiem | feature | test_id | Thuỳ Anh | Mã hoá lại | Nhãn chốt | Lý do của Thuỳ Anh | Chốt bởi | Hiền đồng ý | Ý kiến của Hiền |
|---|---|---|---|---|---|---|---|---|---|
| Aplus | txt-parfmt-props | TC-UT-0002 | lap_examples | khong_kiem_duoc | lap_examples | Luật 4.5 (23/11): scenario Get tab stops (dòng 11–13) không có Examples, Then chỉ đòi 'là TabStops object'; ca kiểm trả về đúng TabStops được cấp, mạnh hơn và bao luôn Then, không thêm đầu vào (sửa lý do 08/12 theo góp ý Hiền). | Thuỳ Anh và Hiền (08/12, BG-16) | co | Đồng ý: kỳ vọng mạnh hơn Then (kiểm đúng đối tượng TabStops được cấp) nên kiểm được, không thêm đầu vào; lý do nên sửa vì scenario Get tab stops không có Examples, giá trị lấy từ vật giả. |
| Aplus2 | api-open-document | TC-UT-0001 | lap_examples | khong_kiem_duoc | lap_examples | [ranh giới] Luật 4.5 (23/11): scenario Open a specified document (dòng 11) không có Examples, Then chỉ đòi 'là Document object'; ca kiểm đúng tài liệu chỉ định và nội dung, mạnh hơn và bao luôn Then, không thêm đầu vào (sửa lý do 08/12 theo góp ý Hiền). | Thuỳ Anh và Hiền (08/12, BG-16) | co | Đồng ý: Then chỉ đòi 'là Document object', ca kiểm mạnh hơn (đúng tài liệu chỉ định và nội dung) nên kiểm được, không thêm đầu vào; lý do nên sửa vì scenario không có Examples. |
| Aplus2 | atomic_transaction_composer | TC-UT-0001 | lap_examples | khong_kiem_duoc | lap_examples | Luật 4.5 (02/12): chữ ký, tham số và giá trị đều có trong dòng boolArgs của Examples, vẫn kiểm được. | Thuỳ Anh và Hiền (08/12, BG-16) | co | Đồng ý: đầu vào trùng dòng boolArgs, ca kiểm một bước con của cùng kịch bản (method call dựng ra) chứ không phải đối tượng khác, nên kiểm được. |
| Aplus2 | atomic_transaction_composer | TC-UT-0003 | lap_examples | khong_kiem_duoc | lap_examples | Luật 4.5 (02/12): như TC-UT-0001, giá trị lấy từ dòng boolArgs của Examples. | Thuỳ Anh và Hiền (08/12, BG-16) | co | Đồng ý: như TC-UT-0001, đầu vào trùng dòng boolArgs, kiểm bước con của cùng kịch bản. |
| Aplus2 | atomic_transaction_composer | TC-UT-0005 | lap_examples | khong_kiem_duoc | lap_examples | Luật 4.5 (02/12): như TC-UT-0001, giá trị lấy từ dòng empty()/boolArgs của Examples. | Thuỳ Anh và Hiền (08/12, BG-16) | co | Đồng ý: đầu vào trùng dòng empty()void, kiểm bước con của cùng kịch bản, kỳ vọng cụ thể nên kiểm được. |
| Aplus2 | atomic_transaction_composer | TC-UT-0016 | lap_examples | khong_kiem_duoc | lap_examples | Luật 4.5 (02/12): "cặp trả về chứa T và S" nói lại bước create a transaction with signer của kịch bản, vẫn kiểm được. | Thuỳ Anh và Hiền (08/12, BG-16) | co | Đồng ý: nói lại bước create a transaction with signer, kỳ vọng cặp chứa T và S kiểm được bằng assertSame, không thêm đầu vào. |
| Aplus2 | doc-settings | TC-UT-0008 | lap_examples | ca_bien | lap_examples | Luật 4.2: trạng thái có thiết lập nhưng tắt đã có trong kịch bản (scenario setter, dòng with / False), nên không phải ca biên. | Thuỳ Anh và Hiền (08/12, BG-16) | co | Đồng ý: trạng thái có thiết lập nhưng tắt đã có ở Examples của scenario setter (dòng with / False), nên không phải ca biên. |
| Aplus2 | hdr-header-footer | TC-UT-0011 | lap_examples | khong_kiem_duoc | lap_examples | Luật 4.5 (02/12): "nhánh tắt trả về trạng thái tắt" nói lại một dòng Examples của scenario setter, vẫn kiểm được. | Thuỳ Anh và Hiền (08/12, BG-16) | co | Đồng ý: trùng dòng with a / False của scenario setter; 'có header trước' không làm hành vi khác đi nên không phải trạng thái mới. |
| Aplus2 | sct-section | TC-UT-0007 | ca_bien | khong_kiem_duoc | ca_bien | Luật 4.5 (23/11): ca kiểm lấy đúng footer của section B, mạnh hơn và bao luôn điều kịch bản cần (là _Footer), nên không tính lệch; tài liệu 2 section là trạng thái mới (4.2). | Thuỳ Anh và Hiền (08/12, BG-16) | co | Đồng ý ca_bien: tài liệu hai section với header/footer phân biệt là trạng thái mới, kỳ vọng kiểm được đúng footer của section B. |
