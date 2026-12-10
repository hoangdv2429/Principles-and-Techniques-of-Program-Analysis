# Gửi Duy · BG-09 python-docx-b01, sandbox cổng 2

Người gửi: Trần Tuấn Việt · 10/12/2026 · nhánh ws6-viet.
AI hỗ trợ đóng gói request từ artefact gốc. Chưa có kết quả chấm mới.

Nhờ Duy kiểm và merge PR WS6 bằng merge commit, rồi chuyển máy chính chạy lô
năm instance theo `python-docx-b01-g2.json`. Không cần duyệt thêm hạn mức; quyền
chạy BG-09 theo comment Hoàng trên PR #29 và hai merge #29/#33 đã được ghi trong approval.

- Run-id: `BG09-python-docx-b01-gates-initial-g2-20261210`.
- Predictions (định dạng evaluate, `files[].content`):
  `work/WS6-viet/xac_nhan/bg09/predictions/initial/python-docx-b01/gates/resolved.predictions.jsonl`.
- SHA256 predictions: `b04e3c294480fa713e76ea475ced39b8b42fc45da91068b171feb74f89077be7`.
- IDs: `work/WS6-viet/xac_nhan/bg09/inputs/python-docx-b01.ids`.
- Hash IDs, pool, sample khóa, pool_sources và static report ở JSON request.

Máy chính nạp env hiện có như README PR #33, rồi chạy:

```sh
.venv/bin/req2test evaluate \
  --predictions work/WS6-viet/xac_nhan/bg09/predictions/initial/python-docx-b01/gates/resolved.predictions.jsonl \
  --project python-docx \
  --instances work/WS6-viet/xac_nhan/bg09/inputs/python-docx-b01.ids \
  --run-id BG09-python-docx-b01-gates-initial-g2-20261210 \
  --metrics exec
```

Giới hạn sandbox theo giao thức: 10 phút/lượt; trả command, hash, rc, thời gian,
outcome từng instance và log compile/binding/runtime, phân biệt lỗi hạ tầng.
Lần này chỉ sandbox G2. Chưa chấm full mutation hoặc tự chuyển cổng 4; Việt cần
receipt G2 để quyết định phiên sửa duy nhất, sau đó mới gửi candidate đã pass
và đúng S_i cho cổng 4.

Lô này gates trước: hoàn tất nhánh gates rồi mới sinh control. Một lỗi capacity
ở lần sinh đầu đã xử lý bằng đúng một retry hạ tầng, giữ bốn prediction hợp lệ;
raw log và provenance của cả hai lượt nằm cùng gói. Chưa có số Pass/KC mới và
chưa có phân tích của Việt để ảnh hưởng phép tính độc lập của Duy.
