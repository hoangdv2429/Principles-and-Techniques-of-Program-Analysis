# Kịch bản nghiệm thu trực tiếp V1.0 — 26/12/2026

Trần Tuấn Việt (WS6) · Bản chuẩn bị 22/12/2026 · Căn cứ phân công #54 ngày 21/12. ChatGPT hỗ trợ soạn/kiểm lệnh; Việt trình bày phần công cụ, Duy trình bày số liệu tái lập. Đây là **kết quả mong đợi**, không phải biên bản đã nghiệm thu. Chỉ dùng fixture tổng hợp hoặc đầu vào được phép và đáng tin; công cụ không gọi model.

## Chuẩn bị

Chạy từ gốc repo trên Linux/macOS, Python ≥ 3.10; giữ nguyên tệp đã commit. Cài theo bước 1; dùng cùng terminal cho các bước sau. Trên Windows xem [INSTALL.md](../INSTALL.md); bước tái lập dùng môi trường có bash.

```sh
git rev-parse --short HEAD
RUN=$(mktemp -d)
```

| Nội dung | Lệnh / thao tác | Kết quả mong đợi | Người trình bày |
|---|---|---|---|
| 1. Cài đặt | `python3 -m venv "$RUN/venv" && . "$RUN/venv/bin/activate" && python -m pip install -r Code/requirements.txt && python -m behave --version` | Python ≥ 3.10, Behave 1.3.3; cài đủ dependency, không cần GPU hay tài khoản AI | Việt |
| 2. Chạy thử | `python -B Code/run_demo.py --out "$RUN/demo"` | 3/3 PASS; thường: G2 pass/G4 warning; biên: pass/no_warning; không kết luận: pass/inconclusive | Việt |
| 3. Tính đúng | `(cd Code && python -B -m unittest -v test_gates test_behave_adapter)`; đọc `"$RUN/demo/normal/summary.json"` và `"$RUN/demo/boundary/summary.json"` | 58 bài test OK (ghi rõ nếu có skip); normal: 1 killed, 1 survived; boundary: 2 killed, 0 survived; test trên mã đúng pass. Đối chiếu bằng oracle của fixture, không coi no_warning là chứng minh đúng | Việt |
| 4. Dữ liệu mới | Tạo dự án phí hai mức theo khối lệnh bên dưới, chạy `run_review.py --trusted`; có thể thay ngưỡng theo giá trị giảng viên chọn | Baseline pass, mutant đổi toán tử tại biên bị killed, G4 no_warning; xuất review, summary và log; không suy rộng từ một fixture | Việt |
| 5. Tái lập | `bash work/WS7-duy/bg14/make_tables.sh` | 26 bước đạt, 0 bước lỗi; đối chiếu danh sách tệp đã commit bị đổi (rỗng). Không sinh test/model hay chấm lại benchmark | Duy (bảng số), Việt (phần WS6) |
| 6. Giới hạn | Đọc `"$RUN/demo/unknown/summary.json"` và `review.md` cùng thư mục | Mutant runtime-error = unknown, G4 inconclusive dù còn survivor; review.md ghi lý do unknown từ verdict log; G1/G3 manual; không sandbox, không tự sinh mutant, Java chỉ static/receipt; hash không xác thực nguồn | Việt |
| 7. Làm chủ công cụ | Mở `Code/gates.py`, `Code/run_review.py`, `Code/behave_adapter.py`, `Code/behave_worker.py`, `Code/architecture.svg`; giải thích luồng dưới đây và trả lời câu hỏi | Giải thích được snapshot, sample theo seed, discovery/execution riêng, phân loại AssertionError, kế hoạch/receipt khóa binding và giới hạn; không đồng nhất exit 0 với verdict | Việt |

## Đầu vào mới (lựa chọn minh họa cho bước 4)

Đặc tả: phí là 20 nếu khối lượng không vượt ngưỡng, 30 nếu vượt ngưỡng. Chọn ngưỡng nguyên dương (mặc định 5, có thể đổi tại lệnh đầu). Tạo test đúng tại ngưỡng, đáp án **20 theo đặc tả**; mutant đổi `<=` thành `<` sẽ trả 30 tại chính ngưỡng đó. Dự án chỉ ở thư mục tạm, manifest tính hash trên bytes thực tế.

```sh
LIMIT=5
python - "$RUN/new-input" "$LIMIT" <<'PY'
import hashlib, json, sys
from pathlib import Path
root = Path(sys.argv[1])
limit = int(sys.argv[2])
assert limit > 0
src = root / "project/src/fee.py"
src.parent.mkdir(parents=True)
src.write_text(f"def fee(weight):\n    return 20 if weight <= {limit} else 30\n", encoding="utf-8")
tests = root / "tests"
(tests / "steps").mkdir(parents=True)
(tests / "fee.feature").write_text(f"Feature: Two-tier fee\n  Scenario: At the limit\n    Then fee for {limit} kg is 20\n", encoding="utf-8")
(tests / "steps/fee_steps.py").write_text(
    'from behave import then\nfrom fee import fee\n@then("fee for {weight:d} kg is {expected:d}")\ndef check(context, weight, expected):\n    assert fee(weight) == expected\n', encoding="utf-8")
manifest = {"schema": "behave-local-mutants/1", "mutants": [
    {"id": "strict-boundary", "path": "fee.py", "sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
     "before": f"weight <= {limit}", "after": f"weight < {limit}"}]}
(root / "project/mutants.json").write_text(json.dumps(manifest), encoding="utf-8")
PY
python -B Code/run_review.py --trusted --project "$RUN/new-input/project" --tests "$RUN/new-input/tests" --manifest "$RUN/new-input/project/mutants.json" --out "$RUN/new-review"
cat "$RUN/new-review/summary.json"
```

Kỳ vọng: `baseline=pass`, `mutation=no_warning`, `outcomes={"strict-boundary":"killed"}`. Với dự án khác do giảng viên cung cấp: chỉ chạy nếu được phép, đúng layout/manifest ở [USAGE.md](../USAGE.md); nêu đáp án kỳ vọng **trước** khi chạy, không sửa verdict cho khớp.

## Luồng giải thích khi được hỏi

- G2: kiểm tĩnh và chạy baseline trên mã đúng; baseline fail/unknown thì không chạy mutant. G4: kiểm trên mẫu mutant đã chọn theo seed, chỉ assertion phát sinh từ cây test mới được tính killed; crash, timeout, thiếu binding hoặc hash sai → unknown. Có unknown trong mẫu → inconclusive, dù có survivor.
- `run_review.py` khóa snapshot nguồn/test/manifest; `behave_adapter.py` tách discovery khỏi execution, kiểm integrity; `behave_worker.py` ghi nguồn assertion. `gates.py` giữ lõi v0.3 để kiểm tĩnh, lấy mẫu và tổng hợp receipt.
- `--plan` và `--receipt` không chạy code; receipt khóa cả feature, manifest, sample và chính sách assertion, nhưng không chứng thực người tạo. `summary.json` là dấu hiệu hoàn thành báo cáo; exit 0 không có nghĩa tất cả cổng đạt. G1/G3 vẫn cần người duyệt nghiệp vụ.

## Bằng chứng cần giữ

Ghi HEAD, phiên bản Python, stdout thực tế, mã thoát, summary/review/log trong thư mục tạm; ghi đúng trường hợp chưa chạy hoặc chưa đạt. Không dùng dự kiến trên thay log cá nhân hoặc log nghiệm thu.
