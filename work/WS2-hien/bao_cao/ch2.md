# Chương 2. Công trình liên quan và khoảng trống

Người viết: Nguyễn Thị Thu Hiền · Ngày: 11/12/2026; cập nhật 15/12/2026 · Trạng thái: **bản nháp** (hạn nháp 15/12). Bản đầy đủ của các mục nằm ở `work/WS2-hien/related_work.md`; chương này rút gọn cho báo cáo, giữ nguyên cách trích.

Chương này đi qua bốn mảng nghiên cứu mà đề tài dựa vào. Mỗi mảng kết thúc bằng khoảng trống mà một câu hỏi nghiên cứu (RQ) của đề tài nhắm tới.

## 2.1. Bộ sinh test được thấy gì (RQ2)

Tổng quan của Liang và cộng sự \cite{liang2026llmtestgen} trên 95 nguồn xếp nghiên cứu sinh test bằng mô hình ngôn ngữ lớn theo bốn chiều: mục tiêu kiểm thử, thông tin mô hình được thấy khi sinh, cơ chế sinh và bằng chứng chất lượng. Hai nhận xét làm nền cho đề tài. Thứ nhất, các loại bằng chứng không thay thế được nhau: một test chạy được, phủ nhiều code hay khớp bản cài đặt tham chiếu vẫn chưa chứng tỏ oracle đúng với yêu cầu. Thứ hai, khi bộ sinh được xem code, nó có thể chép hành vi của code, kể cả hành vi sai, vào oracle.

Phần lớn nghiên cứu sinh unit test cho bộ sinh xem code. Walczak và cộng sự \cite{walczak2026impact} thấy thêm docstring cải thiện độ đủ rõ hơn thêm toàn bộ cài đặt; chain-of-thought đạt tới 96,3% branch coverage nhưng mutation score trung bình chỉ 57%. MuTAP \cite{dakhel2024effective} đưa mutant còn sống vào prompt để sinh test diệt chúng. A3Test \cite{alagarsamy2024a3test} bổ sung kiến thức assertion và kiểm chữ ký test, làm số test đúng tăng 147% so với AthenaTest. Cả ba coi code là đầu vào đương nhiên và code đó đúng.

Hai nghiên cứu gần đây bỏ giả định code đúng. Huang và cộng sự \cite{huang2026incorrect} so năm kiểu prompt trên 11 mô hình; so với mô tả kèm code sai, mô tả kèm code đúng làm độ chính xác của test cao hơn 57%, độ phủ cao hơn 12% và tỷ lệ phát hiện lỗi cao hơn 24%. Zhao và cộng sự \cite{zhao2026misguidance} định nghĩa lại "test bị dẫn sai" là test đạt trên bản lỗi nhưng hỏng trên bản đã sửa; trên 318 phương thức lỗi của Defects4J, đưa code lỗi thay bản đã sửa làm số test bị dẫn sai tăng từ 16,46 lên 137,69. Cách khắc phục của bài là thay code bằng docstring đặc tả do LLM sinh.

**Khoảng trống → RQ2.** Các bài trên sinh unit test cho từng hàm, đầu vào là đề bài hoặc một phương thức kèm ngữ cảnh lớp. Trong các bài đã đọc, chưa bài nào đo cùng hiện tượng khi agent làm việc trên cả kho mã, chạy được code trong lúc sinh, và kết quả mong đợi lấy từ kịch bản yêu cầu. RQ2 hỏi: cho agent thấy code thì khả năng phát hiện lỗi và tỷ lệ oracle sai thay đổi ra sao, kể cả khi code đã bị cài lỗi.

## 2.2. Sinh test và đặc tả kiểm thử từ yêu cầu (RQ1)

Sinh test từ yêu cầu ngôn ngữ tự nhiên là hướng lâu đời. Ánh xạ hệ thống của Navarro và Ibarra \cite{navarro2026automatic} trên 61 nghiên cứu (2004–2024) cho thấy đầu vào chủ yếu là yêu cầu viết tự do, mức tự động hoá phần lớn chỉ trung bình; chỉ số hay báo nhất là precision, mà các bài định nghĩa là tỷ lệ test đúng cú pháp; mutation score chỉ xuất hiện ở 6 bài. Trước thời LLM, CiRA \cite{fischbach2023automatic} trích câu điều kiện trong yêu cầu để sinh test nghiệm thu tối thiểu, sinh được 71,8% trong 578 test viết tay ở ba đối tác công nghiệp. Alagarsamy và cộng sự \cite{alagarsamy2025enhancing} tinh chỉnh GPT-3.5 để sinh test từ văn bản yêu cầu, đạt 67,09% khớp yêu cầu và 61,7% code coverage, nhưng không đo khả năng diệt mutant.

BDD đưa yêu cầu về dạng kịch bản Given–When–Then. Binamungu và Maro \cite{binamungu2023bdd} chỉ ra trong 166 bài rất thiếu thước đo chất lượng cho đặc tả BDD và ít nghiên cứu có góc nhìn công nghiệp. Hassani và cộng sự \cite{hassani2026law} cho 10 người chấm 60 kịch bản Gherkin do LLM sinh; điểm cao nhưng vẫn có thiếu sót, chi tiết bịa và ý định lẫn lộn. Ferreira và cộng sự \cite{ferreira2025acceptance} làm trọn chuỗi trong công nghiệp: từ user story sinh Gherkin, rồi sinh script Cypress; 60% test phản ánh đúng kịch bản ngay từ đầu và 92% sau khi thêm ngữ cảnh hoặc sửa nhỏ.

Một hướng khác sinh đặc tả kiểm thử thay vì code test. Milchevski và cộng sự \cite{milchevski2025multistep} xây trợ lý sinh đặc tả mức hệ thống trong ngành ô tô, đi qua các sản phẩm trung gian như kỹ sư test vẫn làm. Trong các bài đã đọc, Req2Test-Bench \cite{qi2026req2test} là bài duy nhất trong mảng này chấm test sinh từ yêu cầu bằng khả năng phát hiện lỗi: 5.086 instance từ artefact BDD của 8 dự án mã nguồn mở; cấu hình tốt nhất pass 82,8% nhưng chỉ 33,8% kill-complete. DevEval \cite{li2024deveval} mở rộng đánh giá ra cả vòng đời phát triển.

**Khoảng trống → RQ1.** Trong các bài đã đọc, ngoài Req2Test-Bench, test và đặc tả sinh từ yêu cầu chỉ được đánh giá bằng độ đúng cú pháp, độ giống tài liệu có sẵn hoặc cảm nhận người dùng; khi test hỏng, nguyên nhân mới được phân loại thô \cite{ferreira2025acceptance}. RQ1 hỏi: khi đặc tả được chuyển thành test chạy được, test đạt điều kiện nghiệm thu tới đâu, và hỏng ở bậc nào trên thang sinh → biên dịch → nối → thực thi → oracle.

## 2.3. Đo chất lượng của test (RQ3)

Độ phủ cho biết code đã chạy qua, không cho biết kết quả đã được kiểm. Schwartz và cộng sự \cite{schwartz2018investigating} chạy bộ test của lập trình viên có độ phủ câu lệnh từ 80% trở lên trên 163.919 mutant của 10 chương trình Java và thấy tỷ lệ diệt khác nhau rõ theo loại lỗi; các loại khó diệt chủ yếu làm sai trạng thái bên trong bằng một giá trị sai, nên oracle phải đủ mạnh. Zhu và cộng sự \cite{zhu2021kill} nhìn từ phía code sản phẩm: các chỉ số về khả năng quan sát, nhất là việc test có gọi trực tiếp phương thức hay không, tương quan với mutation score mạnh hơn các chỉ số chất lượng code thông thường. Ba và cộng sự \cite{ba2026metamorphic} đề xuất Metamorphic Coverage, nhạy hơn line coverage 4 lần và rẻ hơn mutation testing 359 lần.

Với test do LLM sinh, Zhao và cộng sự \cite{zhao2026coverage} lặp lại hai nghiên cứu kinh điển trên hơn 100.000 test của 11 LLM cho Defects4J. Khi code đưa vào là bản đúng và so giữa các mô hình, độ phủ và raw mutation score tương quan vừa tới mạnh với tỷ lệ phát hiện lỗi thật; trong cùng một mô hình, tương quan yếu; khi code có lỗi, độ phủ không còn cho biết test có bắt được lỗi đó không. Tổng quan của Papadakis và cộng sự \cite{papadakis2019mutation} trên hơn 400 bài đưa ra bảy điểm thực hành tốt khi dùng mutation trong thí nghiệm có kiểm soát, trong đó có giải thích lựa chọn toán tử và nói rõ có dựa vào giả định chương trình sạch hay không.

**Khoảng trống → RQ3.** Quan hệ giữa độ phủ và khả năng diệt mutant đã được nghiên cứu với test do người viết và test do LLM sinh từ code, nhưng chưa với test do agent sinh từ kịch bản yêu cầu khi không thấy cài đặt. RQ3 hỏi: trong các test đã chạy đạt, Pass và độ phủ có dự báo được KillComplete không.

## 2.4. Đặc tả UT và triển khai trong công nghiệp (RQ4)

Các công cụ sinh đặc tả và test đã được dùng thật trong công ty: Milchevski và cộng sự \cite{milchevski2025multistep}, Ferreira và cộng sự \cite{ferreira2025acceptance} và CiRA \cite{fischbach2023automatic}. Điểm đáng chú ý là cách các bài đánh giá kết quả sinh ra. Milchevski so đặc tả với tài liệu lịch sử bằng ROUGE-L, BERTScore và điểm do LLM chấm, rồi hỏi 10 kỹ sư; người dùng ước lượng tiết kiệm 30–40% thời gian, nhưng đó là ước lượng chủ quan. Ferreira đối chiếu tay từng test case với Gherkin, báo chi phí 0,12 € mỗi script và hỏi 16 lập trình viên; chỉ một test trượt tình cờ chỉ ra lỗi thật. CiRA đánh giá bằng tỷ lệ sinh được trong bộ test viết tay.

Ở quy mô công nghiệp, các báo cáo từ Meta cho thấy LLM đã được dùng để cải thiện bộ test thật. TestGen-LLM \cite{alshahwan2024testgen} sinh test bổ sung cho test người viết rồi lọc theo tiêu chí đo được: 75% test build được, 57% pass ổn định, 25% tăng coverage và 73% đề xuất được nhận vào production. ACH \cite{harman2025mutation} sinh ít mutant nhắm đúng lỗi chưa bắt rồi sinh test diệt chúng; áp trên 10.795 lớp Kotlin Android, sinh 9.095 mutant và 571 test. TestPilot \cite{schafer2024empirical} sinh unit test JavaScript từ chữ ký, cài đặt và ví dụ docstring, đạt trung vị 70,2% statement và 52,8% branch coverage trên 25 gói npm. ChatUniTest \cite{chen2024chatunittest} thêm vòng generation–validation–repair; IntUT \cite{nan2025intut} đưa test intention gồm đầu vào, hành vi mock và kết quả mong đợi vào prompt, tăng 94% branch coverage trên ba dự án Java công nghiệp.

Về oracle, Barr và cộng sự \cite{barr2015oracle} đặt bài toán phân biệt hành vi mong đợi với hành vi quan sát được. Wang và cộng sự \cite{wang2026reag} sinh oracle nghiệm thu từ yêu cầu cho phần mềm dựa trên LLM, đạt 3,91/5 trên một case study công nghiệp. Về sinh oracle, Konstantinou và cộng sự \cite{konstantinou2024oracles} thấy oracle do LLM sinh trên 24 repo Java chủ yếu bám hành vi thực tế của code, nên khó bắt lỗi; TOGA \cite{dinella2022toga} sinh oracle ngoại lệ và assertion từ ngữ cảnh hàm, còn Bodicoat và cộng sự \cite{bodicoat2025oracle} cho thấy thêm cả lớp cần kiểm vào prompt nâng độ chính xác oracle. Cả ba đo oracle ở mức từng oracle; đề tài đo KillComplete của cả test và đo riêng hiện tượng chép lỗi (E2). Về phương pháp, Runeson và Höst \cite{runeson2009guidelines} là khung cho case study ở chương 4.

**Khoảng trống → RQ4.** Các bài trong mảng này đánh giá đặc tả và test do LLM sinh bằng độ giống tài liệu lịch sử, điểm do LLM chấm, cảm nhận và ước lượng thời gian của người dùng, hoặc bằng coverage và Pass trên bộ test có sẵn. Trong các bài đã đọc, chưa bài nào chạy đặc tả UT thành test rồi chấm bằng khả năng diệt đúng tập mutant mà test gốc diệt được, cũng chưa bài nào đo chi phí của một chuỗi cổng kiểm chứng và hỏi ý kiến của người phát triển công cụ. RQ4 hỏi: đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao.

## 2.5. Bảng "đề tài khác gì" so với 5 công trình gần nhất

**Bảng 2.1.** So sánh đề tài với 5 công trình gần nhất.

| Tiêu chí | Req2Test-Bench | Konstantinou et al. | TestGen-LLM | ACH (Meta) | SWT-Bench | Đề tài |
|---|---|---|---|---|---|---|
| **Đầu vào** | Kịch bản Gherkin + chữ ký hàm (thân hàm bị che) | Mã nguồn hàm + tài liệu | Test người viết có sẵn + mã nguồn | Mã nguồn + mutant theo một vấn đề quan tâm | Issue thật + repo | Kịch bản Gherkin + đặc tả UT của công cụ BA (A+); nhánh A giấu code, nhánh B thấy code |
| **Oracle** | Agent tự viết assertion; chấm bằng test gốc | LLM sinh/phân loại oracle (ngoại lệ, assertion) | Giữ oracle của test có sẵn, sinh thêm test | Test sinh ra phải diệt mutant | Test vàng của bản sửa | Lấy từ kịch bản; E2 đo việc oracle chép hành vi code lỗi |
| **Cách đo** | Pass và kill-completeness trên mutant của test gốc | Độ chính xác oracle + khả năng bắt lỗi thật | Build, pass, coverage | Số mutant bị diệt, số test, chi phí | Tỷ lệ tái hiện issue + thay đổi coverage; test làm bộ lọc bản sửa | Pass@1, KillComplete@1, tỷ lệ theo khâu, tỷ lệ chép lỗi, chi phí cổng |
| **Có đo trên code có lỗi?** | Có mutant, không có lỗi thật | Có (hành vi thực tế vs mong đợi) | Không (cải thiện coverage) | Có mutant sinh theo vấn đề, không phải lỗi thật | Có (issue và bản sửa thật) | Có: E2 và y1-mo-rong cài mutant; E2 đo oracle chép lỗi (0/30 ca) |
| **Bối cảnh công nghiệp?** | Không (8 dự án mã nguồn mở) | Không (24 repo Java) | Có (Meta, Instagram/Facebook) | Có (Meta, 7 nền tảng) | Không (repo GitHub) | Chưa có; kế hoạch: 1 người phát triển công cụ đánh giá trên benchmark công khai (BG-10, chưa chạy) |
| **Khác đề tài ở đâu** | Cùng benchmark, nhưng chỉ một chế độ thông tin và không có đặc tả UT | Oracle sinh từ code, không từ yêu cầu; không có bộ cổng | Bắt đầu từ test có sẵn, không từ kịch bản | Mutation dẫn hướng sinh test; đề tài dùng mutation để chấm | Có bản sửa đúng và test vàng; đề tài không có | Chuỗi yêu cầu → đặc tả UT → test, có 4 cổng và đo chi phí; kết quả âm vẫn báo |

> **Ghi chú ô E2 (0/30):** 0/30 là vì không có test nào trượt trên code đúng, nên chưa có ca để xét chép lỗi — không phải đã kiểm được oracle. Xem `e2_results.md`.

Năm công trình đối chiếu: Req2Test-Bench, Konstantinou và cộng sự, TestGen-LLM, ACH của Meta, SWT-Bench. Khác biệt chính: (1) đề tài giữ kịch bản làm chuẩn và đo riêng hiện tượng oracle chép hành vi code lỗi; (2) đề tài tách khâu hỏng trên thang sinh → biên dịch → nối → thực thi → oracle; (3) đề tài lượng hoá chi phí của bộ kiểm chứng và có đánh giá của người phát triển công cụ, dù quy mô công nghiệp nhỏ hơn Meta.

## 2.6. Tóm tắt chương

| Câu hỏi | Đã có | Còn thiếu |
|---|---|---|
| RQ1 | Test và đặc tả sinh từ yêu cầu, chấm bằng cú pháp, độ giống tài liệu, cảm nhận người dùng \cite{navarro2026automatic, ferreira2025acceptance, milchevski2025multistep}; một benchmark chấm bằng kill-completeness \cite{qi2026req2test} | Hỏng ở bậc nào trên thang kết quả |
| RQ2 | Code sai làm oracle chép lỗi khi sinh unit test từ code \cite{huang2026incorrect, zhao2026misguidance} | Cùng hiện tượng khi đầu vào là kịch bản yêu cầu và agent chạy được code |
| RQ3 | Quan hệ độ phủ, mutation, lỗi thật với test do người viết \cite{schwartz2018investigating, zhu2021kill} và test do LLM sinh từ code \cite{zhao2026coverage} | Test sinh từ yêu cầu khi không thấy cài đặt, đo bằng KillComplete |
| RQ4 | Đặc tả và test do LLM sinh được đánh giá trong công nghiệp bằng độ giống tài liệu, người chấm, cảm nhận và ước lượng thời gian của người dùng \cite{milchevski2025multistep, ferreira2025acceptance, hassani2026law}, hoặc bằng coverage và Pass trên bộ test có sẵn \cite{harman2025mutation, nan2025intut} | Đặc tả UT chạy thành test, chấm bằng KillComplete, kèm chi phí bộ kiểm chứng và đánh giá của người phát triển công cụ |

> **Giới hạn tìm tài liệu:** chuỗi truy vấn chỉ chạy trên arXiv và Crossref (nhóm không có quyền truy cập Scopus/IEEE/ACM). Trong 12 bài bổ sung, 7 bài bắt buộc, 3 bài chọn theo khoảng trống và 2 bài từ sàng lọc 1.046 kết quả thô (527 bản ghi sau khi bỏ trùng); metadata cả 12 đã kiểm. Khi có quyền truy cập, cần chạy lại ba nguồn còn lại trước khi chốt bản cuối.
