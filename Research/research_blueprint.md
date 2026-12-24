# Research Blueprint · Đề tài 1TT, nhóm M3

- **Đề tài:** kiểm chứng test do agent sinh từ kịch bản yêu cầu và đặc tả kiểm thử đơn vị (UT).
- **Người soạn:** Nguyễn Thị Thu Hiền (WS2), bản đầu 19/12/2026 và chỉnh theo góp ý 20–21/12/2026. Đỗ Việt Hoàng (WS1) sắp lại theo bảy nội dung của giảng viên, 20/12/2026 (máy chính).
- **Phạm vi:** đề xuất cho giai đoạn sau môn học; chưa thí nghiệm nào ở mục 3 và 5 được chạy.

## 1. Kết quả nghiên cứu và sản phẩm có thể kế thừa

- **Khâu hỏng:** 72/73 lượt trượt ở khâu nối API/framework (*mô tả*; báo cáo mục 5.1).
- **Chạy đạt chưa đủ:** ở E1, chỉ 54–58% test chạy đạt diệt hết mutant mà test nhà phát triển diệt được (*mô tả*; mục 5.3).
- **Bộ kiểm chứng:** trên 38 cặp chưa dùng, test bắt hết lỗi ngoài mẫu tăng 15 → 24 (p = 0,0156, *theo giao thức*), token tăng khoảng 63% (mục 6.2).
- **Công cụ V1.0:** kiểm cổng 2 và 4 cho Python/Behave, 58 test, ba kịch bản mẫu ([`Code/`](../Code/), [`USAGE.md`](../USAGE.md)).
- **Dữ liệu:** test đã sinh, kết quả chấm mutation, 415 ca UT gán nhãn, giao thức và script tái lập mọi bảng ([`REPRODUCE.md`](../REPRODUCE.md), [`Experiments/`](../Experiments/)).
- **Quan hệ với bộ phận:** quy trình AS-IS, TO-BE, phiếu đánh giá, biên bản ký 18/12/2026 ([`Industrial_Evaluation/`](../Industrial_Evaluation/), [`Confirmation/`](../Confirmation/)).

## 2. Hạn chế khoa học và kỹ thuật còn tồn tại

**Khoa học**

- Một model (`gpt-6.1-sol`), hai dự án mã nguồn mở; chưa có dữ liệu từ dự án của công ty.
- Lượt xác nhận gộp cả quy trình (cổng 2–4, phản hồi, sửa), gồm sandbox trả lỗi (cũng lộ hành vi code); chưa tách từng cổng, thiếu nhánh “không UT nhưng có cổng” và đối chứng cùng ngân sách token (nhánh qua cổng tốn token hơn khoảng 63%).
- Cảnh báo cổng 4 và UTQ-01 chưa đủ nhãn trên dữ liệu mới. UTQ-01 được chọn sau khi xem nhãn; 50 ca ngoài mẫu (17/12) không có ca không kiểm được; đo lại 109 ca sinh lại bắt 108/109, nhưng chỉ trên hai feature đã dùng khi chọn luật (mục 6.1.8).
- Phỏng vấn một buổi, hai người; phiếu đánh giá chỉ một người trả lời, và người này cũng phát triển công cụ; hiểu biết nội bộ do trưởng nhóm cung cấp, nên không phải xác nhận độc lập.
- Tổng quan chỉ arXiv/Crossref; mã hoá UT có κ = 0,63 (vừa), và người mã hoá lại đã góp ý codebook nên phần mẫu vừa không hoàn toàn độc lập.

**Kỹ thuật**

- V1.0 chạy thật với Python/Behave; Java/Cucumber mới kiểm tĩnh; người dùng tự cung cấp mutant.
- Cổng 1, cổng 3 vẫn cần người đọc; mã cổng 1 đã vào nhánh chính của công cụ ở bộ phận (24/12) nhưng mới ở mức gợi ý.
- Chưa có một lệnh cho cả chuỗi cổng, cấu hình ngưỡng, xử lý ngoại lệ, người ngoài nhóm chạy thử hay mốc hiện trạng định lượng tại bộ phận.

## 3. Câu hỏi nghiên cứu và đóng góp mới dự kiến

| Câu hỏi | Đóng góp dự kiến | Ưu tiên |
|---|---|---|
| **NQ1.** Lợi ích đến từ cổng 2, cổng 4, đặc tả UT hay chỉ việc sinh thêm? | Ước lượng riêng từng cổng; tách đóng góp đặc tả UT | Cao |
| **NQ2.** Kết quả chính có giữ khi đổi model, thêm dự án? | Bằng chứng độ tổng quát | Cao |
| **NQ3.** Cảnh báo cổng 4 đúng bao nhiêu theo hợp đồng nghiệp vụ? | Bộ cảnh báo có nhãn | Vừa |
| **NQ4.** UTQ-01 bắt được bao nhiêu ca UT không kiểm được trên feature mới? | Căn cứ giữ cổng 1 gợi ý hay chuyển chặn | Vừa |
| **NQ5.** Trên module của công ty, bộ kiểm chứng có giảm thời gian review? | Nghiên cứu trường hợp doanh nghiệp | Cao, chờ thoả thuận dữ liệu |

## 4. Phương án hoàn thiện công cụ và mở rộng triển khai tại doanh nghiệp

**Hoàn thiện công cụ:** (1) adapter Java/Cucumber chạy thật; (2) nối công cụ sinh mutant; (3) lưu test theo phiên bản để cổng 3 phát hiện assertion sửa theo code; (4) dùng lại fixture/test đã đạt để bớt token; (5) một lệnh cả chuỗi cổng, cấu hình (luật tĩnh, số mutant k, ngưỡng cảnh báo), báo cáo Markdown và hướng dẫn bộ phận.

**Triển khai bốn bước, bước sau chỉ bắt đầu khi bước trước đạt:**

1. Chủ công cụ bộ phận duyệt, gộp cổng 1, thống nhất vị trí cổng 2–4; chốt ngưỡng cảnh báo/chặn, xử lý ngoại lệ.
2. Thu mốc hiện trạng tại bộ phận (nếu được phép): thời gian viết đặc tả/UT, tỷ lệ ca UT bị sửa, lỗi lọt.
3. Có thoả thuận dữ liệu thì chạy cảnh báo trên một module chọn trước, môi trường cô lập của bộ phận; đo thời gian review, cảnh báo đúng.
4. Chỉ xét chế độ chặn khi đo được tỷ lệ cảnh báo sai; thay đổi chỉ đụng tới đặc tả/nguồn chuẩn.

## 5. Thực nghiệm, phương pháp đối chứng và dữ liệu cần bổ sung

| Câu hỏi | Nhánh so sánh hoặc cách làm | Dữ liệu | Số đo chính |
|---|---|---|---|
| NQ1 | Không cổng; chỉ cổng 2; chỉ cổng 4; cả hai; không UT + cổng; sinh *k* lần cùng ngân sách token | Instance mới | Bắt hết lỗi ngoài mẫu; token, thời gian |
| NQ2 | Lặp nhánh chính với model thứ hai | Hai dự án hiện có + ít nhất một dự án | Hiệu hai nhánh theo từng model |
| NQ3 | Hai người gán nhãn độc lập | Cảnh báo cổng 4 đã lưu | Tỷ lệ cảnh báo sai |
| NQ4 | Gán nhãn trước khi chạy luật | Feature mới chọn trước, có ca lệch đối tượng | Tỷ lệ bắt được, báo nhầm |
| NQ5 | Review trước/sau khi có báo cáo cổng, so mốc hiện trạng | Một module bộ phận, có thoả thuận dữ liệu | Thời gian review, cảnh báo đúng, tỷ lệ ca UT sửa |

Nguyên tắc: commit giao thức trước khi sinh, một số đo chính mỗi câu hỏi, phân tích theo cụm feature, báo cả kết quả không như mong đợi.

## 6. Hội nghị hoặc tạp chí dự kiến và lý do lựa chọn

Nhóm chưa gửi bài; chỉ gửi sau khi giảng viên thống nhất nội dung, tác giả, dữ liệu và phương án công bố. Mốc tra 20/12/2026.

| Nơi dự kiến | Mốc chính | Vì sao chọn |
|---|---|---|
| [**EASE 2027, Industry Papers**](https://conf.researchr.org/track/ease-2027/ease-2027-industry-papers) (lựa chọn chính) | Tóm tắt 22/02, bài 01/03/2027; họp 15–18/06 tại Hà Nội | Nhận bài kinh nghiệm doanh nghiệp (8+2 trang); họp Hà Nội nên nhóm/bộ phận dự được |
| [**EASE 2027, Reproducibility and Negative Results**](https://conf.researchr.org/dates/ease-2027) (dự phòng) | Cùng hai mốc trên | Hợp phần mở rộng Req2Test-Bench và kết quả đặc tả UT chưa cho thấy cải thiện |
| [**ASE 2027, Research Papers**](https://conf.researchr.org/dates/ase-2027) (mức cao) | Tóm tắt 04/03, bài 10/03/2027 | Đúng chủ đề tự động hoá kiểm thử; chỉ xét khi có NQ1, NQ2 |
| [**Journal of Systems and Software**, mục In Practice](https://shop.elsevier.com/journals/journal-of-systems-and-software/0164-1212) (bản mở rộng) | Chưa tìm thấy hạn cố định | Nhận báo cáo doanh nghiệp; cần NQ5 trước |

## 7. Thành viên đăng ký tiếp tục, nhiệm vụ và tiến độ thực hiện

Cột "Tiếp tục" theo trả lời từng người; nhiệm vụ, tiến độ là **đề xuất chờ xác nhận**.

| Thành viên | Tiếp tục | Nhiệm vụ đề xuất |
|---|---|---|
| Đỗ Việt Hoàng | Có; hướng làm của bộ phận nơi Hoàng công tác; chưa chọn hướng cụ thể | Điều phối, bộ phận, NQ5, chấm mutation |
| Lê Hoàng Duy | Có, chưa chọn hướng | Giao thức, thống kê NQ1–NQ2 |
| Đinh Thuỳ Anh | Có, chưa chọn hướng | NQ3, NQ4: nhãn, đồng thuận |
| Đoàn Chính Hào | Có, chưa chọn hướng | NQ5: khảo sát, phiếu bộ phận |
| Nguyễn Thị Thu Hiền, Ngô Văn Tấn Lưu, Trần Tuấn Việt | Không | Bàn giao phần đang giữ |

| Thời gian | Việc và kết quả cần có |
|---|---|
| 28/12/2026 – 10/01/2027 | Chốt nơi gửi, tác giả với giảng viên; nhận bàn giao công cụ |
| 11/01 – 31/01/2027 | Commit giao thức; NQ1, NQ4 trên feature mới |
| 01/02 – 01/03/2027 | Viết bài EASE (22/02, 01/03); NQ2 nếu còn hạn mức |
| 03 – 09/2027 | NQ3; NQ5 khi có dữ liệu; bản mở rộng tạp chí |

**Rủi ro:** người viết công cụ không tiếp tục, cần bàn giao trước NQ1; đến tháng 3 chưa có thoả thuận dữ liệu thì bài đầu chỉ báo cáo benchmark công khai.
