# BG-14 · `make_tables.sh` (phần của Duy)

Người làm: Lê Hoàng Duy · 15/12/2026 · Việc: BG-14 (`BAN_GIAO.md` mục 8: "`make_tables.sh`: một lệnh dựng lại mọi bảng số từ dữ liệu trong repo, không gọi model"). Làm cùng Lưu; danh sách làm sạch của Lưu ở `work/WS5-luu/bg14/`.

- **Chạy:** từ gốc repo, trên bản checkout sạch: `bash work/WS7-duy/bg14/make_tables.sh`. Bản công bố sẽ đặt file này ở gốc repo.
- **Làm gì:** chạy 26 script số liệu của cả nhóm (RQ1–RQ4, độ ổn định, vận hành, đóng góp, `EXPERIMENTS.md`). Script có `--check` thì tự so với file đã commit. Script ghi lại file kết quả thì cuối cùng `git diff` cho biết file nào đổi. Không gọi model, không chạy benchmark, không chấm mutation, không dùng mạng.
- **Đầu vào:** chỉ file trong repo. `PYTHONHASHSEED=0`.

## Lần chạy thử 16/12 (bản sao sạch của `main` `e29af43` sau #104 và #106, máy Duy)

**26/26 bước đạt, 0 bước lỗi**; chạy hết khoảng 1 phút 10 giây. Sau khi chạy, **không file nào đã commit bị đổi nội dung** (kể cả `cong4.md`).

Bổ sung vào danh sách làm sạch BG-14 (gửi Lưu, từ rà soát #96 ngày 16/12 và quyết định 16/12 trên #54):
- `work/WS1-hoang/cong1-cong-cu/README.md` nhắc đường dẫn thư mục `masterba` và câu `"PR draft #84 ở repo công cụ"`.
- `work/WS1-hoang/cong1-cong-cu/do_cong1.py` dòng 14–15 import module nội bộ của công cụ.
- **Ba mục không đưa vào repo công bố (Hoàng quyết 16/12):** `work/WS1-hoang/bao_ve/` (hỏi–đáp bảo vệ, #121), `work/WS1-hoang/temp/` (nhánh tạm), và `BAN_GIAO.md` (chứa điểm sơ bộ và mục tiêu điểm).
- **Khoá hash của `replay.py` (#128):** 75 tệp trong `work/WS6-viet/gates/gates.py`, `work/WS6-viet/xac_nhan/` và `work/WS1-hoang/bg09-may-chinh/runs/` không được sửa byte nào khi làm sạch (đã quét quy tắc 9 sạch).

## Lần chạy thử 15/12 (bản sao sạch của `main` `07afe1a`, máy Duy)

25/26 bước đạt; chạy hết khoảng 2,5 phút. Sau khi chạy, chỉ một file đổi nội dung.

| Chỗ chưa đạt | Nguyên nhân | Ai sửa |
|---|---|---|
| `work/WS2-hien/ch5_1_so_lieu.py` lỗi | cần `scipy`, máy Duy không có (đã nêu ở rà soát 14/12, #54) | Hiền: thêm dòng cài vào README hoặc bỏ `scipy` |
| `work/WS1-hoang/quan_sat/cong4.md` đổi 6 dòng (từng nhóm, lệch 1–2 điểm %) | `cong4.py` dòng 29 duyệt `glob(...mutation/w*.jsonl)` **không sắp xếp**, nên thứ tự file, và vì thế mẫu mutant rút bằng `rng.sample`, phụ thuộc máy. Trên một máy, chạy nhiều lần ra giống nhau. Dòng Tổng (chương 5.3 dùng) không đổi | Hoàng: bọc `sorted(...)` rồi chạy lại để ghi `cong4.md` |
| `tools/e1/analyze.py` không đưa vào | đọc `~/.req2test/runs` và `~/work/...`, ngoài repo | Không cần: số E1 tính lại từ `results/E1*/.../instances.jsonl` ở bước `dong_gop_so.py --check` |

Ghi chú: `fail_causes.py` ghi lại `fail_causes.csv` với xuống dòng CRLF; nội dung giống hệt, script bỏ qua khác biệt này.

Chưa gồm: script dựng hình và slide (`make_slides.py`, `make_figure.py`), script đo DevBench cần Docker (`build.sh`), script vận hành lô chạy. Đó không phải bảng số.

## Phần dùng AI

Claude Code (Claude Opus 5.5) liệt kê script số liệu trong repo, viết `make_tables.sh`, chạy thử trên bản sao tạm (worktree, không sửa thư mục của ai) và tìm nguyên nhân hai chỗ chưa đạt. Duy duyệt.
