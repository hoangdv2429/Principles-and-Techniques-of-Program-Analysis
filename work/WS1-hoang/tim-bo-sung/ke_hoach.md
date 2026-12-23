# Kế hoạch tìm tài liệu bổ sung trên OpenAlex

*Viết và commit ngày 23/12/2026, trước khi chạy truy vấn. Người làm: Đỗ Việt Hoàng (máy chính).*

## 1. Vì sao tìm thêm

Lần tìm ngày 10/12 (`work/WS2-hien/bg06_tim_kiem.md`) chỉ chạy được trên arXiv và Crossref. Góp ý lần 3 của giảng viên chỉ ra ba bài rất sát mà nhóm chưa trích. Lần này hỏi một câu hẹp: **còn bài nào rất sát mà nhóm bỏ sót không?** Đây là lần tìm bổ sung sau góp ý, không thay số liệu 1.046 → 527 → 222 → 149 của lần trước.

## 2. Nguồn

OpenAlex (`api.openalex.org/works`), trường `title_and_abstract.search`, năm 2023–2026. OpenAlex gom siêu dữ liệu từ Crossref, arXiv và nhiều nhà xuất bản, nhưng nhiều bản ghi thiếu tóm tắt; khi đó chỉ khớp theo tên bài. Nó không thay được Scopus, IEEE Xplore hay ACM DL.

Trước khi viết kế hoạch, máy chính đã gửi hai lần cùng một truy vấn ngắn (`"test generation" AND Gherkin`, một bản ghi) để thử kết nối; không dùng kết quả.

## 3. Truy vấn (chốt trước, không sửa sau khi xem kết quả)

`LLM` = `("large language model" OR "large language models" OR LLM OR LLMs OR "coding agent" OR "coding agents")`
`TEST` = `("test generation" OR "test case generation" OR "unit test" OR "unit tests" OR "test suite" OR "test suites" OR "acceptance test" OR "acceptance tests" OR "test oracle" OR "test oracles")`

| Mã | Ý | Chuỗi |
|---|---|---|
| Q1 | Từ yêu cầu sinh test | `LLM AND TEST AND ("natural language requirements" OR "software requirements" OR "user stories" OR "user story" OR Gherkin OR BDD OR "behavior-driven" OR "acceptance criteria" OR "requirements specification" OR "from specifications")` |
| Q2 | Mutation | `LLM AND TEST AND ("mutation testing" OR "mutation score" OR "mutation analysis" OR mutants)` |
| Q3 | Mã lỗi, mã nguồn làm lệch oracle | `LLM AND TEST AND ("buggy code" OR "incorrect code" OR "faulty code" OR "code under test" OR "actual behavior" OR "expected behavior" OR "intended behavior")` |
| Q4 | Kiểm và sửa bằng phản hồi | `LLM AND TEST AND ("execution feedback" OR "mutation feedback" OR "feedback loop" OR "iterative repair" OR "quality gate" OR "quality gates" OR "test validation")` |
| Q5 | Đặc tả kiểm thử trung gian | `LLM AND ("test specification" OR "test specifications" OR "test scenarios" OR "test plan" OR "test design" OR "manual test cases") AND ("test generation" OR "test case generation" OR "test automation" OR "test scripts")` |

Mỗi truy vấn lấy theo điểm liên quan, tối đa 1.000 bản ghi. Nếu nhiều hơn thì ghi rõ là đã cắt.

## 4. Tiêu chí

**Rất sát** khi đạt C1 và ít nhất một trong C2–C5:

- **C1.** LLM hoặc agent sinh test chạy được, hoặc sinh assertion/oracle, cho phần mềm.
- **C2.** Đầu vào là yêu cầu, đặc tả hoặc kịch bản bằng ngôn ngữ tự nhiên, **và** test được chấm bằng mutant, lỗi thật hoặc theo từng khâu hỏng (RQ1, RQ3).
- **C3.** So sánh có thấy và không thấy mã nguồn, hoặc mã đúng và mã có lỗi (RQ2).
- **C4.** Có bước kiểm hoặc phản hồi (chạy thử, mutant, cổng) trên test do LLM sinh, và **đo được phần thay đổi do bước đó** (RQ4).
- **C5.** Đánh giá đặc tả hoặc ca kiểm thử bằng ngôn ngữ tự nhiên do LLM viết, dùng làm bước trung gian trước khi có mã test (RQ4).

**Loại:** kiểm thử chính LLM; GUI, mobile, phần cứng/RTL, robot, lái xe tự động, lượng tử, hợp đồng thông minh; sinh mã mà test chỉ để chấm mã; chỉ chọn, sửa hay tóm tắt test; giáo dục; luận văn, bộ dữ liệu, bản ghi trùng; bài đã có trong `Reference/references.bib`.

Preprint được nhận (ba bài giảng viên nêu đều có trên arXiv) nhưng phải ghi rõ là preprint.

## 5. Các bước

1. Gộp, bỏ trùng theo tên bài đã chuẩn hoá, bỏ bài đã trích.
2. Sàng bằng luật từ khoá (`loc.py`), rồi AI đọc tên bài còn lại, rồi AI đọc tóm tắt theo mục 4.
3. Đưa Hoàng **không quá 10 bài**, mỗi bài có tiêu chí đạt và một câu lý do; đề nghị trích **không quá 5 bài**. Hoàng quyết định.
4. Bài được chọn phải khớp tên, tác giả, năm với Crossref hoặc arXiv trước khi vào `references.bib`. Câu viết về bài chỉ dùng điều có trong tóm tắt, trừ khi đã đọc toàn văn.
5. Không tìm thấy bài nào rất sát cũng ghi lại.

## 6. Giới hạn biết trước

Một người sàng cùng AI, không có người thứ hai sàng độc lập. Tiêu chí viết sau khi đã biết ba bài giảng viên nêu và biết kết quả của nhóm, nên đây là kiểm tra bỏ sót, không phải tổng quan hệ thống.
