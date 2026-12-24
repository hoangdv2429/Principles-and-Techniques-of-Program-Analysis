# Reference · Tài liệu tham khảo và tổng quan

Danh mục nền gồm 29 tài liệu nhóm đã trích trong hai lần báo cáo tiến độ (19/11 và 25/11/2026), do Đỗ Việt Hoàng lập ngày 28/11/2026; các bảng bên dưới được giữ nguyên (số thứ tự [n] theo slide báo cáo tiến độ). Cập nhật cho bản nộp cuối: Nguyễn Thị Thu Hiền, 18/12/2026.

- **BibTeX dùng trong báo cáo:** [`references.bib`](references.bib) — 47 khoá, đồng bộ với `work/WS2-hien/refs.bib` (23/12/2026): 22 khoá của hai báo cáo tiến độ, 12 bài bổ sung BG-06, 3 tài liệu phương pháp BG-03 (Popper, Hevner, Peffers), Braun & Clarke (BG-07) preprint Ma & Eisty (15/12/2026) ba bài thêm theo góp ý lần 3 của thầy (TestSuiteBench, RESTestBench, MutGen, 23/12/2026) và năm bài từ lượt tìm bổ sung trên OpenAlex ([`tim-bo-sung/`](../work/WS1-hoang/tim-bo-sung/), 23/12/2026).
- **Tổng quan tài liệu:** [`tong_quan.md`](tong_quan.md) — bốn mảng nghiên cứu, khoảng trống RQ1–RQ4, vị trí đề tài và danh mục 12 bài bổ sung BG-06.
- **File PDF:** [`pdf/`](pdf/), tên file là `<số>_<khoá BibTeX>.pdf` (26 file của danh mục nền 29 tài liệu).
- **Tóm tắt từng bài và nguồn kiểm chứng:** [`work/WS2-hien/related_work.md`](../work/WS2-hien/related_work.md), [`work/WS2-hien/bg06_bai_moi.md`](../work/WS2-hien/bg06_bai_moi.md).
- **Thông báo, hướng dẫn của giảng viên:** [`thong-bao/`](thong-bao/)

Các PDF để nhóm và giảng viên đọc khi chấm bài; bản quyền thuộc tác giả và nhà xuất bản, cần dùng lại thì lấy từ nguồn gốc. Bản arXiv có thể khác bản đăng tạp chí; khi trích dẫn thì dùng thông tin của bản đăng (xem `references.bib`).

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

## Bổ sung cho báo cáo cuối

Các tài liệu dưới đây không nằm trong danh mục nền 29 tài liệu của hai báo cáo tiến độ nhưng có trong `references.bib` của báo cáo cuối. PDF của nhóm bài BG-06 chưa có trong `pdf/`; nguồn tra cứu ở `work/WS2-hien/bg06_bai_moi.md` và `work/WS2-hien/related_work.md`.

### 12 bài bổ sung BG-06

| # | Khoá | Bài | Venue / nguồn | Người đọc |
|---|---|---|---|---|
| 1 | `konstantinou2024oracles` | Can we find bugs using LLM-generated oracles? | arXiv 2410.21136 (preprint) | Thuỳ Anh |
| 2 | `alshahwan2024testgen` | Automated Unit Test Improvement using LLMs at Meta (TestGen-LLM) | FSE 2024 Companion, 10.1145/3663529.3663839 | Thuỳ Anh |
| 3 | `schafer2024empirical` | An Empirical Evaluation of Using LLMs for Automated Unit Test Generation (TestPilot) | TSE 50(1), 2024, 10.1109/TSE.2023.3334955 | Thuỳ Anh |
| 4 | `mundler2024swtbench` | SWT-Bench | NeurIPS 2024, arXiv 2406.12952 | Thuỳ Anh |
| 5 | `dinella2022toga` | TOGA: A Neural Method for Test Oracle Generation | ICSE 2022, 10.1145/3510003.3510141 | Thuỳ Anh |
| 6 | `bodicoat2025oracle` | Understanding LLM-Driven Test Oracle Generation | AIware 2025, 10.1109/AIWARE69974.2025.00011 | Thuỳ Anh |
| 7 | `barr2015oracle` | The Oracle Problem in Software Testing: A Survey | TSE 41(5), 2015, 10.1109/TSE.2014.2372785 | Hiền |
| 8 | `harman2025mutation` | Mutation-Guided LLM-based Test Generation at Meta (ACH) | FSE 2025, 10.1145/3696630.3728544 | Hiền |
| 9 | `runeson2009guidelines` | Guidelines for Conducting and Reporting Case Study Research in SE | EMSE 14(2), 2009, 10.1007/s10664-008-9102-8 | Hiền |
| 10 | `chen2024chatunittest` | ChatUniTest: A Framework for LLM-Based Test Generation | FSE 2024 Companion, 10.1145/3663529.3663801 | Hiền |
| 11 | `nan2025intut` | Test Intention Guided LLM-Based Unit Test Generation (IntUT) | ICSE 2025, 10.1109/ICSE55347.2025.00243 | Hiền |
| 12 | `wang2026reag` | Requirements-Augmented Generation for Trustworthy Acceptance Testing of LLM-Based Software (REAG) | ASE 2026, 10.1145/3832783.3834491 | Hiền |

### Tài liệu bổ sung khác

| Khoá | Tài liệu | Dùng ở |
|---|---|---|
| `popper1959logic` | Popper, The Logic of Scientific Discovery | Triết lý khoa học, chương 3.2 |
| `hevner2004design` | Hevner và cộng sự, Design Science in Information Systems Research | Mục 3.2.4 |
| `peffers2007design` | Peffers và cộng sự, A Design Science Research Methodology for Information Systems Research | Mục 3.2.4 |
| `braun2006thematic` | Braun và Clarke, Using Thematic Analysis in Psychology | BG-07 (Hào); chưa trích trong báo cáo |
| `ma2026requirements` | Ma và Eisty, From Business Requirements to Test Assertions: Evaluating LLM-Generated Oracles on Real Bugs (arXiv 2607.10277, preprint) | Mục 2.3 (bổ sung 15/12/2026, ngoài 12 bài BG-06) |
| `egashira2026testsuitebench` | Egashira và cộng sự, TestSuiteBench: Coding Agents Struggle to Generate Strong Test Suites from Specifications (arXiv 2610.13065, preprint) | Mục 2.3, 2.6 (bổ sung 23/12/2026 theo góp ý lần 3 của thầy) |
| `kogler2026restestbench` | Kogler và cộng sự, RESTestBench: A Benchmark for Evaluating the Effectiveness of LLM-Generated REST API Test Cases from NL Requirements (arXiv 2604.25862, được nhận ở EASE 2026) | Mục 2.3, 2.6 (bổ sung 23/12/2026) |
| `wang2026mutgen` | Wang và cộng sự, Mutation-Guided Unit Test Generation with a Large Language Model (IEEE TSE, 10.1109/TSE.2026.3682975; arXiv 2506.02954) | Mục 2.2, 2.6 (bổ sung 23/12/2026) |
| `shi2026reqtestagent` | Shi và Song, ReqTestAgent: execution-grounded language-model agents for acceptance testing under requirement ambiguity (Frontiers in Artificial Intelligence, 10.3389/frai.2026.1960601) | Mục 2.5 (tìm bổ sung 23/12/2026) |
| `qi2026intention` | Qi và cộng sự, Generating Project-Specific Test Cases with Requirement Validation Intention (PACMSE/ISSTA, 10.1145/3832181) | Mục 2.3 (tìm bổ sung 23/12/2026) |
| `mathews2026validate` | Mathews và Nagappan, When AI-Generated Unit Tests Validate Bugs: The Risk of Faulty Assertions (IEEE Software, 10.1109/MS.2025.3597574) | Mục 2.2 (tìm bổ sung 23/12/2026) |
| `liang2026auditing` | Liang và cộng sự, Auditing and Decomposing Feedback-Driven Evolution in LLM Test Generation under the Oracle Problem (arXiv 2608.19626, preprint) | Mục 2.5 (tìm bổ sung 23/12/2026) |
| `alcantara2026brinai` | de Alcântara Júnior và cộng sự, An Agent-Based Approach for Automating Behavior-Driven Development (arXiv 2611.38338, preprint) | Mục 2.3 (tìm bổ sung 23/12/2026) |

## Cách lấy file

Người làm: Đỗ Việt Hoàng, 28/11/2026. Claude Code tải các bài có bản arXiv hoặc bản mở ([4]–[9], [11]–[13], [15], [20]–[23], [25]) rồi đối chiếu tên bài ở trang đầu của từng file. Ba bài gốc [1]–[3] và DesBench là file nhóm đã có, chuyển từ `Paper/` sang đây. Hoàng tải bằng trình duyệt các bài [10], [14], [16], [19], [24], [26], [27] (bản đăng); Claude Code đổi tên file và đối chiếu tên bài.
