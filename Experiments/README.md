# Mục lục thực nghiệm (`Experiments/`)

Người lập: Lê Hoàng Duy (WS7) · Ngày: 17/12/2026.

Thư mục này đóng vai trò **mục lục tập trung** và **bảng đối chiếu kết luận** cho toàn bộ thực nghiệm của đề tài. Theo nguyên tắc bảo toàn tính tái lập, **không tệp dữ liệu hay script nào trong `results/`, `tools/` và `work/` bị di chuyển hay đổi tên**.

## 1. Tài liệu cốt lõi trong thư mục này

- [`BANG_DOI_CHIEU_KET_LUAN.md`](BANG_DOI_CHIEU_KET_LUAN.md): bảng nối từng kết luận chính (RQ1–RQ4, C1–C4) với số liệu, loại bằng chứng, dữ liệu gốc, script tái lập và giới hạn bắt buộc đọc kèm.
- [`../EXPERIMENTS.md`](../EXPERIMENTS.md): sổ đăng ký đầy đủ 30 thí nghiệm và phân tích (mốc commit giao thức, đường dẫn kết quả, loại bằng chứng — kiểm tự động bằng `python3 work/WS7-duy/check_experiments.py`).
- [`../REPRODUCE.md`](../REPRODUCE.md): hướng dẫn tái lập theo 3 mức.

## 2. Mục lục dữ liệu và phân tích theo từng thí nghiệm

| Nhóm | Thí nghiệm / Phân tích | Thư mục gốc | Loại bằng chứng chính |
|---|---|---|---|
| **RQ1 · Khâu hỏng** | Phân loại 73 lượt trượt (E1 2 lượt + A+) | [`work/WS2-hien/`](../work/WS2-hien/), [`work/WS3-thuyanh/`](../work/WS3-thuyanh/) | *mô tả* |
| | Case study DevBench (2 repo Java, 52 ca UT) | [`results/DevBench/`](../results/DevBench/), [`work/WS4-hao/`](../work/WS4-hao/), [`work/WS5-luu/`](../work/WS5-luu/) | *mô tả* |
| **RQ2 · Thấy code & prompt** | E1 & E1r2 (A so với B, 180 instance × 2 lượt) | [`results/E1/`](../results/E1/), [`results/E1r2/`](../results/E1r2/), [`results/E1rep/`](../results/E1rep/) | *theo giao thức* (gộp 2 lượt: *sau khi xem số*) |
| | B-norun (`y-kien-1-2`, 45 instance python-docx) | [`work/WS1-hoang/y-kien-1-2/`](../work/WS1-hoang/y-kien-1-2/) | *theo giao thức* (sơ bộ, 1 lượt) |
| | E2 & E2ctrl (B-buggy, 30 instance, gán nhãn mù) | [`results/E2/`](../results/E2/), [`results/E2ctrl/`](../results/E2ctrl/), [`work/WS2-hien/`](../work/WS2-hien/), [`work/WS7-duy/`](../work/WS7-duy/) | *theo giao thức* |
| | `y1-mo-rong` (E2p so với E2o, 320 cặp, 3 đợt) | [`work/WS1-hoang/y1-mo-rong/`](../work/WS1-hoang/y1-mo-rong/) | *theo giao thức* (M1); *mô tả* (M2, trượt code đúng) |
| **RQ3 · Pass, độ phủ, mutant** | P(KC \| pass) và AUC (`coverage_j`, `api_f1`) | [`work/WS7-duy/bao_cao/`](../work/WS7-duy/bao_cao/) | *mô tả* |
| | Mutant sống theo vùng & trần lợi ích cổng 1, 2, 4 | [`work/WS1-hoang/phan-tich-ca/`](../work/WS1-hoang/phan-tich-ca/), [`work/WS1-hoang/quan_sat/`](../work/WS1-hoang/quan_sat/) | *sau khi xem số* |
| **RQ4 · Đặc tả UT & 4 cổng** | A+ (pilot 13; mẫu vừa `Aplus2`/`Aplus2r2` 45 × 2) | [`results/Aplus/`](../results/Aplus/), [`results/Aplus2/`](../results/Aplus2/), [`results/Aplus2r2/`](../results/Aplus2r2/) | chọn mẫu *theo giao thức*; so dao động *sau khi xem số* |
| | Mã hoá 415 ca UT, đồng thuận κ (51 ca), UTQ-01 | [`work/WS3-thuyanh/`](../work/WS3-thuyanh/), [`work/WS1-hoang/cong1-cong-cu/`](../work/WS1-hoang/cong1-cong-cu/) | *mô tả* / *sau khi xem số* (UTQ-01) |
| | Lượt xác nhận BG-09 (38 cặp chưa dùng, G2/G4) | [`work/WS6-viet/xac_nhan/`](../work/WS6-viet/xac_nhan/), [`work/WS1-hoang/bg09-may-chinh/`](../work/WS1-hoang/bg09-may-chinh/), [`work/WS7-duy/bg09/`](../work/WS7-duy/bg09/) | *theo giao thức* (`KC_ngoài`); phụ *mô tả* |
| | Hậu nghiệm BG-09: sinh 2 lần, đường sửa, diff 21 ca | [`work/WS1-hoang/bg09-best2/`](../work/WS1-hoang/bg09-best2/), [`work/WS6-viet/test_diff/`](../work/WS6-viet/test_diff/) | *sau khi xem số*, *mô tả* |
| | Kiểm tích hợp ngoại tuyến CLI v0.3 (nhóm & P1) | [`work/WS6-viet/gates/`](../work/WS6-viet/gates/), [`work/WS6-viet/gates_offline/`](../work/WS6-viet/gates_offline/) | *kiểm tích hợp ngoại tuyến, mô tả* |
| | Đánh giá người dùng bộ phận (BG-10, phiếu P1) | [`work/WS4-hao/pilot/`](../work/WS4-hao/pilot/), [`work/WS1-hoang/bg10/`](../work/WS1-hoang/bg10/), [`work/WS5-luu/bg10/`](../work/WS5-luu/bg10/) | *mô tả* |
| **Vận hành & ổn định** | Chi phí vận hành, độ ổn định 2 lượt E1, BG-18 | [`work/WS7-duy/`](../work/WS7-duy/) | *mô tả* |

## Phần dùng AI

Trợ lý AI hỗ trợ tổng hợp đường dẫn mục lục từ `EXPERIMENTS.md` và README các thư mục; Lê Hoàng Duy đối chiếu đường dẫn và chịu trách nhiệm bản cuối.
