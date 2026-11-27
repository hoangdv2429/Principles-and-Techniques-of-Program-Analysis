# Giao thức: ý kiến 1 mở rộng (prompt "kịch bản là chuẩn" trên code có lỗi)

Viết và commit ngày 28/11/2026, **trước** khi sinh test. Không sửa sau khi thấy số. Phân tích nào làm sau khi xem số thì ghi là "quan sát thăm dò". Hoàng duyệt thiết kế và ngoại lệ quy tắc 4 ngày 28/11/2026 (`DECISIONS.md`).

## 1. Câu hỏi và lý do làm lại

Khi agent thấy code có một lỗi cài sẵn, prompt nói rõ "kịch bản là chuẩn, code có thể sai" (E2p) có làm test bắt được lỗi cài nhiều hơn prompt gốc (E2o) không?

Lần chạy 26/11 (`../y-kien-1-2/`) không trả lời được vì hai lý do:
- **Trần:** E2 chọn mutant mà test B đã diệt ở cả hai lượt, nên prompt gốc bắt sẵn 26/30. Dù cả 4 ca còn lại lật hết, p McNemar cũng chỉ là 0,125.
- **Khác máy:** E2 cũ sinh trên máy khác, E2p trên máy chính.

Lần này: bỏ điều kiện "B đã bắt được", sinh lại **cả hai nhánh** trên cùng máy, cùng đợt, xen nhau theo thời gian.

## 2. Mẫu (`chon_mau.py`, seed 20261128)

- **Instance:** mọi instance của E1 (python-docx, algorand-sdk) có ít nhất một mutant hợp lệ: **173** (python-docx 116 trong 67 file feature, algorand-sdk 57 trong 13 file feature). Không lọc theo kết quả của B.
- **Mutant hợp lệ:** trong pool của benchmark với `gold_outcome = killed`; nằm trọn trong phần code bị che ở view TH; áp được theo byte trên view B thật.
- **Mỗi instance rút sẵn 2 mutant khác nhau** theo thứ tự ngẫu nhiên: `mutants_1.json` (173) dùng cho lượt chính; `mutants_2.json` (147 instance có mutant thứ hai) chỉ dùng nếu mục 4 cho phép.
- **Pilot:** 20 instance (`pilot.ids`; python-docx 13, algorand-sdk 7), rút ngẫu nhiên phân tầng theo project. Pilot là một phần của mẫu chính (cùng cấu hình), không bỏ đi.
- 30 instance của E2 cũ có thể nằm trong mẫu, với mutant rút mới. Kết quả của lần 26/11 không dùng trong phân tích.

## 3. Hai nhánh

| Nhánh | Code agent thấy | Prompt |
|---|---|---|
| E2o | view B + 1 mutant | prompt gốc của task B (như E2 cũ) |
| E2p | view B + 1 mutant | đổi đúng hai câu, như `../y-kien-1-2/prompt_e2p.diff` (`kiem_prompt.py` kiểm từng chữ) |

- Cùng mutant ở hai nhánh của một instance. Không báo cho model biết code có lỗi.
- Cấu hình giữ nguyên như E1 và y-kien-1-2: Codex 0.161.0, gpt-6.1-sol, reasoning high, `tools/overnight/gen.py` nguyên vẹn (`gen_ym.py` chỉ trỏ driver sang `drive_ym.py`), 3 worker.
- Máy chính, tài khoản Plus của Hoàng. Nếu phải dùng thêm máy khác, máy đó chạy **trọn lô** ở cả hai nhánh, và ghi rõ.
- Không có nhánh code đúng với prompt mới (E2pctrl). Prompt gốc trên code đúng đã có ở E1 và E1r2 nhánh B.

## 4. Quyết định sau pilot (viết trước, theo cặp lệch gộp hai chiều)

`python3 -B tinh.py thu` chỉ in **tổng số cặp lệch** của pilot (E2o bắt mà E2p không, cộng ngược lại), không in chiều, nên quyết định không dựa vào nhánh nào đang hơn. Với d = cặp lệch / số cặp pilot:

- 173·d ≥ 30: chỉ chạy đợt `chinh` (mutant_1).
- 173·d < 30 và 320·d ≥ 20: chạy `chinh`, rồi đợt `m2` (mutant thứ hai, 147 instance) nếu kịp mốc cắt.
- 320·d < 20: chạy `chinh`, không chạy `m2`; báo trước kết quả là thiếu cỡ mẫu.

Mốc 30 cặp lệch: với tỷ lệ lệch 3:1 như lần 26/11, McNemar chính xác có độ mạnh khoảng 80% ở α = 0,05.

Pilot còn kiểm: mỗi phiên ra prediction; mutant có trong workspace của agent; chấm chạy trọn; số phiên tốn trên mỗi % khung tuần.

## 5. Vận hành (`lap_lo.py`, `chay.sh`, `cham.sh`)

- **Lô:** mỗi đợt, mỗi project, xáo instance rồi chia lô tối đa 10. Mỗi lô chạy cả hai nhánh, thứ tự rút ngẫu nhiên (`lo/ORDER`), để hai nhánh xen nhau theo thời gian.
- **Số phiên:** pilot 40, `chinh` 306, `m2` 294.
- **Hạn mức:** `--max-resets 0`, không dùng lượt reset. Hết khung thì dừng, chạy lại cùng lệnh để tiếp.
- **Mốc cắt:** sinh test xong trước 23:59 ngày 12/12/2026, chấm xong trước 14/12. Cặp thiếu một nhánh lúc cắt thì bỏ cả cặp và báo số bỏ.
- **Đầu ra thô** ở `~/r2t-work/Y1MR/`. Commit vào thư mục này: `runs/` (prediction, `instances.jsonl`, `exec.jsonl`, `mutation/`) và bảng số. Không ghi vào `results/`.

## 6. Phân tích (`tinh.py`)

- **Đơn vị:** (đợt, instance) với mutant của đợt đó. Chỉ dùng cặp đủ hai nhánh.
- **Số đo chính, M1 bắt được lỗi cài:** test đạt trên code đúng **và** bản ghi của đúng mutant đã cài là `failed` (`work/WS2-hien/e2-protocol.md` mục 3.2).
- **Kiểm định chính (một phép duy nhất):** hiệu tỷ lệ M1 (E2p − E2o), p hai phía bằng hoán dấu theo cụm file feature, α = 0,05. KTC 95% bằng bootstrap cụm file feature (10 000 lần, seed 20261128). Cụm theo feature vì instance cùng file feature, và hai mutant của cùng instance, không độc lập.
- **Độ nhạy:** McNemar chính xác chỉ trên cặp mutant_1.
- **Phụ, chỉ mô tả, không kiểm định:**
  - đạt trên code đúng, KillComplete@1 của từng nhánh;
  - lượt trượt trên code đúng tách lỗi nối / lỗi oracle (luật `../y-kien-1-2/phan_loai.py`; AI đề xuất, Hoàng duyệt);
  - **M2, chép lỗi:** lượt trượt trên code đúng có assert khớp hành vi của mutant và trái kịch bản. AI đề xuất nhãn trên gói **ẩn tên nhánh**, Hoàng duyệt rồi mới giải mã;
  - tách theo project.
- **Cách đọc, viết trước:**
  - p < 0,05 và hiệu > 0: "prompt mới bắt lỗi cài nhiều hơn". Nếu lỗi oracle trên code đúng của E2p cũng nhiều hơn E2o từ 3 ca trở lên, thêm "có đánh đổi".
  - p < 0,05 và hiệu < 0: "prompt mới bắt lỗi cài ít hơn".
  - p ≥ 0,05: "không phát hiện khác biệt", kèm KTC. Không viết "prompt mới không có tác dụng".
  - Mọi kết luận chỉ cho mô hình, phiên bản Codex và hai project này, 1 lượt sinh mỗi đơn vị.

## 7. Giới hạn biết trước

- 1 lượt sinh mỗi đơn vị; dao động giữa các lượt nằm trong sai số (nhánh B của E1: trong 173 instance pass ở lượt 1, 167 instance pass lại ở lượt 2).
- algorand-sdk chỉ có 13 file feature, nên phần này ít cụm.
- Mutant của benchmark không phải lỗi thật; chỉ lấy mutant mà test gốc diệt được (gold killed).
- Model và agent thấy cùng mutant ở hai nhánh; khác biệt chỉ ở prompt.
