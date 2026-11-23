# WS7 · Số liệu vận hành và độ ổn định (Lê Hoàng Duy)

| Sản phẩm | Ngày | Đầu vào | Chạy lại | Trạng thái |
|---|---|---|---|---|
| `ops.py`, `ops.md`, `ops_table.csv`, `ops_masterba.csv`: bảng vận hành v1 (việc 1) | 21/11/2026 | `results/{E1,E1r2,Aplus,Aplus2,Aplus2r2}/` gồm `timings.tsv`, `quota.tsv`, `quota_events.tsv`, `llm_calls.tsv`, `*.gen_status.json`, `logs/batch.log`, `logs/eval.log` | `python work/WS7-duy/ops.py` (kiểm tra: `--check`) | xong v1 |
| `stability.py`, `stability.md`: độ ổn định 2 lượt E1, kiểm chứng độc lập (việc 2) | 21/11/2026 | `results/E1/runs/*/*/th/instances.jsonl`, `results/E1r2/runs/*/*/th/instances.jsonl`; đối chiếu sau với `results/E1rep/RESULTS.md` | `python work/WS7-duy/stability.py` (kiểm tra: `--check`) | xong |
| `aplus_vs_noise.py`, `aplus_vs_noise.md` (việc 3) | – | – | – | chưa làm |
| `m2/` (việc 4) | – | – | – | chưa làm |
| `e2-seed.sha256`, `e2_pack.sha256`, `e2-goi/`: gói gán nhãn E2 mù lượt (việc 5) | 23/11/2026 | `results/E2/`, `results/E2ctrl/` (chỉ ca cần gán nhãn), `results/E2/inputs/{Bbuggy.tasks.jsonl,mutants.json,sample.tsv}`; danh sách ca từ `work/WS2-hien/e2_analysis.py` | sau khi nhãn được chốt: `python work/WS7-duy/e2_pack.py pack ...` với seed đã công bố (lệnh đầy đủ ở đầu `e2_pack.py`) | xong. Nhãn chốt ở `main` `3e1584b`; đã công bố `e2-seed.txt` (một dòng `<seed>:<salt>`), `e2_pack.py`, `e2-key.csv` (giao thức mục 4.1 bước 7) |

Chỉ cần Python 3 (thư viện chuẩn). Không chạy benchmark hay Codex.

## Phần dùng AI

- Việc 1: Claude Code (Claude Opus 5.5) đọc định dạng log, viết `ops.py` và bản nháp `ops.md`. Mục cần chú ý: khử trùng phiên trong `quota.tsv`, quy ước lấy chênh lệch phần trăm hạn mức, cách cắt thời gian chờ.
- AI đã kiểm chéo (người làm cần tự xác nhận trước khi commit): số instance khớp `gen_status.json` (180 mỗi nhánh mỗi lượt E1, 45 ở A+ mẫu vừa); Δ khung tuần khớp với phép trừ tay phần trăm đầu/cuối (xem `ops.md`, mục "Quy ước tính hạn mức").
- Việc 2: Claude Code chốt định nghĩa, viết `stability.py` và chạy ra số trước, rồi mới mở `results/E1rep/RESULTS.md` và `tools/e1/repeats.py` để đối chiếu. Mọi số đều khớp; chỗ khác duy nhất là cách gọi tên "đổi chiều" (xem `stability.md`). Người làm cần tự đọc lại các định nghĩa và kết luận.
- Việc 5: Claude Code viết `e2_pack.py` và chạy thử trên E1-A / E1r2-A (180 instance, diff mutant giả) trước khi mở E2: đóng gói hai lần ra giống hệt, đã xoá ngày giờ chấm ở các ca algorand, assertion giữ nguyên, quét đạt và bắt được dấu vết cài thử. Hash seed và hash script được push (commit `7c20e03`, PR #8) trước khi mở E2. Seed do script sinh, chỉ in hash, không đưa vào chat AI. AI chạy bước thống kê chưa có nhãn và đóng gói; kết quả thống kê, seed và bảng giải mã ở ngoài repo, không in số theo lượt. Kiểm thêm: danh sách ca trong gói khớp mục "Ca cần gán nhãn" của `e2_analysis.py`; không có dòng log nào chỉ xuất hiện ở một lượt (≥ 3 instance). Gói không có ca nào cần gán nhãn, nên `e2-goi/` chỉ có `e2_labels.csv` với dòng tiêu đề (giao thức mục 4.2 bước 5 đã tính trường hợp này). Đã kiểm đây không phải do đọc thiếu dữ liệu: mỗi lượt có đủ thư mục run và 30 instance, không có ca loại 5.
- Việc 5, bước công bố (23/11, sau khi nhãn chốt ở `3e1584b`): AI kiểm hash của `e2_pack.py` khớp `e2_pack.sha256`, hash của `e2-seed.txt` khớp `e2-seed.sha256`, rồi dựng lại gói từ seed đã công bố: gói và `e2-key.csv` giống hệt bản đã giao và bản giữ ngoài repo. Kiểm lại: `python work/WS7-duy/e2_pack.py hash-file work/WS7-duy/e2_pack.py`, `python work/WS7-duy/e2_pack.py hash-secret work/WS7-duy/e2-seed.txt`.
