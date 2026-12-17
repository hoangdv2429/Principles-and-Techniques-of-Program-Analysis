# Verification gates V1.0 — WS6

Trần Tuấn Việt · 17/12/2026. ChatGPT hỗ trợ chép CLI, thiết kế adapter Behave, dự án mẫu, test, tài liệu, sơ đồ và chạy kiểm; Việt cần đọc, kiểm và xác nhận trước khi nghiệm thu. Công cụ nghiên cứu, không phải bản triển khai đã được doanh nghiệp chứng nhận.

Theo kế hoạch [#132](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/132) và [phân công #54 ngày 17/12](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/issues/54#issuecomment-7800756342). Bản này **chép nguyên byte** `gates.py`, `test_gates.py` và hai cấu hình từ `work/WS6-viet/gates/` v0.3 (#108). Blob Git của CLI gốc: `1a9446cbea001299d5bf37f96eec2fdb3b71dd1a`. Không thay đổi v0.3, replay, kết quả BG-09, dữ liệu hoặc giao thức; không chạy model hay benchmark.

## Chức năng

| Trạng thái | Chức năng | Phạm vi và bằng chứng |
|---|---|---|
| Xong (v0.3 giữ nguyên) | G2 kiểm tĩnh Python, heuristic context, cấu hình static; template/receipt ngoại tuyến | Unit test v0.3; các quy tắc có giới hạn, không chứng minh đúng |
| Xong | Adapter Behave 1.3.3 chạy baseline và từng mutant | Python thật; discovery trước thực thi; giữ log; kiểm thử 3 kịch bản |
| Xong | Sample mutant xác định theo seed; patch manifest có SHA-256 và đúng một vị trí | Mỗi mutant trên bản sao mới; hash đầu vào trước/sau; không tự sinh mutant |
| Xong | G4 phân biệt killed/survived/unknown; ngưỡng cảnh báo mặc định 0 | Chỉ assertion xác nhận mới được tính killed; unknown không tính kill |
| Xong | Báo cáo markdown, summary JSON, evidence log, kiểm thử tự động | `run_review.py`, `run_demo.py`, `test_behave_adapter.py` |
| Thử nghiệm | Tích hợp với đầu vào Python mới tuân thủ layout | Có test dự án clamp độc lập với mẫu discount; cần người khác nghiệm thu máy sạch |
| Thử nghiệm | Kết nối với runner bên ngoài qua receipt/adapter | Giữ API v0.3; không xác thực nguồn receipt; không tự cung cấp sandbox |
| Dự kiến / chưa làm | Adapter Java/Cucumber thực thi; sinh mutant tổng quát; sandbox độc lập; tích hợp công cụ BA | Java chỉ kiểm tĩnh tùy cấu hình và replay cũ; không chạy thực tế |
| Manual | G1 chất lượng UT và G3 oracle nghiệp vụ | Cần reviewer; không suy ra correctness hoặc benchmark KillComplete |

## Cách chạy nhanh

Python 3.10+; môi trường kiểm thực tế Python 3.12.16. Tạo venv riêng và cài `requirements.txt` (phiên bản được khóa). Từ thư mục này:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B -m unittest -v test_gates test_behave_adapter
python -B run_demo.py --out /tmp/ws6-v1-demo
```

Trên Windows kích hoạt venv hoặc gọi trực tiếp `.venv\Scripts\python.exe`; chọn đường dẫn đầu ra mới, ngoài đầu vào. Xem [USAGE](../USAGE.md) để chạy từng kịch bản, manifest, kết quả mong đợi và giới hạn. Cách cài/Dockerfile chính thức do Lưu chuẩn bị riêng.

## Kiến trúc

[architecture.svg](architecture.svg) (nguồn [architecture.dot](architecture.dot)). `run_review.py` gọi nguyên vẹn lõi v0.3, adapter dịch kết quả Behave sang protocol 0/10/2, output gồm review, summary và log; test code phải được tin cậy. Lõi v0.3 cũng vẫn dùng độc lập cho static/receipt, không cần Behave.

V1.0 **không phải sandbox**, không chạy generated code chưa đáng tin cậy trên máy thật. Chỉ copy `src/` và thư mục features (bao gồm steps); không hỗ trợ hooks, cấu hình runner riêng, external dependencies không được cài, các phần tử Gherkin mà adapter không xác nhận được. Cần môi trường cô lập được cấp phép để xử lý code ngoài mẫu. Hash là kiểm tính nhất quán, không xác thực nguồn. Không có phép đo khoa học mới.

## Kiểm thực tế

Xem `validation.md` và `test_run.txt`. Kết quả là kiểm kỹ thuật trên fixture tổng hợp, không phải nghiệm thu trên máy Việt hoặc số thực nghiệm. Người nghiệm thu máy sạch thực hiện theo kế hoạch, không lấy log này thay thế.
