# Làm thay Thuỳ Anh (WS3 Việc 3–6), 02/12/2026

Người làm: Đỗ Việt Hoàng, làm thay Đinh Thuỳ Anh (ngoại lệ `DECISIONS.md` 02/12/2026). AI máy chính viết script và đề xuất; Hoàng duyệt.

**Cập nhật 03/12:** Thuỳ Anh đã làm xong Việc 3–7 (PR #25, gộp 03/12). **Bản chính thức là của Thuỳ Anh** ở `work/WS3-thuyanh/` (`agreement.md`, `ut_vs_aplus.md`, `review_fail_causes.md`). Thư mục này giữ để đối chiếu; số khớp: đồng thuận 51 ca kappa 0,63 (bản 02/12 của thư mục này loại 6 ca chưa duyệt nên ra 0,79, không dùng số đó); Việc 5 cùng kết quả ở 7 instance chỉ có ca không kiểm được; Việc 6 cùng đồng ý 73/73.

| File | Việc WS3 | Đầu vào | Chạy lại (từ gốc repo) | Phần dùng AI | Trạng thái |
|---|---|---|---|---|---|
| `dong_thuan.py`, `dong_thuan.md` | 3–4 | `work/WS3-thuyanh/ut_codes.csv` (dòng đã duyệt), `recode_sample*.csv`, `work/WS2-hien/ut_recode.csv`, `work/WS1-hoang/recode_Aplus2/ut_recode_Aplus2.csv` | `python3 -B work/WS1-hoang/thay-thuyanh/dong_thuan.py` | AI viết script (dùng lại hàm kappa của Thuỳ Anh). Hai bản mã hoá lại do người làm tay | Chạy lại 03/12 với đủ 51 ca: kappa 0,63 |
| `ut_vs_aplus.py`, `ut_vs_aplus.md` | 5 | `ut_codes.csv`, `results/Aplus2/Aplus.tasks.jsonl`, `results/{E1,E1r2,Aplus2,Aplus2r2}/runs` | `python3 -B work/WS1-hoang/thay-thuyanh/ut_vs_aplus.py` | AI viết script và câu đọc | Chờ Hoàng đọc |
| `fail_causes_review.py`, `fail_causes_review.csv` | 6 | `work/WS2-hien/fail_causes.csv`, `exec.jsonl` và `predictions.norm.jsonl` gốc | `python3 -B work/WS1-hoang/thay-thuyanh/fail_causes_review.py` | AI xếp nhóm bằng luật máy (62 ca) và đọc tay (11 ca, ghi trong script), đề xuất `dong_y` | Hoàng duyệt 73/73 (02/12), đồng ý cả 73 nhãn của Hiền |
