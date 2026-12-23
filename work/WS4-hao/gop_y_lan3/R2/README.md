# Góp ý lần 3, nhóm R2: điểm nên nói rõ hơn trong báo cáo

- **Người làm:** Đoàn Chính Hào (làm thay cả nhóm theo góp ý lần 3 của thầy), 23/12/2026. AI (Claude Code) viết script và soạn câu sửa; Hào duyệt trước khi commit.
- **Đầu vào:** góp ý lần 3 của thầy, mục 4; dữ liệu lượt xác nhận `work/WS6-viet/xac_nhan/` (`heldout.ids`, `effective_pools.jsonl`, `mutant_sample.json`) và biên nhận chấm `work/WS1-hoang/bg09-may-chinh/runs/BG09-*-final-*/` (`instances.jsonl`, `mutation.jsonl`).

## `p_min.py`

Tự tính KC_ngoài từng cặp từ pool, mẫu và biên nhận chấm (không gọi `analyze_final.py`), gom theo cụm feature, đếm cụm có tổng chênh khác 0, rồi in p của phép hoán dấu chính xác hai phía và p nhỏ nhất có thể với số cụm đó.

```sh
python3 -I -B work/WS4-hao/gop_y_lan3/R2/p_min.py
```

Kết quả (23/12/2026): 38 cặp, control 15/38, gates 24/38; 13 cụm, 7 cụm khác 0, cả 7 cùng chiều; p nhỏ nhất với 7 cụm = 2/2^7 = 2/128 = 0,015625; p tính được = 2/128, bằng p nhỏ nhất. Khớp `analyze_final.py` của Việt (`clusters` 13, `active_clusters` 7, `p` 0,015625) và `ket_qua.md` mục 2.

## Ai hoàn tất phần chuyển người ngày 20/12

Lấy từ lịch sử commit, không có số mới:

```sh
git log --since=2026-12-20 --no-merges --format='%h %an %ad %s' -- Report work/WS5-luu/bao_cao/latex Research REVIEW_RESPONSE.md work/WS2-hien
```

Kết quả ghi ở `CONTRIBUTIONS.md` mục 3 và Phụ lục A (`work/WS7-duy/bao_cao/phu_luc_credit_ai.md`).

## Phần dùng AI

AI viết `p_min.py`, chạy lệnh `git log` và `gh api` (đọc PR đã gộp) để tìm bằng chứng, soạn câu sửa trong các chương. Hào cần đọc lại từng câu sửa và chạy lại script.
