# Verification gates — minimal review wrapper (WS6, v0.3)

15/12/2026 · Trần Tuấn Việt (WS6); implementation and documentation drafted with ChatGPT, reviewed and merged via PR #108. This is a portable review prototype, not a validated industrial implementation or a change to the frozen BG-09 procedure. Python 3.10+ (documented supported version for this prototype; unit tests verified on Python 3.12), standard library only. No model calls or benchmark executions. Default mode is static-only, with no execution of generated code.

## One-command review

From this directory, choose `config.behave.json` or `config.cucumber.json` and adapt to the project:

```sh
python3 -B gates.py --project /path/to/project --tests /path/to/generated-tests --config config.behave.json --out review.md
python3 -B -m unittest -v test_gates
```

The report identifies framework, test file fingerprint, declared project revision, static findings, baseline status, planned sample and observed mutation outcomes. Output paths must not already exist. No changes are made to the project by the static/receipt-only mode. G1 UT quality and G3 semantic oracle review are explicitly unevaluated/manual. No warning is not proof of correctness.

Configuration: `framework` selects Python/Behave or Java/Cucumber, `static_rules` toggles available framework-specific heuristics, `static_warning_count` defaults to one finding, `k` is the requested mutant sample size, `seed` determines a stable hash-based sample, `survivor_warning_fraction` defaults to zero (warn for any survivor), `timeout_seconds` limits each subprocess. `mutant_pool` is a list of unique, nonempty project-local IDs. If the pool has fewer than k entries, the actual sample is smaller and reported. Thresholds are proposals, not approved company policy. Python syntax is checked automatically; the reserved-context heuristic is adapted from the frozen BG-09 rule. The optional `algorand_R1` heuristic is SDK-specific, not a general Java/Cucumber API check. Generic Java/Cucumber has no static rule enabled by default and the report says `not_configured`. Scenario-dependent R2b is not ported because this wrapper does not receive the required Gherkin Examples mapping.

## Offline receipt integration (recommended for existing isolated runners)

Set `project_revision` to the clean revision identifier and `mutant_pool` to the eligible IDs in the configuration. Prepare the evidence template:

```sh
python3 -B gates.py --project /path/to/project --tests /path/to/generated-tests --config config.behave.json --plan --out plan.json
```

The existing trusted isolated runner must execute the intended generated tests on pristine code and on exactly the selected mutants, then produce a separate `receipt.json` with the same `schema`, `identity`, and `sample` as `plan.json`. Set `baseline` to `pass`, `fail`, or `unknown`; fill `outcomes` by mutant ID (`killed`, `survived`, `unknown`). No mutation outcomes are accepted when baseline is not passing. Do not manually fill a passing verdict without evidence. Then run:

```sh
python3 -B gates.py --project /path/to/project --tests /path/to/generated-tests --config config.behave.json --receipt receipt.json --out review.md
```

The wrapper checks the sample and identity, including SHA-256 of the inspected generated Python/Java files and operator-declared revision. This is a consistency check, not authentication of the receipt, verification of the project revision, or a hash of external feature files, dependencies, and entire environment. The operator must bind those inputs separately and retain logs. Missing mutant outcomes are unknown and yield an inconclusive G4 verdict. Do not label a project-local sample as benchmark KillComplete or as independent validation of an oracle.

## Optional execution via trusted project adapters

The wrapper can call configured commands in a disposable isolated checkout by adding `--run` to the one-command review. It is **not a sandbox**. Do not execute untrusted generated tests on the host. The operator is responsible for isolation (no credentials/network, read-only originals, reproducible dependencies), ensuring the correct scenarios are discovered/executed, and restoring pristine source between mutations. Commands are argv arrays, not shell strings; placeholders `{project}`, `{tests}`, and `{mutant}` are expanded. `baseline_command` must return 0 only for a confirmed passing baseline, 10 only for a confirmed test failure, other codes for unknown/infrastructure. `mutant_command` must return 0 for a confirmed survivor, 10 for a confirmed test-detected mutation, other codes for unknown (compile errors, crashes, timeouts, infrastructure). Do not pass raw runner or PIT exit codes as this protocol. The wrapper does not repair tests or change production code itself. Example configuration shape (paths are illustrative, adapters must be supplied by the operator):

```json
{
  "baseline_command": ["/trusted/bin/check-baseline", "{project}", "{tests}"],
  "mutant_command": ["/trusted/bin/check-mutant", "{project}", "{tests}", "{mutant}"]
}
```

### Python/Behave requirements

Use the project's pinned Python environment and Behave configuration. Supply the intended feature files/Examples and install or bind the generated steps in the isolated workspace. Run the exact intended scenario(s) via the existing runner, check discovery and step binding, preserve logs. A project-local mutation adapter must enumerate eligible mutants, apply exactly one mutant in a fresh copy, execute the same scenario(s) and discard the mutated copy. For BG-09 use the already established target-hidden/slice mechanism on the main machine; do not start a new full-pool benchmark merely to test this wrapper.

### Java/Cucumber requirements

Use the project's pinned JDK, Maven/Gradle or existing Cucumber runner and test discovery configuration. Bind the generated Java steps to the intended Gherkin and Examples. Distinguish actual test assertion failures from compile/binding/infrastructure errors; keep logs. A project-local mutation adapter must enumerate eligible mutants, execute only the selected ones, and use the same tests and pristine environment for each (e.g. a project-specific PIT integration, if supported). Generic Java binding analysis is not implemented. No real Cucumber integration or mutation execution is claimed.

If no developer reference tests exist, define a project-local mutant eligibility policy independently, document equivalent/invalid mutants and treatment of timeouts, and set warning thresholds with the reviewer; this is not the developer-killed effective pool of Req2Test.

## Validation and handoff

`python3 -B -m unittest -v test_gates` passed all 15 unit/integration tests in the assistant container using synthetic inputs, temporary files, mocked runners and a synthetic subprocess exit-code protocol. Includes actual CLI/report invocation, framework filtering, receipt round-trip, stale test hash rejection, missing mutation evidence, blocked mutation on failed baseline and invalid config. See `test_run.txt`. No real Behave/Cucumber or mutation engine was executed; adapters must be supplied and smoke-tested on authorized isolated infrastructure. No new empirical result is claimed. G1/G3 remain manual; report warnings are review aids, not acceptance verdicts.

Repository placement approved by Hoàng on 15/12 at [issue #54](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/issues/54#issuecomment-7734257005): `work/WS6-viet/gates/`, v0.3 frozen, separate PR. No exception to `AGENTS.md` is needed. Do not overwrite any frozen BG-09 files. Source of method: WS6 `../xac_nhan/gates.py`, `../xac_nhan/giao_thuc.md`, `../xac_nhan/ket_qua.md`; this wrapper is new engineering work, not part of the original experiment.

## Bộ phận cần gì để dùng? (bàn giao 15/12)

| Điều kiện | Bộ phận cung cấp / quyết định |
|---|---|
| Đầu vào | Bản revision mã đúng, thư mục test sinh, feature/scenario và Examples tương ứng; môi trường Python/Behave hoặc JDK/Cucumber đã cố định |
| Cổng 2 | Runner cô lập tin cậy, discovery/binding đúng scenario và log đủ để phân biệt test failure với lỗi hạ tầng |
| Cổng 4 | Danh sách mutant hợp lệ, chính sách loại mutant không hợp lệ/tương đương, adapter chạy từng mutant trên bản sao sạch; hoặc receipt từ runner hiện có |
| Ngưỡng | Người phụ trách quyết định k, seed, ngưỡng cảnh báo và xử lý ngoại lệ; mặc định chỉ là đề xuất |
| Cổng 1 và 3 | Review đặc tả UT và oracle nghiệp vụ bởi người có thẩm quyền; wrapper không tự đánh giá |
| Nghiệm thu | Chạy unit test, chạy thử adapter trên module được phép, đối chiếu log và receipt; xác nhận quy trình và thời gian trước khi áp dụng thật |

Ưu tiên chạy static-only, sau đó nhập receipt ngoại tuyến; chỉ bật `--run` trong môi trường cô lập do bộ phận kiểm soát. Không đưa test sinh chưa được tin cậy vào máy chủ thật. Wrapper không cung cấp sandbox, không tự sinh/sửa test và không tự quyết định nghiệm thu.

**Tái kiểm khi bàn giao:** ngày 15/12/2026, Python 3.13.5, chạy `python3 -B -m unittest -v test_gates` trên ZIP gốc do Việt tải lại: 15/15 đạt (6,928 giây trong môi trường ChatGPT; log gốc `test_run.txt` giữ nguyên). Mã CLI, bộ test, hai cấu hình và log gốc không đổi byte; chỉ README được cập nhật. Chưa chạy adapter Behave/Cucumber hay mutation engine thật. AI ChatGPT hỗ trợ kiểm, đối chiếu Git blob và viết phần bàn giao; Việt cần tự đọc, xác nhận trước khi nghiệm thu. Không có kết quả BG-09 mới.
