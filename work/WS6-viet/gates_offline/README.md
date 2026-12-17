# WS6 · Kiểm tích hợp ngoại tuyến CLI v0.3

Trần Tuấn Việt · 15/12/2026 · Kế hoạch trước khi chạy, theo quyết định [#54](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/issues/54#issuecomment-7739610528). AI ChatGPT hỗ trợ chuẩn bị script và tài liệu; Việt tự chạy, đọc và xác nhận. Kế hoạch đối chiếu giữ nguyên; theo [cập nhật 16/12](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/issues/54#issuecomment-7743070856), ưu tiên hoàn tất PR và gộp vào `main` trong tối 16/12 để người ngoài nhóm có thể thử.

**Số tham chiếu đã khóa, không phải kết quả chạy lại:** G2 tĩnh ban đầu **2/38**; G4 lần đầu (sau sửa G2 nếu có, trước sửa G4) **15/38**. So cả từng ID, không chỉ tổng; giữ mọi sai khác, không chỉnh luật để khớp. Hai ID loại đối xứng theo quyết định BG-09 đã duyệt.

Đọc prediction đầu của gates từ receipt G2, và prediction chính xác của lượt G4 đầu từ receipt G4 của máy chính; kiểm SHA-256, ID, tập mẫu khóa. Không lấy candidate cuối sau sửa G4. Chạy CLI static-only trên từng instance, bật luật phù hợp framework (Python reserved_context_attribute; Java algorand_R1 opt-in). CLI không có R2b dựa trên Examples; đối chiếu riêng các ID lệch với luật đã khóa. Nhập receipt G4 với đúng mười ID mẫu đã khóa làm pool nhập (không lấy mẫu mới từ effective pool), sắp xếp theo CLI; ánh xạ passed=survived, failed=killed từ receipt hợp lệ, không suy outcome thiếu. Baseline pass từ receipt G4, hash file test do CLI tạo từ chính prediction G4; project_revision là định danh nguồn lưu trữ BG-09, không tự nhận đã xác minh revision source thật. Không thực thi code test.

Chỉ đọc repo; file tạm trong thư mục tạm, đầu ra mới trong WS6. Không gọi model, không chạy framework/runner/mutation, không sửa CLI hay BG-09. Python >= 3.10 theo yêu cầu Hoàng (máy chính Python 3.8 lỗi 13/15 test, Python 3.12 đạt 15/15). CLI gốc ở PR #108, commit 511e0049b776d287aeca38fd4872f93843787610. Tách PR khỏi #108.

Sản phẩm dự kiến: script chạy lại, summary và bảng từng ID, hai review.md mẫu (mỗi project chọn ID đầu tiên theo thứ tự từ điển, không chọn theo kết quả). Sau khi Việt chạy, ghi cả khớp và lệch. Chỉ bổ sung 2–3 câu mục 6.2/phụ lục sau khi người ngoài nhóm (P1) phản hồi; nếu P1 không chạy thì chỉ ghi kiểm tra của nhóm. Nhãn *kiểm tích hợp ngoại tuyến, mô tả*, không phải bằng chứng hiệu quả hay áp dụng tại bộ phận.

## Cách chạy trên máy Việt

Từ gốc repo, với working tree sạch (không reset hoặc ghi đè việc đang làm):

```sh
git fetch origin ws6-viet-gates-offline:refs/remotes/origin/ws6-viet-gates-offline
git fetch origin ws6-viet-gates-v03:refs/remotes/origin/ws6-viet-gates-v03
git switch --track origin/ws6-viet-gates-offline
python3 --version
python3 -B work/WS6-viet/gates_offline/replay.py
```

Nếu nhánh local đã có thì dùng `git switch ws6-viet-gates-offline` và `git pull --ff-only` thay dòng switch trên. Nếu #108 đã gộp và nhánh remote đã bị xóa, lấy commit CLI từ main bằng `git fetch origin main` trước khi chạy; script ưu tiên đọc đúng commit CLI đã ghi và kiểm Git blob hash; từ cập nhật 17/12, nếu `git show` thất bại, đọc `work/WS6-viet/gates/gates.py` ngay trong cây làm việc nhưng vẫn phải đúng blob đã khóa. Không cần checkout #108 vào cây làm việc này. Chỉ dùng Python chuẩn và Git; không cài framework.

Đầu ra `replay_result/summary.json`, `instances.tsv`, hai thư mục project có `review.md` và receipt chuyển đổi mẫu. Mỗi review có phần static-only của candidate đầu và phần receipt của candidate trước G4. Khi chạy lại dùng `--out work/WS6-viet/gates_offline/replay_result_2` (không ghi đè). Script dừng nếu sai hash/ID/pool hoặc dữ liệu không đủ; nếu chỉ khác verdict G2/G4 thì lưu đầy đủ sai khác, không ép bằng 2/38 hay 15/38. G4 dùng receipt hoàn chỉnh đã xác nhận baseline pass; không tự sinh verdict. Mã test chỉ được ghi vào thư mục tạm để CLI đọc, không thực thi. CLI dùng thư mục tạm làm project placeholder vì không cần checkout mã thật khi chạy offline.

## Chạy thử cho người ngoài nhóm

Chỉ sử dụng bản repo/dữ liệu BG-09 được Hoàng cho phép chia sẻ. Bắt đầu tại gốc checkout (repo nhóm có lịch sử Git hoặc bản công bố một commit đã làm sạch) có CLI v0.3 đúng blob và đủ prediction/receipt BG-09 đã lưu trong repo; không cần mã nguồn riêng của bộ phận, tài khoản model, Behave, Cucumber, runner, mutation engine hay sandbox.

1. Với repo nhóm, checkout `main` đã có các PR cập nhật replay; với bản công bố một commit, dùng checkout đã được phép chia sẻ, không cần fetch lịch sử repo nhóm:

   ```sh
   git switch main
   git pull --ff-only
   ```

2. Kiểm tra Python (cần phiên bản 3.10 trở lên, chỉ sử dụng thư viện chuẩn):

   ```sh
   python3 --version
   ```

3. Chạy một lệnh, với tên thư mục đầu ra **chưa tồn tại** tại thời điểm chạy:

   ```sh
   python3 -B work/WS6-viet/gates_offline/replay.py --out work/WS6-viet/gates_offline/replay_external
   ```

   Đổi `replay_external` thành tên khác khi cần chạy lại.

Đọc `replay_external/summary.json` để xem số tham chiếu và số tái lập, cùng `cli_source`, `g2_mismatch`, `g4_mismatch`, `g4_inconclusive`; đọc `python-docx/review.md` và `algorand-sdk/review.md` bên trong thư mục kết quả để xem hai báo cáo mẫu. `instances.tsv` ghi từng ID và đối chiếu nguồn. Có sai khác hoặc lỗi thì giữ nguyên và báo lại, không sửa dữ liệu hay tìm cách ép khớp.

Script chỉ kiểm tĩnh test dưới dạng văn bản và nhập kết quả mutation đã ghi trước đó; **không thực thi test sinh, không chấm mutant, không cần sandbox, không gọi model**. CLI v0.3 ưu tiên đọc bằng `git show` tại commit gốc #108 (`cli_source=git-commit`). Nếu lệnh thất bại (ví dụ bản công bố một commit không có object gốc), đọc đúng đường dẫn `work/WS6-viet/gates/gates.py` (`cli_source=working-tree`). Cả hai nguồn đều phải có Git blob SHA-1 `1a9446cbea001299d5bf37f96eec2fdb3b71dd1a`; thiếu tệp hoặc sai hash thì dừng trước khi thực thi CLI. `cli_commit` vẫn là định danh phiên bản CLI khóa, không phải commit checkout; các summary cũ trước cập nhật không có trường `cli_source`. Nếu thiếu CLI đúng hash hay đầu vào đã khóa, báo Hoàng để cung cấp bản được phép, đủ dữ liệu; không tự truy cập hoặc chia sẻ repo riêng tư, không bỏ kiểm hash.

Người chạy ngoài nhóm có thể phản hồi qua Hoàng: phiên bản Python, commit checkout, thời gian chạy (nếu đã đo), `summary.json`, nhận xét về hai báo cáo và lỗi/khó khăn nếu có. Không cần gửi thông tin đăng nhập, đường dẫn máy riêng hay dữ liệu của bộ phận.

## BG-14 — kiểm nhánh dự phòng 17/12/2026

Theo [Hoàng duyệt ở #124](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/124#issuecomment-7772557168), chỉ đổi cách nạp CLI, không sửa `gates.py`, receipt, prediction, mẫu, giao thức hoặc kết quả lưu trước đó.

**Cách kiểm lại trên checkout được phép:** chạy replay với thư mục đầu ra mới; đối với bản một commit, tạo một bản sao cục bộ trong thư mục tạm bằng `git archive HEAD`, giải nén vào đó, `git init` và commit một lần (không push, không công bố bản sao repo nhóm). Trước khi chạy, xác nhận `git rev-list --count HEAD` là 1 và `git cat-file -e 511e0049b776d287aeca38fd4872f93843787610^{commit}` thất bại ở bản đó. Cả hai dùng cùng lệnh `python3 -B work/WS6-viet/gates_offline/replay.py --out work/WS6-viet/gates_offline/replay_fallback_check` tại gốc mỗi checkout (chọn tên mới khi chạy lại). Đọc hai summary; so `instances.tsv`, hai `review.md` và hai `receipt.json` từng byte. Không ghi đè artefact cũ. Máy chính cần chạy trên bản công bố thực tế trước tag/Zenodo.

**Kết quả kiểm của AI ChatGPT, 17/12** (Python 3.12.16, Git 2.56.1). Do môi trường trợ lý không có xác thực Git trực tiếp, dựng bản sao tối thiểu đủ đầu vào bằng 77 tệp lấy qua GitHub API tại `main` `d9d6dcc7f5aaa07375a58b478f6bd693a11bd5f2`, kiểm Git blob từng tệp trước khi sửa replay. Trường hợp lịch sử có *đúng* Git object commit `511e0049b776d287aeca38fd4872f93843787610` và các tree chứa CLI tái dựng từ API (kiểm SHA từng object, `git show` trả đúng bytes CLI khóa; không phải clone đầy đủ repo nhóm). Trường hợp sạch dùng `git archive HEAD` từ bản sao tối thiểu đã sửa replay rồi init/commit một lần, xác nhận commit gốc không tồn tại.

| Trường hợp | cli_source | rc | G2 | G4 | g2_mismatch | g4_mismatch | g4_inconclusive |
|---|---|---:|---:|---:|---|---|---|
| Có object CLI gốc | git-commit | 0 | 2/38 | 15/38 | [] | [] | [] |
| Bản sạch một commit | working-tree | 0 | 2/38 | 15/38 | [] | [] | [] |

Hai summary giống nhau trừ `cli_source`; năm tệp đầu ra khác trùng từng byte. `instances.tsv` cũng trùng từng byte với `replay_result/instances.tsv` của Việt và `replay_p1/instances.tsv` của P1 (38 ID duy nhất, 38/38 khớp mỗi cổng, SHA-256 `44ef44f30cd825edc8d3eeb0cf3688eed148b965631882fdf095b4f775b66eef`). Kiểm âm trên bản sạch: sửa bytes CLI và xóa tệp CLI lần lượt đều bị từ chối (rc=1, không tạo đầu ra); trên bản có commit gốc, thay đổi tạm file working tree không làm đổi nguồn `git-commit`. Tất cả sửa đổi kiểm âm chỉ ở thư mục tạm, đã khôi phục. Không thực thi test sinh, không chấm mutation, không gọi model.

AI ChatGPT soạn patch, kiểm thử và ghi bằng chứng trên bản sao nói trên; không nhận là Việt hoặc máy chính đã chạy lại bản mới. Việt/Hoàng/Duy rà trước khi gộp; máy chính thử lại bản công bố đầy đủ.

## Trạng thái kiểm tra và nghiệm thu

- **Máy chính (Hoàng, 16/12):** theo [comment #54](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/issues/54#issuecomment-7743070856), chạy thử `replay.py` trên checkout `ws6-viet-gates-offline`, Python 3.12, đầu ra tạm, không commit: 4 giây; G2 **2/38**, G4 **15/38**, cả ba danh sách sai khác/không kết luận rỗng, có hai báo cáo mẫu. Đây là số do máy chính báo, không phải kết quả máy Việt.
- **Máy Việt (16/12):** Việt chạy trực tiếp `python3 -B work/WS6-viet/gates_offline/replay.py` sau khi fetch và tạo nhánh local tracking `origin/ws6-viet-gates-offline`, Python **3.12.16**. Theo stdout do Việt cung cấp, script hoàn thành và ghi `replay_result/`. Cohort 38; CLI commit `511e0049b776d287aeca38fd4872f93843787610`, blob `1a9446cbea001299d5bf37f96eec2fdb3b71dd1a`. G2 **2/38**, G4 **15/38**, đúng số tham chiếu; `g2_mismatch`, `g4_mismatch`, `g4_inconclusive` đều rỗng. Hai ID mẫu: `python-docx/features/cmt-mutations.feature:42` và `algorand-sdk/features/unit/v2algodclient_paths.feature:120`. Terminal không ghi riêng SHA checkout, mã thoát hay thời gian chạy; không suy đoán các giá trị này. AI ChatGPT chỉ đọc stdout người dùng cung cấp và ghi nhận kết quả, không chạy thay Việt. Việt đã commit đủ sáu tệp kết quả thực tế trong `replay_result/` tại `aff66574607f94e6c23e1fc102f84642b16e224a` (tác giả GitHub `konnozeki`). AI đọc các tệp đã commit qua GitHub API: 38 ID duy nhất (python-docx 20, algorand-sdk 18), đếm lại G2/G4 khớp summary; hai receipt có đúng 10 mutant mỗi mẫu, SHA-256 test và outcome từng mutant khớp báo cáo mẫu và bảng từng ID (python-docx 7 killed/3 survived, algorand-sdk 9 killed/1 survived). Không chạy lại script hay test trên môi trường AI. Việt vẫn tự đọc và xác nhận trước khi bấm Ready for review.
- **P1 (16/12):** theo [cập nhật của Hoàng ở #54](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/issues/54#issuecomment-7770225348) và nhật ký [#118](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/118), người ngoài nhóm đã chạy thử CLI ngoại tuyến. Kết quả lưu ở [`replay_p1/`](replay_p1/) trên `main` (`d9d6dcc`): Python **3.15.3**, CLI commit `511e0049b776d287aeca38fd4872f93843787610`, blob `1a9446cbea001299d5bf37f96eec2fdb3b71dd1a`; đủ 38 instance, G2 tĩnh **2/38**, G4 **15/38**, khớp từng ID; `g2_mismatch`, `g4_mismatch`, `g4_inconclusive` đều rỗng. Hoàng báo máy chính đối chiếu cùng lệnh (Python 3.12.11), sáu tệp trùng từng byte ngoại trừ dòng phiên bản Python. Chưa có commit checkout, thời gian chạy hay nhận xét của P1 về hai `review.md`. Đây là *kiểm tích hợp ngoại tuyến, mô tả*, không phải xác nhận benchmark chạy lại hoặc hiệu quả tại bộ phận. AI ChatGPT đối chiếu `summary.json` và 38 dòng `instances.tsv` đã commit, soạn cập nhật tài liệu; không chạy thay P1 hay máy chính.

Không sửa CLI, giao thức, prediction, receipt hay kết quả khoa học BG-09. Không đưa ra kết luận về hiệu quả, khả năng dùng trên module của bộ phận hay thực thi tích hợp thật từ lượt replay này.
