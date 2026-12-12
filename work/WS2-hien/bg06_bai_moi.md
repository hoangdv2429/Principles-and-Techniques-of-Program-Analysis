# BG-06 · Ghi chú 12 bài bổ sung

Người làm: Nguyễn Thị Thu Hiền · Ngày: 10/12/2026; cập nhật 12/12/2026 · Việc: BG-06 · Trạng thái: phiếu đọc nhanh. **Đủ 12/12 bài có tóm tắt và câu nối RQ**: 6 bài của Hiền (5 toàn văn, IntUT theo abstract — Hiền duyệt 12/12/2026) và 6 bài của Thuỳ Anh (chị ấy đọc và viết, gửi 12/12/2026; Hiền ghép nguyên văn từ nhánh `ws3-thuyanh`).

Quy ước: mỗi bài 4 dòng — khoá bib, nguồn và trạng thái xuất bản, một câu đóng góp có số, một câu nối với RQ cụ thể; bài của Thuỳ Anh giữ nguyên nội dung chị ấy viết, Hiền chỉ ghép định dạng. Metadata đối chiếu Crossref/arXiv ngày 10/12/2026; bản của Thuỳ Anh ngày 12/12/2026.

## Thuỳ Anh đọc (6 bài)

### 1. `konstantinou2024oracles` — Can we find bugs using LLM-generated oracles?

- **Nguồn:** arXiv:2410.21136 (v1 28/10/2024, v2 05/10/2026). **Preprint, chưa có bản đăng** — Hiền kiểm Crossref 10/12/2026.
- **Đóng góp:** thí nghiệm có kiểm soát trên test của lập trình viên và test do EvoSuite sinh ở 24 repo Java, với hai việc phân loại oracle và sinh oracle, cho thấy oracle do LLM sinh chủ yếu bám hành vi thực tế của code (nên khó bắt lỗi), LLM sinh oracle chính xác hơn tự phân loại oracle (tới 13,29% trung bình), và mọi oracle LLM gợi ý đều cần người kiểm.
- **Nối RQ:** RQ2 — đây là hiện tượng "chép lỗi" mà đề tài đo khi agent thấy code có lỗi cài; khác ở chỗ bài cho LLM sinh từng oracle cho hàm Java, còn đề tài cho agent sinh trọn test từ kịch bản Gherkin và đo tác dụng của chỉ dẫn "kịch bản là chuẩn".
- **Đã đọc:** Thuỳ Anh đọc và viết 12/12/2026; Hiền ghép 12/12/2026.
- **Người đọc:** Thuỳ Anh.

### 2. `alshahwan2024testgen` — Automated Unit Test Improvement using LLMs at Meta

- **Nguồn:** FSE 2024 Companion, tr. 185–196, doi:10.1145/3663529.3663839. **Đã đăng.**
- **Đóng góp:** TestGen-LLM dùng LLM cải thiện test có sẵn và chỉ giữ test qua được các bộ lọc chứng minh có cải thiện đo được; trên Reels và Stories của Instagram, 75% test sinh ra build được, 57% pass ổn định và 25% tăng độ phủ; qua các đợt test-a-thon Instagram và Facebook, công cụ cải thiện 11,5% số lớp được áp dụng và kỹ sư Meta chấp nhận 73% đề xuất.
- **Nối RQ:** RQ4 — lọc nhiều tầng trước khi đưa test vào dùng ở quy mô công nghiệp, gần với bộ kiểm chứng 4 cổng; khác ở chỗ bộ lọc của Meta lấy độ phủ làm tiêu chí, còn cổng 4 của đề tài chấm bằng mutant vì RQ3 cho thấy pass và độ phủ chưa đủ dự báo khả năng bắt lỗi.
- **Đã đọc:** Thuỳ Anh đọc và viết 12/12/2026; Hiền ghép 12/12/2026.
- **Người đọc:** Thuỳ Anh.

### 3. `schafer2024empirical` — An Empirical Evaluation of Using LLMs for Automated Unit Test Generation

- **Nguồn:** IEEE TSE 50(1):85–105, 2024, doi:10.1109/TSE.2023.3334955. **Đã đăng.**
- **Đóng góp:** TestPilot cho LLM sinh unit test JavaScript từ chữ ký hàm, phần cài đặt và ví dụ trong tài liệu, gọi lại model kèm thông báo lỗi khi test hỏng; trên 25 gói npm (1.684 hàm API), gpt-3.5-turbo đạt độ phủ câu lệnh trung vị 70,2% và độ phủ nhánh 52,8%, cao hơn Nessie (51,3% và 25,6%).
- **Nối RQ:** RQ1 — vòng "test hỏng thì đưa lỗi cho model sửa" gắn với câu hỏi test hỏng ở khâu nào; khác ở chỗ bài đo độ phủ, còn đề tài tách khâu hỏng (sinh, biên dịch, nối, thực thi, oracle) và chấm bằng KillComplete.
- **Đã đọc:** Thuỳ Anh đọc và viết 12/12/2026; Hiền ghép 12/12/2026.
- **Người đọc:** Thuỳ Anh.

### 4. `mundler2024swtbench` — SWT-Bench

- **Nguồn:** NeurIPS 2024 (proceedings), arXiv:2406.12952. **Đã đăng.**
- **Đóng góp:** benchmark ghép issue thật trên các repo GitHub phổ biến với bản sửa lỗi và test chuẩn, cho thấy LLM sinh được test liên quan, agent dành cho sửa code làm tốt hơn các hệ thống chuyên sinh test, và dùng test sinh ra để lọc bản sửa giúp tăng khoảng gấp đôi precision của SWE-Agent.
- **Nối RQ:** RQ1 và RQ3 — cũng cho agent sinh test và chấm bằng khả năng bắt lỗi thật; khác ở chỗ đầu vào là mô tả issue và chấm bằng fail-to-pass, còn đề tài đi từ kịch bản Gherkin và chấm bằng mutant (KillComplete).
- **Đã đọc:** Thuỳ Anh đọc và viết 12/12/2026; Hiền ghép 12/12/2026.
- **Người đọc:** Thuỳ Anh.

### 5. `dinella2022toga` — TOGA: A Neural Method for Test Oracle Generation

- **Nguồn:** ICSE 2022, tr. 2130–2141, doi:10.1145/3510003.3510141. **Đã đăng.**
- **Đóng góp:** TOGA dùng transformer suy ra oracle ngoại lệ và oracle assertion từ ngữ cảnh của hàm cần kiểm, chính xác hơn các cách trước 33% (96% trên tập kiểm tra), và khi ghép với EvoSuite tìm được 57 lỗi thật trong các chương trình Java lớn, 30 lỗi trong đó không phương pháp tự động nào khác tìm ra.
- **Nối RQ:** RQ2 và RQ3 — bài nền về sinh oracle bám hành vi mong đợi; khác ở chỗ TOGA chỉ sinh oracle còn phần đầu test do EvoSuite tạo, còn đề tài để agent làm trọn test từ yêu cầu.
- **Đã đọc:** Thuỳ Anh đọc và viết 12/12/2026; Hiền ghép 12/12/2026.
- **Người đọc:** Thuỳ Anh.

### 6. `bodicoat2025oracle` — Understanding LLM-Driven Test Oracle Generation

- **Nguồn:** AIware 2025, tr. 29–39, doi:10.1109/AIWARE69974.2025.00011. **Đã đăng.** Bản tác giả: arXiv:2601.05542.
- **Đóng góp:** trên 36 lỗi Java lấy ngẫu nhiên từ benchmark GHRB, với StarCoder và GPT-4o-mini, bài cho thấy thêm cả lớp cần kiểm vào prompt nâng độ chính xác oracle từ 40,74% (chỉ phần đầu test) lên 53,64%, zero-shot (54,56%) tốt hơn chain-of-thought (31,11%) và tree-of-thoughts (29,26%), kiểu prompt ảnh hưởng lớn nhất (chênh 25,30 điểm), và cấu hình tốt nhất (GPT-4o, few-shot, cả lớp) đạt 74,44%.
- **Nối RQ:** RQ2 — bài thấy cho xem nhiều code hơn thì oracle chính xác hơn, trong khi C1 của đề tài thấy cho xem code chủ yếu giúp test nối đúng API chứ chưa làm oracle mạnh hơn; khác ở chỗ bài đo độ chính xác của từng oracle, còn đề tài đo KillComplete của cả test.
- **Đã đọc:** Thuỳ Anh đọc và viết 12/12/2026; Hiền ghép 12/12/2026.
- **Người đọc:** Thuỳ Anh.

## Hiền đọc (6 bài)

### 7. `barr2015oracle` — The Oracle Problem in Software Testing: A Survey

- **Nguồn:** IEEE TSE 41(5):507–525, 2015, doi:10.1109/TSE.2014.2372785. **Đã đăng.** Bản mở: PDF tác giả trên earlbarr.com — đã đọc toàn văn 12/12/2026.
- **Đóng góp:** khảo sát bài toán oracle trên 30 năm: phân biệt hành vi mong đợi với hành vi quan sát được; chia các hướng thành bốn nhóm — oracle đặc tả được, oracle suy ra được, oracle dựng từ thông tin ngầm, và trường hợp không tự động hoá được nên phải giảm công sức con người; kèm phân tích xu hướng công bố.
- **Nối RQ:** RQ2 và RQ3 — khung khái niệm cho "oracle chép lỗi" và cho việc tách mutant sống vì không chạy tới khỏi mutant sống vì oracle yếu.
- **Đã đọc:** toàn văn 12/12/2026, AI đối chiếu; Hiền đã duyệt 12/12/2026.
- **Người đọc:** Hiền.

### 8. `harman2025mutation` — Mutation-Guided LLM-based Test Generation at Meta

- **Nguồn:** FSE 2025, tr. 180–191, doi:10.1145/3696630.3728544 (bản arXiv 2501.12862 xếp Foster đứng đầu). **Đã đăng.** Bản mở: arXiv 2501.12862 — đã đọc toàn văn 12/12/2026.
- **Đóng góp:** ACH sinh ít mutant nhưng nhắm đúng lỗi chưa bị bắt theo một vấn đề quan tâm, rồi sinh test diệt chúng; áp trên 10.795 lớp Kotlin Android thuộc 7 nền tảng của Meta, sinh 9.095 mutant và 571 test; test-a-thon tại Messenger/WhatsApp: kỹ sư chấp nhận 73% test, 36% được đánh giá là liên quan quyền riêng tư; agent phát hiện mutant tương đương đạt precision 0,79 và recall 0,47, lên 0,95/0,96 với tiền xử lý đơn giản.
- **Nối RQ:** RQ3 và RQ4 — mutation dẫn hướng sinh test ở quy mô công nghiệp; đề tài dùng mutation để chấm (cổng 4) chứ không dẫn hướng sinh, nên đây là mốc so sánh về chi phí và độ nhạy.
- **Đã đọc:** toàn văn 12/12/2026, AI đối chiếu; Hiền đã duyệt 12/12/2026.
- **Người đọc:** Hiền.

### 9. `runeson2009guidelines` — Guidelines for Conducting and Reporting Case Study Research in SE

- **Nguồn:** Empirical Software Engineering 14(2):131–164, 2009, doi:10.1007/s10664-008-9102-8. **Đã đăng.** Bản mở: PDF trên Chalmers — đã đọc toàn văn 12/12/2026.
- **Đóng góp:** hướng dẫn case study trong kỹ nghệ phần mềm: mục tiêu có thể là thăm dò, mô tả, giải thích hoặc cải tiến; thiết kế, thu thập dữ liệu, phân tích và báo cáo; kèm checklist được suy ra có hệ thống từ các checklist sẵn có và đánh giá qua nghiên cứu sinh và mạng lưới nghiên cứu.
- **Nối RQ:** phương pháp — dùng cho chương 4 (thiết kế) và phần threats cho case study DevBench và đánh giá tại bộ phận (BG-10).
- **Đã đọc:** toàn văn 12/12/2026, AI đối chiếu; Hiền đã duyệt 12/12/2026.
- **Người đọc:** Hiền.

### 10. `chen2024chatunittest` — ChatUniTest: A Framework for LLM-Based Test Generation

- **Nguồn:** FSE 2024 Companion, tr. 572–576, doi:10.1145/3663529.3663801. **Đã đăng.** Bản mở: arXiv 2305.04764 — đã đọc toàn văn 12/12/2026 (bài ngắn 5 trang).
- **Đóng góp:** ChatUniTest dùng cơ chế focal context thích ứng và vòng generation–validation–repair để sửa test sinh sai; trong đánh giá, thắng TestSpark và EvoSuite ở một nửa số dự án và đạt line coverage cao nhất, kèm user study.
- **Nối RQ:** RQ1 — vòng kiểm–sửa gần với cổng 2 (sandbox rồi sửa); đề tài đo hiệu quả của cổng trên dữ liệu chưa dùng thay vì coverage đơn thuần.
- **Đã đọc:** toàn văn 12/12/2026, AI đối chiếu; Hiền đã duyệt 12/12/2026.
- **Người đọc:** Hiền.

### 11. `nan2025intut` — Test Intention Guided LLM-Based Unit Test Generation

- **Nguồn:** ICSE 2025, tr. 1026–1038, doi:10.1109/ICSE55347.2025.00243. **Đã đăng.** Chưa có bản mở toàn văn; đã đọc abstract + thông tin IEEE Xplore 12/12/2026.
- **Đóng góp:** IntUT đưa "test intention" (đầu vào, hành vi mock, kết quả mong đợi) vào prompt để dẫn LLM; trên 3 dự án Java công nghiệp, branch coverage tăng 94% và line coverage tăng 49% so với sinh test trực tiếp; live study trên 3 dự án Java mới đạt trên 80% line coverage và giảm 30% thời gian viết test.
- **Nối RQ:** RQ1 và RQ4 — "kết quả mong đợi" chính là oracle do người viết; đề tài kiểm xem đặc tả UT của công cụ BA tạo sinh có thay được bước viết oracle đó không.
- **Đã đọc:** abstract + thông tin hội nghị (chưa có toàn văn mở); Hiền đã duyệt 12/12/2026 theo abstract — đọc toàn văn qua thư viện sau.
- **Người đọc:** Hiền.

### 12. `wang2026reag` — Requirements-Augmented Generation for Trustworthy Acceptance Testing of LLM-Based Software

- **Nguồn:** ASE 2026, tr. 3993–4005, doi:10.1145/3832783.3834491. **Đã đăng.** Bản mở: arXiv 2608.12970 — đã đọc toàn văn 12/12/2026.
- **Đóng góp:** REAG truy hồi yêu cầu, kiến thức miền và persona để sinh oracle nghiệm thu theo ngữ cảnh, rồi lọc bằng phán xét tầng có hiệu chuẩn độ tin cậy; case study công nghiệp trên một ứng dụng tư vấn dinh dưỡng đang chạy đạt 3,91/5 điểm chất lượng oracle, 82% ca đủ hoặc biên, bộ lọc đạt 98,8% độ chính xác, nâng điểm lên 4,30 và tiết kiệm 31,7% chi phí.
- **Nối RQ:** RQ1 và RQ4 — chuỗi yêu cầu → oracle nghiệm thu đúng chuỗi của đề tài; khác ở chỗ đối tượng là phần mềm dựa trên LLM, còn đề tài là thư viện thường với kịch bản Gherkin.
- **Đã đọc:** toàn văn 12/12/2026, AI đối chiếu; Hiền đã duyệt 12/12/2026.
- **Người đọc:** Hiền.

## Link

| # | Bài | Link |
|---|---|---|
| 1 | Konstantinou et al., Can we find bugs using LLM-generated oracles? | https://arxiv.org/abs/2410.21136 |
| 2 | Alshahwan et al., TestGen-LLM (FSE 2024 Companion) | https://doi.org/10.1145/3663529.3663839 · https://arxiv.org/abs/2402.09171 |
| 3 | Schäfer et al., An Empirical Evaluation… (TSE 2024) | https://doi.org/10.1109/TSE.2023.3334955 · https://arxiv.org/abs/2302.06527 |
| 4 | Mündler et al., SWT-Bench (NeurIPS 2024) | https://arxiv.org/abs/2406.12952 |
| 5 | Dinella et al., TOGA (ICSE 2022) | https://doi.org/10.1145/3510003.3510141 |
| 6 | Bodicoat et al., Understanding LLM-Driven Test Oracle Generation (AIware 2025) | https://doi.org/10.1109/AIWARE69974.2025.00011 |
| 7 | Barr et al., The Oracle Problem in Software Testing (TSE 2015) | https://doi.org/10.1109/TSE.2014.2372785 · PDF: https://earlbarr.com/publications/testoracles.pdf |
| 8 | Harman et al., Mutation-Guided LLM-based Test Generation at Meta (FSE 2025) | https://doi.org/10.1145/3696630.3728544 · https://arxiv.org/abs/2501.12862 |
| 9 | Runeson & Höst, Guidelines for Case Study Research (EMSE 2009) | https://doi.org/10.1007/s10664-008-9102-8 · PDF: https://www.cse.chalmers.se/~feldt/advice/runeson_2009_emse_case_study_guidelines.pdf |
| 10 | Chen et al., ChatUniTest (FSE 2024 Companion) | https://doi.org/10.1145/3663529.3663801 · https://arxiv.org/abs/2305.04764 |
| 11 | Nan et al., Test Intention Guided LLM-Based Unit Test Generation (ICSE 2025) | https://doi.org/10.1109/ICSE55347.2025.00243 |
| 12 | Wang et al., REAG (ASE 2026) | https://doi.org/10.1145/3832783.3834491 · https://arxiv.org/abs/2608.12970 |

## Ghi chú chung

- Bài 1 là **preprint duy nhất**; 11 bài còn lại đã đăng. Nếu Hoàng/Duy muốn toàn bộ published thì thay bài 1 bằng một bài oracle published khác (TOGA đã có trong danh sách nên không dùng lại) và vẫn giữ đủ 12.
- BAN_GIAO gọi bài 8 là "Foster và cộng sự" theo bản arXiv; bản đăng FSE 2025 xếp Harman đứng đầu — khi viết dùng "Harman và cộng sự (2025)".
- Nguồn đọc: 6 bài của Thuỳ Anh do chị ấy đọc và viết, gửi 12/12/2026 (nguồn: `work/WS3-thuyanh/bg06_doc_bai.md`), Hiền ghép nguyên văn; 6 bài của Hiền đã đối chiếu toàn văn 5 bài (Barr, Harman, Runeson, ChatUniTest, REAG), riêng IntUT đọc abstract — **Hiền đã duyệt 6/6 ngày 12/12/2026**. Đủ 12/12 bài có câu nối RQ.
