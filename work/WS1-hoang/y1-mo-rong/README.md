# Ý kiến 1 mở rộng · E2p so với E2o trên 173 instance

Người làm: Đỗ Việt Hoàng · Ngày: 28/11/2026 · Trạng thái (30/11): pilot và `chinh` đã sinh xong; `m2` chia máy (algorand-sdk trên máy Việt, `HUONG_DAN_m2.md`). AI máy chính thiết kế và soạn theo yêu cầu của Hoàng; Hoàng duyệt thiết kế và ngoại lệ quy tắc 4 ngày 28/11/2026.

Làm lại ý kiến 1 (`../y-kien-1-2/`) cho đủ cỡ mẫu: bỏ điều kiện "B đã bắt được lỗi" gây trần, sinh cả hai nhánh trên cùng máy, xen nhau. Chi tiết: `giao_thuc.md`.

## File

| File | Nội dung | Ai làm |
|---|---|---|
| `giao_thuc.md` | Giao thức, quy tắc quyết định sau pilot, cách đọc | AI soạn, Hoàng duyệt |
| `chon_mau.py`, `chon_mau.log` | Chọn 173 instance, 2 mutant mỗi instance, pilot 20 (seed 20261128) | AI |
| `sample.tsv`, `mutants_1.json`, `mutants_2.json`, `pilot.ids`, `tasks/` | Mẫu đã chọn, task B gốc của E1 | AI (`chon_mau.py`) |
| `lap_lo.py`, `lo/` | Chia lô, thứ tự hai nhánh trong lô | AI |
| `drive_ym.py`, `gen_ym.py`, `kiem_prompt.py` | Driver: `gen.py` nguyên vẹn, hai nhánh E2o/E2p; kiểm prompt trùng y-kien-1-2 | AI |
| `chay.sh`, `cham.sh` | Sinh test, chấm (tham số thứ hai tuỳ chọn: chỉ một project) | AI |
| `thanh_vien_m2.sh`, `HUONG_DAN_m2.md` | Sinh `m2` algorand-sdk trên máy thành viên, gom kết quả vào `work/WS6-viet/y1mr-m2/` | AI |
| `tinh.py` | Quyết định sau pilot và phân tích chính (viết trước khi có số) | AI |

## Chạy lại

```sh
cd work/WS1-hoang/y1-mo-rong
source ~/work/env.sh; python3 -B chon_mau.py   # mẫu (máy chính, cần req2test)
python3 -B lap_lo.py                             # lô
bash chay.sh thu; bash cham.sh thu               # pilot (máy chính, gọi Codex)
python3 -B tinh.py thu                           # quyết định theo giao_thuc.md mục 4
bash chay.sh chinh; bash cham.sh chinh           # đợt chính
python3 -B tinh.py                               # số chính -> ket_qua.txt
```
