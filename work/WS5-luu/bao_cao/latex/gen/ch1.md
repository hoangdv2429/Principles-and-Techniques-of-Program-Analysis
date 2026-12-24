# Bối cảnh tại công ty và hiện trạng

## Bộ phận và công cụ BA tạo sinh

Đề tài được thực hiện cùng một bộ phận phát triển phần mềm tại công ty. Bộ phận đang phát triển một công cụ BA tạo sinh: từ tài liệu yêu cầu, công cụ lần lượt viết tài liệu yêu cầu nghiệp vụ (BRD), đặc tả yêu cầu phần mềm (SRS), thiết kế cơ bản, thiết kế chi tiết, và đặc tả kiểm thử ở ba mức: kiểm thử đơn vị (UT), kiểm thử tích hợp (IT) và kiểm thử hệ thống (ST). Các tài liệu được nối với nhau bằng liên kết truy vết; chẳng hạn mỗi ca trong đặc tả UT ghi đầu vào, các bước, kết quả mong đợi và yêu cầu mà ca đó kiểm. Khi tài liệu đầu vào chưa rõ, công cụ ghi lại câu hỏi mở cho người viết yêu cầu.

Công cụ là sản phẩm đang được bộ phận phát triển, không phải dự án cá nhân của thành viên nhóm. Trong báo cáo, công cụ được gọi là "công cụ BA tạo sinh đang được bộ phận phát triển"; tên công ty, tên công cụ và mã nguồn của công cụ không được nêu. Nhóm phỏng vấn hai người của bộ phận trong một buổi chung (mục 1.4): P1 là người phát triển chính công cụ, P2 tập trung vào kiểm thử giao diện. Nội dung về công cụ chủ yếu do P1 trả lời [B §1]; P1 cũng là người đánh giá gói kết quả ở chương 6.

Nhóm dùng công cụ như một hộp đen: đưa tài liệu yêu cầu vào, nhận các tài liệu đầu ra và log vận hành (token, thời gian). Trong các thí nghiệm, nhóm không sửa công cụ.

## Vì sao cần đánh giá

Trong quy trình mà đề tài khảo sát, đặc tả UT do công cụ viết chưa phải là điểm cuối. Bước tiếp theo, một agent lập trình đọc yêu cầu, kèm hoặc không kèm đặc tả UT, rồi viết test chạy được trên mã nguồn. Một test như vậy chỉ có ích khi đi được hết thang sinh → biên dịch → nối → thực thi → oracle: được sinh ra, biên dịch được, gọi đúng framework và API của dự án, chạy được, và kiểm đúng điều yêu cầu đòi hỏi. Test đạt chưa có nghĩa là test bắt được lỗi. Benchmark Req2Test-Bench đo khoảng cách này bằng KillComplete: test phải đạt **và** diệt mọi mutant mà test của lập trình viên diệt được.

Vì thế, câu hỏi bộ phận cần trả lời trước khi đưa đặc tả UT vào quy trình là: đặc tả UT của công cụ có giúp test do agent sinh bắt lỗi tốt hơn không, cái giá là bao nhiêu, và cần kiểm gì để tin một test đạt. Câu hỏi này là RQ4 của đề tài:

> **RQ4.** Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao?

Ba RQ còn lại trả lời các câu hỏi mà RQ4 dựa vào: test hỏng ở khâu nào trên thang (RQ1); thấy mã nguồn, kể cả mã có lỗi, thay đổi kết quả ra sao (RQ2); và trong các test đã đạt, Pass và độ phủ dự báo khả năng bắt lỗi tới đâu (RQ3). Chương 3 trình bày đủ bốn RQ.

Mọi kết quả trong báo cáo là **đánh giá công cụ của bộ phận trên benchmark công khai** (Req2Test-Bench, DevBench). Phần người phát triển công cụ ở bộ phận cho ý kiến về gói kết quả (chương 6) được gọi là "ý kiến ban đầu" của người dùng bộ phận trên benchmark công khai, vì chỉ một người chấm và người đó cũng phát triển công cụ; báo cáo không gọi là "triển khai tại doanh nghiệp", vì nhóm không làm thí nghiệm trên dự án của công ty, do thoả thuận bảo mật (mục 1.6).

## Hiện trạng có số liệu

Nhóm hỏi bộ phận bốn chỉ số hiện trạng. Chỉ số thời gian được hỏi riêng cho đặc tả UT và cho UT code, nên Bảng 1.1 có năm dòng. Các câu trả lời chép từ biên bản [B §3], đối chiếu với câu trả lời cho sáu câu hỏi gợi ý [B §2] và câu trả lời bổ sung ngày 14/12/2026 [B §8]. Số nào biên bản không có thì ghi "không có"; nhóm không ước đoán thêm. Trong chương này, [B §n] chỉ mục n của biên bản phỏng vấn đã ẩn danh, [S1] chỉ slide báo cáo tiến độ lần 1 của nhóm, và [H] chỉ trả lời bổ sung của một thành viên nhóm đang làm việc tại bộ phận (mục 1.6).

Table: Bốn chỉ số hiện trạng do bộ phận trả lời

| Chỉ số | Trả lời | Loại | Nguồn |
|---|---|---|---|
| Số dự án hoặc module đang dùng công cụ | 1 dự án nội bộ | có số | [B §3] |
| Thời gian viết đặc tả UT | 3–8 ngày công cho mỗi UT (một feature của module) | có số (khoảng) | [B §3; §2 câu 1; §8 câu 5] |
| Thời gian viết UT code thủ công | không có (biên bản ghi "tính bằng tuần") | không có số | [B §3] |
| Tỷ lệ ca UT bị sửa khi review | khoảng 10% | ước lượng | [B §3; §2 câu 2; §8 câu 7] |
| Lỗi lọt qua UT trong 3 tháng | không có | chưa đo | [B §3] |

Trong năm dòng, hai dòng có số (số dự án, thời gian viết đặc tả UT), một dòng là ước lượng (tỷ lệ sửa), một dòng chưa đo (lỗi lọt) và một dòng không có số (thời gian viết UT code).

Bốn điểm cần đọc kèm bảng:

- **Phạm vi dùng công cụ.** Dự án duy nhất là dự án nội bộ của bộ phận, phục vụ chính việc phát triển công cụ, không phải dự án cho khách hàng [B §3].
- **Công sức viết đặc tả UT.** Biên bản ghi 3–8 ngày công cho mỗi UT, đơn vị ngày công đã được người phỏng vấn xác nhận [B §3]. Khi được hỏi bổ sung, người được phỏng vấn cho biết một UT ứng với một feature của module [B §8 câu 5]. Câu trả lời cho câu 1 nói thêm: mỗi màn hình tính theo tuần; màn hình quan trọng hoặc cần sửa cách xử lý dữ liệu có thể tới cả tháng nếu phát sinh lỗi hay thay đổi mô tả [B §2 câu 1].
- **Tỷ lệ sửa khi review là ước lượng** của người được phỏng vấn, phụ thuộc dự án và chất lượng nhân sự [B §2 câu 2]. Trong buổi phỏng vấn có hai cách nói: "khoảng 10%" [B §3] và "thường dưới 10% sau khi review với khách hàng" [B §2 câu 2]. Khi được hỏi lại, người được phỏng vấn chốt "khoảng 10%" [B §8 câu 7].
- **Lỗi lọt qua UT chưa được đếm.** Biên bản chỉ mô tả loại lỗi lọt, trình bày ở mục 1.4 [B §2 câu 3].

Nhóm đã hỏi bổ sung ba điểm chưa rõ của bảng. Hai điểm đã có trả lời: đơn vị "mỗi UT" và tỷ lệ sửa khi review, như trên [B §8 câu 5, 7]. Điểm còn lại, viết UT code thủ công mất khoảng bao lâu, người được phỏng vấn không trả lời. Một thành viên nhóm đang làm việc tại bộ phận cho biết UT code tính theo module, "có thể tính bằng tuần" [H]; câu này không có số, nên dòng tương ứng của Bảng 1.1 vẫn ghi "không có".

Vì vậy, Bảng 1.1 chỉ cho biết bộ phận thấy chi phí viết đặc tả UT ở mức nào; nó không đủ để tính mức tiết kiệm khi dùng công cụ.

## Quy trình hiện tại (AS-IS)

Nhóm phỏng vấn bộ phận một buổi trực tuyến khoảng 1 giờ ngày 09/12/2026. Biên bản là ghi chép của người phỏng vấn, đã ẩn danh; P1 đồng ý cho dùng nội dung [B §1]. Buổi phỏng vấn không đi lại các bước từ yêu cầu khách hàng tới UT code. Vì vậy, các bước trong Hình 1.1 lấy từ mô tả quy trình tài liệu mà nhóm đã trình bày ở báo cáo tiến độ lần 1 [S1 slide 3, 4, 32], còn người làm, công cụ và người review lấy từ biên bản [B §4]. Bốn điểm buổi phỏng vấn chưa nói rõ (review tuần tự hay song song, tài liệu bị trả lại về đâu, UT code có qua review không, UT code viết thế nào) được nhóm hỏi bổ sung và Hoàng trả lời ngày 13/12/2026 [H]. [H] là hiểu biết nội bộ của một thành viên nhóm đang làm việc tại bộ phận, cũng là người phỏng vấn; đây không phải lời P1. Biên bản đã có một ý cùng loại: đơn vị “ngày công” ở mục 1.3 do người phỏng vấn xác nhận [B §3]. Mỗi ý trong Hình 1.1 và Bảng 1.2 đều ghi nguồn. Ý lấy từ slide là mô tả của nhóm, không phải lời người được phỏng vấn.

```{=latex}
\begin{figure}[htbp]
\centering
\resizebox{\textwidth}{!}{\input{gen/as_is.tikz}}
\caption[Quy trình hiện tại (AS-IS), từ yêu cầu khách hàng tới UT code]{Quy trình hiện tại (AS-IS), từ yêu cầu khách hàng tới UT code. Hình thoi: vòng review. Mũi tên chấm: tài liệu bị trả lại (hình vẽ ví dụ một bước lùi; tài liệu có thể lùi xa hơn). Nguồn: {[}S1 slide 3, 4, 32; B §4; H{]}.}
\end{figure}
```

Tài liệu đi theo chuỗi RF (yêu cầu khách hàng) → BRD, SRS → thiết kế cơ bản (BD) → thiết kế chi tiết (DD) và đặc tả UT. Công cụ BA tạo sinh viết các tài liệu từ BRD tới đặc tả UT [S1 slide 3, 32]. Mỗi bước do một team phụ trách, và mỗi tài liệu qua vòng review của BA lead, trưởng nhóm (TL) và khách hàng [S1 slide 4; B §4]. Thứ tự BA lead → TL → khách hàng lấy từ slide; biên bản chỉ kể ba người. Tài liệu review xong mới sang bước kế tiếp [H câu 1]. Tài liệu bị trả lại thì quay về bước vừa làm, hoặc ngược về các bước trước nữa, tuỳ mức ảnh hưởng [H câu 2]. Đặc tả UT được chia cho các nhóm phát triển theo các giai đoạn của quy trình công cụ [B §2 câu 1]. Nó được dùng như tài liệu để người đọc review: UT dùng để làm gì, luồng nghiệp vụ nào, hành vi nào cần kiểm [B §2 câu 4]. Công cụ chưa sinh code hay test [S1 slide 3, 32], nên UT code nằm ngoài phần công cụ: người làm viết từ đặc tả UT, kết hợp viết tay và dùng AI [B §4; H câu 4]. UT code cũng qua vòng review, nhưng người review là dev của bước DD, tester, TL và khách hàng [H câu 3]. Quy trình này đang triển khai, chưa được ứng dụng chính thức [S1 slide 4], và công cụ mới được dùng ở 1 dự án nội bộ (mục 1.3).

Table: Các bước của quy trình hiện tại

| # | Bước | Ai làm | Công cụ | Đầu ra | Nguồn |
|---|---|---|---|---|---|
| 1 | Yêu cầu khách hàng | Khách hàng | không nêu | RF | [S1 slide 4, 32] |
| 2 | Sinh tài liệu yêu cầu | Một team phụ trách mỗi bước; người làm kết hợp với AI | Công cụ BA tạo sinh | BRD, SRS | [S1 slide 3, 4, 32; B §4] |
| 3 | Thiết kế cơ bản | như bước 2 | Công cụ BA tạo sinh | BD | [S1 slide 3, 4, 32] |
| 4 | Thiết kế chi tiết và đặc tả UT | như bước 2 | Công cụ BA tạo sinh | DD, đặc tả UT (mô tả ca kiểm thử, chưa phải code test) | [S1 slide 3, 4, 32] |
| 5 | Review mỗi tài liệu (sau bước 2, 3, 4) | BA lead → TL → khách hàng | không nêu | Đạt: sang bước kế tiếp; trả lại: về bước vừa làm hoặc các bước trước, tuỳ mức ảnh hưởng | người review: [B §4]; thứ tự: [S1 slide 4]; tuần tự và trả lại: [H câu 1, 2] |
| 6 | Viết UT code | Người làm kết hợp với AI (viết tay và dùng AI) | Trợ lý lập trình AI, kho mã nguồn | UT code | [B §4; H câu 4; S1 slide 3, 32] |
| 7 | Review UT code | Dev của bước DD, tester, TL, khách hàng | không nêu | không nêu | [H câu 3] |

Biên bản kể công cụ chung cho cả quy trình (hệ thống quản lý công việc, kho mã nguồn, trợ lý lập trình AI), không gắn với từng bước [B §4]. Bảng 1.2 đặt trợ lý lập trình AI và kho mã nguồn ở bước 6 vì đó là bước duy nhất có code. Hệ thống quản lý công việc dùng ở bước nào thì biên bản không nêu.

**Không có bước kiểm riêng** đặc tả UT so với điều kiện nghiệm thu: việc này nằm trong từng vòng review [B §4]. Vì vậy, ngoài vòng review, Hình 1.1 không có hộp kiểm nào giữa đặc tả UT và UT code. Đây là chỗ quy trình đề xuất ở mục 1.5 thay đổi.

**Hình không thể hiện** các điểm sau, vì các nguồn đều không nêu:

- Thứ tự review UT code giữa dev bước DD, tester, TL và khách hàng.
- UT code bị trả lại khi review thì quay về đâu. Vì vậy hình không có mũi tên quay lại từ vòng review UT code.

Ngoài ra, slide 4 chỉ vẽ RF → BD → DD, không có bước BRD, SRS; Hình 1.1 theo slide 3 và 32.

Bốn điểm của hiện trạng liên quan trực tiếp tới đề tài:

- **Không có bước kiểm riêng** đặc tả UT so với điều kiện nghiệm thu; việc này nằm trong từng vòng review [B §4].
- **Bằng chứng để tin test** hiện chỉ là chạy đạt và độ phủ; bộ phận chưa đánh giá thế nào là một bộ UT chất lượng [B §2 câu 5].
- **Lỗi lọt qua UT** thường là edge case và trường hợp kiểu fuzzy test bị bỏ sót, cùng lệch cách hiểu nghiệp vụ giữa các module; chúng được phát hiện ở IT, ST rồi bổ sung ngược vào UT [B §2 câu 3]. Vòng này nằm sau UT code, nên không vẽ trong Hình 1.1.
- **Ưu tiên hiện tại** của bộ phận là làm cho quy trình chạy được trước, chưa tính tới đánh giá chất lượng đầu ra, vì bộ phận đang trong giai đoạn phát triển và chuyển đổi [B §6].

Mã hoá chủ đề 27 đơn vị của biên bản (mã do AI đề xuất, một người duyệt) cho sáu chủ đề:

1. **Viết UT tốn công, chỉ có ước lượng:** tính bằng ngày công đến tuần cho mỗi màn hình, có khi cả tháng; người làm kết hợp với AI; không có số đo [B §2 câu 1, §3, §4].
2. **Chất lượng UT được kiểm qua luồng review của người:** không có bước kiểm riêng; tỷ lệ sửa là ước lượng; nếu dùng bộ kiểm chứng thì TL chạy và kết quả đi theo luồng review cũ [B §2 câu 2, §3, §4, §5].
3. **Lỗi lọt là ca biên và lệch nghiệp vụ, chưa đo** [B §2 câu 3, §3].
4. **Chưa có tiêu chí tin test do AI sinh:** chỉ dựa vào chạy đạt và độ phủ; cả 4 cổng được xem là hữu ích [B §2 câu 5, §5].
5. **Đưa vào quy trình phụ thuộc khách hàng và ưu tiên hiện tại:** khách hàng phải đồng ý quy trình mới; bộ phận ưu tiên làm được trước; chi phí token chưa ước tính [B §2 câu 6, §5, §6].
6. **Công cụ trong quy trình hiện tại:** công cụ BA tạo sinh dùng ở 1 dự án nội bộ; đặc tả UT là tài liệu cho review [B §2 câu 4, §3, §4].

Chủ đề 1, 2, 5, 6 có trong hình AS-IS; chủ đề 3 (vòng IT/ST) không vẽ, chỉ nêu ở đây; chủ đề 4 là chỗ TO-BE thay đổi (mục 1.5).

## Quy trình đề xuất (TO-BE)

```{=latex}
\begin{figure}[htbp]
\centering
\resizebox{\textwidth}{!}{\input{gen/to_be.tikz}}
\caption[Quy trình đề xuất (TO-BE) với bộ kiểm chứng 4 cổng]{Quy trình đề xuất (TO-BE) với bộ kiểm chứng 4 cổng}
\end{figure}
```

<!-- Khi ghép LaTeX: thay khối Mermaid trên bằng hình TikZ work/WS4-hao/bao_cao/hinh/to_be.tikz (cùng kiểu Hình 1.1; bảng chi tiết từng cổng ở work/WS4-hao/khao_sat/to_be.md). -->

Quy trình đề xuất giữ nguyên chuỗi tài liệu và luồng review, và chèn bộ kiểm chứng 4 cổng giữa đặc tả UT và test do agent sinh: cổng 1 kiểm đặc tả, cổng 2 kiểm test có nối đúng framework và API, cổng 3 kiểm assertion có bị chỉnh theo code, cổng 4 kiểm test đạt có bắt được lỗi. Biên bản ghi ý kiến cho cả bộ kiểm chứng, không theo từng cổng: cả 4 cổng đều hữu ích để đánh giá chất lượng bộ UT đã sinh; TL là người chạy; kết quả đi ngược theo luồng review cũ BA → BA lead → TL → review với khách hàng; điều kiện để đưa vào quy trình là khách hàng đồng ý dùng quy trình sản xuất mới [B §5]. Trong AS-IS, UT code có vòng review riêng gồm dev của bước DD, tester, TL và khách hàng [H câu 3]. Vì vậy, trên Hình 1.2, kết quả cổng 1 (kiểm đặc tả UT, là tài liệu) đi theo vòng review tài liệu, còn kết quả cổng 2–4 (kiểm test, tức UT code) đi theo vòng review UT code. Cách chia này là nhóm đọc [B §5] cùng [H câu 3], đang chờ người được phỏng vấn xác nhận. Trả lời bổ sung ngày 14/12 làm rõ ba điểm. Người được phỏng vấn cho biết khi đặc tả có dấu hiệu chưa rõ hoặc có thể sai thì phải dừng lại để người đủ thẩm quyền đọc và duyệt; khi nguồn chuẩn không bị ảnh hưởng thì chỉ cần cảnh báo, vì đã có harness ngăn sai sót lan rộng [B §8 câu 1]. Nhóm áp dụng mức cảnh báo cho cổng 2–4. Ngưỡng mặc định nhóm đề xuất, chờ bộ phận chốt: cổng 2 cảnh báo khi có từ một lỗi tĩnh trở lên hoặc test trượt trên code đúng; cổng 4 cảnh báo khi còn ít nhất một mutant sống trong mẫu 10 mutant (cấu hình mặc định của CLI kiểm chứng). Với cổng 1, nhóm giữ mức gợi ý cho người review, chưa chặn (quyết định ngày 15/12), vì trên mẫu gốc (dùng để chọn luật) luật kiểm đặc tả bắt 102/107 ca không kiểm được nhưng 51/153 cảnh báo là báo nhầm, khoảng một phần ba, và khả năng bắt của luật mới chỉ đo được trên hai feature đã dùng khi chọn luật: đo lại trên 109 ca đặc tả sinh lại của hai feature này, luật bắt 108/109; lần đo 50 ca ngoài mẫu không có ca nào không kiểm được, nên trên feature khác khả năng bắt vẫn chưa đo được (mục 6.1.6). Chỉ chuyển sang chặn khi đo trên feature khác cho thấy luật bắt được ca không kiểm được mà ít báo nhầm. Theo [H câu 3], cổng chạy tự động và TL xem kết quả; khi cổng báo sai hoặc người dùng không đồng ý, người phụ trách task thảo luận với team, kết luận và chịu trách nhiệm [H câu 2]. Hai ý sau là hiểu biết nội bộ của thành viên nhóm, không phải lời người được phỏng vấn. Chi tiết từng cổng và kết quả đo ở chương 6.

## Phạm vi và giới hạn của bối cảnh

**Dữ liệu của bộ phận.** Tài liệu yêu cầu chức năng (RF), tài liệu thiết kế (DD) và mã nguồn của bộ phận thuộc thoả thuận bảo mật, nên nhóm không dùng được. Mọi thí nghiệm chạy trên repo mã nguồn mở: Req2Test-Bench (yêu cầu dạng kịch bản Gherkin) và DevBench (yêu cầu dạng PRD). Do đó báo cáo không đo hiệu quả của công cụ trên dự án của công ty.

**Khoảng cách giữa đầu vào thí nghiệm và tài liệu thật.** Kịch bản Gherkin có cấu trúc Given/When/Then; tài liệu RF thật của bộ phận có thể khác về định dạng và mức chi tiết. Nhóm không đối chiếu được hai loại (việc này đã bỏ vì cùng lý do bảo mật). Phần DevBench, với đầu vào là PRD dạng văn xuôi, chỉ thu hẹp một phần khoảng cách này. Chương 7 bàn thêm.

**Phỏng vấn.** Chỉ có một buổi phỏng vấn chung với hai người, và nội dung về công cụ chủ yếu từ một người (P1, người phát triển chính công cụ); nhóm không phỏng vấn thêm. Biên bản là ghi chép của người phỏng vấn, không có câu trích nguyên văn; ngoài số dự án dùng công cụ, các số ở mục 1.3 là khoảng ước lượng hoặc đơn vị thô (ngày công, tuần), không phải số đo. Mã chủ đề do AI đề xuất và một người duyệt, nên không có số đồng thuận. Kết quả ở mục 1.3–1.5 mô tả cách bộ phận, qua P1, thấy quy trình, không khái quát cho cả bộ phận hay công ty.

**Nguồn [H].** Một số ý ở mục 1.3–1.5 (một câu về hiện trạng; ai chạy bộ kiểm chứng, xử lý ngoại lệ, vòng review theo cổng) dựa trên trả lời bổ sung của Hoàng, ghi là [H], không phải lời P1. Hoàng vừa là người phỏng vấn, vừa là nguồn [H], vừa viết luật UTQ-01 của công cụ, nên các ý [H] là hiểu biết nội bộ của một người có lợi ích gắn với kết quả, chưa được bộ phận xác nhận độc lập.

**Đánh giá tại bộ phận.** Nhóm không làm thí nghiệm trên dự án của công ty vì thoả thuận bảo mật (NDA). Thay vào đó, người phát triển công cụ (P1) đánh giá gói kết quả của lượt xác nhận trên repo mã nguồn mở và trả lời phiếu ngày 16/12/2026 (mục 6.4), và báo cáo gọi kết quả phiếu là "ý kiến ban đầu". P1 vừa là người phát triển chính công cụ, vừa là người chấm phiếu duy nhất, nên đây là ý kiến ban đầu của một người có lợi ích gắn với công cụ, không phải xác nhận độc lập. Theo bốn mức triển khai của học phần: đề tài không dùng dữ liệu của doanh nghiệp; nhóm không làm thí nghiệm trên dự án của công ty; có người dùng thực tế tham gia, ở quy mô một người. Ngày 18/12/2026 trưởng bộ phận ký biên bản ghi nhận, chọn mức "đã hoặc đang áp dụng vào quy trình" tính từ 15/12/2026, với phạm vi hẹp: chỉ cổng 1 có mã trong công cụ, ở mức gợi ý; cổng 2–4 mới có đặc tả và đề xuất vị trí trong quy trình; chủ repo công cụ gộp phần dùng được của PR ngày 24/12/2026, sau khi biên bản được ký (mục 6.4.4, mục 8.5). Mức này là bộ phận tự đánh giá, không phải số đo hiệu quả trên dự án của công ty.
