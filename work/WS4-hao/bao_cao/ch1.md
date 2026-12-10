# Chương 1 · Bối cảnh tại công ty và hiện trạng

Người viết: Hào, Lưu (BAN_GIAO BG-11) · Nháp mục 1.1, 1.2, 1.6 ngày 09/12/2026 · AI (Claude Code) soạn nháp theo yêu cầu của Hào, từ `DECISIONS.md` (07/12/2026), `PLAN.md` mục 5 (bộ RQ chốt 07/12, gộp ở PR #31) và cấu trúc đầu ra của công cụ trong `results/`; Hào duyệt từng câu. Dàn ý và nguồn từng mục ở [`ch1_dan_y.md`](ch1_dan_y.md).

> **Ghi chú khi ghép (xoá khi ghép):** chưa chia phần với Lưu; mục 1.3, 1.4 chờ biên bản phỏng vấn của Hoàng (BG-07), mục 1.5 chờ khung TO-BE được điền. Chương này không có con số nào; số hiện trạng ở mục 1.3 lấy từ bảng của Lưu.

## 1.1 Bộ phận và công cụ BA tạo sinh

Đề tài được thực hiện cùng một bộ phận phát triển phần mềm tại công ty. Bộ phận đang phát triển một công cụ BA tạo sinh: từ tài liệu yêu cầu, công cụ lần lượt viết tài liệu yêu cầu nghiệp vụ (BRD), đặc tả yêu cầu phần mềm (SRS), thiết kế cơ bản, thiết kế chi tiết, và đặc tả kiểm thử ở ba mức: kiểm thử đơn vị (UT), kiểm thử tích hợp (IT) và kiểm thử hệ thống (ST). Các tài liệu được nối với nhau bằng liên kết truy vết; chẳng hạn mỗi ca trong đặc tả UT ghi đầu vào, các bước, kết quả mong đợi và yêu cầu mà ca đó kiểm. Khi tài liệu đầu vào chưa rõ, công cụ ghi lại câu hỏi mở cho người viết yêu cầu.

Công cụ là sản phẩm đang được bộ phận phát triển, không phải dự án cá nhân của thành viên nhóm. Trong báo cáo, công cụ được gọi là "công cụ BA tạo sinh đang được bộ phận phát triển"; tên công ty, tên công cụ và mã nguồn của công cụ không được nêu. Hai người trực tiếp phụ trách công cụ ở bộ phận là những người được phỏng vấn ở mục 1.4 và đánh giá kết quả ở chương 6; báo cáo gọi họ là P1 và P2.

Nhóm dùng công cụ như một hộp đen: đưa tài liệu yêu cầu vào, nhận các tài liệu đầu ra và log vận hành (token, thời gian). Nhóm không sửa công cụ.

## 1.2 Vì sao cần đánh giá

Trong quy trình mà đề tài khảo sát, đặc tả UT do công cụ viết chưa phải là điểm cuối. Bước tiếp theo, một agent lập trình đọc yêu cầu, kèm hoặc không kèm đặc tả UT, rồi viết test chạy được trên mã nguồn. Một test như vậy chỉ có ích khi đi được hết thang sinh → biên dịch → nối → thực thi → oracle: được sinh ra, biên dịch được, gọi đúng framework và API của dự án, chạy được, và kiểm đúng điều yêu cầu đòi hỏi. Test đạt chưa có nghĩa là test bắt được lỗi. Benchmark Req2Test-Bench đo khoảng cách này bằng KillComplete: test phải đạt **và** diệt mọi mutant mà test của lập trình viên diệt được.

Vì thế, câu hỏi bộ phận cần trả lời trước khi đưa đặc tả UT vào quy trình là: đặc tả UT của công cụ có giúp test do agent sinh bắt lỗi tốt hơn không, cái giá là bao nhiêu, và cần kiểm gì để tin một test đạt. Câu hỏi này là RQ4 của đề tài:

> **RQ4.** Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và 2 người phụ trách công cụ ở bộ phận đánh giá khả năng áp dụng ra sao?

Ba RQ còn lại trả lời các câu hỏi mà RQ4 dựa vào: test hỏng ở khâu nào trên thang (RQ1); thấy mã nguồn, kể cả mã có lỗi, thay đổi kết quả ra sao (RQ2); và trong các test đã đạt, Pass và độ phủ dự báo khả năng bắt lỗi tới đâu (RQ3). Chương 3 trình bày đủ bốn RQ.

Mọi kết quả trong báo cáo là **đánh giá công cụ của bộ phận trên benchmark công khai** (Req2Test-Bench, DevBench). Báo cáo chỉ gọi là "triển khai tại doanh nghiệp" khi có đánh giá của người dùng bộ phận (BG-10) và biên bản ghi nhận.

## 1.3 Hiện trạng có số liệu

*Chờ bảng của Lưu (`work/WS5-luu/hien_trang/`) và biên bản phỏng vấn (BG-07).* Bốn chỉ số: số dự án hoặc module dùng công cụ; thời gian viết đặc tả UT và UT thủ công; tỷ lệ ca UT bị sửa khi review; lỗi lọt qua UT trong 3 tháng. Chỉ số nào biên bản không có thì ghi "không có".

## 1.4 Quy trình hiện tại (AS-IS)

*Chờ biên bản phỏng vấn ẩn danh của Hoàng.* Hình AS-IS và các chủ đề rút từ phỏng vấn P1, P2 (`work/WS4-hao/khao_sat/ma_hoa_chu_de.md`).

## 1.5 Quy trình đề xuất (TO-BE)

*Chờ biên bản để điền các ô "cần biên bản".* Hình TO-BE với 4 cổng (`work/WS4-hao/khao_sat/to_be.md`); chi tiết từng cổng ở chương 6.

## 1.6 Phạm vi và giới hạn của bối cảnh

**Dữ liệu của bộ phận.** Tài liệu yêu cầu chức năng (RF), tài liệu thiết kế (DD) và mã nguồn của bộ phận thuộc thoả thuận bảo mật, nên nhóm không dùng được. Mọi thí nghiệm chạy trên repo mã nguồn mở: Req2Test-Bench (yêu cầu dạng kịch bản Gherkin) và DevBench (yêu cầu dạng PRD). Do đó báo cáo không đo hiệu quả của công cụ trên dự án thật của bộ phận.

**Khoảng cách giữa đầu vào thí nghiệm và tài liệu thật.** Kịch bản Gherkin có cấu trúc Given/When/Then; tài liệu RF thật của bộ phận có thể khác về định dạng và mức chi tiết. Nhóm không đối chiếu được hai loại (việc này đã bỏ vì cùng lý do bảo mật). Phần DevBench, với đầu vào là PRD dạng văn xuôi, chỉ thu hẹp một phần khoảng cách này. Chương 7 bàn thêm.

**Phỏng vấn.** Chỉ hai người trực tiếp phụ trách công cụ được phỏng vấn, và nhóm không phỏng vấn thêm. Kết quả ở mục 1.3–1.5 mô tả cách hai người này thấy quy trình, không khái quát cho cả bộ phận hay công ty.

**Đánh giá tại bộ phận.** Không có pilot trên module thật. Thay vào đó, hai người phụ trách công cụ đánh giá gói kết quả của lượt xác nhận trên repo mã nguồn mở (BG-10), và báo cáo gọi phần này là "đánh giá của người dùng bộ phận trên benchmark công khai". *[Sửa khi chốt: BG-10 chỉ làm khi bộ phận đồng ý; nếu tới 15/12 chưa có đồng ý thì bỏ BG-10 và thay câu này bằng "đánh giá trên benchmark công khai, mô phỏng quy trình của công ty".]*
