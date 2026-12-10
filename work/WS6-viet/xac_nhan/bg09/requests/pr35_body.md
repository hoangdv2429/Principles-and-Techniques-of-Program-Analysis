BG-09 đã qua cửa duyệt và kiểm tra môi trường, sinh đủ 5 prediction **gates** của lô `python-docx-b01`. Cổng tĩnh không báo cảnh báo; đang chờ sandbox G2 trên máy chính. Chưa sinh control, sửa theo cổng, chấm mutation hoặc phân tích Pass/KC.

Một instance lỗi provider “Selected model is at capacity” không có prediction. Đã dùng đúng một retry hạ tầng cùng task/model, giữ nguyên bốn prediction hợp lệ. Lưu cả lượt lỗi, retry, session, token/quota log, BA snapshot và provenance. Không reset hạn mức; không đổi mẫu, model, ngân sách, luật cổng hay phép phân tích.

Kiểm tra: `test_pipeline.py`, `preflight.py`, hash kit/pool/runtime và `verify_handoff.py` đạt. Chỉ sửa `work/WS6-viet/`, không có file đăng nhập trong gói. Kiểm whitespace code/docs đạt; dữ liệu Gherkin/prompt gốc giữ nguyên trailing spaces để bảo toàn hash, có receipt riêng.

Người phụ trách: Trần Tuấn Việt (git viettt). AI hỗ trợ kiểm tra, script vận hành và đóng gói; BA/Codex sinh đặc tả/test theo giao thức.

@leeduy0403 nhờ Duy kiểm, merge bằng merge commit rồi chuyển máy chính yêu cầu sandbox G2 theo [request có hash và run-id](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/blob/3ca9784306a9b2494e2e11412c19bcc418d42956/work/WS6-viet/xac_nhan/bg09/requests/python-docx-b01-g2.md). Request JSON: `work/WS6-viet/xac_nhan/bg09/requests/python-docx-b01-g2.json`.

Run-id: `BG09-python-docx-b01-gates-initial-g2-20261210`. Trả receipt command/hash/rc/thời gian/outcome và log lỗi từng instance; lần này chỉ `--metrics exec`. Việt dừng ở G2 chờ receipt trước khi sửa và gửi mẫu S_i sang cổng 4; hoàn tất gates trước control theo lịch đóng băng.
