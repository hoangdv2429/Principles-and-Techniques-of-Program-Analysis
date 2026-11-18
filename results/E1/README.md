# E1 — A (view TH) so với B (view không che), kết quả chính

- Mẫu: 180 instance, lấy mẫu phân tầng theo feature (tools/overnight/sample.py), seed 20261118,
  chia theo tỉ lệ project: python-docx 123/237 (67 feature), algorand-sdk 57/111 (13 feature).
  20 instance đầu của python-docx trùng mẫu pilot 18/11 (cùng seed) nhưng được sinh lại từ đầu.
- Model: Codex 0.161.0 + gpt-6.1-sol, reasoning high, ChatGPT Plus (DECISIONS.md 18/11).
- Nhánh B = view TH + khôi phục file overlay từ base.tar.zst; prompt chỉ đổi câu "Implementation visibility".
- Kiểm tra B trước khi gọi model (checkB-*.json): gt_tests chạy trong runtime pack, phải đạt trên B như trên mã gốc,
  và phải chạy thật ≥1 scenario. algorand-sdk: feature được dựng lại từ requirement của task, lọc theo dòng,
  glue = unit + integration + cucumber.shared (gt step của một số instance nằm ở package integration).
- Sinh test theo chunk (inputs/chunks/ORDER: algorand-sdk trước vì đánh giá lâu), mỗi chunk A rồi B.
  gen.py chủ động chờ reset khi khung 5h ≥90% hoặc tuần ≥97%.
- Đánh giá: req2test evaluate --metrics all (mutation đầy đủ), chạy song song với sinh test.
- Script: tools/e1/{checkb,gen,eval,status}.sh; tmux session `e1`. Chạy lại script = tiếp tục (dấu .done).

## Nhật ký kiểm tra B (18/11)
- Lần 1: tìm feature theo đường dẫn trong base -> sai (feature của instance được ghép, khác file base). Bỏ.
- Lần 2 (checkB-try/…try2): glue = unit + integration + shared -> 6/57 algorand lỗi cả trên mã gốc do
  DuplicateStepDefinitionException (gt_tests có file ở cả unit và integration). Không phải lỗi view B.
- Lần 3 (dùng chính thức): glue như runner mặc định (unit + shared); chỉ khi gt_tests không có file
  trong unit thì glue đúng package của gt. 8 instance khó (6 lỗi trước + offline:59 + tealsign:4) đều đạt.
- python-docx: 123/123 đạt ngay lần 2 (behave, feature:dòng).
- Trong lúc kiểm tra, nhánh A đã chạy trước 3 chunk algorand (gen.sh cũ bỏ qua B khi checkB.fail); đã dừng
  và chạy lại gen.sh để B chạy sau khi kiểm tra đạt. Không có prediction nào bị mất hay sinh lại.
