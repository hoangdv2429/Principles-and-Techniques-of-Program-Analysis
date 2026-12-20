# Research Blueprint · Đề tài 1TT, nhóm M3

- **Đề tài:** kiểm chứng test do agent sinh từ kịch bản yêu cầu và đặc tả kiểm thử đơn vị (UT).
- **Người soạn:** Nguyễn Thị Thu Hiền (WS2) · Ngày: 20/12/2026.
- **Phạm vi:** đề xuất cho giai đoạn sau môn học; chưa thí nghiệm nào ở mục 3 và 5 được chạy.

## 1. Kết quả nghiên cứu và sản phẩm có thể kế thừa

- **Khâu hỏng:** 72/73 lượt trượt hỏng ở khâu nối với API hoặc framework (*mô tả*; báo cáo mục 5.1).
- **Chạy đạt chưa đủ:** chỉ 54–58% test chạy đạt diệt hết mutant mà test của nhà phát triển diệt được (*mô tả*; mục 5.3).
- **Bộ kiểm chứng:** trên 38 cặp chưa dùng, số test bắt hết lỗi ngoài mẫu tăng từ 15 lên 24 (p = 0,0156, *theo giao thức*), token tăng khoảng 63% (mục 6.2).
- **Công cụ V1.0:** kiểm cổng 2 và cổng 4 cho Python và Behave, có 52 test và ba kịch bản mẫu ([`Code/`](../Code/), [`USAGE.md`](../USAGE.md)).
- **Dữ liệu:** test đã sinh, kết quả chấm mutation, 415 ca UT đã gán nhãn, giao thức và script tính lại mọi bảng ([`REPRODUCE.md`](../REPRODUCE.md), [`Experiments/`](../Experiments/)).
- **Quan hệ với bộ phận:** quy trình AS-IS, TO-BE, phiếu đánh giá, biên bản ký 18/12/2026 ([`Industrial_Evaluation/`](../Industrial_Evaluation/), [`Confirmation/`](../Confirmation/)).

## 2. Hạn chế khoa học và kỹ thuật còn tồn tại

**Khoa học**

- Kết quả chỉ từ một model (`gpt-6.1-sol`) và hai dự án mã nguồn mở; chưa có dữ liệu module thật của bộ phận.
- Lượt xác nhận gộp cả quy trình (cổng 2, cổng 4, phản hồi, sửa); chưa tách từng cổng, thiếu nhánh “không đặc tả UT nhưng có cổng” và đối chứng cùng ngân sách token (token gates cao hơn khoảng 63%).
- Cổng 2 chạy test trong sandbox và trả lỗi về cho agent nên cũng lộ hành vi code (gần nhánh B), không chỉ kiểm tĩnh.
- Cảnh báo cổng 4 và UTQ-01 chưa có đủ nhãn trên dữ liệu mới; UTQ-01 mới đo trên dữ liệu đã thấy nhãn (50 ca ngoài mẫu ngày 17/12 không có ca không kiểm được).
- Đánh giá tại bộ phận mới một buổi, hai người, nhiều số là ước lượng; người đánh giá cũng phát triển công cụ và hiểu biết nội bộ [H] do trưởng nhóm cung cấp, nên không phải xác nhận độc lập.
- Tổng quan tài liệu mới dựa trên arXiv và Crossref; mã hoá UT có κ = 0,63 (vừa), codebook chỉnh sau khi xem ca lệch.

**Kỹ thuật**

- Công cụ V1.0 mới chạy thật với Python/Behave; Java/Cucumber mới kiểm tĩnh; người dùng tự cung cấp danh sách mutant.
- Cổng 1, cổng 3 vẫn cần người đọc; mã cổng 1 trong công cụ bộ phận mới ở mức gợi ý, chưa gộp nhánh chính.
- Chưa có một lệnh cho cả chuỗi cổng, cấu hình ngưỡng cảnh báo/chặn, xử lý ngoại lệ hay người ngoài nhóm chạy thử.
- Chưa có mốc hiện trạng định lượng tại bộ phận (thời gian viết UT, tỷ lệ ca bị sửa, lỗi lọt).

## 3. Câu hỏi nghiên cứu và đóng góp mới dự kiến

| Câu hỏi | Đóng góp dự kiến | Ưu tiên |
|---|---|---|
| **NQ1.** Lợi ích đến từ cổng 2, cổng 4, đặc tả UT hay chỉ từ việc được sinh thêm? | Ước lượng riêng cho từng cổng; tách đóng góp của đặc tả UT | Cao |
| **NQ2.** Các kết quả chính có giữ khi đổi model và thêm dự án không? | Bằng chứng về độ tổng quát | Cao |
| **NQ3.** Cảnh báo của cổng 4 đúng bao nhiêu theo hợp đồng nghiệp vụ? | Bộ cảnh báo có nhãn | Vừa |
| **NQ4.** Luật UTQ-01 bắt được bao nhiêu ca UT không kiểm được trên feature mới? | Căn cứ để giữ cổng 1 ở mức gợi ý hay chuyển sang chặn | Vừa |
| **NQ5.** Trên một module thật, bộ kiểm chứng có giảm thời gian review không? | Nghiên cứu trường hợp tại doanh nghiệp | Cao, chờ thoả thuận dữ liệu |

## 4. Phương án hoàn thiện công cụ và mở rộng triển khai tại doanh nghiệp

**Hoàn thiện công cụ:** (1) adapter Java với Cucumber chạy thật; (2) nối với một công cụ sinh mutant có sẵn; (3) lưu test theo phiên bản để cổng 3 phát hiện assertion bị sửa theo code; (4) dùng lại fixture và test đã đạt để bớt token; (5) đóng gói một lệnh cho cả chuỗi cổng, có cấu hình (luật tĩnh theo framework, số mutant k, ngưỡng cảnh báo), báo cáo Markdown cho người review và hướng dẫn cho bộ phận.

**Mở rộng triển khai theo bốn bước, bước sau chỉ bắt đầu khi bước trước đạt:**

1. Chủ công cụ của bộ phận duyệt và gộp thay đổi về cổng 1, thống nhất vị trí của cổng 2–4; đề xuất ngưỡng cảnh báo/chặn mặc định và cách xử lý ngoại lệ để bộ phận chốt.
2. Thu mốc hiện trạng định lượng tại bộ phận (nếu được phép): thời gian viết đặc tả/UT, tỷ lệ ca UT bị sửa khi review, lỗi lọt qua UT.
3. Có thoả thuận về dữ liệu thì chạy ở chế độ cảnh báo trên một module chọn trước, trong môi trường cô lập của bộ phận; đo thời gian review và tỷ lệ cảnh báo đúng.
4. Chỉ xét chế độ chặn khi đã đo được tỷ lệ cảnh báo sai, và chỉ cho thay đổi đụng tới đặc tả hoặc nguồn chuẩn.

## 5. Thực nghiệm, phương pháp đối chứng và dữ liệu cần bổ sung

| Câu hỏi | Nhánh so sánh hoặc cách làm | Dữ liệu | Số đo chính |
|---|---|---|---|
| NQ1 | Không cổng; chỉ cổng 2; chỉ cổng 4; cả hai; không đặc tả UT + cổng; sinh *k* lần cùng ngân sách token | Instance chưa dùng | Tỷ lệ bắt hết lỗi ngoài mẫu; token và thời gian |
| NQ2 | Lặp lại các nhánh chính với model thứ hai | Hai dự án hiện có, thêm ít nhất một dự án | Hiệu giữa hai nhánh theo từng model |
| NQ3 | Hai người gán nhãn độc lập | Cảnh báo cổng 4 đã lưu | Tỷ lệ cảnh báo sai |
| NQ4 | Gán nhãn trước khi chạy luật | Feature mới, chọn trước, có ca kiểm lệch đối tượng | Tỷ lệ bắt được, báo nhầm |
| NQ5 | Review trước/sau khi có báo cáo cổng, đối chiếu mốc hiện trạng | Một module của bộ phận, có thoả thuận dữ liệu | Thời gian review, cảnh báo đúng, tỷ lệ ca UT bị sửa |

Nguyên tắc giữ như hiện tại: commit giao thức trước khi sinh, một số đo chính cho mỗi câu hỏi, phân tích theo cụm feature, báo cá kết quả không như mong đợi.

## 6. Hội nghị hoặc tạp chí dự kiến và lý do lựa chọn

Nhóm chưa gửi bài ở đâu, và chỉ gửi sau khi giảng viên thống nhất nội dung, tác giả, dữ liệu và phương án công bố. Các mốc tra ngày 20/12/2026.

| Nơi dự kiến | Mốc chính | Vì sao chọn |
|---|---|---|
| [**EASE 2027, Industry Papers**](https://conf.researchr.org/track/ease-2027/ease-2027-industry-papers) (lựa chọn chính) | Tóm tắt 22/02, bài 01/03/2027; họp 15–18/06 tại Hà Nội | Nhận bài kinh nghiệm từ doanh nghiệp, 8 trang cộng 2 trang tài liệu. Họp tại Hà Nội nên nhóm và bộ phận dự được |
| [**EASE 2027, Reproducibility and Negative Results**](https://conf.researchr.org/dates/ease-2027) (dự phòng) | Cùng hai mốc trên | Hợp với phần mở rộng Req2Test-Bench và kết quả đặc tả UT chưa cho thấy cải thiện |
| [**ASE 2027, Research Papers**](https://conf.researchr.org/dates/ase-2027) (mức cao) | Tóm tắt 04/03, bài 10/03/2027 | Đúng chủ đề tự động hoá kiểm thử. Chỉ xét khi đã có kết quả NQ1, NQ2 |
| [**Journal of Systems and Software**, mục In Practice](https://shop.elsevier.com/journals/journal-of-systems-and-software/0164-1212) (bản mở rộng) | Chưa tìm thấy hạn cố định | Nhận báo cáo áp dụng trong doanh nghiệp. Cần có kết quả NQ5 trước |

EASE thu phí xuất bản mở của ACM, nên cần thống nhất kinh phí trước khi nộp.

## 7. Thành viên đăng ký tiếp tục, nhiệm vụ và tiến độ thực hiện

Cột "Tiếp tục" ghi theo trả lời của từng người. Nhiệm vụ và tiến độ là **đề xuất, chờ từng người xác nhận**.

| Thành viên | Tiếp tục | Nhiệm vụ đề xuất |
|---|---|---|
| Đỗ Việt Hoàng | Có; đây là hướng làm của bộ phận nơi Hoàng công tác; chưa chọn hướng cụ thể | Điều phối, làm việc với bộ phận, NQ5, chấm mutation |
| Lê Hoàng Duy | Có, chưa chọn hướng | Giao thức và thống kê cho NQ1, NQ2 |
| Đinh Thuỳ Anh | Có, chưa chọn hướng | NQ3, NQ4: tiêu chí gán nhãn, đo đồng thuận |
| Đoàn Chính Hào | Có, chưa chọn hướng | NQ5: khảo sát và phiếu đánh giá tại bộ phận |
| Nguyễn Thị Thu Hiền, Ngô Văn Tấn Lưu, Trần Tuấn Việt | Không | Bàn giao phần đang giữ |

| Thời gian | Việc và kết quả cần có |
|---|---|
| 28/12/2026 – 10/01/2027 | Thống nhất với giảng viên về nơi gửi bài và tác giả; nhận bàn giao công cụ |
| 11/01 – 31/01/2027 | Commit giao thức rồi chạy NQ1; NQ4 trên feature mới |
| 01/02 – 01/03/2027 | Viết bài cho EASE: tóm tắt 22/02, bài 01/03; NQ2 nếu còn hạn mức |
| 03 – 09/2027 | NQ3; NQ5 khi có thoả thuận dữ liệu; bản mở rộng cho tạp chí |

**Rủi ro lớn nhất:** người viết công cụ không tiếp tục, nên bàn giao phải xong trước khi chạy NQ1. Nếu tới tháng 3 chưa có thoả thuận dữ liệu thì bài đầu chỉ báo cáo kết quả trên benchmark công khai.
