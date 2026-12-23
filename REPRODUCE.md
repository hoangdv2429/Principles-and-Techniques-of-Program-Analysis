# Hướng dẫn tái lập kết quả (REPRODUCE)

Người viết: Lê Hoàng Duy (WS7) · Ngày: 17/12/2026; 23/12/2026 sửa số phép kiểm của `kiem_so.py` (27 số) theo góp ý lần 3 của thầy · Phạm vi: tái lập theo **3 mức** cho đề tài 1TT, nhóm M3, môn IT5440.

Mọi tệp dữ liệu thô, biên nhận chấm (`receipt`) và script phân tích được giữ nguyên vị trí trong `results/`, `tools/` và `work/` để bảo toàn tính tái lập.

---

## Mức 1 · Tái lập toàn bộ bảng số trong báo cáo (offline, không gọi LLM)

**Yêu cầu:** Linux / WSL / macOS, **Python 3** (thư viện chuẩn, không cần `scipy` hay thư viện ngoài), `bash`, bản checkout sạch của kho mã. **Thời gian:** khoảng 1–2 phút.

### 1.1. Lệnh dựng và kiểm chứng 26 bảng số chính

Chạy từ thư mục gốc kho mã:

```bash
bash work/WS7-duy/bg14/make_tables.sh
```

**Kết quả kỳ vọng:**
- `Xong: 26 bước đạt, 0 bước lỗi.`
- Danh sách tệp đã commit bị đổi sau khi chạy: `(rỗng)` (tất cả 26 bước đều khớp số liệu đã công bố, bao gồm `ch5_1_so_lieu.py`, `so_lieu.py` RQ2, `y1-mo-rong`, `quan_sat/cong4.py`, `rq3_so.py`, `agreement.py`, `aplus_vs_noise.py --check`, `analyze_final.py` BG-09, `kiem_chung.py` BG-09, `DevBench`, `stability.py --check`, `ops.py --check`, `bg18_quota.py`, `dong_gop_so.py --check`, `check_experiments.py`).

### 1.2. Các lệnh kiểm chứng bổ sung (báo cáo, hình vẽ và phân tích hậu nghiệm)

Chạy từ thư mục gốc kho mã (chỉ đọc dữ liệu đã commit, không gọi model):

```bash
# Kiểm toàn bộ số trong Chương 8 (ch8.md) khớp bảng số (ch8_so.md)
python3 -I -B work/WS1-hoang/bao_cao/ch8_so.py --check

# Kiểm phân tích hậu nghiệm "sinh hai lần so với bộ cổng" (BG-09, câu hỏi bảo vệ 1)
python3 -I -B work/WS1-hoang/bg09-best2/tinh.py --check

# Kiểm 2 hình SVG (RQ2 E1 và BG-09) khớp từng byte với bảng trong chương
python3 -B work/WS6-viet/bao_cao/figures/make_figures.py --check

# Kiểm phân tích hậu nghiệm đường sửa, diff 21 candidate và FPR trước sửa G4 (BG-09)
python3 -B work/WS6-viet/xac_nhan/repair_paths.py
python3 -B work/WS6-viet/test_diff/check_followup.py
python3 -B work/WS6-viet/xac_nhan/check_pre_g4.py

# Kiểm bản viết lại độc lập luật gợi ý UTQ-01 (cổng 1, không cần mã công cụ BA)
python3 -B work/WS3-thuyanh/utq01/do_utq01.py

# Kiểm toàn bộ 27 con số và minh chứng trong hồ sơ triển khai tại bộ phận (Industrial_Evaluation/)
python3 -I -B Industrial_Evaluation/kiem_so.py
```

Chi tiết từng thí nghiệm, mốc commit giao thức và loại bằng chứng xem tại [`EXPERIMENTS.md`](EXPERIMENTS.md), [`Experiments/BANG_DOI_CHIEU_KET_LUAN.md`](Experiments/BANG_DOI_CHIEU_KET_LUAN.md), hồ sơ triển khai tại [`Industrial_Evaluation/`](Industrial_Evaluation/) và bản ẩn danh biên bản ghi nhận tại [`Confirmation/README.md`](Confirmation/README.md).

---

## Mức 2 · Tái lập công cụ kiểm chứng (CLI ngoại tuyến & công cụ V1.0)

**Yêu cầu:** **Python ≥ 3.10** (Python 3.8 không tương thích với CLI v0.3), không gọi LLM, không cần mạng.

### 2.1. Kiểm thử đơn vị CLI v0.3 đã khoá hash (15 test)

```bash
(cd work/WS6-viet/gates && python3 -B -m unittest -v test_gates)
```

**Kết quả kỳ vọng:** `Ran 15 tests ... OK` (xác minh kiểm tĩnh theo framework, lọc cấu hình, kiểm hash bản test khi nhập receipt, trạng thái `unknown` khi thiếu dữ liệu, không ghi đè tệp đầu ra).

### 2.2. Chạy lại ngoại tuyến trên 38 instance của lượt xác nhận BG-09

```bash
python3 -B work/WS6-viet/gates_offline/replay.py --out work/WS6-viet/gates_offline/replay_check
```

*(Lưu ý: script chỉ nhận thư mục đầu ra mới nằm dưới `work/WS6-viet/gates_offline/` và từ chối ghi đè; cần xoá `work/WS6-viet/gates_offline/replay_check` trước khi chạy lại.)*

**Kết quả kỳ vọng** (khoảng 4 giây, không chạy test sinh, không chấm mutant):
- `summary.json`: cảnh báo tĩnh G2 = **2/38**, cảnh báo G4 trước sửa = **15/38**; ba danh sách sai khác (`g2_mismatch`, `g4_mismatch`, `g4_inconclusive`) đều rỗng. Riêng `summary.json` ghi phiên bản Python và `cli_source` nên thay đổi theo máy chạy.
- Năm tệp đầu ra (`instances.tsv`, hai `receipt.json`, hai `review.md` mẫu cho `python-docx` và `algorand-sdk`) khớp từng byte với kết quả đã lưu của nhóm ([`work/WS6-viet/gates_offline/replay_result/`](work/WS6-viet/gates_offline/replay_result/)) và kết quả chạy thử của người phát triển công cụ ở bộ phận ([`work/WS6-viet/gates_offline/replay_p1/`](work/WS6-viet/gates_offline/replay_p1/)).
- Script tự kiểm tra SHA-256 của tệp `gates.py` đã khoá hash và hoạt động được cả trên kho mã đầy đủ lịch sử lẫn bản sao một commit (`cli_source`: `git-commit` hoặc `working-tree`).

### 2.3. Chạy công cụ V1.0 trên dự án mẫu (adapter Behave)

Phiên bản V1.0 (mã nguồn chép mới trong [`Code/`](Code/), bổ sung adapter Behave thật, dự án mẫu nhỏ, 52 bài kiểm thử tự động và 3 kịch bản thường / biên / không kết luận được) đi kèm hướng dẫn cài đặt ([`INSTALL.md`](INSTALL.md)), [`Dockerfile`](Dockerfile) và hướng dẫn sử dụng ([`USAGE.md`](USAGE.md)) ở thư mục gốc. Bản CLI v0.3 tại [`work/WS6-viet/gates/`](work/WS6-viet/gates/) được giữ nguyên không sửa đổi.

---

## Mức 3 · Tái lập đầu-cuối (sinh test bằng LLM, chấm mutation, DevBench Docker)

Mức này không bắt buộc để kiểm chứng số liệu báo cáo, nhưng toàn bộ giao thức, cấu hình và script nguồn đều được lưu lại:

1. **Req2Test-Bench (E1, E1r2, A+, E2, y1-mo-rong, BG-09):**
   - Benchmark gốc: Req2Test-Bench v1.1.0, commit `c0d7138` (xem [`EXTERNAL.md`](EXTERNAL.md)).
   - Cấu hình sinh test đóng băng: `Codex CLI 0.161.0`, model `gpt-6.1-sol`, mức suy luận `high` (tài khoản ChatGPT Plus); công cụ BA tạo sinh dùng cùng model mức `medium`.
   - Script chạy và chấm nằm ở [`tools/`](tools/) (`tools/e1/`, `tools/aplus/`, `tools/e2/`, `tools/overnight/`), [`work/WS6-viet/xac_nhan/`](work/WS6-viet/xac_nhan/) và [`work/WS1-hoang/bg09-may-chinh/`](work/WS1-hoang/bg09-may-chinh/).
   - **Giới hạn tái lập đầu-cuối:** (i) mô hình LLM không tất định nên sinh lại sẽ không trùng từng instance — nhóm đã định lượng mức dao động ở [`work/WS7-duy/stability.md`](work/WS7-duy/stability.md) (trùng Pass 94,4–96,1%, trùng KC 89,4–93,3%) và [`work/WS7-duy/aplus_vs_noise.md`](work/WS7-duy/aplus_vs_noise.md); (ii) công cụ BA tạo sinh là sản phẩm nội bộ đang phát triển của bộ phận và tài liệu RF/DD/mã thật thuộc NDA, nên bên ngoài không chạy lại bước sinh đặc tả UT từ công cụ này mà sử dụng trực tiếp các tệp đặc tả UT đã sinh trên benchmark công khai trong `results/`.
2. **DevBench (2 repo Java: `idcenter`, `java_heap`):**
   - Benchmark gốc: DevEval commit `bb593c1f` (Docker JDK 14.0.2, Gradle + JaCoCo).
   - Script dựng container, chạy 52 phương thức JUnit và đo độ phủ nằm ở [`work/WS5-luu/`](work/WS5-luu/) (`Dockerfile`, `build.sh`, `junit_hao/`) và bản đối chiếu ở [`work/WS4-hao/`](work/WS4-hao/).
3. **Biên dịch báo cáo PDF từ nguồn Markdown:**
   - Yêu cầu `pandoc >= 3`, `XeLaTeX`, `latexmk`, `bibtex`, font Times New Roman / TeX Gyre Termes.
   - Chạy `python3 work/WS5-luu/bao_cao/latex/ghep.py` (từ gốc kho mã) để ghép toàn bộ chương 1–8 và Phụ lục A thành [`work/WS5-luu/bao_cao/latex/main.pdf`](work/WS5-luu/bao_cao/latex/main.pdf).

## Phần dùng AI

Trợ lý AI hỗ trợ tổng hợp lệnh chạy lại từ `work/WS7-duy/bg14/make_tables.sh`, README các thư mục thí nghiệm và biên bản kiểm chứng; Lê Hoàng Duy chạy kiểm chứng các lệnh mức 1 và mức 2, rà soát và chịu trách nhiệm bản cuối.
