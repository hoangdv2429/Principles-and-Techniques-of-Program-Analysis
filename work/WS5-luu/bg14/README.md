# BG-14 · Danh sách cho bản công bố (gửi Duy)

Người làm: Ngô Văn Tấn Lưu · 13/12/2026 · Việc ở #48 (hạn T4 16/12): liệt kê file còn tên (quy tắc 9) và đề xuất dữ liệu nặng tách sang Zenodo. **Chỉ liệt kê, chưa sửa file gốc nào.** Quyết định cách làm bản công bố là của Duy và Hoàng.

- **Đầu vào:** mọi file git đang theo dõi trên `main` @ `dc50d97` (6052 file). Khoá E2 đã mở (`work/WS2-hien/e2_labels_agreed.csv` có trên `main`), nên quét cả `results/E2*`.
- **Chạy lại** (từ gốc repo, chỉ đọc):
  ```bash
  python3 work/WS5-luu/bg14/tim_ten.py      # danh sách 1 → ket_qua_tim_ten.tsv
  python3 work/WS5-luu/bg14/du_lieu_nang.py # danh sách 2 → file_lap.tsv, file_lon.tsv
  ```
- **AI:** Claude Code viết hai script và soạn file này; Lưu duyệt.

File này **không chép lại tên**, chỉ dùng mã: **CT** = tên công ty (xem `PLAN.md` dòng 7), **CC** = tên công cụ, **RP** = đường dẫn, chủ repo của công cụ (xem `EXTERNAL.md`). Cả thư mục `work/WS5-luu/bg14/` là tài liệu nội bộ: `tim_ten.py` chứa mẫu tìm và các file `.tsv` chứa đường dẫn có tên, nên phải loại khỏi bản công bố.

## Danh sách 1 · File còn tên (quy tắc 9)

Quét nội dung file chữ, XML trong `.docx`, `.pptx`, `.xlsx`, file trong `.zip`, chữ của `.pdf` (`pdftotext`), và đường dẫn file. Không phân biệt hoa thường.

**Kết quả: 748 file có tên.** 219 file có tên trong nội dung; 529 file chỉ có tên trong đường dẫn. Danh sách đủ từng file và số lần mỗi mã: [`ket_qua_tim_ten.tsv`](ket_qua_tim_ten.tsv).

| Mã | File có trong nội dung | File có trong đường dẫn |
|---|---|---|
| CT (công ty) | 1 (`PLAN.md`, 3 lần) | 0 |
| CC (công cụ) | 219 | 530 |
| RP (repo công cụ) | 2 (`EXTERNAL.md`, `ONBOARDING-Aplus2.md`) | 0 |

### 1a. Tên trong đường dẫn (530 file)

Hầu hết do **một thư mục mang tên công cụ** (CC) trong các thư mục kết quả A+ và DevBench:

| Ở đâu | Số file |
|---|---|
| `results/Aplus2/<thư mục CC>/` | 345 |
| `results/Aplus/<thư mục CC>/` | 96 |
| `results/DevBench/<thư mục CC>/` | 68 |
| `work/WS6-viet/xac_nhan/bg09/receipts/release-*/` (tên file có CC, 2 file mỗi lần phát hành × 9) | 18 |
| `tools/aplus/` (tên file có CC) | 2 |
| `work/WS7-duy/` (tên file có CC) | 1 |

Đề xuất: đổi tên thư mục và file sang tên trung tính, ví dụ `ba_tool`, **cùng lúc** với các script đọc đường dẫn đó (mục 1b). Trong nội dung, cách viết phổ biến nhất của CC là đúng tên thư mục này nằm giữa hai dấu `/` (1085 lần), nên đổi tên thư mục và thay chuỗi đường dẫn sẽ xử lý phần lớn.

### 1b. Tên trong nội dung (219 file)

| Thư mục | File | Số lần CC | Ghi chú |
|---|---|---|---|
| `work/WS6-viet/` | 158 | 1525 | Chủ yếu biên nhận (receipt) và log BG-09 ở `xac_nhan/` |
| `tools/aplus/` | 12 | 53 | Script A+, đọc thư mục CC |
| `work/WS3-thuyanh/` | 11 | 19 | Script và ghi chú A+ |
| `results/Aplus2/` | 7 | 110 | README, log vận hành |
| `work/WS1-hoang/` | 7 | 14 | |
| `results/Aplus/` | 4 | 35 | |
| `work/WS4-hao/` | 4 | 8 | `TASK.md`, `README.md`, `junit/` |
| `work/WS7-duy/` | 4 | 7 | `ops.py`, `ops.md`, `dong_gop_so.py`, `README.md` |
| `results/Aplus2r2/` | 3 | 47 | |
| `results/DevBench/` | 1 | 1 | |
| File ở gốc repo | 7 | 29 | `.gitignore`, `AGENTS.md`, `DECISIONS.md` (6), `EXTERNAL.md` (2, kèm RP), `HANDOFF.md` (2), `ONBOARDING-Aplus2.md` (11, kèm RP), `PLAN.md` (5, kèm CT 3 lần) |
| `Presentation/Report_1/` | 1 | 1 | Slide báo cáo tiến độ lần 1 (`.pptx`) |

Đề xuất:
- **File ở gốc repo:** `PLAN.md`, `EXTERNAL.md`, `DECISIONS.md` viết lại bản công bố bỏ tên (`BAN_GIAO.md` BG-14 đã ghi); `AGENTS.md`, `HANDOFF.md`, `ONBOARDING-Aplus2.md` là tài liệu vận hành nội bộ, đề xuất không đưa vào bản công bố.
- **Slide báo cáo tiến độ lần 1:** có tên công cụ 1 lần. Đề xuất không đưa vào bản công bố, hoặc sửa slide đó.
- **Script và kết quả:** thay chuỗi theo mục 1a; chạy lại script sau khi thay để chắc vẫn ra đúng số.

### 1c. Đã sạch

- Các chương báo cáo (`work/*/bao_cao/*.md`), khung Word `work/WS5-luu/bao_cao/bao_cao.docx` và mẫu `mau_bao_cao.docx`: không có tên.
- `Reference/`, `Paper/`, `Code/`: không có tên.
- Chuỗi chữ cái ngẫu nhiên trong dữ liệu base64 của algorand-sdk có chứa 3 chữ trùng tên viết tắt của công ty, nhưng không phải tên (22 file); mẫu tìm đã dùng ranh giới từ nên không tính.
- Không đọc được chữ: 1 file ảnh (`work/WS5-luu/mau/hinh_do_phu.png`, hình độ phủ do Lưu vẽ, không có tên). Ảnh chụp màn hình nếu có trong file Office thì chưa kiểm bằng mắt.

## Danh sách 2 · Dữ liệu nặng tách sang Zenodo

**Repo hiện có 635 MB** (6052 file). Theo thư mục:

| Thư mục | MB |
|---|---|
| `results/E1` | 187,8 |
| `results/E1r2` | 179,1 |
| `work/WS1-hoang` | 59,8 |
| `Reference/pdf` | 46,4 |
| `results/smoke` | 34,0 |
| `results/overnight` | 29,1 |
| `results/Aplus2` | 19,2 |
| `results/Aplus2r2` | 16,8 |
| `results/E2` | 15,6 |
| `results/E2ctrl` | 15,3 |
| `results/Aplus` | 13,7 |
| `work/WS6-viet` | 13,4 |

### 2a. File lặp: 382 MB thừa

12 nhóm file giống hệt nhau (cùng SHA-256) nằm ở nhiều thư mục chạy. Bốn nhóm lớn là cache của bộ chấm, mỗi dự án (python-docx, algorand-sdk) một bản, chép lại trong **mọi** thư mục chạy (`<run>/<project>/th/behaviour/gold_run.jsonl` và `<run>/<project>/th/cache/manifest.json`):

| File | Kích thước | Số bản | MB thừa |
|---|---|---|---|
| `gold_run.jsonl` (python-docx) | 6,93 MB | 33 | 221,8 |
| `manifest.json` (algorand-sdk) | 2,64 MB | 32 | 81,8 |
| `gold_run.jsonl` (algorand-sdk) | 1,91 MB | 32 | 59,2 |
| `manifest.json` (python-docx) | 0,55 MB | 33 | 17,5 |

Danh sách đủ 12 nhóm và mọi đường dẫn: [`file_lap.tsv`](file_lap.tsv).

Đề xuất: **giữ một bản mỗi dự án ở `results/E1/runs/E1-A-<project>-c01/`**, bỏ các bản khác khỏi repo công bố (bản đầy đủ lên Zenodo). Lý do giữ đúng chỗ đó: `work/WS1-hoang/phan-tich-ca/common.py` đọc `manifest.json` ở `E1-A-<project>-c01`. Các script khác cần kiểm trước khi bỏ: `work/WS6-viet/xac_nhan/audit_data.py` có nhắc `gold_run.jsonl`.

### 2b. Thư mục đề xuất tách cả thư mục

| Thư mục | MB (ngoài phần lặp đã tính ở 2a) | Lý do |
|---|---|---|
| `Reference/pdf/` | 46,4 | PDF bài báo của người khác: không nên phát hành lại (bản quyền). Giữ danh mục tài liệu tham khảo |
| `results/smoke/` | 10,0 | Chạy thử, `AGENTS.md` ghi bỏ qua khi phân tích. `results/smoke/*.sh` và `work/WS6-viet/xac_nhan/` có nhắc tới, cần kiểm |
| `results/overnight/` | 9,6 | Log chạy đêm; `tools/overnight/overnight.sh` ghi vào đây |

### 2c. Ước tính

Tách 2a và 2b: bớt **449 MB**, repo công bố còn khoảng **187 MB**. Danh sách các file từ 1 MB (130 file, 447 MB) để chọn thêm: [`file_lon.tsv`](file_lon.tsv).

## Việc chưa làm (chờ Duy, Hoàng quyết)

- Tên trung tính thay cho CC trong đường dẫn, và có đổi tên trong `results/` hay chỉ trong bản công bố.
- Danh sách file loại khỏi bản công bố (tài liệu vận hành nội bộ, `work/WS5-luu/bg14/`).
- Cấu trúc thư mục trên Zenodo; đăng Zenodo để sau 19/12 (#48).
