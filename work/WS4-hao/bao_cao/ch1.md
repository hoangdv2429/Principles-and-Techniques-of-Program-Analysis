# Chương 1 · Bối cảnh tại công ty và hiện trạng

Người viết: Hào, Lưu (BAN_GIAO BG-11) · Nháp mục 1.1, 1.2, 1.6 ngày 09/12/2026; sửa theo biên bản phỏng vấn và câu chữ RQ4 mới, thêm mục 1.3 (theo bảng của Lưu), 1.4, 1.5 ngày 11/12/2026; chèn chủ đề vào 1.4 ngày 12/12/2026 · AI (Claude Code) soạn nháp theo yêu cầu của Hào, từ `DECISIONS.md` (07/12, 09/12 và 10/12/2026), `PLAN.md` mục 5, biên bản phỏng vấn ẩn danh `work/WS1-hoang/phong_van/bien_ban_phong_van.md` (gọi tắt [B]), slide báo cáo tiến độ lần 1 (gọi tắt [S1]) và cấu trúc đầu ra của công cụ trong `results/`; Hào duyệt từng câu. Dàn ý và nguồn từng mục ở [`ch1_dan_y.md`](ch1_dan_y.md).

> **Ghi chú khi ghép (xoá khi ghép):** chưa chia phần với Lưu; hình AS-IS là của Lưu (`work/WS5-luu/hien_trang/as_is.md`, `DECISIONS.md` 11/12), chữ mục 1.4 đã đối chiếu với hình đó ([`doi_chieu_as_is.md`](../khao_sat/doi_chieu_as_is.md)); mục 1.3 viết từ bảng hiện trạng của Lưu (`work/WS5-luu/hien_trang/`, 11/12), Lưu có thể viết lại mục này. Chương này không có con số tự tính; các số ở mục 1.3–1.5 là câu trả lời ghi trong biên bản, chép nguyên, không suy thêm.

## 1.1 Bộ phận và công cụ BA tạo sinh

Đề tài được thực hiện cùng một bộ phận phát triển phần mềm tại công ty. Bộ phận đang phát triển một công cụ BA tạo sinh: từ tài liệu yêu cầu, công cụ lần lượt viết tài liệu yêu cầu nghiệp vụ (BRD), đặc tả yêu cầu phần mềm (SRS), thiết kế cơ bản, thiết kế chi tiết, và đặc tả kiểm thử ở ba mức: kiểm thử đơn vị (UT), kiểm thử tích hợp (IT) và kiểm thử hệ thống (ST). Các tài liệu được nối với nhau bằng liên kết truy vết; chẳng hạn mỗi ca trong đặc tả UT ghi đầu vào, các bước, kết quả mong đợi và yêu cầu mà ca đó kiểm. Khi tài liệu đầu vào chưa rõ, công cụ ghi lại câu hỏi mở cho người viết yêu cầu.

Công cụ là sản phẩm đang được bộ phận phát triển, không phải dự án cá nhân của thành viên nhóm. Trong báo cáo, công cụ được gọi là "công cụ BA tạo sinh đang được bộ phận phát triển"; tên công ty, tên công cụ và mã nguồn của công cụ không được nêu. Nhóm phỏng vấn hai người của bộ phận trong một buổi chung (mục 1.4): P1 là người phát triển chính công cụ, P2 tập trung vào kiểm thử giao diện. Nội dung về công cụ chủ yếu do P1 trả lời [B §1]; P1 cũng là người đánh giá gói kết quả ở chương 6.

Nhóm dùng công cụ như một hộp đen: đưa tài liệu yêu cầu vào, nhận các tài liệu đầu ra và log vận hành (token, thời gian). Nhóm không sửa công cụ.

## 1.2 Vì sao cần đánh giá

Trong quy trình mà đề tài khảo sát, đặc tả UT do công cụ viết chưa phải là điểm cuối. Bước tiếp theo, một agent lập trình đọc yêu cầu, kèm hoặc không kèm đặc tả UT, rồi viết test chạy được trên mã nguồn. Một test như vậy chỉ có ích khi đi được hết thang sinh → biên dịch → nối → thực thi → oracle: được sinh ra, biên dịch được, gọi đúng framework và API của dự án, chạy được, và kiểm đúng điều yêu cầu đòi hỏi. Test đạt chưa có nghĩa là test bắt được lỗi. Benchmark Req2Test-Bench đo khoảng cách này bằng KillComplete: test phải đạt **và** diệt mọi mutant mà test của lập trình viên diệt được.

Vì thế, câu hỏi bộ phận cần trả lời trước khi đưa đặc tả UT vào quy trình là: đặc tả UT của công cụ có giúp test do agent sinh bắt lỗi tốt hơn không, cái giá là bao nhiêu, và cần kiểm gì để tin một test đạt. Câu hỏi này là RQ4 của đề tài:

> **RQ4.** Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao?

Ba RQ còn lại trả lời các câu hỏi mà RQ4 dựa vào: test hỏng ở khâu nào trên thang (RQ1); thấy mã nguồn, kể cả mã có lỗi, thay đổi kết quả ra sao (RQ2); và trong các test đã đạt, Pass và độ phủ dự báo khả năng bắt lỗi tới đâu (RQ3). Chương 3 trình bày đủ bốn RQ.

Mọi kết quả trong báo cáo là **đánh giá công cụ của bộ phận trên benchmark công khai** (Req2Test-Bench, DevBench). Phần người phát triển công cụ ở bộ phận cho ý kiến về gói kết quả (chương 6) được gọi là "đánh giá của người dùng bộ phận trên benchmark công khai"; báo cáo không gọi là "triển khai tại doanh nghiệp", vì không có pilot trên dự án thật (mục 1.6).

## 1.3 Hiện trạng có số liệu

Nhóm hỏi bộ phận bốn chỉ số hiện trạng. Bảng 1.x chép các câu trả lời từ biên bản [B §3], theo bảng hiện trạng của Lưu (`work/WS5-luu/hien_trang/bang_hien_trang.md`); số nào biên bản không có thì ghi "không có".

*Bảng 1.x. Bốn chỉ số hiện trạng do bộ phận trả lời*

| Chỉ số | Trả lời | Loại | Nguồn |
|---|---|---|---|
| Số dự án hoặc module đang dùng công cụ | 1 dự án nội bộ | có số | [B §3] |
| Thời gian viết đặc tả UT | 3–8 ngày công cho mỗi UT | có số (khoảng) | [B §3; §2 câu 1] |
| Thời gian viết UT code thủ công | tính bằng tuần, không có số cụ thể | không có số | [B §3] |
| Tỷ lệ ca UT bị sửa khi review | khoảng 10% | ước lượng | [B §3; §2 câu 2] |
| Lỗi lọt qua UT trong 3 tháng | chưa đo | chưa đo | [B §3] |

Ba điểm cần đọc kèm bảng. Thứ nhất, công cụ mới dùng trên một dự án nội bộ phục vụ chính việc phát triển công cụ, chưa dùng cho dự án của khách hàng. Thứ hai, viết đặc tả UT tốn công: 3–8 ngày công cho mỗi UT, và theo câu trả lời về câu 1, mỗi màn hình tính theo tuần, màn hình quan trọng có thể tới cả tháng [B §2]. Biên bản không nói "mỗi UT" là một màn hình, một module hay một tài liệu đặc tả. Thứ ba, tỷ lệ sửa khi review là ước lượng của người được phỏng vấn (§3 ghi "khoảng 10%", câu 2 ghi "thường dưới 10%"), và bộ phận chưa đo lỗi lọt qua UT; lỗi lọt chỉ được mô tả định tính ở mục 1.4.

Vì vậy, bảng này chỉ cho biết bộ phận thấy chi phí viết đặc tả UT ở mức nào; nó không đủ để tính mức tiết kiệm khi dùng công cụ.

## 1.4 Quy trình hiện tại (AS-IS)

Nhóm phỏng vấn bộ phận một buổi trực tuyến khoảng 1 giờ ngày 09/12/2026. Biên bản là ghi chép của người phỏng vấn, đã ẩn danh; P1 đồng ý cho dùng nội dung [B §1]. Phần quy trình tài liệu lấy thêm từ mô tả khái quát mà nhóm đã trình bày ở báo cáo tiến độ lần 1, vì buổi phỏng vấn không đi lại các bước này [B §4].

*Hình 1.x. Quy trình hiện tại (AS-IS)*: hình của Lưu, `work/WS5-luu/hien_trang/as_is.md` (BG-07, chuyển cho Lưu 11/12).

Ở bộ phận, tài liệu đi theo chuỗi RF (yêu cầu khách hàng) → BRD, SRS → thiết kế cơ bản → thiết kế chi tiết và đặc tả UT [S1 slide 3, 32], mỗi bước do một team phụ trách, và mỗi tài liệu qua vòng review của BA lead, trưởng nhóm (TL) và khách hàng [S1 slide 4; B §4]. Đặc tả UT và UT code do người làm kết hợp với AI viết, chia theo nhóm phát triển và theo giai đoạn; công cụ hỗ trợ là hệ thống quản lý công việc, kho mã nguồn và trợ lý lập trình AI [B §2 câu 1, §4]. Đặc tả UT được dùng như tài liệu để người đọc review: UT dùng để làm gì, luồng nghiệp vụ nào, hành vi nào cần kiểm [B §2 câu 4]. Công cụ BA tạo sinh viết được chuỗi tài liệu tới đặc tả UT nhưng chưa sinh code hay test [S1 slide 3, 32], và mới được dùng ở 1 dự án nội bộ của bộ phận [B §3].

Bốn điểm của hiện trạng liên quan trực tiếp tới đề tài:

- **Không có bước kiểm riêng** đặc tả UT so với điều kiện nghiệm thu; việc này nằm trong từng vòng review [B §4].
- **Bằng chứng để tin test** hiện chỉ là chạy đạt và độ phủ; bộ phận chưa đánh giá thế nào là một bộ UT chất lượng [B §2 câu 5].
- **Lỗi lọt qua UT** thường là edge case và trường hợp kiểu fuzzy test bị bỏ sót, cùng lệch cách hiểu nghiệp vụ giữa các module; chúng được phát hiện ở IT, ST rồi bổ sung ngược vào UT [B §2 câu 3].
- **Ưu tiên hiện tại** của bộ phận là làm cho quy trình chạy được trước, chưa tính tới đánh giá chất lượng đầu ra, vì bộ phận đang trong giai đoạn phát triển và chuyển đổi [B §6].

Mã hoá chủ đề 27 đơn vị của biên bản ([`ma_hoa_chu_de.md`](../khao_sat/ma_hoa_chu_de.md), Bảng 3; mã do AI đề xuất, một người duyệt) cho sáu chủ đề:

1. **Viết UT tốn công, chỉ có ước lượng:** tính bằng ngày công đến tuần cho mỗi màn hình, có khi cả tháng; người làm kết hợp với AI; không có số đo [B §2 câu 1, §3, §4].
2. **Chất lượng UT được kiểm qua luồng review của người:** không có bước kiểm riêng; tỷ lệ sửa là ước lượng; nếu dùng bộ kiểm chứng thì TL chạy và kết quả đi theo luồng review cũ [B §2 câu 2, §3, §4, §5].
3. **Lỗi lọt là ca biên và lệch nghiệp vụ, chưa đo** [B §2 câu 3, §3].
4. **Chưa có tiêu chí tin test do AI sinh:** chỉ dựa vào chạy đạt và độ phủ; cả 4 cổng được xem là hữu ích [B §2 câu 5, §5].
5. **Đưa vào quy trình phụ thuộc khách hàng và ưu tiên hiện tại:** khách hàng phải đồng ý quy trình mới; bộ phận ưu tiên làm được trước; chi phí token chưa ước tính [B §2 câu 6, §5, §6].
6. **Công cụ trong quy trình hiện tại:** công cụ BA tạo sinh dùng ở 1 dự án nội bộ; đặc tả UT là tài liệu cho review [B §2 câu 4, §3, §4].

Chủ đề 1, 2, 5, 6 có trong hình AS-IS; chủ đề 3 (vòng IT/ST) không vẽ, chỉ nêu ở đây; chủ đề 4 là chỗ TO-BE thay đổi (mục 1.5) ([`doi_chieu_as_is.md`](../khao_sat/doi_chieu_as_is.md) mục 3).

## 1.5 Quy trình đề xuất (TO-BE)

*Hình 1.y. Quy trình đề xuất (TO-BE) với bộ kiểm chứng 4 cổng*: xem `work/WS4-hao/khao_sat/to_be.md`.

Quy trình đề xuất giữ nguyên chuỗi tài liệu và luồng review, và chèn bộ kiểm chứng 4 cổng giữa đặc tả UT và test do agent sinh: cổng 1 kiểm đặc tả, cổng 2 kiểm test có nối đúng framework và API, cổng 3 kiểm assertion có bị chỉnh theo code, cổng 4 kiểm test đạt có bắt được lỗi. Biên bản ghi ý kiến cho cả bộ kiểm chứng, không theo từng cổng: cả 4 cổng đều hữu ích để đánh giá chất lượng bộ UT đã sinh; TL là người chạy; kết quả đi ngược theo luồng review cũ BA → BA lead → TL → review với khách hàng; điều kiện để đưa vào quy trình là khách hàng đồng ý dùng quy trình sản xuất mới [B §5]. Buổi phỏng vấn không nêu ngưỡng chặn và cách xử lý ngoại lệ của từng cổng. Chi tiết từng cổng và kết quả đo ở chương 6.

## 1.6 Phạm vi và giới hạn của bối cảnh

**Dữ liệu của bộ phận.** Tài liệu yêu cầu chức năng (RF), tài liệu thiết kế (DD) và mã nguồn của bộ phận thuộc thoả thuận bảo mật, nên nhóm không dùng được. Mọi thí nghiệm chạy trên repo mã nguồn mở: Req2Test-Bench (yêu cầu dạng kịch bản Gherkin) và DevBench (yêu cầu dạng PRD). Do đó báo cáo không đo hiệu quả của công cụ trên dự án thật của bộ phận.

**Khoảng cách giữa đầu vào thí nghiệm và tài liệu thật.** Kịch bản Gherkin có cấu trúc Given/When/Then; tài liệu RF thật của bộ phận có thể khác về định dạng và mức chi tiết. Nhóm không đối chiếu được hai loại (việc này đã bỏ vì cùng lý do bảo mật). Phần DevBench, với đầu vào là PRD dạng văn xuôi, chỉ thu hẹp một phần khoảng cách này. Chương 7 bàn thêm.

**Phỏng vấn.** Chỉ có một buổi phỏng vấn chung với hai người, và nội dung về công cụ chủ yếu từ một người (P1, người phát triển chính công cụ); nhóm không phỏng vấn thêm. Biên bản là ghi chép của người phỏng vấn, không có câu trích nguyên văn; ngoài số dự án dùng công cụ, các số ở mục 1.3 là khoảng ước lượng hoặc đơn vị thô (ngày công, tuần), không phải số đo. Mã chủ đề do AI đề xuất và một người duyệt, nên không có số đồng thuận. Kết quả ở mục 1.3–1.5 mô tả cách bộ phận, qua P1, thấy quy trình, không khái quát cho cả bộ phận hay công ty.

**Đánh giá tại bộ phận.** Không có pilot trên module thật. Thay vào đó, người phát triển công cụ (P1) đánh giá gói kết quả của lượt xác nhận trên repo mã nguồn mở, và báo cáo gọi phần này là "đánh giá của người dùng bộ phận trên benchmark công khai". *[Kiểm khi chốt: biên bản ghi nhận của bộ phận đã có (09/12, `BAN_GIAO.md` mục 7) và gói BG-10 gửi cho P1 (`DECISIONS.md` 09/12). Câu này chỉ giữ khi P1 trả ý kiến về gói BG-10; nếu không thì thay bằng "đánh giá trên benchmark công khai, mô phỏng quy trình của công ty".]*
