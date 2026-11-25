# Phân tích ca E1, E1+, E2 và kiểm từng suy đoán

Người làm: Đỗ Việt Hoàng (WS1) · Ngày: 24–25/11/2026 · Dữ liệu: `main` tại `861025c`
Trạng thái: **AI (phiên claude.ai của Hoàng) soạn và chạy script; Hoàng kiểm lại 7 suy đoán trên máy chính (25/11). Chưa duyệt.**

Số lấy từ `ket_qua.md`, đầu ra nguyên văn của các script dưới đây (`AGENTS.md`, quy tắc 10). Số đếm log phiên lấy từ `chay_thu.md` (xem `README.md`).

- **Phân tích E2 ở đây làm SAU khi đã xem kết quả E2, ngoài giao thức của Hiền.** Chỉ báo là "quan sát chi tiết (làm sau khi xem số, ngoài giao thức)".
- **Phân loại nguyên nhân lượt trượt ở đây là sơ bộ.** Phân loại chính thức là Việc 4 của Hiền (hạn 30/11, Thuỳ Anh rà soát, `PHAN_CONG.md`); `e1_luot_truot.py` là đầu vào cho việc đó.

## Script

Chạy từ gốc repo, Python 3 thư viện chuẩn, chỉ đọc `results/` và `work/WS3-thuyanh/ut_codes.csv`. Không dựng lại môi trường chấm.

| Script | Câu hỏi |
|---|---|
| `e1_luot_truot.py` | Lượt trượt E1, A+ do đâu; lượt trượt do `context.table` báo lỗi gì, có cảnh báo của behave không |
| `e1_dat_chua_kc.py` | Vì sao test đạt mà chưa KC: "suýt đạt", mở tài liệu mẫu hay không (ví dụ `par-access-inner-content:7`), mutant sống có nằm trên dòng test chạy qua không |
| `paths_execute.py` | algorand-sdk `*_paths`: gửi request thật thì đạt hay trượt; lượt trượt sai ở đâu; A+ so với A tách theo feature |
| `e2_chinh_test.py` | E2: ca không diệt lỗi đã cài, diff test lượt có lỗi với lượt đối chứng |
| `aplus_theo_feature.py` | E1+: KC của A, A+, B theo feature, cạnh nhãn đặc tả UT |
| `cong_cu_ba_duong_dan.py` | Đường dẫn API trong đầu vào còn ở tài liệu nào công cụ BA sinh ra; ca "không kiểm được" theo feature |
| `repro_context_table.py` | Chạy lại test có gán `context.table` trên python-docx 06/2025 (clone và venv ngoài repo), trước và sau khi đổi tên biến; khoảng 6 phút |
| `tao_ket_qua.py` | Chạy lại các script trên (trừ `repro_context_table.py`) và ghi `ket_qua.md` |
| `common.py` | Đọc `instances.jsonl`, `predictions.norm.jsonl`, `exec.jsonl`, `mutation/w*.jsonl`, `cache/manifest.json` |

`python3 work/WS1-hoang/phan-tich-ca/tao_ket_qua.py`

## Tóm tắt quan sát

1. **E1: 59 lượt trượt = 58 lượt nối sai + 1 lượt sai oracle.** 50 gán `context.table` (45 báo `NoneType`, 5 báo assertion sai; cảnh báo `ContextMaskWarning` đọc được ở 25/50, 25 lượt còn lại bị cắt đầu ra); 7 URL khác kịch bản; 1 gọi API sai kiểu tham số (`atomic_transaction_composer:7`); 1 sai oracle (`doc-coreprops:7`). Benchmark xếp cả 59 vào `assertion_failure`. A+: 15/15 lượt trượt python-docx cũng do `context.table`. Đổi tên biến thì 47/50 đạt (python-docx 06/2025, chưa ai kiểm lại).
2. **Test đạt mà chưa KC chủ yếu vì không chạy tới code.** Mở tài liệu mẫu KC 82%, tự dựng 42%. Mutant sống không nằm trên dòng test chạy qua: python-docx 93,3% (3.394/3.636; nhóm tự dựng 94%), algorand-sdk 68%.
3. **`*_paths`:** không thấy code, gửi request thì trượt 10/12, không gửi 6/33 (p = 0,0001, lạc quan vì lượt không độc lập). 6 lượt không gửi mà trượt: 4 lượt `:58` thừa `header-only=false`, 2 lượt indexer lệch thứ tự tham số. B gửi 6 lần, đạt cả 6.
4. **B đạt nhiều hơn gắn với việc chạy được test** (`chay_thu.md`): B 218/218 phiên chạy được test thì đạt; 16/16 lượt B trượt là phiên không chạy được. A: python-docx 0/246, algorand-sdk 5/114. Quan sát, không phải thí nghiệm.
5. **E2: 4/30 test không diệt lỗi đã cài**, chỗ khác đối chứng nằm đúng ở lỗi. Prompt mọi nhánh: "run and pass against the unmodified production code"; facts mọi task: harness chấm "against a separate, complete implementation". Cùng đề bài, 26/30 test vẫn giữ assertion theo yêu cầu. Chưa có log phiên E2.
6. **E1+:** 14/15 feature chênh ≤ 1 KC; ngoại lệ `v2algodclient_paths` (A 10/12, A+ 6/12), 4 lượt trượt mới của A+ đều gửi request và bị lặp đường dẫn. A+ gửi request 8/19 so với A 4/26 (p = 0,086); tách theo feature cùng chiều (indexer p = 0,35; algod p = 0,093): chưa đủ bằng chứng.
7. **Công cụ BA bỏ đường dẫn API từ bước tách yêu cầu:** đầu vào 129 và 47 lần `/v2/`, mọi tài liệu sau 0 lần. 102/102 ca "không kiểm được" đã duyệt ở hai feature này; 5 ca cùng nhãn chưa duyệt.

## Kết quả kiểm từng suy đoán (25/11)

| # | Suy đoán | Kết quả | Kiểm ở | Sửa câu chữ |
|---|---|---|---|---|
| 1 | 50 lượt trượt do gán `context.table` | Đúng: 50/51 lượt trượt python-docx E1; A+ 15/15 | Repo, máy chính | 45 `NoneType`, 5 assertion sai |
| 2 | Gửi request thì trượt 10/12, không gửi 6/33 | Số đúng, p = 0,0001 | Repo, máy chính | 4 ca `:58` + 2 ca lệch thứ tự tham số; p lạc quan |
| 3 | B tốt hơn vì chạy thử được test | Ủng hộ (`chay_thu.py`) | Máy chính | Nói "gắn với", không nói "do" |
| 4 | Mutant sống vì test không chạy tới | Khớp | Repo, máy chính | Ghi rõ mẫu số 93% hay 94% |
| 5 | E2: test chỉnh cho khớp code lỗi | Khớp phần dữ liệu; chưa có log | Repo, máy chính | Thêm câu đề bài; chưa nói "chạy rồi mới sửa" |
| 6 | Công cụ BA mất đường dẫn từ bước đầu | Đúng nguyên văn | Repo, máy chính | Thêm 102/102 ca ở hai feature |
| 7 | Đặc tả UT kéo agent gửi request | Chưa đủ bằng chứng | Repo, máy chính | Ghi lệch tập instance |

## Đối chiếu với phân tích hậu thực nghiệm của Việt (25/11)

Nguồn: `work/WS6-viet/post_hoc_analysis/findings.md`, nhánh `ws6-viet-post-hoc` (commit `9bb2fa3`, chưa gộp vào `main`, chờ Việt duyệt). Việt làm độc lập, không dùng script ở thư mục này.

| Điểm | Việt kết luận | So với phân tích ở đây |
|---|---|---|
| Nhãn `assertion_failure` của E1 | Gộp cả exception của framework (ví dụ `tbl-merge-cells:42` lỗi ở `context.table.cell`, chưa tới Then) | Cùng kết luận với quan sát 1 |
| E1+: mất thông tin ở chuỗi tài liệu | SUPPORTED: BRD chỉ trích dòng When, bỏ Then và Examples; SRS đổi đối tượng nghiệm thu sang dữ liệu trả về | Chi tiết hơn quan sát 7 (chỉ đếm `/v2/`) |
| E1+: test cuối có bị kéo sang kiểm dữ liệu trả về không | CONTRADICTED: 13/13 prediction vẫn kiểm đường dẫn | Khớp; `paths_execute.py` đếm thêm: 19/19 lượt A+, 26/26 lượt A, 26/26 lượt B |
| E1: cơ chế "chạy thử rồi sửa" | INCONCLUSIVE (máy Việt không có log phiên E1); A vẫn gọi được lệnh test nhưng dừng ở thân hàm bị che ("implementation hidden", phiên A+) | Bổ sung cho quan sát 4 (`chay_thu.md` chỉ đếm, không có timeline); đề xuất thiết kế 2 × 2 có runner kín |
| E2: cơ chế | INCONCLUSIVE; `program_sanity_check:3`: chính kịch bản viết "if the heuristic sanity check throws an error", nên assertion có điều kiện có thể chỉ theo câu chữ | Sửa quan sát 5: 3 ca rõ, 1 ca không phân biệt được. Quy trình kiểm theo timeline: `e2_followup.md` của Việt |
| E2 còn khoá? | Việt làm trên `f677297` (22/11), lúc đó chưa có `e2_labels_agreed.csv` | Trên `main`, file này đã gộp ngày 23/11 (`d85626c`), nên E2 đã mở khoá theo quy tắc 7; Việt có thể chạy `e2_followup.md` |

## Còn phải làm

- Log 4 phiên E2 ở máy thứ hai: Việt chạy theo `e2_followup.md` (E2 đã mở khoá trên `main`).
- Hiền phân loại chính thức nguyên nhân lượt trượt (30/11).
- Nếu muốn dùng "47/50" trên slide: một người khác chạy lại `repro_context_table.py`.

## Phần dùng AI

Claude (Opus 5.5, phiên claude.ai của Hoàng) đọc dữ liệu, viết các script ở bảng trên, chạy, và soạn file này. Hoàng cần đọc lại cách phân loại trong `e1_luot_truot.py`, quy ước "mở tài liệu mẫu" và cách đối chiếu dòng mutant với độ phủ trong `e1_dat_chua_kc.py`. `chay_thu.py` do AI máy chính viết, xem `README.md`.
