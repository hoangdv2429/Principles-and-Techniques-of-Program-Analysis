# BG-09 · Gửi máy chính qua Duy: python-docx-b01, cổng 4

Trần Tuấn Việt · 10/12/2026 · AI hỗ trợ đối chiếu và đóng gói.

G2 máy chính đã đạt cả năm instance, rc=0, không lỗi hạ tầng; bảy hash đầu vào
khớp request. Receipt nguồn PR #37, commit `6036010d6bd204e451d25ba2cd6eb578d8dd8d59`,
đã sao vào `receipts/main-machine/python-docx-b01-g2/` với manifest nguồn.
Hoàng xác nhận tại PR #35 comment `7578328821`. Không cần sửa G2.

Nhờ Duy chuyển máy chính chấm đúng S_i đã khoá, 10 mutant cho mỗi instance của
lô năm instance. Dùng nguyên candidate ban đầu; không chấm full mutation ở bước này.
JSON request có mọi ID, mutant ID và hash: `requests/python-docx-b01-g4.json`.

```sh
.venv/bin/python -I work/WS1-hoang/bg09-may-chinh/slice_eval.py \
  --predictions work/WS6-viet/xac_nhan/bg09/predictions/initial/python-docx-b01/gates/resolved.predictions.jsonl \
  --project python-docx \
  --instances work/WS6-viet/xac_nhan/bg09/inputs/python-docx-b01.ids \
  --sample work/WS6-viet/xac_nhan/mutant_sample.json \
  --run-id BG09-python-docx-b01-gates-initial-g4-20261210 \
  --receipt work/WS1-hoang/bg09-may-chinh/runs/BG09-python-docx-b01-gates-initial-g4-20261210/receipt_g4.json
```

Trả receipt command/hash/rc/thời gian và outcome từng cặp đúng mẫu. Nếu cảnh báo,
trả vị trí/diff của survivor trong S_i để Việt thực hiện tối đa một sửa G4 rồi
kiểm lại G2 và cùng S_i. Không trả mutant ngoài mẫu cho agent; chưa chấm full pool.

Phê duyệt gối đầu đã có comment `7578243997` và merge `961c77f`; giữ cấu hình cũ
trong bwrap theo quyết định Hoàng. Các lô khác được sinh trong lúc chờ G4, vẫn
giữ dependency/thứ tự bên trong từng lô và một worker trên máy Việt.
