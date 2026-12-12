# BG-06 · 6 bài phần Thuỳ Anh

Người phụ trách: Đinh Thuỳ Anh · Ngày: 12/12/2026 · Gửi Hiền ghép vào `work/WS2-hien/bg06_bai_moi.md` (PR #42).

## 1. `konstantinou2024oracles` — Can we find bugs using LLM-generated oracles?

- **Nguồn đọc:** arXiv:2410.21136 (v1 28/10/2024, v2 05/10/2026). Preprint, chưa có bản đăng (Hiền kiểm Crossref 10/12/2026).
- **Đóng góp:** thí nghiệm có kiểm soát trên test của lập trình viên và test do EvoSuite sinh ở 24 repo Java, với hai việc phân loại oracle và sinh oracle, cho thấy oracle do LLM sinh chủ yếu bám hành vi thực tế của code (nên khó bắt lỗi), LLM sinh oracle chính xác hơn tự phân loại oracle (tới 13,29% trung bình), và mọi oracle LLM gợi ý đều cần người kiểm.
- **Nối RQ:** RQ2 — đây là hiện tượng "chép lỗi" mà đề tài đo khi agent thấy code có lỗi cài; khác ở chỗ bài cho LLM sinh từng oracle cho hàm Java, còn đề tài cho agent sinh trọn test từ kịch bản Gherkin và đo tác dụng của chỉ dẫn "kịch bản là chuẩn".
- **Người đọc:** Thuỳ Anh.

## 2. `alshahwan2024testgen` — Automated Unit Test Improvement using LLMs at Meta

- **Nguồn đọc:** FSE 2024 Companion, tr. 185–196, doi:10.1145/3663529.3663839. Đã đăng.
- **Đóng góp:** TestGen-LLM dùng LLM cải thiện test có sẵn và chỉ giữ test qua được các bộ lọc chứng minh có cải thiện đo được; trên Reels và Stories của Instagram, 75% test sinh ra build được, 57% pass ổn định và 25% tăng độ phủ; qua các đợt test-a-thon Instagram và Facebook, công cụ cải thiện 11,5% số lớp được áp dụng và kỹ sư Meta chấp nhận 73% đề xuất.
- **Nối RQ:** RQ4 — lọc nhiều tầng trước khi đưa test vào dùng ở quy mô công nghiệp, gần với bộ kiểm chứng 4 cổng; khác ở chỗ bộ lọc của Meta lấy độ phủ làm tiêu chí, còn cổng 4 của đề tài chấm bằng mutant vì RQ3 cho thấy pass và độ phủ chưa đủ dự báo khả năng bắt lỗi.
- **Người đọc:** Thuỳ Anh.

## 3. `schafer2024empirical` — An Empirical Evaluation of Using LLMs for Automated Unit Test Generation

- **Nguồn đọc:** IEEE TSE 50(1):85–105, 2024, doi:10.1109/TSE.2023.3334955. Đã đăng.
- **Đóng góp:** TestPilot cho LLM sinh unit test JavaScript từ chữ ký hàm, phần cài đặt và ví dụ trong tài liệu, gọi lại model kèm thông báo lỗi khi test hỏng; trên 25 gói npm (1.684 hàm API), gpt-3.5-turbo đạt độ phủ câu lệnh trung vị 70,2% và độ phủ nhánh 52,8%, cao hơn Nessie (51,3% và 25,6%).
- **Nối RQ:** RQ1 — vòng "test hỏng thì đưa lỗi cho model sửa" gắn với câu hỏi test hỏng ở khâu nào; khác ở chỗ bài đo độ phủ, còn đề tài tách khâu hỏng (sinh, biên dịch, nối, thực thi, oracle) và chấm bằng KillComplete.
- **Người đọc:** Thuỳ Anh.

## 4. `mundler2024swtbench` — SWT-Bench

- **Nguồn đọc:** NeurIPS 2024 (proceedings), arXiv:2406.12952. Đã đăng.
- **Đóng góp:** benchmark ghép issue thật trên các repo GitHub phổ biến với bản sửa lỗi và test chuẩn, cho thấy LLM sinh được test liên quan, agent dành cho sửa code làm tốt hơn các hệ thống chuyên sinh test, và dùng test sinh ra để lọc bản sửa giúp tăng khoảng gấp đôi precision của SWE-Agent.
- **Nối RQ:** RQ1 và RQ3 — cũng cho agent sinh test và chấm bằng khả năng bắt lỗi thật; khác ở chỗ đầu vào là mô tả issue và chấm bằng fail-to-pass, còn đề tài đi từ kịch bản Gherkin và chấm bằng mutant (KillComplete).
- **Người đọc:** Thuỳ Anh.

## 5. `dinella2022toga` — TOGA: A Neural Method for Test Oracle Generation

- **Nguồn đọc:** ICSE 2022, tr. 2130–2141, doi:10.1145/3510003.3510141. Đã đăng.
- **Đóng góp:** TOGA dùng transformer suy ra oracle ngoại lệ và oracle assertion từ ngữ cảnh của hàm cần kiểm, chính xác hơn các cách trước 33% (96% trên tập kiểm tra), và khi ghép với EvoSuite tìm được 57 lỗi thật trong các chương trình Java lớn, 30 lỗi trong đó không phương pháp tự động nào khác tìm ra.
- **Nối RQ:** RQ2 và RQ3 — bài nền về sinh oracle bám hành vi mong đợi; khác ở chỗ TOGA chỉ sinh oracle còn phần đầu test do EvoSuite tạo, còn đề tài để agent làm trọn test từ yêu cầu.
- **Người đọc:** Thuỳ Anh.

## 6. `bodicoat2025oracle` — Understanding LLM-Driven Test Oracle Generation

- **Nguồn đọc:** AIware 2025, tr. 29–39, doi:10.1109/AIWARE69974.2025.00011. Đã đăng. Bản tác giả: arXiv:2601.05542.
- **Đóng góp:** trên 36 lỗi Java lấy ngẫu nhiên từ benchmark GHRB, với StarCoder và GPT-4o-mini, bài cho thấy thêm cả lớp cần kiểm vào prompt nâng độ chính xác oracle từ 40,74% (chỉ phần đầu test) lên 53,64%, zero-shot (54,56%) tốt hơn chain-of-thought (31,11%) và tree-of-thoughts (29,26%), kiểu prompt ảnh hưởng lớn nhất (chênh 25,30 điểm), và cấu hình tốt nhất (GPT-4o, few-shot, cả lớp) đạt 74,44%.
- **Nối RQ:** RQ2 — bài thấy cho xem nhiều code hơn thì oracle chính xác hơn, trong khi C1 của đề tài thấy cho xem code chủ yếu giúp test nối đúng API chứ chưa làm oracle mạnh hơn; khác ở chỗ bài đo độ chính xác của từng oracle, còn đề tài đo KillComplete của cả test.
- **Người đọc:** Thuỳ Anh.
