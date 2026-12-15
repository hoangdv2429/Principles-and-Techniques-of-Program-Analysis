# BG-06 · Tìm tài liệu có hệ thống

Người làm: Nguyễn Thị Thu Hiền · Ngày: 10/12/2026; cập nhật 12/12/2026 · Việc: BG-06 (`BAN_GIAO.md`, hạn 13/12) · Trạng thái: **đã sàng lọc xong, đủ 12/12 bài có tóm tắt và câu nối RQ**; chỉ chạy được arXiv và Crossref (không có tài khoản Scopus/IEEE/ACM); chốt 12 bài và metadata.

Mục tiêu: bổ sung 8–12 bài mới, ưu tiên bản đã xuất bản, phủ hai mảng còn thiếu theo nhận xét của giảng viên (oracle và sinh test trong công nghiệp). Kết quả: **12 bài = 7 bắt buộc + 3 chọn theo khoảng trống + 2 từ sàng lọc**.

Ba bài [10], [14], [16]: PDF trong `Reference/pdf/`; đã đọc toàn văn và viết lại câu tóm tắt trong `related_work.md` ngày 13/12/2026 (nguồn tóm tắt ghi "toàn văn PDF").

6 bài của Hiền: đã đối chiếu toàn văn 5 bài (Barr, Harman, Runeson, ChatUniTest, REAG) ngày 12/12/2026; IntUT đọc abstract — Hiền đã duyệt 6/6 ngày 12/12/2026 (IntUT duyệt theo abstract, đọc toàn văn sau).

6 bài của Thuỳ Anh: chị ấy đọc và viết, gửi 12/12/2026 (`work/WS3-thuyanh/bg06_doc_bai.md`, nhánh `ws3-thuyanh`); Hiền ghép nguyên văn vào `bg06_bai_moi.md` và `related_work.md` ngày 12/12/2026.

## 1. Bảng từ khoá 5 nhóm

| Nhóm | Khái niệm | Từ khoá tiếng Anh (dùng trong chuỗi truy vấn) |
|---|---|---|
| 1. Bài toán | Từ yêu cầu/đặc tả sinh test; BDD/Gherkin | `test generation`, `test case generation`, `requirement`, `specification`, `Gherkin`, `BDD`, `acceptance test` |
| 2. Tác tử | LLM agent sinh test, chạy được code, tự sửa | `LLM`, `large language model`, `agent`, `code agent`, `tool use`, `execution feedback`, `repair` |
| 3. Oracle | Oracle/assertion, hành vi mong đợi vs thực tế | `test oracle`, `oracle problem`, `assertion generation`, `expected behavior`, `oracle classification` |
| 4. Đo chất lượng | Mutation, coverage, phát hiện lỗi, benchmark | `mutation testing`, `mutation score`, `kill`, `fault detection`, `coverage`, `benchmark`, `Pass@1` |
| 5. Công nghiệp | Triển khai, chi phí, người dùng | `industrial`, `industry`, `deployment`, `adoption`, `cost`, `developer study` |

## 2. Tiêu chí nhận/loại (viết trước khi sàng lọc)

**Nhận** — phải đủ cả bốn:

1. Đã xuất bản: journal hoặc proceedings có DOI/venue, 2020–2026 (bài bắt buộc trong BAN_GIAO là ngoại lệ).
2. Về LLM/agent sinh test hoặc oracle, hoặc yêu cầu → test, hoặc đo chất lượng test, hoặc triển khai trong công nghiệp.
3. Nối được ít nhất một RQ (ghi rõ ở cột "Liên hệ" của bài).
4. Không trùng 22 bài cũ và 7 bài bắt buộc.

**Loại** — một trong các dấu hiệu:

- Chỉ có preprint, không có bản đăng (trừ bài bắt buộc).
- Không liên quan sinh test/oracle (ví dụ kiểm thử chính LLM: safety, bias, red teaming).
- Chỉ sửa, đọc, tóm tắt hay chọn test (repair, readability, summarization, selection) — không sinh test/oracle.
- Ngoài phạm vi: GUI, mobile, robot, phần cứng/RTL, quantum, autonomous driving.
- Trùng hướng với bài đã có (ví dụ thêm một bài oracle generation na ná TOGA).

## 3. Chuỗi truy vấn và kết quả

### 3.1. arXiv — chạy ngày 10/12/2026

Đếm bằng `opensearch:totalResults` của arXiv API, mỗi truy vấn lấy `max_results=1`.

| Nhóm | Chuỗi truy vấn | Số kết quả |
|---|---|---:|
| Mẫu BAN_GIAO | `(all:"LLM" OR all:"large language model" OR all:agent) AND (all:"test generation" OR all:"test oracle") AND (all:requirement OR all:specification OR all:Gherkin OR all:BDD)` | **276** |
| 1. Bài toán | `all:"test generation" AND (all:"large language model" OR all:LLM OR all:agent) AND (all:requirement OR all:specification OR all:Gherkin OR all:BDD)` | **230** |
| 2. Tác tử | `(all:agent OR all:"code agent") AND (all:"test generation" OR all:"unit test") AND (all:"large language model" OR all:LLM)` | **185** |
| 3. Oracle | `(all:oracle OR all:assertion) AND (all:"test generation" OR all:"unit test") AND (all:"large language model" OR all:LLM)` | **83** |
| 4. Đo chất lượng | `(all:"mutation testing" OR all:"mutation score" OR all:"fault detection" OR all:coverage) AND (all:"test generation" OR all:"unit test") AND (all:"large language model" OR all:LLM)` | **198** |
| 5. Công nghiệp | `(all:industrial OR all:industry OR all:deployment) AND (all:"test generation" OR all:"unit test") AND (all:"large language model" OR all:LLM)` | **74** |

Tổng thô 6 truy vấn: 1.046 lượt (có trùng giữa các nhóm). Sau khi gộp và bỏ trùng theo arXiv id: **527 bản ghi**.

**Kết quả sàng lọc** (tiêu chí ở mục 2):

| Bước | Số |
|---|---:|
| Tìm được (6 truy vấn, thô) | 1.046 |
| Bỏ trùng | 527 |
| Sau sàng tiêu đề | 222 |
| Sau sàng tóm tắt | 149 |
| Kiểm bản đăng của 20 ứng viên sát nhất | 20 |
| Có bản đăng (kiểm Crossref) | 10 |
| Chọn bổ sung | **2** |

Hai bài chọn: `wang2026reag` (ASE 2026) và `bodicoat2025oracle` (AIware 2025) — bù đúng hai khoảng trống còn lại (yêu cầu → oracle nghiệm thu; nghiên cứu thực nghiệm về sinh oracle). Hai mươi ứng viên và quyết định:

| # | arXiv | Bài (rút gọn) | Bản đăng | Quyết định |
|---|---|---|---|---|
| 1 | 2608.12970 | Requirements-Augmented Generation for Trustworthy Acceptance Testing | ASE 2026 | **Chọn** |
| 2 | 2601.05542 | Understanding LLM-Driven Test Oracle Generation | AIware 2025 | **Chọn** |
| 3 | 2405.03786 | TOGLL: Correct and Strong Test Oracle Generation | ICSE 2025 | Dự phòng: trùng hướng TOGA |
| 4 | 2504.18985 | Tracking the Moving Target: Continuous Evaluation in Industry | EASE 2025 | Dự phòng: trùng hướng công nghiệp |
| 5 | 2405.12766 | Test Oracle Automation in the Era of LLMs | TOSEM 2025 | Dự phòng: trùng Barr |
| 6 | 2408.11324 | HITS: High-coverage Unit Test Generation via Method Slicing | ASE 2024 | Dự phòng: trùng hướng đo chất lượng |
| 7 | 2305.04207 | Evaluating and Improving ChatGPT for Unit Test Generation | PACMSE 2024 | Dự phòng: trùng Schäfer/ChatUniTest |
| 8 | 2501.17461 | AugmenTest: Enhancing Tests with LLM-Driven Oracles | ICST 2025 | Dự phòng: trùng TOGA |
| 9 | 2510.25297 | Understanding LLM-Generated Property-Based Tests | AIware 2025 | Dự phòng: phạm vi hẹp |
| 10 | 2607.05031 | LLM-Based Test Oracles: Source-of-Authority Taxonomy (SLR) | IEEE Access 2026 | Dự phòng: trùng Barr |
| 11 | 2607.10277 | From Business Requirements to Test Assertions | không có | Loại: preprint (bổ sung vào related work ngày 15/12/2026 vì sát RQ1; Hiền đã tự mở và xác nhận bài có thật; không tính vào 12 bài đã chọn) |
| 12 | 2606.08588 | LLM vs. Human Unit Tests: Fault Detection on Real Python Bugs | không có | Loại: preprint |
| 13 | 2604.25862 | RESTestBench: REST API Test Cases from NL Requirements | không có | Loại: preprint |
| 14 | 2610.14629 | Executable but Unfaithful: Mock, Stub, Assertion Generation | không có | Loại: preprint |
| 15 | 2610.32548 | Beyond Coverage and Mutation: Blind-Spot Analysis | không có | Loại: preprint |
| 16 | 2412.14137 | Design choices prevent LLM test generators from finding bugs | không có | Loại: preprint |
| 17 | 2407.00225 | Large-scale study of LLMs for test case generation | không có | Loại: preprint |
| 18 | 2411.01789 | Executable oracles for JDK Javadocs requirements | không có | Loại: preprint |
| 19 | 2412.02883 | TDD-Bench Verified | không có | Loại: preprint |
| 20 | 2602.10471 | TestExplora: Repository-Level Test Generation | không có | Loại: preprint |

### 3.2. Crossref — chốt 3 bài chọn theo khoảng trống

Ba bài dưới đây chốt bằng truy vấn Crossref ngày 08–10/12/2026, trước khi chạy sàng lọc: oracle, vòng sinh–kiểm–sửa, và "test intention".

| Bài | Truy vấn Crossref (bibliographic) | DOI |
|---|---|---|
| TOGA | `TOGA neural method test oracle generation` | 10.1145/3510003.3510141 |
| ChatUniTest | `ChatUniTest framework LLM test generation` | 10.1145/3663529.3663801 |
| IntUT | `Test Intention Guided LLM-Based Unit Test Generation` | 10.1109/ICSE55347.2025.00243 |

Ứng viên bị loại: *TestBench: Evaluating Class-Level Test Case Generation Capability of LLMs* (arXiv 2409.17561) — chỉ có preprint, không có bản đăng.

**Giới hạn truy cập:** không có tài khoản Scopus, IEEE Xplore và ACM DL (ACM DL không lọc được ngày nếu không có premium). Vì vậy sổ này chỉ ghi hai nguồn chạy được là arXiv và Crossref. BG-06 mục 2 yêu cầu bốn CSDL; báo cáo phải ghi rõ giới hạn này ở phần phương pháp tìm tài liệu, không được viết như đã tìm trên bốn CSDL.

## 4. Sơ đồ lọc

```
Nguồn 1: 7 bài bắt buộc (BAN_GIAO)                          7 → giữ 7
Nguồn 2: chọn theo khoảng trống (Crossref, 08–10/12)         4 → loại 1 (preprint) → giữ 3
Nguồn 3: arXiv 6 truy vấn + Crossref                       1.046 thô → 527 duy nhất
         → sàng tiêu đề (tiêu chí mục 2)                   222
         → sàng tóm tắt                                    149
         → kiểm bản đăng 20 ứng viên sát nhất              20
         → có bản đăng                                      10
         → chọn bổ sung (bù khoảng trống)                    2
Tổng giữ: 12 bài (7 + 3 + 2); 8 bài published để dự phòng
```

## 5. 12 bài bổ sung

| # | Khoá bib | Bài | Venue / DOI | Đã đăng? | Người đọc |
|---|---|---|---|---|---|
| 1 | `konstantinou2024oracles` | Can we find bugs using LLM-generated oracles? | arXiv 2410.21136 | **Preprint** | Thuỳ Anh |
| 2 | `alshahwan2024testgen` | Automated Unit Test Improvement using LLMs at Meta (TestGen-LLM) | FSE 2024 Companion, 10.1145/3663529.3663839 | Có | Thuỳ Anh |
| 3 | `schafer2024empirical` | An Empirical Evaluation of Using LLMs for Automated Unit Test Generation (TestPilot) | TSE 50(1), 10.1109/TSE.2023.3334955 | Có | Thuỳ Anh |
| 4 | `mundler2024swtbench` | SWT-Bench | NeurIPS 2024, arXiv 2406.12952 | Có (proceedings) | Thuỳ Anh |
| 5 | `dinella2022toga` | TOGA: A Neural Method for Test Oracle Generation | ICSE 2022, 10.1145/3510003.3510141 | Có | Thuỳ Anh |
| 6 | `bodicoat2025oracle` | Understanding LLM-Driven Test Oracle Generation | AIware 2025, 10.1109/AIWARE69974.2025.00011 | Có | Thuỳ Anh |
| 7 | `barr2015oracle` | The Oracle Problem in Software Testing: A Survey | TSE 41(5), 10.1109/TSE.2014.2372785 | Có | Hiền |
| 8 | `harman2025mutation` | Mutation-Guided LLM-based Test Generation at Meta (ACH) | FSE 2025, 10.1145/3696630.3728544 | Có | Hiền |
| 9 | `runeson2009guidelines` | Guidelines for Conducting and Reporting Case Study Research in SE | EMSE 14(2), 10.1007/s10664-008-9102-8 | Có | Hiền |
| 10 | `chen2024chatunittest` | ChatUniTest: A Framework for LLM-Based Test Generation | FSE 2024 Companion, 10.1145/3663529.3663801 | Có | Hiền |
| 11 | `nan2025intut` | Test Intention Guided LLM-Based Unit Test Generation (IntUT) | ICSE 2025, 10.1109/ICSE55347.2025.00243 | Có | Hiền |
| 12 | `wang2026reag` | Requirements-Augmented Generation for Trustworthy Acceptance Testing of LLM-Based Software | ASE 2026, 10.1145/3832783.3834491 | Có | Hiền |

Ghi chú tên bài 8: BAN_GIAO gọi là "Foster và cộng sự" theo bản arXiv (Foster đứng đầu); bản đăng FSE 2025 xếp **Harman** đứng đầu. Khoá bib dùng `harman2025mutation`, khi viết gọi "Harman và cộng sự (2025)".

Tóm tắt: 12/12 bài đã có đóng góp/liên hệ/ghi chú ở `related_work.md` **nhóm 10** và trong `bg06_bai_moi.md`. 6 bài của Hiền do Hiền đọc; 6 bài của Thuỳ Anh do chị ấy đọc và viết, gửi 12/12/2026 (`work/WS3-thuyanh/bg06_doc_bai.md`), Hiền ghép nguyên văn.

## 6. Việc còn lại trước 13/12

1. ~~Thuỳ Anh đọc toàn văn 6 bài của mình, viết câu đóng góp, gửi trước 11/12.~~ Xong 12/12/2026.
2. ~~Hiền gộp câu của Thuỳ Anh, kiểm `refs.bib` không còn mục nào được trích mà thiếu, rồi mới commit.~~ Xong 12/12/2026: 38 khoá, không thiếu khoá nào được trích.
3. ~~Chương 2 ghi rõ giới hạn: chỉ tìm trên arXiv + Crossref, không có Scopus/IEEE/ACM.~~ Xong 12/12/2026: đã thêm ghi chú giới hạn ở cuối chương 2.
