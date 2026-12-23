# Góp ý lần 3, nhóm R1: đếm số ca tới phép kiểm trong 72 lượt trượt RQ1

Người làm: Đoàn Chính Hào (làm thay nhóm theo góp ý lần 3) · Ngày: 23/12/2026 · Phần dùng AI: Claude Code viết `dem_72_ca.py` và chạy; Hào duyệt.

**Câu hỏi.** Góp ý cho mục 7.1 đề nghị viết "phần lớn chưa tới bước kiểm; 8 ca đã tới bước kiểm nhưng vẫn hỏng do lỗi nối hoặc gọi trước". Script đếm lại từ dữ liệu gốc.

**Đầu vào (chỉ đọc).** `work/WS2-hien/fail_causes.csv` (73 lượt trượt đã duyệt, lấy 72 dòng `goi_sai_api`); `per_step`, `stdout_tail`, `bench_meta` trong `results/{E1,E1r2,Aplus,Aplus2}/runs/*/<project>/th/exec.jsonl`; Gherkin của kịch bản trong task gốc (`results/E1/inputs/`, `results/Aplus/`, `results/Aplus2/inputs/`). Không đọc `results/E2*`.

**Chạy lại** (từ gốc repo, chỉ cần Python 3):

```sh
python3 -I -B work/WS4-hao/gop_y_lan3/R1/dem_72_ca.py
```

**Kết quả (23/12/2026).** Xét bước trượt đầu tiên của 72 lượt:

| Loại | Số lượt |
|---|---:|
| Trượt ở bước Given/When (chưa tới bước Then) | 23 |
| Tới bước Then nhưng đổ trước phép so (`'NoneType' object has no attribute ...` khi đọc `context.table`) | 31 |
| Phép so đã chạy và trượt ở assertion | 18 |

- 18 lượt loại cuối: 6 `context.table`, 6 gọi `getRequestUrl()` trước `execute()`, 4 gọi setter boolean với `false`, 2 so chuỗi URL thô.
- 6/31 lượt ở loại giữa đã qua một bước Then trước bước trượt.
- Kiểm chéo: vị trí bước khớp Gherkin 72/72; số bước Then khớp `bench_meta.n_oracle_steps` 72/72.

**Khác với góp ý.** Số đã tới phép kiểm là 18, không phải 8. Số 8 cũ ở mục 5.1.4 (6 ca `context.table` và 2 ca so chuỗi URL thô) bỏ sót 10 ca algorand-sdk (6 ca `getRequestUrl()`, 4 ca setter `false`): cả 10 ca đều trượt ở assertion của bước `Then expect the path used to be ...`. Mục 5.1.4 và 7.1 đã sửa theo số của script.

Chỉ đếm, mô tả, không kiểm định.
