# Hiểu phần WS3 trong 5 phút

Trang này để Thuỳ Anh tự giải thích được phần của mình khi họp hoặc khi trình bày M2.

## Bối cảnh

- Nhóm thử xem: cho AI viết test từ yêu cầu, thêm **đặc tả unit test (UT)** do công cụ BA tạo sinh thì test có tốt hơn không. So sánh nhánh A (chỉ có yêu cầu) với nhánh A+ (yêu cầu + đặc tả UT).
- Yêu cầu gốc là một **kịch bản** (feature file). Trong kịch bản có **bảng Examples**: mỗi dòng là một cặp "đầu vào → kết quả đúng".
- Công cụ BA tạo sinh đọc kịch bản đó rồi viết ra danh sách ca UT. Mỗi ca có `input`, `expected`, `steps`.

## Câu hỏi của WS3

> Ca UT do công cụ viết ra có cho thêm thông tin gì mà kịch bản gốc chưa có không?

Nếu ca UT chỉ nhắc lại bảng Examples thì AI viết test cũng không biết thêm gì. Khi đó khó mong A+ tốt hơn A. Nếu ca UT thêm ca biên, ca lỗi, thì A+ có thêm thông tin. Việc 5 sẽ kiểm xem những chỗ có thêm thông tin thì A+ có hơn A không.

## Chị làm gì

1. **Bộ mã hoá** (`codebook.md`): 5 nhãn, kèm quy tắc chọn khi một ca hợp nhiều nhãn. Đọc bảng ở mục "2. Gán nhãn".
2. **Mã hoá**: gán một nhãn cho mỗi ca và ghi vào `ut_codes.csv`. AI đề xuất trước, chị duyệt rồi ký tên ở cột `duyet_boi`.
3. Sau đó: Hiền mã hoá lại 10% số ca, không xem nhãn của chị. So hai bên để đo độ đồng thuận (Cohen's kappa). Bước này chứng minh bộ mã hoá đủ rõ để người khác dùng ra cùng kết quả.

## Cách duyệt (Việc 1)

1. Mở `review_tbl-cell-access.md`. Mỗi hàng đặt ca UT cạnh dòng Examples tương ứng.
2. So cột "Ca UT nói gì" với cột "Dòng Examples". Ví dụ TC-UT-0002 ghi "horizontal span → 1 2 3 4 4 6 7 8 9", dòng 17 ghi "a horizontal span · 1 2 3 4 4 6 7 8 9". Hai cột giống nhau, vậy nhãn `lap_examples` đúng.
3. Nếu muốn chắc hơn, mở `results/Aplus/intake/tbl-cell-access.md` và nhìn đúng số dòng đó.
4. Đúng thì điền `Thuỳ Anh` vào `duyet_boi` của dòng đó trong `ut_codes.csv`. Thấy sai thì sửa `nhan`, đổi `de_xuat_boi` thành `nguoi`, ghi lý do.

## Kết quả Việc 1, nói bằng một câu

> Ở `tbl-cell-access`, cả 24 ca UT đều chỉ nhắc lại 12 dòng Examples, mỗi dòng 2 lần. Không có ca biên hay ca lỗi nào. Điều này khớp với việc A+ không hơn A ở feature này (cả hai cùng 0/3 pass, theo bảng kết quả trong `results/Aplus/README.md`).

## Câu hỏi hay gặp

- **Vì sao mỗi dòng Examples có 2 ca?** Công cụ thiết kế 2 lớp (module và processing step) và viết ca cho từng lớp. Đầu vào và kỳ vọng giống hệt nhau, nên vẫn là lặp.
- **Vì sao không gán `khong_kiem_duoc` dù ca nhắc tới "module" không có trong python-docx?** Vì kỳ vọng (chuỗi số) vẫn kiểm được qua API thật. Đối tượng kiểm vẫn là thứ kịch bản yêu cầu.
- **Vì sao xếp `khong_kiem_duoc` cao nhất?** Ca đã không kiểm được thì việc nó "thêm" gì cũng không giúp gì cho test.
- **AI làm phần nào?** AI viết script ghép ca với Examples, đề xuất nhãn, soạn lời bộ mã hoá. Thuỳ Anh chọn các quy tắc và duyệt từng nhãn.
