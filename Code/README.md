# Verification gates V1.0 — WS6

Trần Tuấn Việt · 17/12/2026 (cập nhật sau audit). ChatGPT hỗ trợ chép CLI, thiết kế adapter Behave, dự án mẫu, test, tài liệu, sơ đồ và chạy kiểm; Ngày 22/12/2026, ChatGPT đã chạy kiểm kỹ thuật lại trên bản sao mã V1.0 (xem [validation](validation.md)); ngày 22/12/2026 Việt đã chạy lại 52/52 test và 3/3 demo (HEAD `02a8e887`, Python 3.12.16, đều đạt); Việt xác nhận đã tự đọc lại và nắm được mã CLI, adapter Behave và các giới hạn của công cụ ngày 22/12/2026. Công cụ nghiên cứu, không phải bản triển khai đã được doanh nghiệp chứng nhận.

Theo kế hoạch [#132](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/132) và [phân công #54 ngày 17/12](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/issues/54#issuecomment-7800756342). Bản này **chép nguyên byte** `gates.py` và hai cấu hình từ `work/WS6-viet/gates/` v0.3 (#108). Blob Git của CLI gốc: `1a9446cbea001299d5bf37f96eec2fdb3b71dd1a`. Không thay đổi v0.3, replay, kết quả BG-09, dữ liệu hoặc giao thức; không chạy model hay benchmark.

Cập nhật 18/12/2026 (Việt, Codex hỗ trợ sửa và chạy thử theo #146). V1.0 dùng đường dẫn thực cho các thư mục tạm, kể cả khi `TMPDIR` đi qua liên kết tượng trưng. Bản `test_gates.py` trong `Code/` chỉ đổi đường dẫn gốc của fixture. Bộ kiểm thử ở bản 18/12 có 52 ca, gồm ca hồi quy `test_symlinked_temp_directory` (bỏ qua nếu máy không tạo được liên kết). Các log ngày 17/12 ghi lại 51 ca trước bản sửa.

Cập nhật 23/12 (#182, ChatGPT hỗ trợ): bộ kiểm thử hiện có **58 ca**. Sửa discovery của Behave 1.3.3 cho hai thứ tự Scenario Outline/Scenario thường, vẫn từ chối bước không bind được; `review.md` hiện hiển thị lý do baseline hoặc mutant `unknown` từ verdict log khi chạy trực tiếp. Chế độ receipt không có log cục bộ nên chỉ thông báo thiếu lý do. Xem [validation](validation.md); 52/52 ở đoạn trên là lượt kiểm cá nhân trước khi sửa #182, không phải xác nhận cá nhân cho bản mới.

## Chức năng

| Trạng thái | Chức năng | Phạm vi và bằng chứng |
|---|---|---|
| Xong (v0.3 giữ nguyên) | G2 kiểm tĩnh Python, heuristic context, cấu hình static; template/receipt ngoại tuyến | Unit test v0.3; các quy tắc có giới hạn, không chứng minh đúng |
| Xong | Adapter Behave 1.3.3 chạy baseline và từng mutant | Python thật; discovery và execution tách bản sao; kiểm hash trước/sau; giữ log; kiểm thử 3 kịch bản |
| Xong | Sample mutant xác định theo seed; patch manifest có SHA-256 và đúng một vị trí | Snapshot toàn lượt; loại patch/kết quả byte trùng; không tự sinh mutant |
| Xong | G4 phân biệt killed/survived/unknown; ngưỡng cảnh báo mặc định 0 | Chỉ AssertionError có frame phát sinh cuối trong cây test được tính killed; assertion src/external và lỗi khác là unknown |
| Xong | Báo cáo markdown, summary JSON, evidence log, kiểm thử tự động | `run_review.py`, `run_demo.py`, `test_behave_adapter.py` |
| Thử nghiệm | Tích hợp với đầu vào Python mới tuân thủ layout | Có test dự án clamp độc lập với mẫu discount; cần người khác nghiệm thu máy sạch |
| Thử nghiệm | Kết nối với runner bên ngoài qua receipt/adapter | Receipt V1.0 khóa src/test tree (gồm feature)/manifest, sample, k/seed, chính sách assertion; giữ lõi v0.3; không xác thực nguồn receipt |
| Dự kiến / chưa làm | Adapter Java/Cucumber thực thi; sinh mutant tổng quát; sandbox độc lập; tích hợp công cụ BA | Java chỉ kiểm tĩnh tùy cấu hình và replay cũ; không chạy thực tế |
| Manual | G1 chất lượng UT và G3 oracle nghiệp vụ | Cần reviewer; không suy ra correctness hoặc benchmark KillComplete |

## Cách chạy nhanh

Python 3.10+; môi trường kiểm thực tế Linux Python 3.12.16. Trên Windows taskkill /T /F là best effort chưa kiểm trực tiếp; Git autocrlf đã kiểm mô phỏng trên Linux, .gitattributes giữ LF. Tạo venv riêng và cài `requirements.txt` (phiên bản được khóa). Từ thư mục này:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B -m unittest -v test_gates test_behave_adapter
python -B run_demo.py --out /tmp/ws6-v1-demo
```

Trên Windows kích hoạt venv hoặc gọi trực tiếp `.venv\Scripts\python.exe`; chọn đường dẫn đầu ra mới, ngoài đầu vào. Xem [USAGE](../USAGE.md) để chạy từng kịch bản, manifest, kết quả mong đợi và giới hạn; [kịch bản nghiệm thu trực tiếp](ACCEPTANCE.md) cho buổi bảo vệ 26/12. Cách cài/Dockerfile chính thức do Lưu chuẩn bị riêng.

## Kiến trúc

[architecture.svg](architecture.svg) (nguồn [architecture.dot](architecture.dot)). `run_review.py` đóng băng một snapshot, gọi lõi v0.3 để chọn mẫu/kiểm tĩnh và tổng hợp qua receipt nội bộ được khóa hash. Adapter dùng worker JSON ghi nguồn AssertionError, bản sao riêng cho discovery và execution, ghi integrity/log; không dùng cơ chế thay placeholder của v0.3. Receipt V1.0 hỗ trợ --plan/--receipt mà không chạy Behave. Lõi v0.3 vẫn giữ nguyên chế độ static/receipt lịch sử; chế độ receipt cũ chỉ bind file Python/Java và revision tự khai, không thay thế receipt V1.0.

V1.0 **không phải sandbox**, không chạy generated code chưa đáng tin cậy trên máy thật. Chỉ copy `src/` và thư mục features (bao gồm thư mục rỗng, steps, table/docstring, Background và Scenario Outline); không hỗ trợ hooks, custom runner/config, dependency chưa cài hay phần tử không xác nhận được. Process group POSIX được dừng khi timeout; Windows best effort, tiến trình tự tách group và side effect tạm rồi khôi phục không thể bảo đảm được bằng hash trước/sau. Cần môi trường cô lập được cấp phép để xử lý code ngoài mẫu. Hash là kiểm tính nhất quán, không xác thực nguồn. Không có phép đo khoa học mới.

## Kiểm thực tế

Xem `validation.md` và `test_run.txt`. Kết quả là kiểm kỹ thuật trên fixture tổng hợp, không phải nghiệm thu trên máy Việt hoặc số thực nghiệm. Người nghiệm thu máy sạch thực hiện theo kế hoạch, không lấy log này thay thế.

## Bản đồ mã thực nghiệm và phân tích đã có

Phần dưới giữ nội dung bản đồ mã gốc của repo; các script lịch sử vẫn nằm đúng chỗ chúng chạy. V1.0 ở trực tiếp trong `Code/`, không thay thế các script này.

### Chạy thí nghiệm (máy chính)

| Thư mục | Làm gì |
|---|---|
| [`tools/e1/`](../tools/e1/) | E1: sinh test nhánh A và B, chấm mutation, bảng cặp, lượt lặp |
| [`tools/aplus/`](../tools/aplus/) | A+: chạy công cụ BA tạo sinh, ghép đặc tả UT vào task, chia lô cho thành viên (`gen_only.sh`), so sánh A với A+ |
| [`tools/e2/`](../tools/e2/) | E2: chọn instance và mutant cài vào code |
| [`tools/overnight/`](../tools/overnight/) | Driver sinh test có chờ hạn mức ChatGPT Plus |

Môi trường chấm: Req2Test-Bench v1.1.0 (commit `c0d7138`) và DevEval (commit `bb593c1f`), ghi ở [`EXTERNAL.md`](../EXTERNAL.md). Cài máy thành viên: [`ONBOARDING-Aplus2.md`](../ONBOARDING-Aplus2.md).

### Phân tích của từng thành viên

| Người | Script chính |
|---|---|
| Hoàng (WS1) | [`work/WS1-hoang/phan-tich-ca/`](../work/WS1-hoang/phan-tich-ca/), [`work/WS1-hoang/y-kien-1-2/`](../work/WS1-hoang/y-kien-1-2/) |
| Hiền (WS2) | [`e2_analysis.py`](../work/WS2-hien/e2_analysis.py), [`e2_precision.py`](../work/WS2-hien/e2_precision.py) |
| Thuỳ Anh (WS3) | [`agreement.py`](../work/WS3-thuyanh/agreement.py), [`match_examples.py`](../work/WS3-thuyanh/match_examples.py) |
| Hào (WS4) | [`prd_smells.py`](../work/WS4-hao/prd_smells.py); JUnit và đo JaCoCo (PR #16) |
| Lưu (WS5) | [`build.sh`](../work/WS5-luu/build.sh), [`parse_results.py`](../work/WS5-luu/parse_results.py), [`Dockerfile`](../work/WS5-luu/Dockerfile) |
| Việt (WS6) | [`check_e2_inputs.py`](../work/WS6-viet/check_e2_inputs.py) |
| Duy (WS7) | [`stability.py`](../work/WS7-duy/stability.py), [`aplus_vs_noise.py`](../work/WS7-duy/aplus_vs_noise.py), [`ops.py`](../work/WS7-duy/ops.py), [`e2_pack.py`](../work/WS7-duy/e2_pack.py) |

Cách chạy lại từng script: xem `README.md` trong thư mục của người đó.
