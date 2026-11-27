# Code · Mã nguồn

Mã nằm đúng chỗ nó chạy, thư mục này chỉ là bản đồ. Đường dẫn tính từ gốc repo.

## Chạy thí nghiệm (máy chính)

| Thư mục | Làm gì |
|---|---|
| [`tools/e1/`](../tools/e1/) | E1: sinh test nhánh A và B, chấm mutation, bảng cặp, lượt lặp |
| [`tools/aplus/`](../tools/aplus/) | A+: chạy công cụ BA tạo sinh, ghép đặc tả UT vào task, chia lô cho thành viên (`gen_only.sh`), so sánh A với A+ |
| [`tools/e2/`](../tools/e2/) | E2: chọn instance và mutant cài vào code |
| [`tools/overnight/`](../tools/overnight/) | Driver sinh test có chờ hạn mức ChatGPT Plus |

Môi trường chấm: Req2Test-Bench v1.1.0 (commit `c0d7138`) và DevEval (commit `bb593c1f`), ghi ở [`EXTERNAL.md`](../EXTERNAL.md). Cài máy thành viên: [`ONBOARDING-Aplus2.md`](../ONBOARDING-Aplus2.md).

## Phân tích của từng thành viên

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
