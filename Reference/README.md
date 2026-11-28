# Reference · Tài liệu tham khảo

29 tài liệu nhóm đã trích trong hai lần báo cáo tiến độ (19/11 và 25/11/2026). Số thứ tự [n] giống số trong slide.

- **File PDF:** [`pdf/`](pdf/), tên file là `<số>_<khoá BibTeX>.pdf`.
- **BibTeX:** [`work/WS2-hien/refs.bib`](../work/WS2-hien/refs.bib), có 22 mục ([1]–[16], [22]–[27]). Các mục [17]–[21], [28], [29] chưa có trong `refs.bib`.
- **Tóm tắt từng bài và liên hệ với đề tài:** [`work/WS2-hien/related_work.md`](../work/WS2-hien/related_work.md)
- **Thông báo, hướng dẫn của giảng viên:** [`thong-bao/`](thong-bao/)

Các PDF chỉ để nhóm và giảng viên đọc. Repo để chế độ riêng tư, không công khai. Bản arXiv có thể khác bản đăng tạp chí; khi trích dẫn thì dùng thông tin của bản đăng (xem `refs.bib`).

## Danh mục

Cột PDF: **có** nghĩa là file đã có trong `pdf/`. **chưa** nghĩa là bài truy cập được nhưng chưa tải về (tải bằng trình duyệt hoặc dùng bản Hiền đã có). **không** nghĩa là sách, tiêu chuẩn hoặc bài cũ không có bản mở.

### [1]–[3] Ba bài gốc giảng viên giao (Chương 9)

| # | Khoá | Bài | PDF |
|---|---|---|---|
| 1 | `liang2026llmtestgen` | LLM-Based Test Generation: Information Sources, Generation Strategies, and Quality Evidence (arXiv 2610.05001) | có |
| 2 | `ba2026metamorphic` | Metamorphic Coverage (PACMSE, ISSTA 2026; arXiv 2508.16307v2) | có |
| 3 | `wang2026namerts` | Names Are All You Need: Effective and Safe Regression Test Selection for Python (arXiv 2605.25356) | có |

### [4]–[5] Hai benchmark dùng trong đề tài

| # | Khoá | Bài | Dùng làm gì | PDF |
|---|---|---|---|---|
| 4 | `qi2026req2test` | Benchmarking LLM Agents for Behaviorally Adequate Test Generation from Software Requirements (arXiv 2610.36584) | Benchmark chính, thước đo KillComplete | có |
| 5 | `li2024deveval` | Prompting Large Language Models to Tackle the Full Software Development Lifecycle: A Case Study (DevBench/DevEval, arXiv 2403.08604) | Case study DevBench, 2 repo Java | có |

### [6]–[16] 11 bài tìm trên ScienceDirect

| # | Khoá | Bài | Nguồn PDF | PDF |
|---|---|---|---|---|
| 6 | `walczak2026impact` | Impact of code context and prompting strategies on automated unit test generation… (JSS 2026) | arXiv 2507.14256 | có |
| 7 | `alagarsamy2025enhancing` | Enhancing large language models for text-to-testcase generation (JSS 2025) | arXiv 2402.11910 | có |
| 8 | `dakhel2024effective` | Effective test generation using pre-trained LLMs and mutation testing (IST 2024) | arXiv 2308.16557 | có |
| 9 | `alagarsamy2024a3test` | A3Test: Assertion-Augmented Automated Test case generation (IST 2024) | arXiv 2302.10352 | có |
| 10 | `navarro2026automatic` | Automatic test case generation using NLP: A systematic mapping study (IST 2026) | ScienceDirect (bản đăng) | có |
| 11 | `fischbach2023automatic` | Automatic creation of acceptance tests by extracting conditionals from requirements (JSS 2023) | arXiv 2202.00932 | có |
| 12 | `binamungu2023bdd` | Behaviour driven development: A systematic mapping study (JSS 2023) | arXiv 2305.05567 | có |
| 13 | `hassani2026law` | From law to Gherkin: … LLM-generated behavioral specifications from food-safety regulations (IST 2026) | arXiv 2508.20744 | có |
| 14 | `schwartz2018investigating` | Investigating faults missed by test suites achieving high code coverage (JSS 2018) | ScienceDirect (bản đăng) | có |
| 15 | `papadakis2019mutation` | Mutation Testing Advances: An Analysis and Survey (Advances in Computers 2019) | Bản preprint của tác giả, mutationtesting.uni.lu/survey.pdf | có |
| 16 | `zhu2021kill` | How to kill them all: … code observability on mutation testing (JSS 2021) | ScienceDirect, truy cập mở CC BY | có |

### [17]–[21] Phương pháp nghiên cứu

| # | Tài liệu | PDF |
|---|---|---|
| 17 | C. Wohlin và cộng sự, *Experimentation in Software Engineering*, Springer, 2012 | không (sách) |
| 18 | Q. McNemar, "Note on the sampling error of the difference between correlated proportions or percentages", Psychometrika, 1947 | không |
| 19 | L. Inozemtseva, R. Holmes, "Coverage is not strongly correlated with test suite effectiveness", ICSE 2014 | có (`19_inozemtseva2014coverage.pdf`) |
| 20 | P. Ralph và cộng sự, "Empirical Standards for Software Engineering Research" (arXiv 2010.03525) | có (`20_ralph2021empirical.pdf`) |
| 21 | J. Sallou, T. Durieux, A. Panichella, "Breaking the Silence: the Threats of Using LLMs in Software Engineering", ICSE-NIER 2024 (arXiv 2312.08055) | có (`21_sallou2024breaking.pdf`) |

### [22]–[29] Bổ sung ở lần báo cáo 2

| # | Khoá | Bài | Nguồn PDF | PDF |
|---|---|---|---|---|
| 22 | `milchevski2025multistep` | Multi-Step Generation of Test Specifications using LLMs for System-Level Requirements (ACL 2025 Industry) | ACL Anthology | có |
| 23 | `ferreira2025acceptance` | Acceptance Test Generation with LLMs: An Industrial Case Study (AST 2025) | arXiv 2504.07244 | có |
| 24 | `leonquinstedt2026restat` | REST-at: An LLM-Based Tool for Automating Traceability between Requirements and Test Cases (AST 2026) | ACM, truy cập mở CC BY | có |
| 25 | `huang2026incorrect` | Measuring the Influence of Incorrect Code on Test Generation (ICSE 2026) | arXiv 2409.09464v3 | có |
| 26 | `zhao2026misguidance` | Evaluating and Mitigating the Misguidance Effect of Buggy Code in LLM-Generated Unit Tests (PACMSE, ISSTA 2026) | ACM, truy cập mở CC BY | có |
| 27 | `zhao2026coverage` | Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? (PACMSE, ISSTA 2026) | ACM | có |
| 28 | — | ISO/IEC/IEEE 29148:2018, Requirements engineering | Tiêu chuẩn có phí | không |
| 29 | — | J. Cohen, "A coefficient of agreement for nominal scales", 1960 | — | không |

### Đã xem xét nhưng không dùng

| Bài | Lý do | PDF |
|---|---|---|
| X. He và cộng sự, "From What to How: Bridging User Requirements with Software Development Using LLMs" (DesBench, arXiv 2602.13611) | Ứng viên benchmark, bị loại vì chưa công bố dữ liệu (slide báo cáo 1) | có (`x_he2026desbench.pdf`) |

## Cách lấy file

Người làm: Đỗ Việt Hoàng, 28/11/2026. Claude Code tải các bài có bản arXiv hoặc bản mở ([4]–[9], [11]–[13], [15], [20]–[23], [25]) rồi đối chiếu tên bài ở trang đầu của từng file. Ba bài gốc [1]–[3] và DesBench là file nhóm đã có, chuyển từ `Paper/` sang đây. Hoàng tải bằng trình duyệt các bài [10], [14], [16], [19], [24], [26], [27] (bản đăng); Claude Code đổi tên file và đối chiếu tên bài.
