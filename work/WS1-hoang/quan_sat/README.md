# Quan sát: lượt trượt python-docx do `context.table`

Người làm: Đỗ Việt Hoàng · Ngày: 02/12/2026 · AI máy chính viết script và soạn theo yêu cầu của Hoàng; chờ Hoàng duyệt.

**Loại bằng chứng:** quan sát sau khi xem kết quả, không có trong giao thức nào. Chỉ đếm, không kiểm định. Trong báo cáo ghi là *gợi ý cho bước sau*, không phải kết quả đã kiểm chứng.

## Hiện tượng

Behave dành riêng `context.table` cho data table của bước đang chạy và đặt lại (thường thành `None`) ở mỗi bước. Test do model sinh hay lưu bảng python-docx vào `context.table` ở bước Given/When, nên bước sau gọi `.style`, `.cell`, `.rows`… trên `None` (hoặc so `column.table is context.table` với một đối tượng khác). Đây là lỗi nối do không biết quy ước của framework: test trượt trên code đúng dù oracle đúng kịch bản.

Phát hiện khi gán nhãn M2 của ý kiến 1 mở rộng (`../y1-mo-rong/nhan_m2/`, Hoàng duyệt 02/12): 31/45 lượt trượt trên code đúng thuộc dạng này, 13 lượt là lỗi gọi SDK khi dựng URL ở algorand-sdk, 1 lượt so hai proxy `Paragraph` bằng `==`; không lượt nào chép lỗi.

## Số đếm trên mọi thí nghiệm (`context_table.py`)

| Thí nghiệm | Lượt python-docx | Trượt | Code gán context.table | trong đó vẫn đạt | Trượt do context.table | % số lượt trượt |
|---|---|---|---|---|---|---|
| E1 (A, B; 2 lượt) | 492 | 51 | 50 | 0 | 46 | 90% |
| A+ (pilot, Aplus2, Aplus2r2) | 54 | 15 | 16 | 1 | 14 | 93% |
| E2, E2ctrl | 40 | 0 | 0 | 0 | 0 | - |
| y-kien-1-2 | 85 | 7 | 7 | 0 | 7 | 100% |
| y1-mo-rong (E2o, E2p) | 414 | 32 | 32 | 1 | 31 | 97% |
| **Tổng** | 1085 | 105 | 105 | 2 | 98 | 93% |

Định nghĩa cột: "Code gán context.table" là code test có phép gán `context.table = …`; "Trượt do context.table" là các lượt đó trượt và bước trượt đầu tiên báo lỗi `NoneType` hoặc sai bảng. 2 lượt gán mà vẫn đạt (bước sau không đọc lại `context.table`), nên phép gán không phải lúc nào cũng gây trượt.

## Gợi ý cho bước sau

- Một luật tĩnh kiểm được bằng máy, ví dụ trong quality gate hay checklist chung: *không gán thuộc tính dành riêng của behave* (`context.table`, `context.text`, `context.feature`, `context.scenario`…). Theo bảng trên, luật này nhắm vào khoảng 93% lượt trượt python-docx.
- **Không** dùng mục "cho test chạy đạt trên code có sẵn" trong các thí nghiệm có cài lỗi (E2, y-kien-1-2, y1-mo-rong): code có sẵn chứa mutant, nên bước đó đẩy agent chép lỗi vào assert.
- Muốn biết checklist có hiệu quả thì phải chạy đợt mới có checklist và so với đợt cũ; bảng trên chỉ cho biết trần lợi ích.
- Phần algorand-sdk (giá trị mặc định qua setter, thứ tự tham số, dựng base URL) phụ thuộc cách dùng SDK, checklist chung khó bao được.

## Chạy lại

`python3 -B work/WS1-hoang/quan_sat/context_table.py` từ gốc repo, chỉ cần Python 3.
