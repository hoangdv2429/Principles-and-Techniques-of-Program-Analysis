WS3 – Codebook phân loại chất lượng Unit Test
1. Mục đích
Tài liệu này quy định cách gán nhãn cho từng test case Unit Test (UT) do MasterBA tạo sinh. Mục tiêu là xác định ca kiểm thử có bổ sung phạm vi kiểm thử so với kịch bản gốc hay không, đồng thời phát hiện ca lỗi, mâu thuẫn hoặc không thể kiểm chứng.
2. Đơn vị phân tích và nguồn đối chiếu
- Đơn vị phân tích: một test case có test_id riêng trong tài liệu UT.
- Feature pilot: tbl-cell-access.
- Tài liệu UT: DOC-TEST_UT-0001.v1.json.
- Kịch bản gốc: results/Aplus/intake/tbl-cell-access.md.
- Đặc tả thiết kế chi tiết dùng để truy vết: DOC-DETAIL_DESIGN-0001.v1.json.
- Phạm vi pilot hiện tại: 24 test case, TC-UT-0001 đến TC-UT-0024.
Khi đối chiếu, so sánh ít nhất đầu vào/điều kiện, hành vi được kiểm tra và kết quả mong đợi. Không chỉ dựa vào câu chữ; hai ca được diễn đạt khác nhau nhưng kiểm tra cùng một tổ hợp hành vi và kết quả vẫn được xem là trùng lặp.

3.1. Định nghĩa nhãn lap_examples
Định nghĩa: Ca UT chỉ kiểm tra lại một trường hợp đã được nêu rõ trong phần Examples của kịch bản gốc; không thêm đầu vào, điều kiện, hành vi hoặc kết quả mới có ý nghĩa kiểm thử.

Ví dụ trong pilot: TC-UT-0001 kiểm tra bảng 3×3 chỉ có ô thông thường và kỳ vọng chuỗi 1 2 3 4 5 6 7 8 9. Tổ hợp này đã có trong Examples “Reported row cell contents” của kịch bản gốc.

Lưu ý: Việc đổi cách diễn đạt từ “row cells text” sang “Row cell sequence access processing”, hoặc tạo thêm một ca từ processing step nhưng vẫn giữ nguyên trường hợp đầu vào/kết quả của Examples, không tự động tạo ra độ bao phủ mới.

3.2. Định nghĩa ca_bien
Định nghĩa: Ca UT kiểm tra một giá trị hoặc tình huống ở ranh giới của miền đầu vào/hành vi, hoặc một cấu hình đặc biệt có ý nghĩa biên, mà kịch bản gốc chưa nêu trong Examples.

Ví dụ minh họa: Kiểm tra chỉ số hàng bằng 0, chỉ số ở vị trí cuối cùng hợp lệ, hoặc bảng có kích thước nhỏ nhất được hỗ trợ, nếu các trường hợp này chưa có trong Examples và đặc tả đủ rõ để xác định kết quả.

Không gán nhãn này cho một cấu hình span đã được liệt kê sẵn trong Examples.

3.3. Định nghĩa ca_loi
Định nghĩa: Ca UT tập trung kiểm tra đầu vào không hợp lệ, điều kiện lỗi, ngoại lệ hoặc cách xử lý thất bại mà kịch bản gốc chưa nêu cụ thể.

Ví dụ minh họa: Truy cập bảng bằng chỉ số âm hoặc chỉ số vượt ngoài phạm vi, nếu ca kiểm thử xác định rõ đầu vào và kết quả lỗi/ngoại lệ cần quan sát.

Lưu ý: Nếu ca mô tả đầu vào lỗi nhưng không có kết quả mong đợi hoặc không có tiêu chí quan sát được, cân nhắc khong_kiem_duoc theo quy tắc ưu tiên.

3.4. Định nghĩa mau_thuan
Định nghĩa: Ca UT có đầu vào/điều kiện và kết quả mong đợi mâu thuẫn trực tiếp với kịch bản gốc hoặc đặc tả được chọn làm nguồn chuẩn.

Ví dụ minh họa: Với bảng 3×3 chỉ có ô thông thường, ca UT kỳ vọng truy cập theo hàng trả về chuỗi theo thứ tự cột, trong khi kịch bản gốc quy định thứ tự hàng.

Lưu ý: Chỉ dùng nhãn này khi có căn cứ đối chiếu cụ thể; không dùng chỉ vì ca kiểm thử khác Examples.
khong_kiem_duoc
Định nghĩa: Ca UT không có đủ thông tin để thực thi hoặc xác định pass/fail một cách khách quan; ví dụ thiếu đầu vào cụ thể, thiếu kết quả mong đợi, kết quả mong đợi mơ hồ hoặc không có tiêu chí quan sát được.

Ví dụ minh họa: Ca yêu cầu “xử lý bảng không hợp lệ đúng cách” nhưng không chỉ rõ bảng đầu vào, lỗi cần phát sinh hoặc kết quả cần kiểm tra.

Lưu ý: Một ca có expected cụ thể và có thể so sánh trực tiếp, như các ca pilot hiện tại, không thuộc nhãn này chỉ vì chưa có mã nguồn thực thi trong tài liệu.

4. Quy tắc ra quyết định và thứ tự ưu tiên
Áp dụng lần lượt các câu hỏi sau cho từng ca:
1. Có mâu thuẫn trực tiếp với nguồn chuẩn không? Nếu có, gán mau_thuan.
2. Có thể xác định khách quan đầu vào, thao tác và kết quả pass/fail không? Nếu không, gán khong_kiem_duoc.
3. Ca có chủ đích kiểm tra đầu vào không hợp lệ hoặc nhánh lỗi không? Nếu có, gán ca_loi.
4. Ca có kiểm tra một giá trị/cấu hình biên mới chưa có trong Examples không? Nếu có, gán ca_bien.
5. Ca có trùng về bản chất với một trường hợp trong Examples không? Nếu có, gán lap_examples.
6. Nếu không đáp ứng các tiêu chí trên, không tự ý ép nhãn. Ghi rõ trường hợp cần thảo luận trong ly_do và xin thống nhất quy tắc trước khi mã hóa tiếp.
Thứ tự ưu tiên khi một ca có vẻ phù hợp nhiều nhãn: mau_thuan → khong_kiem_duoc → ca_loi → ca_bien → lap_examples. Ghi nhận các đặc điểm phụ trong ly_do, nhưng mỗi dòng CSV chỉ có một nhãn chính.

5. Quy tắc ghi CSV
- thi_nghiem: mã/thư mục thí nghiệm chứa tài liệu được đánh giá (pilot này là Aplus).
- feature: tên feature (tbl-cell-access).
- test_id: mã test case giữ nguyên từ JSON.
- nhan: một trong năm nhãn quy định ở Mục 3.
- ly_do: nêu căn cứ đối chiếu cụ thể, gồm đầu vào/hành vi/kết quả và trường hợp nguồn tương ứng.
- de_xuat_boi: người/công cụ đề xuất nhãn ban đầu.
- duyet_boi: người rà soát xác nhận nhãn cuối cùng. Để trống cho đến khi người đánh giá thực sự duyệt.
  
6. Ghi chú về pilot tbl-cell-access
Kịch bản gốc có ba Scenario Outline và ba bảng Examples: truy cập chuỗi ô theo hàng (4 trường hợp), theo cột (4 trường hợp), và truy cập ô theo chỉ số hàng/cột (4 trường hợp). Tổng cộng 12 tổ hợp đầu vào/kết quả được nêu trong Examples.

24 ca UT trong tài liệu sinh tạo ánh xạ vào đúng 12 tổ hợp đó: mỗi nhóm thao tác có bốn trường hợp từ module và bốn trường hợp tương ứng từ processing step. Vì vậy, theo codebook này, cả 24 ca pilot được đề xuất nhãn lap_examples; việc tách thành module/processing step không làm xuất hiện tổ hợp kiểm thử mới.

Đây là nhãn đề xuất ban đầu, cần Thuỳ Anh kiểm tra và điền tên mình/của người duyệt vào cột duyet_boi sau khi xác nhận.
