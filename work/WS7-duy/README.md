# WS7 · Số liệu vận hành và độ ổn định (Lê Hoàng Duy)

| Sản phẩm | Ngày | Đầu vào | Chạy lại | Trạng thái |
|---|---|---|---|---|
| `ops.py`, `ops.md`, `ops_table.csv`, `ops_masterba.csv`: bảng vận hành v1 (việc 1) | 21/11/2026 | `results/{E1,E1r2,Aplus,Aplus2,Aplus2r2}/` gồm `timings.tsv`, `quota.tsv`, `quota_events.tsv`, `llm_calls.tsv`, `*.gen_status.json`, `logs/batch.log`, `logs/eval.log` | `python work/WS7-duy/ops.py` (kiểm tra: `--check`) | xong v1 |
| `stability.py`, `stability.md`: độ ổn định 2 lượt E1, kiểm chứng độc lập (việc 2) | 21/11/2026 | `results/E1/runs/*/*/th/instances.jsonl`, `results/E1r2/runs/*/*/th/instances.jsonl`; đối chiếu sau với `results/E1rep/RESULTS.md` | `python work/WS7-duy/stability.py` (kiểm tra: `--check`) | xong |
| `aplus_vs_noise.py`, `aplus_vs_noise.md` (việc 3) | – | – | – | chưa làm |
| `m2/` (việc 4) | – | – | – | chưa làm |

Chỉ cần Python 3 (thư viện chuẩn). Không chạy benchmark hay Codex.

## Phần dùng AI

- Việc 1: Claude Code (Claude Opus 5.5) đọc định dạng log, viết `ops.py` và bản nháp `ops.md`. Mục cần chú ý: khử trùng phiên trong `quota.tsv`, quy ước lấy chênh lệch phần trăm hạn mức, cách cắt thời gian chờ.
- AI đã kiểm chéo (người làm cần tự xác nhận trước khi commit): số instance khớp `gen_status.json` (180 mỗi nhánh mỗi lượt E1, 45 ở A+ mẫu vừa); Δ khung tuần khớp với phép trừ tay phần trăm đầu/cuối (xem `ops.md`, mục "Quy ước tính hạn mức").
- Việc 2: Claude Code chốt định nghĩa, viết `stability.py` và chạy ra số trước, rồi mới mở `results/E1rep/RESULTS.md` và `tools/e1/repeats.py` để đối chiếu. Mọi số đều khớp; chỗ khác duy nhất là cách gọi tên "đổi chiều" (xem `stability.md`). Người làm cần tự đọc lại các định nghĩa và kết luận.
