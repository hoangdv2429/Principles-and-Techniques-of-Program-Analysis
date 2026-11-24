# Slide M2 · Hoàng (WS1)

Người làm: Đỗ Việt Hoàng · Ngày: 24/11/2026 · Trạng thái: **AI máy chính soạn, chờ Hoàng duyệt**

Theo ngoại lệ ở `../quyet-dinh-2026-11-24.md`, mục 1.

## Sản phẩm

| File | Nội dung |
|---|---|
| `mo_dau.tex` | 4 slide: trang tên, câu hỏi, thiết kế, kết quả E1 |
| `ket_luan.tex` | 2 slide: kết luận E1, E1+, E2; giới hạn và việc tiếp |
| `make_data.py` | Sinh `gen/data.tex`, nguồn của mọi số trên hai file trên |
| `loi_noi.md` | Lời nói, bản nháp |
| `mau/` | Khung slide dùng chung cho cả nhóm (xem `mau/README.md`) |
| `nguon_so.md` | Chỗ có sẵn số trên `main` cho từng người; thứ tự trình bày đề xuất |
| `ghep.sh` | Ghép slide cả nhóm thành `build/M2.pdf` |

## Đầu vào

- E1: `results/E1/runs/*/*/th/instances.jsonl`, `results/E1r2/runs/*/*/th/instances.jsonl`. Khoảng tin cậy: chạy lại `tools/e1/repeats.py` ra file tạm, cùng seed như `results/E1rep/RESULTS.md`.
- E1+: `instances.jsonl` của `results/Aplus2`, `results/Aplus2r2` và nhánh A của E1, E1r2 trên cùng 45 instance.
- E2: chạy lại `work/WS2-hien/e2_analysis.py` (lệnh bước 7 của giao thức) ra file tạm, đọc bảng "Phân tích chính".
- DevBench: số file `work/WS4-hao/intake/*.md`.

`make_data.py` tự đếm điểm ước lượng của E1 từ `instances.jsonl` và dừng nếu lệch với `repeats.py`. Các số E1+ trùng `work/WS7-duy/aplus_vs_noise.md` Bảng 1. Các số E2 trùng `work/WS2-hien/e2_results.md` mục 2–4.

## Chạy lại

```sh
cd work/WS1-hoang/m2
python3 -B make_data.py                       # khoảng 35 giây (bootstrap của repeats.py)
tectonic mo_dau.tex && tectonic ket_luan.tex  # hoặc latexmk -xelatex
bash ghep.sh                                  # ghép cả nhóm -> build/M2.pdf
```

Máy chính chưa có LaTeX. Tectonic cài ngoài repo, ở `~/r2t-work/tectonic/` (`ghep.sh` tự tìm ở đó).

## Phần dùng AI

AI máy chính (Claude Code, Claude Opus 5.5) đã làm:
- viết `make_data.py`, `ghep.sh` và khung `mau/`;
- soạn nội dung slide, lời nói và `nguon_so.md`.

Hoàng duyệt nội dung và câu chữ trước khi dùng. Phần câu chữ cần Hoàng xem kỹ nhất: tiêu đề trang tên (tạm), câu đọc kết quả ở slide E1 và slide kết luận.
