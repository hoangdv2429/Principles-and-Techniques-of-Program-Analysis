# Kiểm kỹ thuật và re-audit V1.0 — 17/12/2026

ChatGPT thực thi trên môi trường thử riêng Linux Python 3.12.16, venv với Behave 1.3.3 và dependency khóa trong requirements.txt. Cập nhật 22/12/2026: Việt đã chạy lại 52/52 test và 3/3 demo (HEAD `02a8e887`, Python 3.12.16, đều đạt); Việt xác nhận đã tự đọc lại và nắm được mã CLI, adapter Behave và các giới hạn của công cụ ngày 22/12/2026. Xem mục xác nhận cá nhân bên dưới. Lượt kiểm ban đầu của ChatGPT không phải test trên máy Việt hoặc máy doanh nghiệp.

- `python -B -m unittest -v test_gates test_behave_adapter`: **51/51 PASS** (15 test gốc v0.3, 36 test adapter, gồm 20 regression mới). Log `test_run.txt`.
- `python -B run_demo.py --out <new-dir>`: **3/3 PASS**; tất cả dùng Behave thật, không mock verdict. Cùng kết quả trước audit.
- Normal: G2 pass, G4 warning; discount-small killed, threshold-strict survived.
- Boundary: G2 pass, G4 no_warning; discount-small killed, threshold-strict killed.
- Unknown: G2 pass, G4 inconclusive; runtime-error unknown, discount-small killed, threshold-strict survived.
- CLI gốc v0.3 giữ nguyên Git blob SHA-1 `1a9446cbea001299d5bf37f96eec2fdb3b71dd1a`. Sơ đồ SVG sinh bằng Graphviz từ architecture.dot.

## Các phản ví dụ audit và kết quả sau sửa

| Phản ví dụ | Sau sửa (kiểm thực tế) |
|---|---|
| Dry-run tạo marker mà actual dựa vào | Baseline fail và chặn mutation: execution dùng bản sao mới |
| Step import ghi đè mutant | Mutant thành unknown; G4 inconclusive; có integrity log |
| Dry-run thay đổi cả bản sao execution | Chặn trước khi chạy execution, unknown |
| Actual sửa feature | Unknown, digest cuối khác |
| Actual sửa source gốc | Không tạo summary, báo error.json |
| Con chạy tiếp sau timeout | Không tạo marker sau timeout; POSIX process group đã dừng |
| Gherkin Background | Pass/warning như test thường |
| Rule + tag và feature ẩn; data table | Đủ scenario/binding; kết quả kỳ vọng |
| Docstring + assertion message nhiều dòng | Cả hai mutant killed, không còn unknown giả |
| Trùng ID/patch hoặc hai patch tạo cùng bytes | Từ chối manifest trước thực thi (không summary) |
| Path có token placeholder, khoảng trắng, Unicode và mutant ID bắt đầu bằng dấu trừ | Kết quả thường đúng, không thay thế tham số dạng chuỗi |
| Thư mục rỗng / source read-only | Bản sao bảo toàn thư mục; patch tạm và khôi phục mode |
| Git core.autocrlf=true | Checkout mô phỏng bằng Git trên Linux giữ hash demo nhờ .gitattributes |
| Tệp source tự đổi LF → CRLF | Fail closed: mutant hash mismatch, unknown (không nới kiểm hash) |
| AssertionError phát sinh từ source | Unknown; worker ghi origin, chỉ assertion leaf trong cây test mới tính killed |
| Receipt cũ với feature đã thay đổi | Lõi v0.3 lịch sử không đổi; V1.0 receipt mới từ chối thay đổi feature dù steps không đổi |
| V1.0 offline plan / replay receipt | Không thực thi test; khớp verdict khi binding không đổi; từ chối stale feature |

Re-audit tách riêng chạy lại các probe trên code sau sửa, ngoài bộ test trên: Background, Rule/tags, dry-run pollution, mutation reset, patch duplicate, path placeholder, SUT assertion, timeout child, empty directory, table, docstring assertion nhiều dòng, Unicode/space path, dash-ID và feature ẩn. Tất cả cho kết quả trên. Probe receipt lịch sử vẫn thể hiện giới hạn trước đây; entrypoint receipt V1.0 mới đã kiểm regression riêng. CRLF được kiểm qua Git checkout test và test hash drift. Test dự án Python clamp khác fixture discount đã giữ nguyên.

**Giới hạn:** G1/G3 manual, Java adapter chưa có, không tự sinh mutant, không chấm lại BG-09, không chạy model. Hash kiểm tính nhất quán trước/sau, không chứng minh không có thay đổi thoáng qua rồi hoàn nguyên. Chỉ chạy trusted input trong môi trường cho phép; không phải sandbox. Process group POSIX được kiểm thực tế; Windows taskkill best effort chưa kiểm trên máy Windows, không bảo đảm tiến trình tự tách group. Assertion từ thư viện ngoài test tree được phân loại unknown bảo thủ; cần người review nếu muốn mở rộng chính sách. V1.0 receipt kiểm binding, không xác thực người tạo evidence. Nghiệm thu độc lập trên máy sạch còn cần thực hiện.

## Kiểm sau chuyển thư mục chính thức (17/12)

ChatGPT trên môi trường thử riêng Linux Python 3.12.16, cài đúng toàn bộ dependency khóa trong venv mới. Đối chiếu 26/26 blob tệp V1.0 từ staging trước khi bổ sung tài liệu; blob `gates.py` giữ nguyên `1a9446cbea001299d5bf37f96eec2fdb3b71dd1a`.
- Từ `Code/`, `python -B -m unittest -v test_gates test_behave_adapter`: 51/51 PASS (21.207 s).
- Từ gốc repo mô phỏng, `python -B Code/run_demo.py --out <thư-mục-mới>`: 3/3 PASS.
- Nhập lại receipt normal từ thư mục gốc: G2 pass, G4 warning, sample/outcomes và các trường summary khác khớp với bản chạy thực; chỉ `adapter` và `evidence` khác theo đúng nguồn bằng chứng (external receipt). Không chạy Behave khi nhập receipt.
- Đây là kiểm kỹ thuật sau di chuyển, không thay nghiệm thu máy sạch của Thuỳ Anh. Không sửa dữ liệu, không chạy model hay chấm lại benchmark. Log bổ sung trong `test_run.txt`.

## Kiểm kỹ thuật bổ sung để chuẩn bị nghiệm thu (22/12/2026)

ChatGPT chạy trong môi trường thử riêng Linux, Python 3.12.16, venv mới với đúng dependency từ `Code/requirements.txt`. Bản sao 20 tệp mã/cấu hình/fixture khớp nội dung từ commit `568eea54`; không phải checkout đầy đủ của repo hay máy cá nhân Việt.

- `python -B -m unittest -v test_gates test_behave_adapter` (trong `Code/`): **Ran 52 tests in 25.256s, OK**, exit 0; không skip.
- `python -B Code/run_demo.py --out <thư mục mới>`: **3/3 PASS**, exit 0; G2 đều pass, G4 lần lượt warning/no_warning/inconclusive, outcomes khớp kỳ vọng của script.
- Chạy nguyên khối lệnh đầu vào mới trong [ACCEPTANCE.md](ACCEPTANCE.md) tại ngưỡng 5: G2 pass, G4 no_warning, `strict-boundary: killed`, exit 0.
- Chưa chạy lại bảng số bằng `make_tables.sh` trong lượt này (cần toàn bộ checkout; bước 5 của kịch bản dùng lệnh của Duy). Không chạy model/benchmark, không sửa code/thực nghiệm. Biên bản máy sạch của Thuỳ Anh ngày 20/12 ở [work/WS3-thuyanh/may_sach/README.md](../work/WS3-thuyanh/may_sach/README.md), không thay cho xác nhận cá nhân của Việt.

## Xác nhận cá nhân của Việt — 22/12/2026

Việt trực tiếp gửi log chạy ngày 22/12/2026 từ HEAD `02a8e887` (nhánh PR #177), Python 3.12.16. Đây là lượt kiểm trên máy Việt, tách khỏi lượt kiểm của ChatGPT và Thuỳ Anh ở trên. Theo stdout Việt cung cấp:

- `python -B -m unittest -v test_gates test_behave_adapter`: **Ran 52 tests in 16.337s — OK**; 52 ca đều `ok`, không skip.
- `python -B Code/run_demo.py --out <thư mục mới>`: **3/3 PASS**.

```text
G2=pass G4=warning outcomes={'discount-small': 'killed', 'threshold-strict': 'survived'}
PASS: normal
G2=pass G4=no_warning outcomes={'discount-small': 'killed', 'threshold-strict': 'killed'}
PASS: boundary
G2=pass G4=inconclusive outcomes={'runtime-error': 'unknown', 'discount-small': 'killed', 'threshold-strict': 'survived'}
PASS: unknown
```

Chưa có log cá nhân cho ví dụ phí hai mức bổ sung hoặc `make_tables.sh` trong lượt này; hai mục đó là phần nghiệm thu/kiểm chứng riêng, không lấy kết quả ChatGPT thay log Việt.

**Tự đọc mã:** Việt xác nhận ngày 22/12/2026 đã tự đọc lại và nắm được mã CLI, adapter Behave và các giới hạn của công cụ. ChatGPT hỗ trợ biên tập xác nhận dựa trên log và phản hồi Việt cung cấp.

## Regression #182 — 23/12/2026

ChatGPT tái hiện, sửa mã và kiểm kỹ thuật trên bản sao 29 tệp từ `main@f5ae0d3b6fa546c8f958021565ee42e2f1425c41` (đối chiếu Git blob SHA-1 đủ 29/29), Linux Python 3.12.16; venv riêng cài đúng toàn bộ `Code/requirements.txt`, Behave 1.3.3. Không chạy trên máy Việt hoặc bộ dữ liệu doanh nghiệp; xác nhận cá nhân ngày 22/12 phía trên chỉ áp dụng cho bản cũ.

- Trước sửa: fixture boundary thêm Scenario thường sau Scenario Outline, G2 unknown / G4 blocked_by_baseline, verdict `ValueError: incomplete discovery`; feature status là `failed` trong discovery JSON, cả bốn scenario đã mở rộng đều `untested`.
- Sửa: bỏ kiểm trạng thái tổng hợp feature **chỉ khi dry-run**; giữ kiểm exit code, tập feature đầy đủ, scenario/step untested, binding và signature, integrity, so khớp discovery/execution và kiểm trạng thái feature khi actual execution. Không thay chính sách assertion, core gates, hash/receipt schema hay lựa chọn mutant.
- Sau sửa: Outline trước Scenario thường và thứ tự ngược lại đều G2 pass / G4 no_warning, hai mutant bị killed; Outline trước kèm bước chưa định nghĩa vẫn G2 unknown / G4 blocked_by_baseline, lý do `discovery failed`.
- Báo cáo: lý do baseline/mutant unknown hiển thị từ verdict log trong `review.md`; receipt nhập lại không có local log, không tự suy diễn lý do. `environment.py` vẫn bị từ chối trước thực thi vì bỏ qua hook có thể thay đổi ngữ nghĩa test; dry-run không chạy hook và hook/test ghi vào cây test có thể vi phạm integrity. Chưa hỗ trợ hook, tính exception là kill hoặc adapter Java. Không chạy lại python-docx đầy đủ.
- Từ `Code/`: `python -B -m unittest -v test_gates test_behave_adapter`: **58/58 PASS**, 40.788 s, exit 0, không skip; thêm 6 regression (cả hai thứ tự, undefined step, lý do baseline, lý do mutant, receipt thiếu lý do). Xem stdout trong `test_run.txt`.
- Từ gốc bản sao: `python -B Code/run_demo.py --out <thư mục mới>`: **3/3 PASS**, exit 0; normal warning, boundary no_warning, unknown inconclusive; tất cả G2 pass.
- Git blob của `Code/gates.py` không đổi (`1a9446cbea001299d5bf37f96eec2fdb3b71dd1a`). Không sửa dữ liệu, v0.3 lịch sử, tài liệu ngoài phạm vi Code/USAGE.md, không chạy model hoặc benchmark. Cần Việt đọc patch và tự chạy lại để xác nhận bản mới.
