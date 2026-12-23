# Hướng dẫn sử dụng bộ kiểm chứng V1.0

Trần Tuấn Việt · 17/12/2026 · ChatGPT hỗ trợ biên soạn và thử chạy; Ngày 22/12/2026, ChatGPT đã chạy kiểm kỹ thuật lại (xem [validation](Code/validation.md)); ngày 22/12/2026 Việt đã chạy lại 52/52 test và 3/3 demo (HEAD `02a8e887`, Python 3.12.16, đều đạt); Việt xác nhận đã tự đọc lại và nắm được mã CLI, adapter Behave và các giới hạn của công cụ ngày 22/12/2026. Kịch bản trực tiếp: [Code/ACCEPTANCE.md](Code/ACCEPTANCE.md). Căn cứ CLI v0.3 và kế hoạch #132. Các mẫu ở đây là fixture tổng hợp cho nghiệm thu kỹ thuật, không thuộc BG-09 và không tạo kết quả nghiên cứu mới.

Cập nhật 23/12 (#182, ChatGPT hỗ trợ): bộ kiểm thử hiện có **58 ca**; kết quả kiểm kỹ thuật mới ở [Code/validation.md](Code/validation.md). Lượt 52/52 ở trên là xác nhận cá nhân của bản trước.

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
- `tests/`: cây Gherkin `.feature` và `steps/*.py` dùng decorator Behave. Adapter copy thư mục này thành `features/`, chạy hết scenario (không lọc tag), dry-run để xác nhận bước được bind trên bản sao riêng; execution trên bản sao khác từ snapshot. Scenario Outline (cả trước và sau Scenario thường), Background, Rule, data table, docstring đã kiểm thực tế. Discovery dựa vào trạng thái từng scenario, tất cả bước đã bind, exit code và tập feature đầy đủ; không dùng trạng thái gộp feature của dry-run. Không hỗ trợ `environment.py`, custom hooks/runner; phần tử khác không được xác nhận sẽ trả unknown. Nếu có `environment.py`, adapter dừng trước khi gọi Behave (G2 unknown, G4 blocked_by_baseline); không tự bỏ hook vì có thể làm sai điều kiện thực thi. Dry-run không chạy hook như execution, và việc hook/test ghi vào cây source/test cũng vi phạm kiểm integrity hiện tại.
- `mutants.json`: danh sách mutant địa phương do người dùng chọn trước (không phải effective pool của benchmark), mỗi mutant là đường dẫn Python tương đối **trong src**, SHA-256 của bytes gốc, đoạn before/after khớp duy nhất. Giữ danh sách đủ nhỏ; không tự nhận mọi mutant hợp lệ hoặc không tương đương.

Ví dụ chính xác trong `Code/demo/project/mutants.json`. Xem hash của file mới:

```sh
python -c "import hashlib,pathlib; print(hashlib.sha256(pathlib.Path('my_project/src/module.py').read_bytes()).hexdigest())"
```

Manifest schema `behave-local-mutants/1`, trường `mutants` gồm đối tượng có `id`, `path`, `sha256`, `before`, `after`. ID duy nhất, chuỗi before không rỗng và xuất hiện đúng một lần. Adapter thay đúng một lần trong từng bản sao, kiểm compile, không sửa file gốc. Hai ID có cùng patch hoặc tạo cùng bytes mutant bị từ chối. Hash gồm bytes chính xác (không chuẩn hóa LF/CRLF khi đọc); `Code/.gitattributes` giữ LF cho fixture demo kể cả checkout autocrlf. Nếu người dùng tự sửa line ending file mẫu, phục hồi bytes từ checkout đúng thay vì sửa manifest để ép khớp. Lõi sample theo seed; `--k` mặc định 10, `--seed` mặc định 20261207, `--timeout` mặc định 15 giây mỗi lần Behave. Nếu pool ít hơn k, chạy toàn bộ pool; ngưỡng cảnh báo survivor > 0.

```sh
python -B Code/run_review.py --trusted --project my_project --tests my_features --manifest my_project/mutants.json --out /tmp/new-review --k 3
```

Chỉ bật `--trusted` khi người vận hành xác nhận input được phép và đáng tin cậy; bản sao tạm không phải sandbox. Hash kiểm được thay đổi còn tồn tại trước/sau, không chứng minh code không có side effect tạm thời rồi khôi phục. Cài dependencies trong môi trường cô lập được phép; không gửi bí mật vào test/code. Timeout dừng process group trên POSIX (đã kiểm tiến trình con); Windows taskkill best effort chưa kiểm máy Windows, process tự tách group không được bảo đảm.

## Đọc kết quả và xử lý thất bại

- `review.md`: đánh giá G2 static, baseline, G4 và trạng thái G1/G3 (manual). Khi chạy `--trusted`, lý do baseline hoặc từng mutant `unknown` lấy từ `verdict.json` và được hiển thị dưới mục Adapter evidence; log JSON giữ nguyên chi tiết. Khi nhập receipt, không có lý do cục bộ và báo cáo ghi rõ nguồn này không cung cấp lý do.
- `summary.json`: verdict, mẫu dự kiến/thực tế, outcomes, hash snapshot src/test tree/manifest (bao gồm thư mục rỗng và bit thực thi của file), test fingerprint của v0.3, số survivor/unknown đã quan sát. Nếu đầu vào gốc/snapshot đổi hoặc receipt sai binding, không tạo summary hợp lệ, có `error.json` nếu đã tạo thư mục output.
- `logs/baseline/`, `logs/mutant-<hash>/`: discovery JSON, signature, execution JSON, stdout/stderr, hash integrity trước/sau, `verdict.json` (ID mutant và lý do). Worker ghi origin của AssertionError. 
- `plan.json` và `receipt.json`: binding V1.0 của từng lượt, có thể nhập lại offline.
- Nếu baseline fail hoặc unknown, không chạy mutant. Nếu baseline pass, `0` = pass/survived, `10` = assertion failure/killed, `2` hoặc exit khác = unknown. Adapter đối chiếu đầy đủ feature/scenario/step, binding arguments và nội dung table/docstring. Chỉ AssertionError có frame phát sinh cuối trong cây test là test assertion; AssertionError phát sinh trong SUT hoặc thư viện ngoài test là unknown theo chính sách bảo thủ, không coi là kill. Không suy từ exit code Behave đơn lẻ.
- Thiếu binding, không có scenario, runtime exception, compile error, timeout, sai hash hoặc kết quả không đầy đủ không phải mutant killed. Unknown trong mẫu → G4 inconclusive, kể cả có survivor khác (vẫn hiển thị số survivor đã quan sát).
- `no_warning` không chứng minh test chính xác, đủ semantic oracle hay không còn lỗi. G1/G3 cần review thủ công.

## Chế độ không chạy code

```sh
python -B Code/gates.py --project Code/demo/project --tests Code/demo/tests/normal --config Code/config.behave.json --out /tmp/v1-static.md
```

Lõi v0.3 không đổi và chế độ static trên không cần Behave. Đối với **receipt Behave V1.0**, dùng entrypoint mới thay vì `gates.py --receipt` lịch sử:

```sh
python -B Code/run_review.py --plan --project Code/demo/project --tests Code/demo/tests/normal --manifest Code/demo/project/mutants.json --out /tmp/v1-plan
python -B Code/run_review.py --receipt /tmp/v1-normal/receipt.json --project Code/demo/project --tests Code/demo/tests/normal --manifest Code/demo/project/mutants.json --out /tmp/v1-replayed
```

Lệnh plan không import hoặc chạy test; template binding khóa toàn cây src/test (kể cả feature), manifest, revision, sample, k/seed và chính sách assertion. Chỉ điền baseline/outcomes từ runner tin cậy đã thực thi đúng snapshot, không tự điền verdict. Receipt của lượt `--trusted` cũng được lưu để replay. Thay đổi feature, code, manifest, sample hoặc chính sách sẽ bị từ chối, kể cả Python steps giữ nguyên. Receipt không phải chữ ký/xác thực nguồn evidence. Chế độ receipt cũ của v0.3 không khóa toàn bộ feature/manifest nên chỉ dành cho tái lập lịch sử. Java vẫn chỉ static/receipt ngoại tuyến tùy cấu hình; không claim adapter Cucumber thật.

Nghiệm thu độc lập: chạy unit/integration tests trong `Code/`, chạy ba demo rồi một input mới do người nghiệm thu tự tạo. Giữ log/summary thực tế, không sửa cho khớp kết quả. Xem `Code/README.md` và `Code/architecture.svg`.
