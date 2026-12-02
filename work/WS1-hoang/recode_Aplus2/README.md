# Mã hoá lại 41 ca UT Aplus2 (đo đồng thuận với Thuỳ Anh)

Người làm: Hoàng (thay Hiền, `DECISIONS.md` 02/12/2026). Đầu vào: `work/WS3-thuyanh/recode_sample_Aplus2.csv`, `work/WS3-thuyanh/codebook.md`, `results/Aplus2/intake/`, `results/Aplus2/masterba/`.

| File | Ai làm | Trạng thái |
|---|---|---|
| `lam_phieu.py`, `phieu.md` | AI viết script, sinh phiếu không nhãn | Xong |
| `phieu.md` (nhãn ghi tay ở dòng `Nhãn:`) | Hoàng gán tay 41/41 ngày 02/12/2026, không dùng AI, không mở `ut_codes.csv`/`review_*.md`. AI không đọc hay nhận xét nhãn | Xong |
| `chep_nhan.py`, `ut_recode_Aplus2.csv` | AI viết script chép nhãn từ phiếu sang CSV (chỉ kiểm định dạng) | Xong, cho `work/WS3-thuyanh/agreement.py` |

Chạy lại phiếu: `python3 -B work/WS1-hoang/recode_Aplus2/lam_phieu.py` (không ghi đè file CSV đã có).
