# Nghiên cứu liên quan (TASK WS2, Việc 1; BG-01)

Người làm: Nguyễn Thị Thu Hiền. Ngày: 23/11/2026; cập nhật 07/12/2026 (BG-01), 10/12/2026 (BG-06), 12/12/2026 (ghép 6 bài Thuỳ Anh), 13/12/2026 (đọc lại [10], [14], [16]), 15/12/2026 (thêm preprint Ma & Eisty).

Trạng thái: **bản hợp nhất** — thay cho `related_work_draft.md` (đã bỏ ngày 07/12/2026). File gồm bản viết (mục 1–4), bảng đối chiếu RQ (mục 5) và danh mục bài kèm nguồn kiểm chứng (phụ lục A).

Thay đổi ngày 07/12/2026 theo BG-01 (`BAN_GIAO.md`): bỏ hẳn RQ4 cũ (lan truyền thay đổi yêu cầu, E3); nối khoảng trống của mảng đặc tả UT và triển khai trong công nghiệp với RQ4 mới đã được Hoàng duyệt 07/12/2026. Bộ RQ dùng trong file là bộ chốt ngày 07/12/2026.

Quy ước:

- Trích dẫn dùng khoá trong `refs.bib` (47 mục: 42 mục đã đối chiếu Crossref và arXiv API, 5 mục thêm ngày 23/12/2026 từ OpenAlex).
- "Nguồn tóm tắt" ở phụ lục A ghi AI dựa vào đâu để viết câu đóng góp: `abstract arXiv`, `paper` (toàn văn Hiền gửi), hoặc `chỉ tên bài` (chưa có tóm tắt, phải đọc rồi viết lại).
- Trích bản đăng tạp chí; bản arXiv chỉ để đọc miễn phí và có thể khác bản đăng.
- Theo `AGENTS.md` quy tắc 9: gọi đối tác là "công ty", gọi công cụ là "công cụ BA tạo sinh".

---

Phần này đi qua bốn mảng nghiên cứu mà đề tài dựa vào. Mảng thứ nhất là thông tin mà bộ sinh test được thấy. Mảng thứ hai là sinh test và đặc tả kiểm thử từ yêu cầu. Mảng thứ ba là cách đo chất lượng của test, kèm tín hiệu truy vết dùng cho chỉ số API F1. Mảng cuối là đặc tả UT và triển khai trong công nghiệp. Mỗi mảng kết thúc bằng khoảng trống mà một câu hỏi nghiên cứu (RQ) của đề tài nhắm tới.

## 1. Bộ sinh test được thấy gì

Tổng quan của Liang et al. \cite{liang2026llmtestgen} trên 95 nguồn xếp các nghiên cứu sinh test bằng mô hình ngôn ngữ lớn (LLM) theo bốn chiều: mục tiêu kiểm thử, thông tin mô hình được thấy khi sinh, cơ chế sinh, và bằng chứng chất lượng. Bài có hai nhận xét làm nền cho đề tài. Thứ nhất, các loại bằng chứng không thay thế được cho nhau: một test chạy được, phủ nhiều code hay khớp với bản cài đặt tham chiếu vẫn chưa chứng tỏ oracle của nó đúng với yêu cầu. Thứ hai, khi bộ sinh được xem code, nó có thể chép hành vi của code, kể cả hành vi sai, vào oracle. Đề tài lấy chiều "thông tin được thấy" làm biến thao tác duy nhất.

Phần lớn nghiên cứu sinh unit test cho bộ sinh xem code. Walczak et al. \cite{walczak2026impact} thấy thêm docstring cải thiện rõ độ đủ của test, còn thêm toàn bộ cài đặt chỉ lợi ít hơn; cách nhắc chain-of-thought đạt tới 96,3% branch coverage nhưng mutation score trung bình chỉ 57%. MuTAP \cite{dakhel2024effective} đưa các mutant còn sống vào prompt để LLM sinh thêm test bắt được chúng. A3Test \cite{alagarsamy2024a3test} bổ sung kiến thức về assertion và kiểm tra chữ ký test, làm số test đúng tăng 147% so với AthenaTest. Cả ba bài đều coi code là đầu vào đương nhiên và code đó là đúng.

Hai nghiên cứu gần đây bỏ giả định code đúng. Huang et al. \cite{huang2026incorrect} so năm kiểu prompt trên 11 LLM, từ chỉ có mô tả bài toán tới mô tả kèm code đúng hoặc code sai. So với mô tả kèm code sai, mô tả kèm code đúng làm độ chính xác của test cao hơn 57%, độ phủ cao hơn 12% và tỷ lệ phát hiện lỗi cao hơn 24%. Trên 41 ví dụ thực tế từ BugsInPy và SWE-Bench, test sinh từ code sai phát hiện lỗi kém hơn 47%. Chỉ có mô tả cũng nằm trong nhóm cho độ chính xác cao nhất, nên tác giả khuyên chỉ đưa mô tả khi không chắc code đúng.

Zhao et al. \cite{zhao2026misguidance} chỉ ra rằng Huang et al. coi mọi test đạt trên bản lỗi là bị dẫn sai, trong khi hơn 90% số test đó cũng đạt trên bản đã sửa. Hai tác giả định nghĩa lại: test bị dẫn sai là test đạt trên bản lỗi nhưng hỏng trên bản đã sửa, tức oracle đã chép hành vi lỗi. Trên 318 phương thức lỗi của Defects4J, đưa code lỗi thay cho bản đã sửa làm số test bị dẫn sai tăng từ trung bình 16,46 lên 137,69, và số test phát hiện lỗi giảm từ 304,08 xuống 104,15. Cách khắc phục của bài là thay code bằng một docstring đặc tả do LLM sinh từ chính code đó: số test phát hiện lỗi tăng lên 186,77, trong khi đặt docstring cạnh code chỉ được 121,92.

**Khoảng trống → RQ2, E1+.** Các bài trên đều sinh unit test cho từng hàm, với đầu vào là đề bài lập trình hoặc một phương thức kèm ngữ cảnh lớp. Chưa bài nào đo cùng hiện tượng khi agent làm việc trên cả kho mã, chạy được code trong lúc sinh, và kết quả mong đợi lẽ ra phải lấy từ kịch bản yêu cầu. RQ2 hỏi: cho agent thấy code thì khả năng phát hiện lỗi và tỷ lệ oracle sai thay đổi ra sao, kể cả khi code đã bị cài lỗi. Kết quả của Zhao et al. về đặc tả cũng gợi ra câu hỏi E1+: đặc tả UT do công cụ BA tạo sinh, vốn sinh từ yêu cầu chứ không từ code, có giúp test bắt lỗi tốt hơn không.

## 2. Sinh test và đặc tả kiểm thử từ yêu cầu

Sinh test từ yêu cầu ngôn ngữ tự nhiên là hướng nghiên cứu lâu đời. Ánh xạ hệ thống của Navarro và Ibarra \cite{navarro2026automatic} trên 61 nghiên cứu sơ cấp (2004–2024) cho thấy đầu vào chủ yếu là yêu cầu viết tự do và mức tự động hoá phần lớn chỉ trung bình. Chỉ số hay được báo nhất là precision, mà các bài định nghĩa là tỷ lệ test đúng cú pháp; mutation score chỉ xuất hiện ở 6 bài, và 9 trên 13 bài có dùng LLM chỉ được đánh giá trên dự án học thuật. Trước khi có LLM, CiRA \cite{fischbach2023automatic} trích các câu điều kiện trong yêu cầu để sinh tập test nghiệm thu tối thiểu, sinh được 71,8% trong 578 test viết tay ở ba đối tác công nghiệp và tìm thêm 80 test bị bỏ sót. Alagarsamy et al. \cite{alagarsamy2025enhancing} tinh chỉnh GPT-3.5 để sinh test từ văn bản yêu cầu, đạt 67,09% khớp yêu cầu và 61,7% code coverage, nhưng không đo khả năng diệt mutant.

BDD đưa yêu cầu về dạng kịch bản Given–When–Then. Ánh xạ hệ thống 166 bài của Binamungu và Maro \cite{binamungu2023bdd} chỉ ra hai thiếu hụt: ít nghiên cứu có góc nhìn công nghiệp, và rất thiếu thước đo chất lượng cho đặc tả BDD. Hassani et al. \cite{hassani2026law} cho 10 người đánh giá 60 kịch bản Gherkin do LLM sinh từ quy định an toàn thực phẩm; điểm cao ở cả năm tiêu chí nhưng vẫn có thiếu sót, chi tiết bịa và ý định lẫn lộn. Ferreira et al. \cite{ferreira2025acceptance} làm trọn chuỗi trong công nghiệp: từ user story sinh kịch bản Gherkin, rồi từ kịch bản và HTML của trang sinh script Cypress. Trên 50 test case, 60% phản ánh đúng kịch bản ngay từ đầu và 92% sau khi thêm ngữ cảnh hoặc sửa nhỏ; phần còn lại hỏng vì thiếu ngữ cảnh, lỗi nhỏ hoặc lỗi phức tạp phải viết tay.

Một hướng khác sinh đặc tả kiểm thử thay vì code test. Milchevski et al. \cite{milchevski2025multistep} xây trợ lý sinh đặc tả kiểm thử mức hệ thống trong ngành ô tô, đi qua các sản phẩm trung gian như kỹ sư test vẫn làm: thiết kế test, kịch bản, mục đích test, rồi đặc tả gồm tiền điều kiện, các bước và kết quả mong đợi. Thêm ví dụ đặc tả tương tự làm ROUGE-L tăng khoảng 30 điểm, nhưng BERTScore và điểm do LLM chấm tăng ít hơn nhiều; người dùng ước lượng tiết kiệm 30–40% thời gian. Đặc tả sinh ra được so với tài liệu lịch sử và được người dùng chấm, không được chạy thành test.

Về oracle sinh từ yêu cầu, Ma và Eisty \cite{ma2026requirements} sinh oracle Java trực tiếp từ yêu cầu nghiệp vụ viết tay trên 10 lỗi thật của Defects4J Lang, không cho mô hình thấy mã nguồn hay cặp vào–ra ví dụ; oracle sinh ra khớp yêu cầu tốt hơn khớp hành vi hệ thống đang kiểm, độ chính xác dao động mạnh theo lỗi và mô hình, còn quan hệ với độ kỹ thuật hay độ mơ hồ của yêu cầu chưa rõ (nghiên cứu thí điểm, preprint). Req2Test-Bench \cite{qi2026req2test} là bài duy nhất trong mảng này chấm test sinh từ yêu cầu bằng khả năng phát hiện lỗi. Benchmark có 5.086 instance lấy từ artefact BDD của 8 dự án mã nguồn mở. Agent nhận một kịch bản Gherkin cùng chữ ký các hàm cần kiểm (thân hàm bị che), phải sinh test hoàn chỉnh, và đạt kill-complete khi test diệt mọi mutant mà test gốc của lập trình viên diệt được. Cấu hình tốt nhất cho test chạy đạt ở 82,8% instance nhưng chỉ 33,8% đạt kill-complete. DevEval \cite{li2024deveval} mở rộng đánh giá ra cả vòng đời phát triển, từ thiết kế tới kiểm thử nghiệm thu và kiểm thử đơn vị, với chuỗi tài liệu gần với chuỗi tài liệu thiết kế của công ty.

**Khoảng trống → RQ1, E1+.** Ngoài Req2Test-Bench, test và đặc tả sinh từ yêu cầu chỉ được đánh giá bằng độ đúng cú pháp, độ giống tài liệu có sẵn hoặc cảm nhận của người dùng; khi test hỏng, nguyên nhân mới được phân loại thô \cite{ferreira2025acceptance}. Req2Test-Bench thì chỉ có một chế độ thông tin. RQ1 hỏi: khi đặc tả được chuyển thành test chạy được, test đạt điều kiện nghiệm thu tới đâu, và hỏng ở bậc nào trên thang sinh → biên dịch → gắn bước → thực thi → assertion → đạt. E1+ đánh giá đặc tả UT do công cụ BA tạo sinh bằng kill-completeness thay vì độ giống tài liệu.

## 3. Đo chất lượng của test

Độ phủ cho biết code đã chạy qua, không cho biết kết quả đã được kiểm. Schwartz et al. \cite{schwartz2018investigating} chạy bộ test của lập trình viên có độ phủ câu lệnh từ 80% trở lên trên 163.919 mutant của 10 chương trình Java và thấy tỷ lệ diệt khác nhau rõ theo loại lỗi; các loại khó diệt chủ yếu làm sai trạng thái bên trong bằng một giá trị sai, nên muốn bắt được thì oracle phải đủ mạnh. Zhu et al. \cite{zhu2021kill} nhìn từ phía code sản phẩm: trên 6 dự án Java, các chỉ số về khả năng quan sát, nhất là việc test có gọi trực tiếp phương thức hay không, tương quan với mutation score mạnh hơn hẳn các chỉ số chất lượng code thông thường. Ba et al. \cite{ba2026metamorphic} chỉ ra cùng giới hạn của độ phủ trong kiểm thử biến hình và đề xuất Metamorphic Coverage, chỉ tính phần code mà một trong hai lần chạy của cặp đầu vào đi qua; chỉ số này nhạy hơn line coverage 4 lần, trùng chỗ sửa của 50 trên 64 lỗi thật và rẻ hơn mutation testing 359 lần.

Với test do LLM sinh, Zhao et al. \cite{zhao2026coverage} lặp lại hai nghiên cứu kinh điển về quan hệ giữa độ phủ, mutation score và khả năng phát hiện lỗi thật, trên hơn 100.000 test do 11 LLM sinh cho Defects4J. Kết luận khác với test do người viết. Khi code đưa vào là bản đúng và so giữa các mô hình, độ phủ và raw mutation score tương quan vừa tới mạnh với tỷ lệ phát hiện lỗi thật. Trong cùng một mô hình, tương quan yếu. Khi code đưa vào đã có lỗi, độ phủ không còn cho biết test có bắt được lỗi đó hay không. Tác giả nêu bối cảnh sinh test từ đặc tả ngôn ngữ tự nhiên mà không thấy cài đặt là hướng cần kiểm tiếp.

Về phương pháp, tổng quan của Papadakis et al. \cite{papadakis2019mutation} trên hơn 400 bài đưa ra bảy điểm thực hành tốt khi dùng mutation trong thí nghiệm có kiểm soát, trong đó có giải thích lựa chọn toán tử và bộ test, kiểm soát mutant dư thừa, và nói rõ có dựa vào giả định chương trình sạch hay không. Đề tài dựa vào giả định này, vì test được chấm trên code đúng trước khi chạy trên mutant.

**Khoảng trống → RQ3.** Quan hệ giữa độ phủ và khả năng diệt mutant đã được nghiên cứu với test do người viết và với test do LLM sinh từ code, nhưng chưa với test do agent sinh từ kịch bản yêu cầu khi không thấy cài đặt. RQ3 hỏi: trong các test đã chạy đạt, Pass và độ phủ có dự báo được KillComplete không. E1 dùng một mô hình, nên kết quả tương quan yếu trong cùng mô hình của \cite{zhao2026coverage} là mốc để so. Đề tài dự kiến mượn ý so sánh cặp lần chạy của \cite{ba2026metamorphic}, đặt lần chạy trên mã gốc cạnh lần chạy trên mutant, để tách mutant sống sót vì test không chạy tới (ứng với \cite{zhu2021kill}) với mutant sống sót vì test chạy tới mà không kiểm (ứng với \cite{schwartz2018investigating}).

### 3.1. Truy vết như tín hiệu phụ cho RQ1

Truy vết cho biết test đang kiểm yêu cầu nào. REST-at \cite{leonquinstedt2026restat} dùng LLM khôi phục liên kết giữa yêu cầu và test thủ công mức hệ thống, so năm mô hình trên hai bộ dữ liệu có sẵn liên kết đúng. F1 đạt khoảng 93–98% trên bộ dữ liệu công nghiệp có quy chuẩn viết tài liệu, nhưng chỉ 57–79% trên bộ còn lại; cách viết prompt và độ mơ hồ của yêu cầu ảnh hưởng mạnh hơn kích thước mô hình. Liang et al. \cite{liang2026llmtestgen} cũng đề nghị truy vết trọn chuỗi từ yêu cầu tới assertion để quy được lỗi về đúng bước biến đổi.

Ở chiều từ test tới code, NameRTS \cite{wang2026namerts} chọn test hồi quy cho Python bằng một đồ thị nối tên định danh với phần tử code: một test được chọn khi từ các tên nó dùng đi tới được phần tử bị sửa, không cần dựng call graph. Trên 500 commit của 10 dự án, công cụ bỏ qua 69,90% file test mà vẫn an toàn ở 99,6% commit. Đề tài không làm chọn test hồi quy nhưng kế thừa ý nối test với code qua tên: chỉ số API F1, so các hàm mà test sinh ra gọi với các hàm mà test gốc gọi, được đặt cạnh Coverage Jaccard vì tên được gọi phản ánh ý định của test sát hơn các dòng được chạy qua.

Bài không dẫn tới một RQ riêng: liên kết sẵn có được dùng để tính API F1 cho RQ1. Hướng lan truyền thay đổi yêu cầu (E3 cũ) đã ra khỏi phạm vi đề tài.

## 4. Đặc tả UT và triển khai trong công nghiệp

Mảng này gồm những công cụ sinh đặc tả và test đã được dùng thật trong công ty: Milchevski et al. \cite{milchevski2025multistep}, Ferreira et al. \cite{ferreira2025acceptance} và CiRA \cite{fischbach2023automatic} (mô tả cách sinh ở mục 2). Điểm đáng chú ý là cách các bài đánh giá kết quả sinh ra. Milchevski et al. so đặc tả sinh ra với đặc tả lịch sử bằng ROUGE-L, BERTScore và điểm do LLM chấm, rồi hỏi 10 kỹ sư trong 87 lượt chạy; người dùng ước lượng tiết kiệm 30–40% thời gian, nhưng đó là ước lượng chủ quan chứ không phải thời gian đo. Ferreira et al. đối chiếu tay từng test case với kịch bản Gherkin, báo chi phí 0,12 € cho mỗi script, và hỏi 16 lập trình viên cùng Scrum Master; chỉ một test trượt tình cờ chỉ ra lỗi thật của ứng dụng. CiRA đánh giá bằng tỷ lệ sinh được trong bộ test viết tay và số test bổ sung.

Các bài về đặc tả BDD cũng cho thấy cùng khoảng trống. Binamungu và Maro \cite{binamungu2023bdd} chỉ ra trong 166 bài rất thiếu thước đo chất lượng cho đặc tả BDD và ít nghiên cứu có góc nhìn công nghiệp. Hassani et al. \cite{hassani2026law} cho 10 người chấm 60 kịch bản Gherkin do LLM sinh; điểm cao ở cả năm tiêu chí nhưng vẫn có thiếu sót, chi tiết bịa và ý định lẫn lộn, nên vẫn cần người duyệt.

Ở quy mô công nghiệp, ACH \cite{harman2025mutation} sinh ít mutant nhắm đúng lỗi chưa bị bắt theo một vấn đề quan tâm rồi sinh test diệt chúng; áp trên 10.795 lớp Kotlin Android thuộc 7 nền tảng của Meta, hệ thống sinh 9.095 mutant và 571 test. ChatUniTest \cite{chen2024chatunittest} thêm vòng generation–validation–repair, còn IntUT \cite{nan2025intut} đưa test intention gồm đầu vào, hành vi mock và kết quả mong đợi vào prompt, tăng 94% branch coverage trên ba dự án Java công nghiệp.

Về oracle, Barr và cộng sự \cite{barr2015oracle} đặt bài toán phân biệt hành vi mong đợi với hành vi quan sát được. Wang và cộng sự \cite{wang2026reag} sinh oracle nghiệm thu từ yêu cầu cho phần mềm dựa trên LLM, đạt điểm chất lượng 3,91/5 trên một case study công nghiệp. Về phương pháp, Runeson và Höst \cite{runeson2009guidelines} là khung cho case study ở chương 4.

> **BG-06 đã ghép (12/12/2026):** sáu bài `alshahwan2024testgen` (TestGen-LLM), `schafer2024empirical` (TestPilot), `mundler2024swtbench` (SWT-Bench), `dinella2022toga` (TOGA), `konstantinou2024oracles` và `bodicoat2025oracle` đã có tóm tắt và câu nối RQ ở mục 10; nguồn: `work/WS3-thuyanh/bg06_doc_bai.md`.

**Khoảng trống → RQ4.** Các bài trong mảng này đánh giá đặc tả và test do LLM sinh bằng độ giống tài liệu lịch sử, điểm do LLM chấm, cảm nhận và ước lượng thời gian của người dùng, hoặc bằng coverage và Pass trên bộ test có sẵn. Chưa bài nào chạy đặc tả UT thành test rồi chấm bằng khả năng diệt đúng tập mutant mà test gốc diệt được, hoặc đo cả lợi ích lẫn chi phí của các cổng kiểm chứng trên test BDD ở mức kho mã và hỏi ý kiến của chính những người phụ trách công cụ (sửa 23/12: ReqTestAgent đã báo chi phí của vòng phản hồi mutant ở mức hàm, xem `work/WS1-hoang/tim-bo-sung/README.md`). RQ4 hỏi: đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao.

## 5. Tóm tắt: mỗi RQ đã có gì, còn thiếu gì

| Câu hỏi | Đã có | Còn thiếu |
|---|---|---|
| RQ1 | Test và đặc tả sinh từ yêu cầu, chấm bằng cú pháp, độ giống tài liệu, cảm nhận người dùng \cite{navarro2026automatic, ferreira2025acceptance, milchevski2025multistep}; một benchmark chấm bằng kill-completeness \cite{qi2026req2test} | Hỏng ở bậc nào trên thang kết quả |
| E1+ | Đặc tả sinh từ code giúp test bắt lỗi ở mức hàm \cite{zhao2026misguidance} | Đặc tả UT sinh từ yêu cầu, với agent trên cả kho mã |
| RQ2 | Code sai làm oracle chép lỗi khi sinh unit test từ code \cite{huang2026incorrect, zhao2026misguidance} | Cùng hiện tượng khi đầu vào là kịch bản yêu cầu và agent chạy được code |
| RQ3 | Quan hệ độ phủ, mutation, lỗi thật với test do người viết \cite{schwartz2018investigating, zhu2021kill} và test do LLM sinh từ code \cite{zhao2026coverage} | Test sinh từ yêu cầu khi không thấy cài đặt, đo bằng KillComplete |
| RQ4 | Đặc tả và test do LLM sinh được đánh giá trong công nghiệp bằng độ giống tài liệu, người chấm, cảm nhận và ước lượng thời gian của người dùng \cite{milchevski2025multistep, ferreira2025acceptance, hassani2026law}, hoặc bằng coverage và Pass trên bộ test có sẵn \cite{harman2025mutation, nan2025intut}; đặc tả BDD thiếu thước đo chất lượng \cite{binamungu2023bdd} | Đặc tả UT chạy thành test, chấm bằng KillComplete, kèm chi phí bộ kiểm chứng và đánh giá của người phụ trách công cụ |

---

## Phụ lục A. Danh mục bài, nguồn kiểm chứng

Metadata (tên bài, tác giả, tạp chí, tập, trang, năm) đã đối chiếu tự động với Crossref (11 DOI) và arXiv API (9 id) ngày 23/11/2026; tất cả khớp với danh sách đầu vào. Riêng [15], Crossref không ghi tác giả và tập; tác giả lấy từ bản preprint (xem ghi chú ở bài đó). Nhóm 0–5 là nền phương pháp; nhóm 6 và 8 là nguồn cho mảng RQ4 ở mục 4; nhóm 7 dùng cho tín hiệu truy vết ở mục 3.1; nhóm 9 dùng cho RQ2, RQ3; nhóm 10 là 12 bài bổ sung của BG-06 (oracle, sinh test công nghiệp, phương pháp), metadata đối chiếu ngày 10/12/2026.

## Nhóm 0. Ba bài gốc nhóm đã đọc

Ba bài trong sheet "Ý hiểu về 3 paper research" (bản PDF Hiền gửi ngày 23/11/2026). Nguồn tóm tắt: paper.

Trong danh mục chung, [1]–[3] là ba bài này và [4]–[5] là hai benchmark ở nhóm 1 (Hiền xác nhận ngày 23/11/2026); 11 bài ScienceDirect là [6]–[16].

- [x] **Liang et al., LLM-Based Test Generation: Information Sources, Generation Strategies, and Quality Evidence (2026)** — `liang2026llmtestgen`, arXiv:2610.05001 (preprint, chưa có DOI).
  - Đóng góp: tổng quan dạng tường thuật có cấu trúc trên 95 nguồn (tới 29/9/2026). Bài xếp các nghiên cứu theo bốn chiều: mục tiêu và sản phẩm kiểm thử, thông tin được dùng lúc huấn luyện và lúc sinh, cơ chế sinh, và bằng chứng chất lượng. Luận điểm chính: chạy được, độ phủ, khớp với bản tham chiếu, phát hiện lỗi và không bác bỏ cài đặt hợp lệ là các loại bằng chứng khác nhau, không gộp thành một điểm.
  - Liên hệ: khung trực tiếp cho thiết kế của đề tài. E1 (A giấu code so với B thấy code) là thay đổi "thông tin được dùng lúc sinh". E2 (B cài lỗi) đúng là câu hỏi mà bài gọi là tác động của code sai lên oracle (mục 7.3). Việc đề tài lấy KillComplete thay vì chỉ Pass khớp với lập luận "chạy được không phải là oracle đúng" (mục 7.1). A+ tương ứng với nguồn gốc đặc tả (specification provenance).
- [x] **Ba, Jiang, Rigger, Metamorphic Coverage (PACMSE 3, ISSTA 2026)** — `ba2026metamorphic`, doi:10.1145/3832104, arXiv:2508.16307.
  - Đóng góp: đề xuất Metamorphic Coverage (MC), tức phần code chỉ một trong hai đầu vào của một cặp kiểm thử biến hình chạy qua (hiệu đối xứng độ phủ). Trên 5 phương pháp kiểm thử biến hình (SQLite, DuckDB, TVM, Z3, CVC4): phần MC đo được trùng chỗ sửa của 50/64 lỗi thật; MC nhạy hơn line coverage 4 lần (hệ số biến thiên); tốn ít thời gian hơn mutation testing 359 lần; dùng MC dẫn hướng fuzzing tìm thêm 41% lỗi so với dẫn hướng bằng code coverage.
  - Liên hệ: cùng câu hỏi với RQ3. Độ phủ thông thường không phân biệt được bộ test mạnh và yếu, còn mutation thì đắt; đề tài cũng thấy Pass cao mà KillComplete thấp, và chi phí chấm mutation là đường găng. Ý "so sánh hai lần chạy theo cặp" cũng gần với thiết kế cặp E2 và E2ctrl.
  - Ghi chú: bài ghi "64 lỗi" ở bảng 2 và tóm tắt nhưng "65 bug fixes" ở đoạn ngay dưới bảng. Nếu trích số thì dùng 50/64 như bảng.
- [x] **Wang, Pradel, Liu, Names Are All You Need: Effective and Safe Regression Test Selection for Python (2026)** — `wang2026namerts`, arXiv:2605.25356 (arXiv ghi "Accepted at ISSTA 2026"; chưa có DOI, Hiền kiểm lại trước khi nộp).
  - Đóng góp: NameRTS chọn test hồi quy cho Python bằng đồ thị hai phía giữa tên định danh và phần tử code, coi việc chọn test là bài toán khả đạt, không cần dựng call graph. Bài thêm hai cách cắt tỉa dùng dữ liệu chạy trước và ngữ cảnh. Trên bộ dữ liệu mới có ground truth (500 commit, 10 dự án Python), NameRTS bỏ qua 69,90% file test, giảm 45,59% thời gian và an toàn ở 99,6% commit, so với 76,6% của BabelRTS.
  - Liên hệ: gián tiếp. Bài cho thấy phân tích tĩnh trên Python khó vì kiểu động và cơ chế import, nên dùng xấp xỉ bảo thủ kết hợp dữ liệu chạy; python-docx của đề tài cũng là Python. Ý chọn test theo phụ thuộc có thể dùng để giảm chi phí chấm mutation (chỉ chạy test chạm tới code bị đột biến). Bài không nói về sinh test bằng LLM.

## Nhóm 1. Benchmark sinh test từ yêu cầu và đánh giá LLM trên vòng đời phần mềm

Hai benchmark đề tài dùng (`PLAN.md` mục 2).

- [x] **Req2Test-Bench** — `qi2026req2test`, arXiv:2610.36584. Nguồn tóm tắt: abstract arXiv.
  - Đóng góp: benchmark 5.086 instance lấy từ artefact BDD của lập trình viên trong 8 dự án mã nguồn mở. Agent nhận yêu cầu Gherkin và giao diện cần kiểm, phải sinh test hoàn chỉnh; đo bằng kill-completeness (diệt mọi mutant mà test gốc diệt). Cấu hình tốt nhất pass 82,8% nhưng chỉ 33,8% kill-complete.
  - Liên hệ: xương sống định lượng của đề tài (E1, E1+, E2). Chỉ số chính KillComplete lấy từ bài này.
- [x] **DevEval** — `li2024deveval`, arXiv:2403.08604. Nguồn tóm tắt: abstract arXiv.
  - Đóng góp: đánh giá LLM trên cả vòng đời phát triển (thiết kế, dựng môi trường, cài đặt, kiểm thử nghiệm thu, kiểm thử đơn vị), bốn ngôn ngữ; các LLM hiện tại, kể cả GPT-4, chưa giải được các bài này.
  - Liên hệ: đề tài dùng 5 repo Java của DevEval làm case study nhỏ cho công cụ BA tạo sinh.

## Nhóm 2. Sinh unit test bằng LLM và học sâu (đầu vào là code)

- [x] **[6] Walczak, Tomalak, Laskowski (JSS 237, 2026)** — `walczak2026impact`, doi:10.1016/j.jss.2026.112834, arXiv:2507.14256. Nguồn tóm tắt: abstract arXiv.
  - Đóng góp: đo ảnh hưởng của ngữ cảnh code (docstring, toàn bộ cài đặt) và chiến lược prompt tới chất lượng unit test do nhiều họ LLM sinh. Docstring cải thiện rõ độ đủ; thêm toàn bộ cài đặt chỉ lợi ít hơn; chain-of-thought cho kết quả tốt nhất (tới 96,3% branch coverage, mutation score trung bình 57%).
  - Liên hệ: gần nhất với RQ2 / E1 (A giấu code so với B thấy code): bài đo tác dụng của việc cấp thêm cài đặt, nhưng là kiểm thử hộp trắng, không xuất phát từ yêu cầu.
- [x] **[8] Moradi Dakhel et al. (IST 171, 2024)** — `dakhel2024effective`, doi:10.1016/j.infsof.2024.107468, arXiv:2308.16557. Nguồn tóm tắt: abstract arXiv.
  - Đóng góp: MuTAP đưa các mutant còn sống vào prompt để LLM sinh test bắt lỗi tốt hơn; phát hiện thêm tới 28% đoạn code lỗi do người viết, mutation score 93,57% trên code lỗi tổng hợp.
  - Liên hệ: dùng mutation testing làm thước đo và tín hiệu như đề tài; bài cũng nêu coverage tương quan yếu với khả năng bắt lỗi (RQ3).
- [x] **[9] Alagarsamy, Tantithamthavorn, Aleti (IST 176, 2024)** — `alagarsamy2024a3test`, doi:10.1016/j.infsof.2024.107565, arXiv:2302.10352. Nguồn tóm tắt: abstract arXiv.
  - Đóng góp: A3Test sinh test case bằng học sâu, bổ sung kiến thức về assertion và bước kiểm tra tên, chữ ký test; trên 5.278 focal method của Defects4J sinh đúng nhiều hơn AthenaTest 147%.
  - Liên hệ: nhấn mạnh assertion (oracle) là chỗ yếu của test sinh tự động; đề tài đo đúng chỗ này ở E2 (test có chép lỗi vào oracle không).

## Nhóm 3. Sinh test từ yêu cầu ngôn ngữ tự nhiên

- [x] **[7] Alagarsamy et al. (JSS 230, 2025)** — `alagarsamy2025enhancing`, doi:10.1016/j.jss.2025.112531, arXiv:2402.11910. Nguồn tóm tắt: abstract arXiv.
  - Đóng góp: tinh chỉnh GPT-3.5 và thiết kế prompt cho bài toán sinh test từ văn bản yêu cầu (bối cảnh TDD); trên năm dự án mã nguồn mở đạt 78,5% đúng cú pháp, 67,09% khớp yêu cầu, 61,7% code coverage.
  - Liên hệ: cùng hướng "yêu cầu → test" với đề tài, nhưng đo bằng độ khớp yêu cầu và coverage, không đo khả năng diệt mutant.
- [x] **[10] Navarro, Ibarra (IST 189, 2026)** — `navarro2026automatic`, doi:10.1016/j.infsof.2025.107929, không có arXiv. Nguồn tóm tắt: **toàn văn PDF**, đọc lại và viết lại 13/12/2026.
  - Phương pháp: ánh xạ hệ thống theo Petersen trên 5 cơ sở dữ liệu (Scopus, Science Direct, IEEE Xplore, ACM DL, Web of Science); 1.262 bài ban đầu, chọn 61 nghiên cứu sơ cấp (2004–2024); trả lời 16 câu hỏi chủ đề và 4 câu hỏi thư mục học (bibliometric).
  - Kết quả chính: 26% bài ở tạp chí, 74% ở hội nghị; số bài tạp chí tăng từ 2022. Kỹ thuật NLP hay dùng nhất là POS tagging, dependency parsing và tokenization; công cụ hay dùng nhất là Stanford CoreNLP (10 bài), NLTK (6), spaCy (4). Đầu vào chủ yếu là yêu cầu ngôn ngữ tự nhiên và hình thức, user story, use case; phần lớn cách tiếp cận chỉ tự động hoá mức trung bình.
  - Kết quả định lượng: chỉ 9/61 bài dùng kỹ thuật thiết kế test (giá trị biên 4 bài, phân hoạch tương đương, chuyển trạng thái, bảng quyết định); 40/61 bài báo ít nhất một metric, 31 bài báo precision — định nghĩa là tỷ lệ test case đúng cú pháp, 22 bài đạt 80–100%; độ phủ được báo nhiều nhất là độ phủ yêu cầu và độ phủ dòng; mutation score chỉ có 6 bài. Trong 13 bài dùng LLM, 9 bài đánh giá trên dự án học thuật.
  - Liên hệ: RQ1 — cho thấy phần lớn nghiên cứu yêu cầu → test đo cú pháp/precision/coverage, ít đo khả năng bắt lỗi; đề tài đo bằng KillComplete trên dự án thật.
  - Ghi chú: bài ánh xạ hệ thống, số là số đếm chứ không phải quan hệ nhân quả; precision ở đây là "test đúng cú pháp", không phải oracle đúng.

- [x] **[11] Fischbach et al. (JSS 197, 2023)** — `fischbach2023automatic`, doi:10.1016/j.jss.2022.111549, arXiv:2202.00932. Nguồn tóm tắt: abstract arXiv.
  - Đóng góp: CiRA trích các câu điều kiện trong yêu cầu không hình thức để sinh tập test nghiệm thu tối thiểu; case study với ba đối tác công nghiệp, 71,8% trong 578 test viết tay sinh được tự động, và tìm thêm 80 test bị bỏ sót.
  - Liên hệ: sinh test nghiệm thu từ yêu cầu, có đánh giá trong công nghiệp; cũng là một ứng viên cho nhóm 8.

## Nhóm 4. BDD và đặc tả Gherkin

- [x] **[12] Binamungu, Maro (JSS 203, 2023)** — `binamungu2023bdd`, doi:10.1016/j.jss.2023.111749, arXiv:2305.05567. Nguồn tóm tắt: abstract arXiv.
  - Đóng góp: ánh xạ hệ thống 166 bài về BDD (2006–2021); thiếu nghiên cứu có góc nhìn công nghiệp và rất thiếu thước đo chất lượng cho đặc tả BDD.
  - Liên hệ: Req2Test-Bench dựng trên kịch bản Gherkin; bài này giải thích bối cảnh BDD và khoảng trống về thước đo mà đề tài góp một phần.
- [x] **[13] Hassani, Sabetzadeh, Amyot (IST 195, 2026)** — `hassani2026law`, doi:10.1016/j.infsof.2026.108122, arXiv:2508.20744. Nguồn tóm tắt: abstract arXiv.
  - Đóng góp: tựa thí nghiệm có người tham gia: 10 người đánh giá 60 đặc tả Gherkin do Claude và Llama sinh từ quy định an toàn thực phẩm; điểm cao ở cả năm tiêu chí nhưng vẫn có thiếu sót, bịa và lẫn ý định, cần người duyệt.
  - Liên hệ: đặc tả kiểm thử do LLM sinh, đánh giá bằng người; đề tài đánh giá đặc tả UT do công cụ BA tạo sinh bằng cách chạy test (A+). Cũng là ứng viên cho nhóm 6.

## Nhóm 5. Độ đủ của test: coverage và mutation

- [x] **[14] Schwartz et al. (JSS 144, 2018)** — `schwartz2018investigating`, doi:10.1016/j.jss.2018.06.024, không có arXiv. Nguồn tóm tắt: **toàn văn PDF**, đọc lại và viết lại 13/12/2026.
  - Phương pháp: 10 chương trình Java mã nguồn mở (6.000–356.000 dòng), bộ JUnit do lập trình viên viết, độ phủ câu lệnh ≥ 80% (hai chương trình có độ phủ nhánh dưới 80% một chút); dùng MuJava với 19 toán tử truyền thống và 26 toán tử mức lớp (bỏ EOA, IHD vì MuJava không sinh được), tổng 45 loại lỗi; sinh 163.919 mutant (122.985 truyền thống + 40.934 mức lớp), mỗi mutant một lỗi.
  - Phân tích: hồi quy số mutant sinh ra và số bị diệt, tính phần dư studentized; điểm |residual| ≥ 2 là outlier ở mức 95%.
  - Kết quả: AORB và ROR bị diệt nhiều hơn kỳ vọng; AOIS, PCI, EAM, AODU bị diệt ít hơn kỳ vọng. Ba trong bốn loại bị diệt ít là loại làm hỏng trạng thái bên trong bằng một giá trị sai. Kết luận: độ phủ chỉ cho biết code đã chạy qua; oracle phải kiểm đủ kỹ (nhất là trạng thái bên trong và giá trị biên), nên phải xét độ phủ cùng độ mạnh oracle.
  - Liên hệ: RQ3 — giải thích vì sao test pass/coverage cao vẫn bỏ sót lỗi, tức khoảng cách Pass–KillComplete; đề tài đo KillComplete trên mutant của test gốc. Toán tử MuJava khác bộ mutant của benchmark, nên không so trực tiếp từng loại.
  - Ghi chú: 45 loại lỗi được sinh tự động, không phải lỗi thật; kết quả là thống kê trên 10 chương trình Java, không phải quan hệ nhân quả cho mọi bộ test.
- [x] **[15] Papadakis et al. (Advances in Computers 112, 2019)** — `papadakis2019mutation`, doi:10.1016/bs.adcom.2018.03.015, không có arXiv. **Chương sách**, khai báo `@incollection`. Nguồn tóm tắt: **toàn văn bản preprint** (mutationtesting.uni.lu/survey.pdf, ghi ngày 14/12/2017).
  - Đóng góp: khảo sát hơn 400 bài về mutation testing trong khoảng mười năm. Các nội dung chính:
    - Quan hệ giữa mutant và lỗi thật.
    - Các bài toán cốt lõi: chọn và giảm mutant, mutant tương đương và mutant dư thừa, sinh test từ mutant, giảm chi phí chạy.
    - Công cụ và các hướng mở rộng.
    - Các yếu tố có thể làm sai kết luận của thí nghiệm dùng mutation, trong đó có "subsumed mutant threat": mutant tầm thường hoặc dư thừa làm lệch mutation score.
    - Kết thúc bằng danh sách 7 điểm thực hành tốt khi dùng mutation trong thí nghiệm có kiểm soát: giải thích chọn toán tử, ghi rõ công cụ và phiên bản, kiểm soát mutant dư thừa, giải thích chọn bộ test và kích thước, nói rõ có dựa vào giả định chương trình sạch (Clean Program Assumption) không, lặp thí nghiệm, trình bày kết quả.
  - Liên hệ: nền tảng phương pháp cho việc dùng mutant làm thước đo (KillComplete) và cài mutant (E2). Danh sách 7 điểm dùng được như checklist cho phần phương pháp của báo cáo. Hai điểm áp trực tiếp:
    - Đề tài chấm test trên code đúng rồi chạy trên mutant, tức là dựa vào giả định chương trình sạch, nên cần nêu rõ.
    - Cách benchmark chọn tập mutant (chỉ các mutant mà test gốc diệt được) cần được giải thích trước mối lo về mutant dư thừa.
  - Ghi chú về `refs.bib`:
    - Tác giả lấy từ bản preprint, khớp với BibTeX trên trang chủ mutationtesting.uni.lu.
    - Nhà xuất bản (Elsevier) và trang 275–378 lấy từ Crossref.
    - Tập 112 lấy từ danh sách đầu vào, Crossref không ghi.
    - Đã bỏ trường người biên tập vì không có nguồn nào xác nhận.
    - Nguồn đọc: bản preprint mutationtesting.uni.lu/survey.pdf (Hiền chọn ngày 23/11/2026, không đối chiếu thân bài với bản đăng). Tóm tắt bản đăng (chương 6, Hiền dán) khớp với tóm tắt bản preprint, chỉ khác chính tả và dấu câu. Khi trích vẫn dùng DOI bản đăng.
- [x] **[16] Zhu, Zaidman, Panichella (JSS 173, 2021)** — `zhu2021kill`, doi:10.1016/j.jss.2020.110864, không có arXiv. Nguồn tóm tắt: **toàn văn PDF**, đọc lại và viết lại 13/12/2026.
  - Phương pháp: 6 dự án Java mã nguồn mở, phân tích mức phương thức (106.888 phương thức, chọn 19.790 phương thức có mutant); dùng PIT 1.4.0 với 7 mutator mặc định (Conditionals Boundary, Increments, Invert Negatives, Math, Negate Conditionals, Return Values, Void Method Calls); 106.892 mutant, 62.857 mutant bị diệt; 64 chỉ số chất lượng code có sẵn và 19 chỉ số observability.
  - Kết quả: 64 chỉ số code có sẵn tương quan yếu với mutation score (|ρ| < 0,27); 19 chỉ số observability mạnh hơn nhưng vẫn dưới 0,5. Top 5: `test_distance` (−0,4921), `direct_test_no` (0,4177), `assertion-density` (0,4096), `assertion-McCabe` (0,3956), `assertion_no` (0,3858); `test_distance` đứng đầu ở 5/6 dự án và toàn bộ dữ liệu. Random Forest kết hợp hai nhóm chỉ số dự đoán tốt nhất; `test_distance` là đặc trưng quan trọng nhất.
  - RQ4: từ cây quyết định J48 rút ra 6 "anti-pattern"; phân tích tay 16 đoạn code. Cách sửa: thêm test gọi trực tiếp nếu `test_distance` > 5; thêm assertion nếu `test_distance` ≤ 5; đổi `private` thành `protected`/`public`; đổi hàm `void` thành có giá trị trả về (3 phương thức); thêm getter (1 phương thức). Refactor đơn giản giúp tăng mutation score nhưng có thể phá tính đóng gói.
  - Liên hệ: RQ3 — giải thích vì sao test pass mà vẫn không diệt được mutant: test chỉ gọi qua giao diện công khai, mutant trong code `private`, hàm `void` hoặc chỗ không quan sát được thì khó bị diệt. Bộ mutator mặc định của PIT gần với các loại mutant của E2 (ReturnValue, NegateConditional, MethodCallRemoval), nên dùng làm khung đọc các ca pass mà không diệt.
  - Ghi chú: tác giả coi mọi mutant là không tương đương; phần lớn phương thức có mutation score 0 hoặc 1; kết quả sửa code dựa trên 16 ca phân tích tay, không phải phép kiểm định.

## Nhóm 6. Đặc tả kiểm thử do AI sinh

- [x] **Milchevski et al. (ACL 2025, Industry Track)** — `milchevski2025multistep`, doi:10.18653/v1/2025.acl-industry.11, không có arXiv. Nguồn tóm tắt: **toàn văn PDF**. 
  - Đóng góp: công cụ trợ lý dùng LLM (Llama-3.1-70B) và các agent để sinh đặc tả kiểm thử mức hệ thống từ yêu cầu viết bằng ngôn ngữ tự nhiên, triển khai trong công nghiệp ô tô (Bosch). Công cụ đi theo quy trình của kỹ sư test, qua các sản phẩm trung gian: yêu cầu → thiết kế test (bảng quyết định, sơ đồ luồng, …) → kịch bản → mục đích test → đặc tả (tiền điều kiện, các bước, kết quả mong đợi). Kết quả:
    - Cho thêm ví dụ đặc tả tương tự (lấy theo yêu cầu và mục đích tương tự) tăng ROUGE-L tới khoảng 30 điểm so với zero-shot. BERTScore và điểm do LLM chấm tăng ít hơn nhiều; tác giả hiểu là phần tăng chủ yếu nằm ở văn phong bề mặt.
    - Agent phản tỉnh (reflection) làm kết quả kém đi. Yêu cầu tuân theo ISO 26262 không giúp gì.
    - LLM có xu hướng liệt kê vét cạn mọi tổ hợp, trong khi kỹ sư chỉ chọn các kịch bản liên quan.
    - Khảo sát người dùng (10 kỹ sư, 87 lượt chạy): người dùng ước lượng tiết kiệm 30–40% thời gian.
  - Liên hệ: sát nhất với A+. Chuỗi sinh đặc tả qua các bước trung gian giống cách công cụ BA tạo sinh đi từ yêu cầu xuống đặc tả UT. Bài chỉ đánh giá đặc tả bằng độ giống với đặc tả lịch sử, LLM chấm điểm và cảm nhận của người dùng; không chạy đặc tả thành test, không đo khả năng phát hiện lỗi. Đề tài làm phần còn thiếu: biến đặc tả UT thành test chạy được và đo bằng KillComplete. Bài cũng dùng được cho nhóm 8 (triển khai trong công nghiệp).
  - Ghi chú khi trích:
    - Bài làm ở mức hệ thống, đặc tả bằng ngôn ngữ tự nhiên, không chạy được; đề tài làm ở mức unit test.
    - Con số 30–40% là ước lượng chủ quan của người dùng, không phải thời gian đo.
    - Các ví dụ trong bài là ví dụ tổng hợp, vì dữ liệu gốc là dữ liệu nội bộ.
- Liên quan: [13] (Gherkin do LLM sinh, đánh giá bằng người).

## Nhóm 7. Truy vết yêu cầu tới test

- [x] **Leon-Quinstedt, Lindgren, Yurdakul, Gomes de Oliveira Neto (AST 2026)** — `leonquinstedt2026restat`, doi:10.1145/3793654.3793746, không có arXiv. Bản đăng truy cập mở (CC BY 4.0). Nguồn tóm tắt: **toàn văn PDF bản đăng ACM**.
  - Đóng góp: REST-at, công cụ mã nguồn mở dùng LLM sinh liên kết truy vết giữa yêu cầu (mô tả ngôn ngữ tự nhiên ngắn) và test thủ công mức hệ thống. Công cụ làm cùng một công ty tư vấn kiểm thử (Test Scouts).
    - Cách làm: gửi cho LLM từng yêu cầu một, kèm toàn bộ bộ test; LLM trả về danh sách test kiểm yêu cầu đó. Mã định danh liên kết sẵn có bị xoá khỏi dữ liệu, để mô hình chỉ dựa vào nội dung.
    - Hai câu hỏi nghiên cứu: loại LLM ảnh hưởng thế nào tới chất lượng liên kết (RQ1); thành phần prompt ảnh hưởng thế nào (RQ2).
    - Dữ liệu có sẵn liên kết đúng để đối chiếu:
      - GBGE, của một công ty năng lượng: 40 yêu cầu, 41 test, chỉ 2,8% số cặp có liên kết.
      - BTHS, đặc tả Bluetooth Headset Profile 1.2: 8 yêu cầu, 16 test.
    - So sánh 5 LLM: GPT-3.5, GPT-4, Mistral 7B, Mixtral 8x7B, Llama 3 70B. Mỗi mô hình chạy 30 lần, nhiệt độ 0,1.
    - Kết quả:
      - Trên GBGE, F1 khoảng 93–98% ở mọi mô hình; Llama 3 đạt recall 100%.
      - Trên BTHS, F1 thấp hơn nhiều, khoảng 57–79%.
      - Kích thước mô hình không có ảnh hưởng rõ; Mixtral và Llama 3 ổn định nhất.
      - Cách viết prompt ảnh hưởng mạnh, và mỗi mô hình phản ứng khác nhau (thử 8 mẫu prompt). Ví dụ, GPT-3.5 với một mẫu prompt cho kết quả bằng 0 trên BTHS; chỉ đổi định dạng đầu ra là kết quả thay đổi hẳn.
      - Lỗi thường gặp đến từ yêu cầu và mô tả test viết mơ hồ. Tác giả giải thích kết quả cao trên GBGE là nhờ công ty có quy chuẩn viết yêu cầu và test.
    - Bài còn nêu khó khăn khi triển khai: chi phí, quản trị dữ liệu khi dùng mô hình thương mại, tài liệu thiếu của mô hình mở.
    - Hướng tiếp theo tác giả nêu: truy vết yêu cầu tới mã nguồn, ví dụ unit test.
  - Liên hệ:
    - Bài khôi phục liên kết giữa yêu cầu và test đã có sẵn. Ở đề tài, liên kết được tạo ra ngay khi sinh: mỗi instance của Req2Test-Bench ghép một kịch bản Gherkin với test của nó, và đặc tả UT của công cụ BA tạo sinh có trường `verifies` trỏ về yêu cầu.
    - Cách đối chiếu với liên kết đúng (precision, recall) của bài có thể dùng để kiểm xem test do LLM sinh còn truy vết được về đúng yêu cầu hay không.
    - Bài chỉ đánh giá liên kết có đúng hay không, không đánh giá test có kiểm đúng yêu cầu hay không. Đó là phần đề tài đo bằng KillComplete.
    - Tác giả nêu truy vết tới unit test là hướng tiếp theo; đề tài làm ở đúng mức unit test (đặc tả UT → test chạy được).
    - Nhận xét "yêu cầu mơ hồ gây lỗi truy vết" khớp với Req2Test-Bench (yêu cầu thiếu đặc tả) và Ferreira et al. (chất lượng test phụ thuộc độ rõ của user story).
  - Ghi chú khi trích:
    - Hai bộ dữ liệu rất nhỏ (tổng 48 yêu cầu, 57 test). Tác giả tự nêu đây là giới hạn về khả năng khái quát.
    - Các mô hình là phiên bản chạy trong tháng 5–7/2024.
    - Tên tác giả theo bản đăng ACM, khớp với Crossref ("Nicole Leon-Quinstedt"). Trang research.chalmers.se ghi khác ("Nicole Andrea Quinstedt"); dùng theo bản đăng.

## Nhóm 8. Thực nghiệm trong công nghiệp với test sinh bằng LLM

- [x] **Ferreira, Viegas, Faria, Lima (AST 2025)** — `ferreira2025acceptance`, doi:10.1109/AST66626.2025.00007, arXiv:2504.07244. Nguồn tóm tắt: **toàn văn PDF bản arXiv v1**.
  - Đóng góp: quy trình hai bước sinh test nghiệm thu cho ứng dụng web bằng GPT-4 Turbo, triển khai tại một đối tác ngành ô tô (Critical TechWorks).
    - Bước 1, công cụ AutoUAT: từ tiêu đề và mô tả user story sinh kịch bản nghiệm thu bằng Gherkin.
      - Workshop với 6 product owner: điểm chất lượng trung bình 8/10.
      - Hai tháng dùng trong công ty: 166 lượt dùng, 65 lượt có phản hồi; 62/65 (95%) cho là hữu ích. Có người dùng nhờ công cụ mà nghĩ ra kịch bản lỗi chưa tính tới.
    - Bước 2, công cụ Test Flow: từ user story, kịch bản Gherkin và HTML của trang (đã lược bỏ style, script), sinh script Cypress chạy được. Đánh giá trên 13 user story của một sản phẩm thương mại điện tử, ra 13 script với 50 test case (mỗi kịch bản Gherkin một test case):
      - 100% đúng cú pháp; 60% phản ánh đúng kịch bản Gherkin ngay từ đầu.
      - Trong 50 test case, 31 chạy thành công và 19 chạy không thành công.
      - Phân loại cuối: 60% dùng được ngay, 24% cần thêm ngữ cảnh rồi sinh lại, 8% cần sửa nhỏ (dưới một dòng code), 8% lỗi phức tạp phải viết tay. Sau khi thêm ngữ cảnh và sửa nhỏ, 92% phản ánh đúng kịch bản.
      - Một test trượt đã chỉ ra lỗi thật của ứng dụng: user story và Gherkin yêu cầu nút bị vô hiệu hoá, nhưng ứng dụng lại ẩn nút.
      - Chất lượng test gắn với độ rõ và đủ ngữ cảnh của user story và Gherkin, không gắn với trang cụ thể.
      - Chi phí trung bình 0,12 € cho mỗi script; prompt vào trung bình khoảng 9.500 token.
      - Khảo sát 16 lập trình viên và Scrum Master: phản hồi tích cực, nhưng có băn khoăn về tích hợp CI/CD và bảo mật dữ liệu.
  - Liên hệ:
    - Cùng bối cảnh với đề tài: kịch bản Gherkin, sinh test chạy được, có đối tác công nghiệp.
    - Bước 2 cho LLM xem HTML của trang, tương tự nhánh B của E1 cho xem code.
    - Bài đánh giá test bằng việc đối chiếu tay với kịch bản Gherkin (test có phản ánh đúng kịch bản không) và mức độ hữu ích do người dùng cảm nhận. Bài không đo khả năng phát hiện lỗi một cách có hệ thống; chỉ có một ca tình cờ tìm ra lỗi. Đề tài bổ sung đúng phần này bằng KillComplete.
    - Nhận xét "chất lượng test phụ thuộc độ rõ của user story và Gherkin" khớp với kết luận của Req2Test-Bench rằng yêu cầu thiếu đặc tả gây ra khoảng trống thông tin.
  - Ghi chú khi trích:
    - Tác giả tự nêu các hạn chế: chỉ một công ty có quy trình chất lượng tốt; cỡ mẫu nhỏ (13 user story cho Test Flow); đánh giá trong hai tháng; chỉ 65 trên 166 lượt dùng AutoUAT có phản hồi, nên kết quả có thể nghiêng về phía tích cực.
    - Dữ liệu không công bố vì lý do bảo mật.
    - Bài định nghĩa "complete" là "phủ hết các bước" của kịch bản, không phải phủ hết hành vi.

## Nhóm 9. Code có lỗi và proxy metric với test do LLM sinh

- [x] **Huang, Zhang, Harman, Du, Cui (ICSE 2026)** — `huang2026incorrect`, doi:10.1145/3744916.3764532, arXiv:2409.09464. Nguồn tóm tắt: **toàn văn PDF bản đăng ACM**.
  - Đóng góp: so năm kiểu prompt (chỉ mô tả; mô tả + code đúng; mô tả + code sai; chỉ code đúng; chỉ code sai) trên 11 LLM, HumanEval/MBPP/APPS và 41 ví dụ thực tế (10 BugsInPy, 31 SWE-Bench).
    - Mô tả + code đúng so với mô tả + code sai: độ chính xác của test cao hơn 57% (73,9% so với 47,1%), độ phủ dòng cao hơn 12%, tỷ lệ phát hiện lỗi cao hơn 24%.
    - Ví dụ thực tế: chỉ code sai cho tỷ lệ phát hiện lỗi thấp hơn 47% so với chỉ code đúng (7,1% so với 13,5%).
    - Chỉ mô tả cũng nằm trong nhóm tốt nhất về độ chính xác (Scott-Knott); tác giả khuyên khi không chắc code đúng thì chỉ đưa mô tả.
    - Phần lớn test sai là do oracle sai, không do đầu vào sai.
    - Không dùng mutation; lỗi lấy từ code sai do LLM sinh hoặc bản trước khi sửa.
  - Liên hệ: gần nhất với RQ2 (nhánh A so với B, và E2). Khác đề tài: sinh test ở mức hàm bằng một lần gọi, đầu vào là đề bài hoặc docstring; đề tài dùng agent trên cả kho mã với kịch bản yêu cầu, đo bằng mutant của benchmark.

- [x] **Zhao, Zhou, Cohen, Misguidance Effect (PACMSE 3, ISSTA 2026)** — `zhao2026misguidance`, doi:10.1145/3832204. Nguồn tóm tắt: **toàn văn PDF bản đăng ACM**.
  - Đóng góp: định nghĩa "test bị dẫn sai" là test đạt trên bản lỗi nhưng hỏng trên bản đã sửa, và chỉ ra thước đo của Huang et al. đếm cả test đạt trên hai bản (hơn 90% số test đạt trên bản lỗi).
    - 318 phương thức lỗi của Defects4J, 11 LLM (13 cấu hình). Đưa code lỗi: trung bình 137,69 test bị dẫn sai và 104,15 test phát hiện lỗi; đưa code đã sửa: 16,46 và 304,08.
    - Đề xuất thay code bằng docstring đặc tả do LLM sinh từ code: test bị dẫn sai giảm còn 113,00, test phát hiện lỗi tăng lên 186,77. Đặt docstring cạnh code chỉ được 121,92 test phát hiện lỗi; bỏ code mà không có docstring thì nhiều test không khớp bản nào.
    - Ưu thế vẫn giữ trong vòng sửa nhiều lượt theo phản hồi lỗi.
  - Liên hệ: định nghĩa "test bị dẫn sai" chính là "oracle chép lỗi" mà E2 đo (RQ2). Kết quả thay code bằng đặc tả hỗ trợ giả thuyết của E1+ (A+). Khác đề tài: đặc tả của bài sinh từ code, đặc tả của công cụ BA tạo sinh sinh từ yêu cầu.

- [x] **Zhao, Zhou, Cohen, Replicability Study (PACMSE 3, ISSTA 2026)** — `zhao2026coverage`, doi:10.1145/3832093. Nguồn tóm tắt: **toàn văn PDF bản đăng ACM**.
  - Đóng góp: lặp lại Inozemtseva và Holmes (2014) và Papadakis et al. (2018) với hơn 100.000 test do 11 LLM sinh cho Defects4J.
    - So giữa các mô hình, khi code đưa vào là bản đúng: độ phủ và raw mutation score tương quan vừa tới mạnh với tỷ lệ phát hiện lỗi thật (ví dụ branch coverage r = 0,861; raw mutation r = 0,863).
    - Trong cùng một mô hình: tương quan yếu (thường dưới 0,2).
    - Khi code đưa vào có lỗi: độ phủ tương quan yếu với việc phát hiện lỗi đó; mutation không áp dụng được.
    - Kích thước bộ test không phải yếu tố gây nhiễu chính, khác với hai bài gốc.
    - Hướng tiếp theo tác giả nêu: kiểm tra trong bối cảnh hộp đen, sinh test từ đặc tả ngôn ngữ tự nhiên mà không thấy cài đặt.
  - Liên hệ: RQ3 nằm đúng hướng tiếp theo này. E1 chỉ dùng một mô hình, nên kết quả "trong cùng mô hình tương quan yếu" là mốc để so.

## Nhóm 10. Bổ sung BG-06 (12 bài)

Mười hai bài dưới đây bổ sung hai mảng còn thiếu (oracle, sinh test trong công nghiệp) và một bài phương pháp. Sáu bài do Hiền đọc (đã có đóng góp, liên hệ, ghi chú); sáu bài do Thuỳ Anh đọc và viết, gửi 12/12/2026, Hiền ghép nguyên văn (`bg06_bai_moi.md`; nguồn `work/WS3-thuyanh/bg06_doc_bai.md`, nhánh `ws3-thuyanh`).

### 10.1. Oracle

- [x] **Barr, Harman, McMinn, Shahbaz, Yoo, The Oracle Problem in Software Testing: A Survey (TSE 41(5), 2015)** — `barr2015oracle`, doi:10.1109/TSE.2014.2372785. Nguồn tóm tắt: toàn văn (PDF tác giả).
  - Đóng góp: khảo sát bài toán oracle trên 30 năm: phân biệt hành vi mong đợi với hành vi quan sát được; chia bốn nhóm — oracle đặc tả được, oracle suy ra được, oracle dựng từ thông tin ngầm, và trường hợp không tự động hoá được nên phải giảm công sức con người; kèm phân tích xu hướng công bố.
  - Liên hệ: RQ2 và RQ3 — khung khái niệm cho "oracle chép lỗi" và cho việc đọc mutant sống.
  - Ghi chú: bài khảo sát, không có thực nghiệm mới; dùng để định nghĩa, không để lấy số. Đã đối chiếu toàn văn; Hiền duyệt 12/12/2026.
- [x] **Konstantinou, Degiovanni, Papadakis, Can we find bugs using LLM-generated oracles? (2024)** — `konstantinou2024oracles`, arXiv:2410.21136 (v1 28/10/2024, v2 05/10/2026). **Preprint duy nhất trong 12 bài**, chưa có bản đăng (kiểm Crossref 10/12/2026). Nguồn tóm tắt: toàn văn (Thuỳ Anh, 12/12/2026).
  - Đóng góp: thí nghiệm có kiểm soát trên test của lập trình viên và test do EvoSuite sinh ở 24 repo Java, với hai việc phân loại oracle và sinh oracle, cho thấy oracle do LLM sinh chủ yếu bám hành vi thực tế của code (nên khó bắt lỗi), LLM sinh oracle chính xác hơn tự phân loại oracle (tới 13,29% trung bình), và mọi oracle LLM gợi ý đều cần người kiểm.
  - Liên hệ: RQ2 — hiện tượng "chép lỗi" mà đề tài đo khi agent thấy code có lỗi cài; khác ở chỗ bài cho LLM sinh từng oracle cho hàm Java, còn đề tài cho agent sinh trọn test từ kịch bản Gherkin và đo tác dụng của chỉ dẫn "kịch bản là chuẩn".
  - Ghi chú: Thuỳ Anh đọc và viết; Hiền ghép 12/12/2026.
- [x] **Dinella, Ryan, Mytkowicz, Lahiri, TOGA: A Neural Method for Test Oracle Generation (ICSE 2022)** — `dinella2022toga`, doi:10.1145/3510003.3510141. Nguồn tóm tắt: toàn văn (Thuỳ Anh, 12/12/2026).
  - Đóng góp: TOGA dùng transformer suy ra oracle ngoại lệ và oracle assertion từ ngữ cảnh của hàm cần kiểm, chính xác hơn các cách trước 33% (96% trên tập kiểm tra), và khi ghép với EvoSuite tìm được 57 lỗi thật trong các chương trình Java lớn, 30 lỗi trong đó không phương pháp tự động nào khác tìm ra.
  - Liên hệ: RQ2 và RQ3 — bài nền về sinh oracle bám hành vi mong đợi; khác ở chỗ TOGA chỉ sinh oracle còn phần đầu test do EvoSuite tạo, còn đề tài để agent làm trọn test từ yêu cầu.
  - Ghi chú: Thuỳ Anh đọc và viết; Hiền ghép 12/12/2026.
- [x] **Bodicoat, Jahangirova, Terragni, Understanding LLM-Driven Test Oracle Generation (AIware 2025)** — `bodicoat2025oracle`, doi:10.1109/AIWARE69974.2025.00011. Bản tác giả: arXiv:2601.05542. Nguồn tóm tắt: toàn văn (Thuỳ Anh, 12/12/2026).
  - Đóng góp: trên 36 lỗi Java lấy ngẫu nhiên từ benchmark GHRB, với StarCoder và GPT-4o-mini, bài cho thấy thêm cả lớp cần kiểm vào prompt nâng độ chính xác oracle từ 40,74% (chỉ phần đầu test) lên 53,64%, zero-shot (54,56%) tốt hơn chain-of-thought (31,11%) và tree-of-thoughts (29,26%), kiểu prompt ảnh hưởng lớn nhất (chênh 25,30 điểm), và cấu hình tốt nhất (GPT-4o, few-shot, cả lớp) đạt 74,44%.
  - Liên hệ: RQ2 — bài thấy cho xem nhiều code hơn thì oracle chính xác hơn, trong khi C1 của đề tài thấy cho xem code chủ yếu giúp test nối đúng API chứ chưa làm oracle mạnh hơn; khác ở chỗ bài đo độ chính xác của từng oracle, còn đề tài đo KillComplete của cả test.
  - Ghi chú: Thuỳ Anh đọc và viết; Hiền ghép 12/12/2026.
- [x] **Wang, Arora, Xie, Liu, Tantithamthavorn, Aleti, Jiang, Requirements-Augmented Generation for Trustworthy Acceptance Testing of LLM-Based Software (ASE 2026)** — `wang2026reag`, doi:10.1145/3832783.3834491. Nguồn tóm tắt: toàn văn (arXiv).
  - Đóng góp: REAG sinh oracle nghiệm thu theo ngữ cảnh bằng cách truy hồi yêu cầu, kiến thức miền và persona qua RAG thích ứng, rồi lọc bằng phán xét tầng có hiệu chuẩn độ tin cậy; case study công nghiệp trên một ứng dụng tư vấn dinh dưỡng đang chạy đạt điểm chất lượng oracle 3,91/5, 82% ca đạt mức đủ hoặc biên, bộ lọc tầng đạt 98,8% độ chính xác, nâng điểm lên 4,30 và tiết kiệm 31,7% chi phí so với baseline một giám khảo.
  - Liên hệ: RQ1 và RQ4 — chuỗi yêu cầu → oracle nghiệm thu đúng chuỗi của đề tài; khác ở chỗ đối tượng là phần mềm dựa trên LLM, còn đề tài là thư viện thường (python-docx, algorand-sdk) với kịch bản Gherkin.
  - Ghi chú: số lấy từ case study công nghiệp của bài; đối tượng LBS nên không so trực tiếp với Pass/KC của đề tài. Đã đối chiếu toàn văn; Hiền duyệt 12/12/2026.

### 10.2. Sinh test ở quy mô công nghiệp

- [x] **Alshahwan, Chheda, Finogenova, Gokkaya, Harman, Harper, Marginean, Sengupta, Wang, Automated Unit Test Improvement using LLMs at Meta (FSE 2024 Companion)** — `alshahwan2024testgen`, doi:10.1145/3663529.3663839. Nguồn tóm tắt: toàn văn (Thuỳ Anh, 12/12/2026).
  - Đóng góp: TestGen-LLM dùng LLM cải thiện test có sẵn và chỉ giữ test qua được các bộ lọc chứng minh có cải thiện đo được; trên Reels và Stories của Instagram, 75% test sinh ra build được, 57% pass ổn định và 25% tăng độ phủ; qua các đợt test-a-thon Instagram và Facebook, công cụ cải thiện 11,5% số lớp được áp dụng và kỹ sư Meta chấp nhận 73% đề xuất.
  - Liên hệ: RQ4 — lọc nhiều tầng trước khi đưa test vào dùng ở quy mô công nghiệp, gần với bộ kiểm chứng 4 cổng; khác ở chỗ bộ lọc của Meta lấy độ phủ làm tiêu chí, còn cổng 4 của đề tài chấm bằng mutant vì RQ3 cho thấy pass và độ phủ chưa đủ dự báo khả năng bắt lỗi.
  - Ghi chú: Thuỳ Anh đọc và viết; Hiền ghép 12/12/2026.
- [x] **Harman, Ritchey, Harper, Sengupta, Mao, Gulati, Foster, Robert, Mutation-Guided LLM-based Test Generation at Meta (FSE 2025)** — `harman2025mutation`, doi:10.1145/3696630.3728544. Nguồn tóm tắt: toàn văn (arXiv).
  - Đóng góp: ACH sinh ít mutant nhắm đúng lỗi chưa bị bắt theo một vấn đề quan tâm rồi sinh test diệt chúng; áp trên 10.795 lớp Kotlin Android thuộc 7 nền tảng của Meta, sinh 9.095 mutant và 571 test; test-a-thon tại Messenger/WhatsApp: kỹ sư chấp nhận 73% test, 36% được đánh giá là liên quan quyền riêng tư; agent phát hiện mutant tương đương đạt precision 0,79 và recall 0,47, lên 0,95/0,96 với tiền xử lý đơn giản.
  - Liên hệ: RQ3 và RQ4 — mutation dẫn hướng sinh test ở quy mô công nghiệp; đề tài dùng mutation để chấm (cổng 4) chứ không dẫn hướng sinh.
  - Ghi chú: bản đăng FSE 2025 xếp Harman đứng đầu; bản arXiv 2501.12862 xếp Foster; BAN_GIAO gọi là "Foster và cộng sự". Đã đối chiếu toàn văn; Hiền duyệt 12/12/2026.
- [x] **Schäfer, Nadi, Eghbali, Tip, An Empirical Evaluation of Using LLMs for Automated Unit Test Generation (TSE 50(1), 2024)** — `schafer2024empirical`, doi:10.1109/TSE.2023.3334955. Nguồn tóm tắt: toàn văn (Thuỳ Anh, 12/12/2026).
  - Đóng góp: TestPilot cho LLM sinh unit test JavaScript từ chữ ký hàm, phần cài đặt và ví dụ trong tài liệu, gọi lại model kèm thông báo lỗi khi test hỏng; trên 25 gói npm (1.684 hàm API), gpt-3.5-turbo đạt độ phủ câu lệnh trung vị 70,2% và độ phủ nhánh 52,8%, cao hơn Nessie (51,3% và 25,6%).
  - Liên hệ: RQ1 — vòng "test hỏng thì đưa lỗi cho model sửa" gắn với câu hỏi test hỏng ở khâu nào; khác ở chỗ bài đo độ phủ, còn đề tài tách khâu hỏng (sinh, biên dịch, nối, thực thi, oracle) và chấm bằng KillComplete.
  - Ghi chú: Thuỳ Anh đọc và viết; Hiền ghép 12/12/2026.
- [x] **Mündler, Müller, He, Vechev, SWT-Bench: Testing and Validating Real-World Bug-Fixes with Code Agents (NeurIPS 2024)** — `mundler2024swtbench`, arXiv:2406.12952. Nguồn tóm tắt: toàn văn (Thuỳ Anh, 12/12/2026).
  - Đóng góp: benchmark ghép issue thật trên các repo GitHub phổ biến với bản sửa lỗi và test chuẩn, cho thấy LLM sinh được test liên quan, agent dành cho sửa code làm tốt hơn các hệ thống chuyên sinh test, và dùng test sinh ra để lọc bản sửa giúp tăng khoảng gấp đôi precision của SWE-Agent.
  - Liên hệ: RQ1 và RQ3 — cũng cho agent sinh test và chấm bằng khả năng bắt lỗi thật; khác ở chỗ đầu vào là mô tả issue và chấm bằng fail-to-pass, còn đề tài đi từ kịch bản Gherkin và chấm bằng mutant (KillComplete).
  - Ghi chú: Thuỳ Anh đọc và viết; Hiền ghép 12/12/2026.
- [x] **Chen, Hu, Zhi, Han, Deng, Yin, ChatUniTest: A Framework for LLM-Based Test Generation (FSE 2024 Companion)** — `chen2024chatunittest`, doi:10.1145/3663529.3663801. Nguồn tóm tắt: toàn văn (arXiv).
  - Đóng góp: dùng cơ chế focal context thích ứng và vòng generation–validation–repair để sửa test sinh sai; thắng TestSpark và EvoSuite ở một nửa số dự án, đạt line coverage cao nhất, kèm user study.
  - Liên hệ: RQ1 — vòng kiểm–sửa gần với cổng 2; đề tài đo trên dữ liệu chưa dùng.
  - Ghi chú: bài ngắn 5 trang ở FSE 2024 Companion. Đã đối chiếu toàn văn; Hiền duyệt 12/12/2026.
- [x] **Nan, Guo, Liu, Xia, Test Intention Guided LLM-Based Unit Test Generation (ICSE 2025)** — `nan2025intut`, doi:10.1109/ICSE55347.2025.00243. Nguồn tóm tắt: abstract (chưa có bản mở toàn văn).
  - Đóng góp: IntUT đưa test intention (đầu vào, hành vi mock, kết quả mong đợi) vào prompt; trên ba dự án Java công nghiệp, branch coverage tăng 94% và line coverage tăng 49% so với sinh test trực tiếp; live study trên 3 dự án Java mới đạt trên 80% line coverage và giảm 30% thời gian viết test.
  - Liên hệ: RQ1 và RQ4 — "kết quả mong đợi" chính là oracle do người viết; đề tài kiểm xem đặc tả UT của công cụ có thay được bước đó không.
  - Ghi chú: kết quả mong đợi do người viết, không do công cụ sinh; cần đọc kỹ phần live study khi trích. Hiền duyệt 12/12/2026 theo abstract; đọc toàn văn qua thư viện sau.

### 10.3. Phương pháp

- [x] **Runeson, Höst, Guidelines for Conducting and Reporting Case Study Research in Software Engineering (EMSE 14(2), 2009)** — `runeson2009guidelines`, doi:10.1007/s10664-008-9102-8. Nguồn tóm tắt: toàn văn (PDF Chalmers).
  - Đóng góp: hướng dẫn case study trong kỹ nghệ phần mềm: mục tiêu có thể là thăm dò, mô tả, giải thích hoặc cải tiến; thiết kế, thu thập dữ liệu, phân tích và báo cáo; kèm checklist được suy ra có hệ thống từ các checklist sẵn có và đánh giá qua nghiên cứu sinh và mạng lưới nghiên cứu.
  - Liên hệ: phương pháp — chương 4 và phần threats cho case study DevBench và BG-10.
  - Ghi chú: bài phương pháp, không có số thực nghiệm. Đã đối chiếu toàn văn; Hiền duyệt 12/12/2026.

### 10.4. Bổ sung sau sàng lọc (preprint, 15/12/2026)

- [x] **Ma, Eisty, From Business Requirements to Test Assertions: Evaluating LLM-Generated Oracles on Real Bugs (arXiv:2607.10277, 2026)** — `ma2026requirements`, arXiv:2607.10277. **Preprint**, không có bản đăng (đã xét ở BG-06, mục sàng lọc #11); bổ sung ngày 15/12/2026 vì sát RQ1, không tính vào 12 bài BG-06. Nguồn tóm tắt: abstract arXiv (đọc 15/12/2026).
  - Đóng góp: đề xuất quy trình sinh oracle từ yêu cầu nghiệp vụ không cần mã nguồn hay cặp vào–ra ví dụ; trên 10 lỗi thật của Defects4J Lang, 5 LLM (DeepSeek-V3, Gemma-3n, Llama-3, Mistral-7B, Qwen-3) sinh oracle Java và được chấm theo hai đích (khớp oracle dẫn từ yêu cầu REQ và khớp hệ thống đang kiểm SUT); oracle khớp REQ hơn khớp SUT, độ chính xác dao động theo lỗi và mô hình, tương quan với thuộc tính yêu cầu yếu và KTC rộng; là nghiên cứu thí điểm.
  - Liên hệ: RQ1 — cùng hướng chuyển yêu cầu thành oracle/assertion; khác ở chỗ đề tài sinh cả test từ kịch bản Gherkin và chấm bằng Pass, KillComplete trên mutant, còn bài chỉ chấm oracle ở mức từng oracle.
  - Ghi chú: preprint chưa qua phản biện, không dùng lấy số cho phân tích chính; dùng làm bối cảnh cho hướng yêu cầu → oracle. Hiền đã tự mở bài, xác nhận bài có thật và duyệt câu tóm tắt ngày 15/12/2026.
