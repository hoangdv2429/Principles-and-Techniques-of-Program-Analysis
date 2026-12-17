# Hướng dẫn sử dụng bộ kiểm chứng V1.0

Trần Tuấn Việt · 17/12/2026 · ChatGPT hỗ trợ biên soạn và thử chạy; Việt xác nhận trước khi nghiệm thu. Căn cứ CLI v0.3 và kế hoạch #132. Các mẫu ở đây là fixture tổng hợp cho nghiệm thu kỹ thuật, không thuộc BG-09 và không tạo kết quả nghiên cứu mới.

## Chuẩn bị và chạy nhanh

Dùng Python 3.10+, Behave 1.3.3 (khóa dependency tại `Code/requirements.txt`); xem hướng dẫn cài của Lưu. Từ thư mục chứa `Code/`:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r Code/requirements.txt
python -B Code/run_demo.py --out /tmp/v1-demo
```

Đầu ra phải là đường dẫn **mới**, ngoài thư mục đầu vào; đổi tên khi chạy lại. Trên Windows dùng venv tương ứng và đường dẫn còn trống. Script thực thi thật ba fixture do nhóm viết, kiểm verdict tự động.

| Kịch bản | Đầu vào | Kết quả dự kiến (G2 / G4) |
|---|---|---|
| Thường | subtotal 120 → 110, 2 mutant có manifest | pass / warning; giảm 5 thay vì 10 bị diệt, đổi >= thành > sống |
| Biên | subtotal 99 → 99, 100 → 90, 120 → 110, cùng 2 mutant | pass / no_warning; cả hai bị diệt |
| Không kết luận được | subtotal 120 → 110; thêm mutant minh họa lỗi RuntimeError | pass / inconclusive; runtime-error = unknown, không tính killed |

Chạy từng ca (từ gốc gói; thay thư mục `--out` cho từng lệnh):

```sh
python -B Code/run_review.py --trusted --project Code/demo/project --tests Code/demo/tests/normal --manifest Code/demo/project/mutants.json --out /tmp/v1-normal
python -B Code/run_review.py --trusted --project Code/demo/project --tests Code/demo/tests/boundary --manifest Code/demo/project/mutants.json --out /tmp/v1-boundary
python -B Code/run_review.py --trusted --project Code/demo/project --tests Code/demo/tests/unknown --manifest Code/demo/project/mutants-unknown.json --out /tmp/v1-unknown
```

Exit 0 của `run_review.py` chỉ cho biết báo cáo được tạo; **đọc verdict trong summary**, không coi exit 0 là cổng đạt. `run_demo.py` chỉ exit 0 khi cả ba verdict đúng.

## Đầu vào mới

- `project/src/`: mã Python gốc, import được từ `src/`. Không đặt test hoặc mã nguồn không được phép trong đó.
- `tests/`: cây Gherkin `.feature` và `steps/*.py` dùng decorator Behave. Adapter copy thư mục này thành `features/`, chạy hết scenario (không lọc tag), dry-run để xác nhận bước được bind. Scenario Outline trong mẫu đã chạy thật. Không hỗ trợ `environment.py`, custom hooks/runner; phần tử khác không được xác nhận sẽ trả unknown.
- `mutants.json`: danh sách mutant địa phương do người dùng chọn trước (không phải effective pool của benchmark), mỗi mutant là đường dẫn Python tương đối **trong src**, SHA-256 của bytes gốc, đoạn before/after khớp duy nhất. Giữ danh sách đủ nhỏ; không tự nhận mọi mutant hợp lệ hoặc không tương đương.

Ví dụ chính xác trong `Code/demo/project/mutants.json`. Xem hash của file mới:

```sh
python -c "import hashlib,pathlib; print(hashlib.sha256(pathlib.Path('my_project/src/module.py').read_bytes()).hexdigest())"
```

Manifest schema `behave-local-mutants/1`, trường `mutants` gồm đối tượng có `id`, `path`, `sha256`, `before`, `after`. ID duy nhất, chuỗi before không rỗng và xuất hiện đúng một lần. Adapter thay đúng một lần trong bản sao, kiểm compile, không sửa file gốc. Lõi sample theo seed; `--k` mặc định 10, `--seed` mặc định 20261207, `--timeout` mặc định 15 giây mỗi lần Behave. Nếu pool ít hơn k, chạy toàn bộ pool; ngưỡng cảnh báo survivor > 0.

```sh
python -B Code/run_review.py --trusted --project my_project --tests my_features --manifest my_project/mutants.json --out /tmp/new-review --k 3
```

Chỉ bật `--trusted` khi người vận hành xác nhận input được phép và đáng tin cậy; bản sao tạm không phải sandbox. Cài dependencies của input trong venv được phép nếu cần; không gửi bí mật vào test/code.

## Đọc kết quả và xử lý thất bại

- `review.md`: đánh giá G2 static, baseline, G4 và trạng thái G1/G3 (manual).
- `summary.json`: verdict, mẫu dự kiến/thực tế, outcomes, hash src/test tree/manifest và test fingerprint của v0.3.
- `logs/baseline/`, `logs/mutant-<hash>/`: discovery JSON, signature, execution JSON, stdout/stderr, `verdict.json` (ID mutant và lý do).
- Nếu baseline fail hoặc unknown, không chạy mutant. Nếu baseline pass, `0` = pass/survived, `10` = assertion failure/killed, `2` hoặc exit khác = unknown. Adapter đối chiếu toàn bộ scenario/step discovery, không suy từ exit code Behave đơn lẻ.
- Thiếu binding, không có scenario, runtime exception, compile error, timeout, sai hash hoặc kết quả không đầy đủ không phải mutant killed. Unknown trong mẫu → G4 inconclusive, kể cả có survivor khác.
- `no_warning` không chứng minh test chính xác, đủ semantic oracle hay không còn lỗi. G1/G3 cần review thủ công.

## Chế độ không chạy code

```sh
python -B Code/gates.py --project Code/demo/project --tests Code/demo/tests/normal --config Code/config.behave.json --out /tmp/v1-static.md
```

Lõi v0.3 không đổi: có template `--plan`, import `--receipt` nếu cấu hình revision và sample đúng. Receipt do runner tin cậy cung cấp, không phải xác thực chứng cứ. Java chỉ hỗ trợ kiểm tĩnh tùy cấu hình/receipt; không claim adapter Cucumber thật.

Nghiệm thu độc lập: chạy unit/integration tests trong `Code/`, chạy ba demo rồi một input mới do người nghiệm thu tự tạo. Giữ log/summary thực tế, không sửa cho khớp kết quả. Xem `Code/README.md` và `Code/architecture.svg`.
