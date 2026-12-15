# WS6 · Kiểm tích hợp ngoại tuyến CLI v0.3

Trần Tuấn Việt · 15/12/2026 · Kế hoạch trước khi chạy, theo quyết định [#54](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/issues/54#issuecomment-7739610528). AI ChatGPT hỗ trợ chuẩn bị script và tài liệu; Việt tự chạy, đọc và xác nhận. Hạn tối 17/12.

**Số tham chiếu đã khóa, không phải kết quả chạy lại:** G2 tĩnh ban đầu **2/38**; G4 lần đầu (sau sửa G2 nếu có, trước sửa G4) **15/38**. So cả từng ID, không chỉ tổng; giữ mọi sai khác, không chỉnh luật để khớp. Hai ID loại đối xứng theo quyết định BG-09 đã duyệt.

Đọc prediction đầu của gates từ receipt G2, và prediction chính xác của lượt G4 đầu từ receipt G4 của máy chính; kiểm SHA-256, ID, tập mẫu khóa. Không lấy candidate cuối sau sửa G4. Chạy CLI static-only trên từng instance, bật luật phù hợp framework (Python reserved_context_attribute; Java algorand_R1 opt-in). CLI không có R2b dựa trên Examples; đối chiếu riêng các ID lệch với luật đã khóa. Nhập receipt G4 với đúng mười ID mẫu đã khóa làm pool nhập (không lấy mẫu mới từ effective pool), sắp xếp theo CLI; ánh xạ passed=survived, failed=killed từ receipt hợp lệ, không suy outcome thiếu. Baseline pass từ receipt G4, hash file test do CLI tạo từ chính prediction G4; project_revision là định danh nguồn lưu trữ BG-09, không tự nhận đã xác minh revision source thật. Không thực thi code test.

Chỉ đọc repo; file tạm trong thư mục tạm, đầu ra mới trong WS6. Không gọi model, không chạy framework/runner/mutation, không sửa CLI hay BG-09. Python >= 3.10 theo yêu cầu Hoàng (máy chính Python 3.8 lỗi 13/15 test, Python 3.12 đạt 15/15). CLI gốc ở PR #108, commit 511e0049b776d287aeca38fd4872f93843787610. Tách PR khỏi #108.

Sản phẩm dự kiến: script chạy lại, summary và bảng từng ID, hai review.md mẫu (mỗi project chọn ID đầu tiên theo thứ tự từ điển, không chọn theo kết quả). Chưa có kết quả chạy. Sau khi Việt chạy, ghi cả khớp và lệch; chỉ bổ sung 2–3 câu mục 6.2/phụ lục, nhãn *kiểm tích hợp ngoại tuyến, mô tả*, không phải bằng chứng hiệu quả hay áp dụng tại bộ phận.

## Cách chạy trên máy Việt

Từ gốc repo, với working tree sạch (không reset hoặc ghi đè việc đang làm):

```sh
git fetch origin ws6-viet-gates-v03:refs/remotes/origin/ws6-viet-gates-v03 ws6-viet-gates-offline:refs/remotes/origin/ws6-viet-gates-offline
git switch --track origin/ws6-viet-gates-offline
python3 --version
python3 -B work/WS6-viet/gates_offline/replay.py
```

Nếu nhánh local đã có thì dùng `git switch ws6-viet-gates-offline` và `git pull --ff-only` thay dòng switch trên. Nếu #108 đã gộp và nhánh remote đã bị xóa, lấy commit CLI từ main bằng `git fetch origin main` trước khi chạy; script đọc đúng commit CLI đã ghi, kiểm Git blob hash, không phụ thuộc merge #108. Không cần checkout #108 vào cây làm việc này. Chỉ dùng Python chuẩn và Git; không cài framework.

Đầu ra `replay_result/summary.json`, `instances.tsv`, hai thư mục project có `review.md` và receipt chuyển đổi mẫu. Mỗi review có phần static-only của candidate đầu và phần receipt của candidate trước G4. Khi chạy lại dùng `--out work/WS6-viet/gates_offline/replay_result_2` (không ghi đè). Script dừng nếu sai hash/ID/pool hoặc dữ liệu không đủ; nếu chỉ khác verdict G2/G4 thì lưu đầy đủ sai khác, không ép bằng 2/38 hay 15/38. G4 dùng receipt hoàn chỉnh đã xác nhận baseline pass; không tự sinh verdict. Mã test chỉ được ghi vào thư mục tạm để CLI đọc, không thực thi. CLI dùng thư mục tạm làm project placeholder vì không cần checkout mã thật khi chạy offline.

**Trạng thái:** script đã soạn theo cấu trúc receipt G2/G4 và prediction đọc trực tiếp từ GitHub; chưa chạy end-to-end trên máy Việt. Chưa có hai review thực tế hoặc số replay; không thêm câu báo cáo trước khi có output. Việt gửi summary/terminal (và bảng instances nếu có sai khác hoặc lỗi) để phân tích và hoàn tất README, PR. 
