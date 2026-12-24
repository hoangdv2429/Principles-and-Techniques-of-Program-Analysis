# Chương 1 · Bối cảnh tại công ty và hiện trạng

Người viết: Hào, Lưu (BAN_GIAO BG-11) · Nháp mục 1.1, 1.2, 1.6 ngày 09/12/2026; sửa theo biên bản phỏng vấn và câu chữ RQ4 mới, thêm mục 1.3 (theo bảng của Lưu), 1.4, 1.5 ngày 11/12/2026; chèn chủ đề vào 1.4 ngày 12/12/2026; chia phần với Lưu, bỏ chữ mục 1.3, 1.4 cũ ngày 13/12/2026; mục 1.6 chọn đoạn "Đánh giá tại bộ phận" theo phiếu P1 ngày 16/12/2026; sửa mục 1.5 theo vòng review UT code [H câu 3] và theo trả lời bổ sung [B §8 câu 1; H câu 2, 3] ngày 14/12/2026; 19/12/2026 sửa câu đo ngoài mẫu ở mục 1.5, viết lại mức triển khai ở mục 1.6 theo biên bản ký 18/12, bỏ đường dẫn khỏi đoạn sáu chủ đề (#54); 20/12/2026 thêm ngưỡng mặc định ở mục 1.5, sửa câu "không sửa công cụ" theo soát chéo (#54); 22/12/2026 cập nhật câu UTQ-01 ở mục 1.5 theo phép đo lại 109 ca (mục 6.1.6); 23/12/2026 sửa theo góp ý lần 3 của thầy: gọi kết quả phiếu P1 là ý kiến ban đầu (mục 1.2, 1.6), nêu cả hai chiều của UTQ-01 trên mẫu gốc (mục 1.5), AI soạn · AI (Claude Code) soạn nháp theo yêu cầu của Hào, từ `DECISIONS.md` (07/12, 09/12 và 10/12/2026), `PLAN.md` mục 5, biên bản phỏng vấn ẩn danh `work/WS1-hoang/phong_van/bien_ban_phong_van.md` (gọi tắt [B]), slide báo cáo tiến độ lần 1 (gọi tắt [S1]) và cấu trúc đầu ra của công cụ trong `results/`; Hào duyệt từng câu. Dàn ý và nguồn từng mục ở [`ch1_dan_y.md`](ch1_dan_y.md).

> **Ghi chú khi ghép (xoá khi ghép):** chia phần với Lưu (Lưu đề xuất, Hào đồng ý 13/12/2026): **Lưu** giữ mục 1.3 và 1.4 (`work/WS5-luu/bao_cao/ch1_1.3.md`, `ch1_1.4.md`, thay hai mục này của bản nháp cũ); **Hào** giữ mục 1.1, 1.2, 1.5, 1.6 và đoạn sáu chủ đề trong mục 1.4. Đánh số theo Lưu: Bảng 1.1 (mục 1.3), Hình 1.1 và Bảng 1.2 (mục 1.4), Hình 1.2 là TO-BE (mục 1.5). Hào đã đối chiếu bản của Lưu với biên bản và `khao_sat/cau_hoi_bo_sung.md` (13/12): không có chỗ lệch. Chương này không có con số tự tính; các số ở mục 1.3–1.5 là câu trả lời ghi trong biên bản, chép nguyên, không suy thêm.

## 1.1 Bộ phận và công cụ BA tạo sinh

Đề tài được thực hiện cùng một bộ phận phát triển phần mềm tại công ty. Bộ phận đang phát triển một công cụ BA tạo sinh: từ tài liệu yêu cầu, công cụ lần lượt viết tài liệu yêu cầu nghiệp vụ (BRD), đặc tả yêu cầu phần mềm (SRS), thiết kế cơ bản, thiết kế chi tiết, và đặc tả kiểm thử ở ba mức: kiểm thử đơn vị (UT), kiểm thử tích hợp (IT) và kiểm thử hệ thống (ST). Các tài liệu được nối với nhau bằng liên kết truy vết; chẳng hạn mỗi ca trong đặc tả UT ghi đầu vào, các bước, kết quả mong đợi và yêu cầu mà ca đó kiểm. Khi tài liệu đầu vào chưa rõ, công cụ ghi lại câu hỏi mở cho người viết yêu cầu.

Công cụ là sản phẩm đang được bộ phận phát triển, không phải dự án cá nhân của thành viên nhóm. Trong báo cáo, công cụ được gọi là "công cụ BA tạo sinh đang được bộ phận phát triển"; tên công ty, tên công cụ và mã nguồn của công cụ không được nêu. Nhóm phỏng vấn hai người của bộ phận trong một buổi chung (mục 1.4): P1 là người phát triển chính công cụ, P2 tập trung vào kiểm thử giao diện. Nội dung về công cụ chủ yếu do P1 trả lời [B §1]; P1 cũng là người đánh giá gói kết quả ở chương 6.

Nhóm dùng công cụ như một hộp đen: đưa tài liệu yêu cầu vào, nhận các tài liệu đầu ra và log vận hành (token, thời gian). Trong các thí nghiệm, nhóm không sửa công cụ.

## 1.2 Vì sao cần đánh giá

Trong quy trình mà đề tài khảo sát, đặc tả UT do công cụ viết chưa phải là điểm cuối. Bước tiếp theo, một agent lập trình đọc yêu cầu, kèm hoặc không kèm đặc tả UT, rồi viết test chạy được trên mã nguồn. Một test như vậy chỉ có ích khi đi được hết thang sinh → biên dịch → nối → thực thi → oracle: được sinh ra, biên dịch được, gọi đúng framework và API của dự án, chạy được, và kiểm đúng điều yêu cầu đòi hỏi. Test đạt chưa có nghĩa là test bắt được lỗi. Benchmark Req2Test-Bench đo khoảng cách này bằng KillComplete: test phải đạt **và** diệt mọi mutant mà test của lập trình viên diệt được.

Vì thế, câu hỏi bộ phận cần trả lời trước khi đưa đặc tả UT vào quy trình là: đặc tả UT của công cụ có giúp test do agent sinh bắt lỗi tốt hơn không, cái giá là bao nhiêu, và cần kiểm gì để tin một test đạt. Câu hỏi này là RQ4 của đề tài:

> **RQ4.** Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao?

Ba RQ còn lại trả lời các câu hỏi mà RQ4 dựa vào: test hỏng ở khâu nào trên thang (RQ1); thấy mã nguồn, kể cả mã có lỗi, thay đổi kết quả ra sao (RQ2); và trong các test đã đạt, Pass và độ phủ dự báo khả năng bắt lỗi tới đâu (RQ3). Chương 3 trình bày đủ bốn RQ.

Mọi kết quả trong báo cáo là **đánh giá công cụ của bộ phận trên benchmark công khai** (Req2Test-Bench, DevBench). Phần người phát triển công cụ ở bộ phận cho ý kiến về gói kết quả (chương 6) được gọi là "ý kiến ban đầu" của người dùng bộ phận trên benchmark công khai, vì chỉ một người chấm và người đó cũng phát triển công cụ; báo cáo không gọi là "triển khai tại doanh nghiệp", vì nhóm không làm thí nghiệm trên dự án của công ty, do thoả thuận bảo mật (mục 1.6).

## 1.3 Hiện trạng có số liệu

*Mục này dùng bản của Lưu: [`work/WS5-luu/bao_cao/ch1_1.3.md`](../../WS5-luu/bao_cao/ch1_1.3.md) (Bảng 1.1).*

## 1.4 Quy trình hiện tại (AS-IS)

*Mục này dùng bản của Lưu: [`work/WS5-luu/bao_cao/ch1_1.4.md`](../../WS5-luu/bao_cao/ch1_1.4.md) (Hình 1.1, Bảng 1.2). Đoạn dưới đây là phần của Hào, chèn nguyên vào chỗ Lưu để trống ở cuối mục 1.4.*

Mã hoá chủ đề 27 đơn vị của biên bản (mã do AI đề xuất, một người duyệt) cho sáu chủ đề:

1. **Viết UT tốn công, chỉ có ước lượng:** tính bằng ngày công đến tuần cho mỗi màn hình, có khi cả tháng; người làm kết hợp với AI; không có số đo [B §2 câu 1, §3, §4].
2. **Chất lượng UT được kiểm qua luồng review của người:** không có bước kiểm riêng; tỷ lệ sửa là ước lượng; nếu dùng bộ kiểm chứng thì TL chạy và kết quả đi theo luồng review cũ [B §2 câu 2, §3, §4, §5].
3. **Lỗi lọt là ca biên và lệch nghiệp vụ, chưa đo** [B §2 câu 3, §3].
4. **Chưa có tiêu chí tin test do AI sinh:** chỉ dựa vào chạy đạt và độ phủ; cả 4 cổng được xem là hữu ích [B §2 câu 5, §5].
5. **Đưa vào quy trình phụ thuộc khách hàng và ưu tiên hiện tại:** khách hàng phải đồng ý quy trình mới; bộ phận ưu tiên làm được trước; chi phí token chưa ước tính [B §2 câu 6, §5, §6].
6. **Công cụ trong quy trình hiện tại:** công cụ BA tạo sinh dùng ở 1 dự án nội bộ; đặc tả UT là tài liệu cho review [B §2 câu 4, §3, §4].

Chủ đề 1, 2, 5, 6 có trong hình AS-IS; chủ đề 3 (vòng IT/ST) không vẽ, chỉ nêu ở đây; chủ đề 4 là chỗ TO-BE thay đổi (mục 1.5).

## 1.5 Quy trình đề xuất (TO-BE)

```mermaid
flowchart LR
    RF[RF<br/>yêu cầu khách hàng] --> BA[Công cụ BA tạo sinh<br/>BRD, SRS, BD, DD, đặc tả UT]
    BA --> C1{Cổng 1<br/>đặc tả}
    C1 -- ca đạt --> AG[Agent sinh test]
    C1 -- gợi ý cho người review --> RVD
    AG --> C2{Cổng 2<br/>nối}
    C2 -- lỗi nối --> AG
    C2 -- chạy được --> C3{Cổng 3<br/>assertion}
    C3 -- cờ test bị chỉnh theo code --> RVC
    C3 -- đạt --> C4{Cổng 4<br/>đạt → bắt lỗi}
    C4 -- mutant sống --> RVC
    C4 -- không cảnh báo --> RVC

    subgraph RVD[Review tài liệu: đặc tả UT]
        direction LR
        BAr[BA] --> BAL[BA lead]
        BAL --> TLd[TL]
        TLd --> KHd[Review với khách hàng]
    end
    subgraph RVC[Review UT code]
        direction LR
        DEV[Dev bước DD] ~~~ TST[Tester]
        TST ~~~ TLc[TL<br/>xem kết quả các cổng]
        TLc ~~~ KHc[Khách hàng]
    end
    RVD --> AG
    RVC --> NT[Đưa vào bộ test]
```
*Hình 1.2. Quy trình đề xuất (TO-BE) với bộ kiểm chứng 4 cổng*

<!-- Khi ghép LaTeX: thay khối Mermaid trên bằng hình TikZ work/WS4-hao/bao_cao/hinh/to_be.tikz (cùng kiểu Hình 1.1; bảng chi tiết từng cổng ở work/WS4-hao/khao_sat/to_be.md). -->

Quy trình đề xuất giữ nguyên chuỗi tài liệu và luồng review, và chèn bộ kiểm chứng 4 cổng giữa đặc tả UT và test do agent sinh: cổng 1 kiểm đặc tả, cổng 2 kiểm test có nối đúng framework và API, cổng 3 kiểm assertion có bị chỉnh theo code, cổng 4 kiểm test đạt có bắt được lỗi. Biên bản ghi ý kiến cho cả bộ kiểm chứng, không theo từng cổng: cả 4 cổng đều hữu ích để đánh giá chất lượng bộ UT đã sinh; TL là người chạy; kết quả đi ngược theo luồng review cũ BA → BA lead → TL → review với khách hàng; điều kiện để đưa vào quy trình là khách hàng đồng ý dùng quy trình sản xuất mới [B §5]. Trong AS-IS, UT code có vòng review riêng gồm dev của bước DD, tester, TL và khách hàng [H câu 3]. Vì vậy, trên Hình 1.2, kết quả cổng 1 (kiểm đặc tả UT, là tài liệu) đi theo vòng review tài liệu, còn kết quả cổng 2–4 (kiểm test, tức UT code) đi theo vòng review UT code. Cách chia này là nhóm đọc [B §5] cùng [H câu 3], đang chờ người được phỏng vấn xác nhận. Trả lời bổ sung ngày 14/12 làm rõ ba điểm. Người được phỏng vấn cho biết khi đặc tả có dấu hiệu chưa rõ hoặc có thể sai thì phải dừng lại để người đủ thẩm quyền đọc và duyệt; khi nguồn chuẩn không bị ảnh hưởng thì chỉ cần cảnh báo, vì đã có harness ngăn sai sót lan rộng [B §8 câu 1]. Nhóm áp dụng mức cảnh báo cho cổng 2–4. Ngưỡng mặc định nhóm đề xuất, chờ bộ phận chốt: cổng 2 cảnh báo khi có từ một lỗi tĩnh trở lên hoặc test trượt trên code đúng; cổng 4 cảnh báo khi còn ít nhất một mutant sống trong mẫu 10 mutant (cấu hình mặc định của CLI kiểm chứng). Với cổng 1, nhóm giữ mức gợi ý cho người review, chưa chặn (quyết định ngày 15/12), vì trên mẫu gốc (dùng để chọn luật) luật kiểm đặc tả bắt 102/107 ca không kiểm được nhưng 51/153 cảnh báo là báo nhầm, khoảng một phần ba, và khả năng bắt của luật mới chỉ đo được trên hai feature đã dùng khi chọn luật: đo lại trên 109 ca đặc tả sinh lại của hai feature này, luật bắt 108/109; lần đo 50 ca ngoài mẫu không có ca nào không kiểm được, nên trên feature khác khả năng bắt vẫn chưa đo được (mục 6.1.6). Chỉ chuyển sang chặn khi đo trên feature khác cho thấy luật bắt được ca không kiểm được mà ít báo nhầm. Theo [H câu 3], cổng chạy tự động và TL xem kết quả; khi cổng báo sai hoặc người dùng không đồng ý, người phụ trách task thảo luận với team, kết luận và chịu trách nhiệm [H câu 2]. Hai ý sau là hiểu biết nội bộ của thành viên nhóm, không phải lời người được phỏng vấn. Chi tiết từng cổng và kết quả đo ở chương 6.

## 1.6 Phạm vi và giới hạn của bối cảnh

**Dữ liệu của bộ phận.** Tài liệu yêu cầu chức năng (RF), tài liệu thiết kế (DD) và mã nguồn của bộ phận thuộc thoả thuận bảo mật, nên nhóm không dùng được. Mọi thí nghiệm chạy trên repo mã nguồn mở: Req2Test-Bench (yêu cầu dạng kịch bản Gherkin) và DevBench (yêu cầu dạng PRD). Do đó báo cáo không đo hiệu quả của công cụ trên dự án của công ty.

**Khoảng cách giữa đầu vào thí nghiệm và tài liệu thật.** Kịch bản Gherkin có cấu trúc Given/When/Then; tài liệu RF thật của bộ phận có thể khác về định dạng và mức chi tiết. Nhóm không đối chiếu được hai loại (việc này đã bỏ vì cùng lý do bảo mật). Phần DevBench, với đầu vào là PRD dạng văn xuôi, chỉ thu hẹp một phần khoảng cách này. Chương 7 bàn thêm.

**Phỏng vấn.** Chỉ có một buổi phỏng vấn chung với hai người, và nội dung về công cụ chủ yếu từ một người (P1, người phát triển chính công cụ); nhóm không phỏng vấn thêm. Biên bản là ghi chép của người phỏng vấn, không có câu trích nguyên văn; ngoài số dự án dùng công cụ, các số ở mục 1.3 là khoảng ước lượng hoặc đơn vị thô (ngày công, tuần), không phải số đo. Mã chủ đề do AI đề xuất và một người duyệt, nên không có số đồng thuận. Kết quả ở mục 1.3–1.5 mô tả cách bộ phận, qua P1, thấy quy trình, không khái quát cho cả bộ phận hay công ty.

**Nguồn [H].** Một số ý ở mục 1.3–1.5 (một câu về hiện trạng; ai chạy bộ kiểm chứng, xử lý ngoại lệ, vòng review theo cổng) dựa trên trả lời bổ sung của Hoàng, ghi là [H], không phải lời P1. Hoàng vừa là người phỏng vấn, vừa là nguồn [H], vừa viết luật UTQ-01 của công cụ, nên các ý [H] là hiểu biết nội bộ của một người có lợi ích gắn với kết quả, chưa được bộ phận xác nhận độc lập.

**Đánh giá tại bộ phận.** Nhóm không làm thí nghiệm trên dự án của công ty vì thoả thuận bảo mật (NDA). Thay vào đó, người phát triển công cụ (P1) đánh giá gói kết quả của lượt xác nhận trên repo mã nguồn mở và trả lời phiếu ngày 16/12/2026 (mục 6.4), và báo cáo gọi kết quả phiếu là "ý kiến ban đầu". P1 vừa là người phát triển chính công cụ, vừa là người chấm phiếu duy nhất, nên đây là ý kiến ban đầu của một người có lợi ích gắn với công cụ, không phải xác nhận độc lập. Theo bốn mức triển khai của học phần: đề tài không dùng dữ liệu của doanh nghiệp; nhóm không làm thí nghiệm trên dự án của công ty; có người dùng thực tế tham gia, ở quy mô một người. Ngày 18/12/2026 trưởng bộ phận ký biên bản ghi nhận, chọn mức "đã hoặc đang áp dụng vào quy trình" tính từ 15/12/2026, với phạm vi hẹp: chỉ cổng 1 có mã trong công cụ, ở mức gợi ý; cổng 2–4 mới có đặc tả và đề xuất vị trí trong quy trình; chủ repo công cụ gộp phần dùng được của PR ngày 24/12/2026, sau khi biên bản được ký (mục 6.4.4, mục 8.5). Mức này là bộ phận tự đánh giá, không phải số đo hiệu quả trên dự án của công ty.
