# Gói kết quả bộ kiểm chứng: đọc trước

Cảm ơn anh/chị đã dành thời gian. Gói này lấy từ một lượt chạy trên **hai repo mã nguồn mở** (python-docx, algorand-sdk), không dùng dữ liệu hay mã của bộ phận. Đọc hết mất khoảng 30–45 phút.

## Lượt chạy so sánh gì

Với mỗi kịch bản Gherkin, công cụ BA tạo sinh viết **đặc tả UT** (chỉ từ file feature, không xem mã). Sau đó một agent viết test theo đặc tả đó, ở hai nhánh:

- **Sinh một lần:** agent viết test, dừng.
- **Qua cổng:** agent viết test, rồi test đi qua **cổng 2** và **cổng 4**. Cổng nào báo lỗi thì agent được sửa **một lần** cho cổng đó.

Hai nhánh dùng cùng kịch bản, cùng đặc tả UT, cùng model.

## Cổng 2: test có chạy đúng trên mã đúng không

- Kiểm tĩnh (heuristic, có thể báo nhầm hoặc bỏ sót): tìm vài lỗi viết test hay gặp.
- Chạy test trên **mã đúng** trong sandbox, đủ kịch bản và mọi dòng Examples. Test trượt trên mã đúng nghĩa là test có vấn đề: fixture, API, cách gọi, hoặc chính giá trị mong đợi (oracle) mà test kiểm.
- Báo lỗi thì agent nhận log lỗi và sửa test; không được đổi kịch bản hay giá trị mong đợi.

## Cổng 4: test có bắt được lỗi không

- Tạo các bản **mã cài lỗi** (mutant): mỗi bản sửa một chỗ nhỏ trong mã, ví dụ trả về `None` thay cho giá trị thật.
- Mỗi kịch bản có **10 mutant đã khoá trước** khi sinh test. Test tốt phải trượt trên mutant (gọi là *diệt*). Mutant mà test vẫn chạy qua là *sống*, và cổng 4 **cảnh báo**. Cảnh báo này là theo benchmark: chưa xác định mutant sống có làm sai hợp đồng của kịch bản hay không.
- Khi có cảnh báo, agent nhận danh sách mutant sống (vị trí và diff) và sửa test **một lần**. Sau đó chạy lại cùng 10 mutant đó.

## Chỉ số chính: KC_ngoài

Cổng 4 cho phiên sửa thấy 10 mutant, nên đo trên chính 10 mutant đó thì không công bằng. Vì vậy chỉ số chính chỉ tính trên **các mutant ngoài mẫu feedback**: phiên sửa không nhận diff hay kết quả của các mutant này (không có nghĩa là model chưa từng thấy đoạn mã đó):

> **KC_ngoài đạt** khi test chạy qua trên mã đúng **và** diệt mọi mutant ngoài 10 mutant của cổng 4.

So sánh tỷ lệ đạt KC_ngoài giữa hai nhánh trên 38 cặp kịch bản. Số ở `02_so_lieu.md`.

## Các ca trong gói

Ca được chọn theo **quy tắc ghi trước khi có kết quả**: xếp 38 cặp vào 4 nhóm, mỗi nhóm lấy một ca bằng hàm băm, không chọn tay. Mỗi nhóm có cả số ca để anh/chị biết ca minh hoạ đại diện cho bao nhiêu ca.

| Nhóm | Ý nghĩa | Trong gói |
|---|---|---|
| N1 | qua cổng đạt KC_ngoài, sinh một lần không đạt: **cổng giúp** | `ca_N1.md` |
| N2 | sinh một lần đạt, qua cổng không đạt: **cổng không giúp hoặc làm hại** | nhóm rỗng trong lượt này |
| N3 | cả hai không đạt, cổng 4 vẫn còn cảnh báo: **cổng báo đúng nhưng sửa chưa được** (đúng theo benchmark: mutant vẫn sống; chưa xác định có vi phạm hợp đồng kịch bản) | `ca_N3.md` |
| N4 | cảnh báo giả của cổng 4 theo hợp đồng kịch bản: **cái giá của cổng 4** | chưa xác định được: chưa có nhãn cảnh báo giả được duyệt |

Số ca từng nhóm ở `chon_ca.md`. Mỗi ca có: kịch bản, đặc tả UT, báo cáo cổng 2 và cổng 4, test của hai nhánh.

## Đọc cả hai mặt

`02_so_lieu.md` mở đầu bằng phần cải thiện, giới hạn và chi phí, chép nguyên từ kết quả của nhóm; sau đó mới là các bảng chi tiết. Tóm tắt các giới hạn chính:

- Đây là benchmark công khai, hai repo, một model; không phải triển khai trong bộ phận.
- Hiệu đo được là của **cả quy trình** (cổng + một lượt sửa + thông tin mutant), không tách riêng từng cổng.
- Chưa có nhãn hợp đồng, nên chưa nói được cảnh báo của cổng 4 có đúng theo nghiệp vụ không.
- Nhánh qua cổng tốn thêm token và thời gian máy (số ở `02_so_lieu.md`).

Sau khi đọc, nhờ anh/chị điền phiếu đánh giá (gửi kèm).
