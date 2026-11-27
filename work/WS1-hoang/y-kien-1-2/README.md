# Ý kiến 1 và 2 (slide xin ý kiến) · chạy bước đầu, 1 lượt, sơ bộ

Người làm: Đỗ Việt Hoàng · Ngày: 26/11/2026 · Trạng thái: **AI máy chính chạy không người trực theo uỷ quyền của Hoàng (26/11, 00:37), Hoàng duyệt 27/11 nhãn ý kiến 1 và 7 nhãn lý do trượt B-norun; 2 nhãn lỗi nối / lỗi oracle của E2pctrl; mọi nhãn đã duyệt**

## Mục đích

- **Ý kiến 1:** chạy lại E2 với prompt nói rõ "kịch bản là chuẩn, code có thể sai". Đo cả hai phía:
  - E2p: code có lỗi;
  - E2pctrl: code đúng.
- **Ý kiến 2:** ô "thấy code nhưng không chạy được test" (B-norun) trên 45 instance python-docx.

Giao thức viết trước khi sinh test: `giao_thuc.md`. Cấu hình và cách làm mà không sửa `tools/`: `cau_hinh_goc.md`.

## File

| File | Nội dung | Ai làm |
|---|---|---|
| `giao_thuc.md`, `cau_hinh_goc.md` | Giao thức, cấu hình | AI soạn theo kế hoạch của Hoàng |
| `chon_mau.py`, `tasks/` | Task E2 (30), mẫu B-norun (45, seed 20261126) | AI |
| `drive_yk.py`, `gen_yk.py`, `chay.sh` | Sinh test: `gen.py` nguyên vẹn + driver riêng (đổi prompt / chặn behave) | AI |
| `prompt_e2p.diff` | Prompt E2p so với prompt gốc | AI |
| `cham.sh`, `runs/` | Chấm như E1; bản chép kết quả chấm | AI |
| `phan_loai.py` | Luật tách lỗi nối / lỗi oracle (đề xuất; nhãn đã duyệt ở `nhan_bnorun.csv`, `nhan_e2pctrl.csv`; trùng Việc 4 của Hiền) | AI |
| `tinh_y_kien_1.py`, `ket_qua_y1.txt` | Số ý kiến 1 | AI |
| `tinh_y_kien_2.py`, `phien_bnorun.tsv`, `ket_qua_y2.txt` | Số ý kiến 2, kiểm chặn kín | AI |
| `nhan_bnorun.csv` | Lý do 7 lượt B-norun trượt (`phan_loai.py` đề xuất, xuất ra file 27/11) | AI đề xuất, Hoàng duyệt 27/11 |
| `nhan_e2pctrl.csv` | Lỗi nối / lỗi oracle của 2 lượt E2pctrl trượt trên code đúng (`phan_loai.py` đề xuất, xuất ra file 27/11) | AI đề xuất, Hoàng duyệt 27/11 |
| `nhan_e2p.csv` | Nhãn ca E2p bỏ sót lỗi: AI đề xuất, Hoàng duyệt 27/11 | AI đề xuất, Hoàng duyệt |
| `ket_qua.md`, `bao_cao_dem.md` | Kết quả theo khung; nhật ký đêm | AI |

## Chạy lại

```sh
cd work/WS1-hoang/y-kien-1-2
python3 -B chon_mau.py                       # task
bash chay.sh thu | y1 | y2                   # sinh test (chỉ máy chính, gọi Codex)
bash cham.sh E2p; bash cham.sh E2pctrl; bash cham.sh Bnorun   # chấm (máy chính)
RID_SUFFIX=-45 bash cham.sh Bnorun           # chấm lại khi prediction đã đổi (run-id mới, harness không cho dùng lại run-id cũ)
python3 -B tinh_y_kien_2.py phien            # đếm phiên chạy test (máy chính, đọc codex-home)
python3 -B tinh_y_kien_1.py                  # mọi máy, từ runs/
python3 -B tinh_y_kien_2.py                  # mọi máy, từ runs/ và phien_bnorun.tsv
```

Đầu ra thô nằm ngoài repo: `~/r2t-work/{E2p,E2pctrl,Bnorun,yk-thu}/` và `~/.req2test/runs/`.
