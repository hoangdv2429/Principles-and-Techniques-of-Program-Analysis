# Phân tích hậu thực nghiệm WS6

- Người phụ trách: Trần Tuấn Việt (`viettt`), ngày 25/11/2026.
- Phạm vi: E2 (đầu vào được phép, output còn khóa), E1+ (hai feature `*_paths`), E1 (kết quả cuối và cấu hình, thiếu session).
- AI: đọc artefact, viết script tính/tra nguồn và đề xuất diễn giải. Việt chưa duyệt nhãn nguyên nhân hay kết luận thay nhóm.
- Không sửa source/prediction/score; không gọi model sinh test, không dựng môi trường, không commit/push.

## Đọc kết quả

- `findings.md`: báo cáo tiếng Việt, giả thuyết/phương pháp/quan sát/bằng chứng trái chiều/kết luận/giới hạn.
- `presentation_summary.md`: nội dung ngắn để review và trình bày.
- `e2_instances.csv`: requirement, mutant ID và trạng thái từng case; `e2_followup.md`: trình tự kiểm sau mở khóa.
- `e1plus_lineage.csv`, `e1plus_traceability.md`: UT → DD → BD → SRS → BRD, theo cạnh thật, cho từng instance được cấp UT. Bảng Gherkin → generated test và tầng đầu lệch nằm trong findings.
- `e1plus_selected_ut.json`, `e1plus_predictions.json`: fact thực nhận, code và đoạn assertion để đối chiếu.
- `e1_scores.json`, `summary_tables.json`: số liệu mô tả tính lại độc lập từ dữ liệu gốc.
- `e1_context_candidates.json`, `e1_pairs.json`: traceback và cặp test cuối; không phải timeline của agent.
- `session_links.json`, `session_events.json`, `execution_candidates.json`: mapping quota tới session, event với dòng nguồn, ứng viên lệnh để review.
- `e1_feedback_summary.json`: độ phủ session và các số đếm chưa xác định (NULL).
- `feedback_review.csv`: khung ghi command/failure/edit/pass theo dòng; `duyet_boi` để người phụ trách duyệt từng đề xuất nhãn.
- `evidence.jsonl`, `source_hashes.json`, `scope.json`: bằng chứng có cấu trúc, hash đầu vào, commit/phạm vi truy cập.

## Chạy lại phân tích

Từ gốc repo, chỉ cần Python 3 và Git có sẵn:

```sh
python3 work/WS6-viet/post_hoc_analysis/analyze.py
python3 work/WS6-viet/post_hoc_analysis/summarize.py
python3 work/WS6-viet/post_hoc_analysis/inspect_pairs.py
python3 work/WS6-viet/post_hoc_analysis/count_feedback.py
```

Script chỉ ghi các sản phẩm trong thư mục này, không thực thi generated test. Không cần thư viện bên ngoài, Docker, venv hay mạng. Các file báo cáo Markdown viết tay không bị ghi đè, trừ chỉ mục `e1plus_traceability.md` được sinh tự động. Nên chạy trên bản sao workspace WS6 của người phụ trách khi chuyển máy.

Đầu vào: `results/E1`, `results/E1r2` (quota, instances, exec), `results/Aplus`/`Aplus2` (intake, documents, tasks, predictions, quota), `Aplus2r2/quota.tsv`, chỉ `results/E2/inputs`, code cấu hình/prompt trong repo và clone pipeline/benchmark tại các commit nêu trong findings. Hai nguồn session mặc định: `codex-home/sessions`, `~/.codex/sessions`. Chỉ mở thân session có tên được manifest E1/A+ gán IID; không mở thân session E2. Việc file agreed xuất hiện sau này cũng không tự khiến script đọc E2 output.

Trên máy có session còn thiếu hoặc bản sao được giao, bổ sung nguồn:

```sh
python3 work/WS6-viet/post_hoc_analysis/analyze.py --sessions /duong-dan/session-da-duoc-giao
python3 work/WS6-viet/post_hoc_analysis/summarize.py
```

Phần thống kê feedback cần review `execution_candidates.json` và timeline trước khi điền `feedback_review.csv`: tách compile, dry-run, real execution; nối call_id và poll session_id; chỉ ghi sửa sau failure khi có patch ghi file thành công và xác định cùng instance. Chỉ đếm failure→pass khi có real run cùng scenario trước/sau, không dùng chấm cuối thay cho pass mà agent quan sát. Script cố ý không tự biến tìm từ khóa thành số đếm đã xác nhận. NULL vẫn giữ nếu chưa review. Manifest có entry thiếu IID và có retry: không lấy số dòng quota làm mẫu số instance hoặc session đã chạy test.

Phương pháp “độc lập”: script chính tự đếm instances và đọc exec, không nhập script so sánh/kết quả phân tích của thành viên khác. Các README đã đọc để xác định protocol và nguồn; số liệu mới đều tính từ artefact gốc. Không thực hiện mã hóa lại độc lập để đo đồng thuận bằng AI.

## Giới hạn

Bản main cục bộ chưa chứa file agreed mở khóa E2. Không khẳng định trạng thái remote. Các số 0/30 và 4/30 trong đề bài không được coi là kết quả đã kiểm lại. Không có session E1 khớp tên trên máy hiện tại; bằng chứng runtime trên stub lấy từ Aplus2, chỉ minh họa khả năng kỹ thuật, không thay cho E1. Các nhãn/cơ chế trong báo cáo là đề xuất AI để Việt review, không thay bộ nhãn chính của WS2/WS3.

## Đếm feedback sau khi người phụ trách review

Mỗi dòng `feedback_review.csv` tương ứng một session đã nối đúng IID. Điền năm cờ 0/1: `ran_test` (real scenario execution, không tính compile/dry-run), `received_failure`, `edited_after_failure`, `failure_to_pass`, `context_table_edit`; kèm dòng command/output/patch, nhãn cơ chế và người duyệt `duyet_boi`. Không điền 0 cho sự kiện chưa xác định. Dòng thiếu người duyệt không được đếm.

Chạy `python3 work/WS6-viet/post_hoc_analysis/count_feedback.py` để tạo `e1_feedback_reviewed_counts.json`. Script kiểm mapping/duplicate/thứ tự dòng và tính trên tập được duyệt; không ngoại suy session thiếu. Mở log để kiểm thật nội dung các dòng vẫn là trách nhiệm người duyệt. Khi file review rỗng, năm số đếm giữ NULL.
