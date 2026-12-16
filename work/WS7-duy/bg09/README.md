# BG-09 · Kiểm chứng độc lập số chính (Duy)

- **Người làm:** Lê Hoàng Duy. **Ngày:** 14/12/2026 (hạn script theo #52, #54).
- **Việc:** tự tính lại số chính của lượt xác nhận BG-09 từ dữ liệu gốc, theo quy tắc 6 của `AGENTS.md`. Script viết trước khi mở `work/WS6-viet/xac_nhan/ket_qua.md` của Việt và không dùng `pipeline.py analyze`. Đối chiếu với kết quả của Việt làm sau, tối 17/12, ghi vào `ket_qua.md` (biên bản đối chiếu).

## Đầu vào

- Giao thức: `work/WS6-viet/xac_nhan/giao_thuc.md` mục 5–6 (BG-08, đã gộp).
- Khung: `heldout.ids` (40 ID), `effective_pools.jsonl` (G_i), `mutant_sample.json` (S_i, 10 mutant/ID), cùng thư mục.
- Kết quả chấm full pool của máy chính: `work/WS1-hoang/bg09-may-chinh/runs/BG09-<project>-<lô>-<nhánh>-final-<ngày>/`, gồm `instances.jsonl` (pass trên code đúng), `mutation.jsonl` (outcome từng mutant), `receipt_full.json` (hash đầu vào, rc).
- Loại trừ: `v2algodclient_responses.feature:55` và `:95`, không sinh cả hai nhánh theo quyết định Hoàng (PR #38 comment 7582074200). Còn 38 cặp vận hành.

## Phép tính

- KC_ngoài = pass trên code đúng và diệt mọi mutant trong G_i \ S_i. `failed` là diệt, `passed` là sống. Outcome khác hoặc thiếu là chưa xác định: script báo và không tính cặp đó, không đổi thành 0. Test không pass thì KC_ngoài = 0.
- Chỉ số chính: hiệu tỷ lệ KC_ngoài, gates − control.
- Kiểm định: hoán dấu tổng chênh theo cụm file feature, hai phía. Tính chính xác khi có tối đa 20 cụm khác 0; nếu nhiều hơn thì 100.000 lần, seed 20261207, p = (hits+1)/100001.
- KTC 95%: bootstrap cụm feature trong từng project, 10.000 lần, seed 20261207, thứ hạng 250 và 9750. Dùng `random.Random` của Python, nên CI có thể lệch chút ít so với script của Việt nếu Việt dùng bộ sinh số khác. Phép hoán dấu chính xác thì phải khớp hoàn toàn.
- Phụ, chỉ mô tả: Pass, KC trên toàn bộ G_i, recall ngoài mẫu trung bình trong số test pass (có ghi mẫu số), số theo project, độ nhạy 40 cặp (hai ID loại tính 0 ở cả hai nhánh).
- Kiểm dữ liệu: |S_i| = 10, S_i ⊆ G_i, |G_i \ S_i| ≥ 5; hash pool và mẫu khớp `receipt_full.json`; rc = 0; không có ID ở hai lô; ID loại không có kết quả. Có vấn đề hoặc thiếu cặp thì in "CHƯA ĐỦ", không in kết luận, và thoát mã 2.

## Chạy lại

```sh
python3 work/WS7-duy/bg09/kiem_chung.py --out work/WS7-duy/bg09/kiem_chung.json
```

Chỉ cần Python 3, chạy dưới 1 giây. `--runs DIR` để chỉ sang thư mục run khác.

## Trạng thái 14/12

- Trên `main` (`f01a396`) có 33/38 cặp. Thiếu lô `algorand-sdk-b02` (5 ID) vì PR #77 và #79 chưa gộp. Script in "CHƯA ĐỦ" và không kết luận.
- Đã chạy thử trên dữ liệu PR #79 (worktree tạm), đủ 38/38 cặp, không có vấn đề dữ liệu.
- 14/12, sau khi gộp #77 và #79 (`main` `c7c59c0`): script chạy đủ 38/38 cặp, không có vấn đề dữ liệu, thoát mã 0. Đối chiếu với `ket_qua.md` tối 17/12.
- **Số chốt 14/12** trên `main` `c81432e`, trước khi có `ket_qua.md` (chưa có trên `main` hay `ws6-viet` lúc chốt): `kiem_chung.txt` (bản in) và `kiem_chung.json` (từng instance). Commit này là mốc "tính trước".

## AI

Claude Code (Opus 5.5) viết script và README theo giao thức, trên máy Duy. Duy đọc lại phép tính so với giao thức mục 5–6 và chịu trách nhiệm về kết quả. AI không mở `ket_qua.md` hay `pipeline.py analyze`.
