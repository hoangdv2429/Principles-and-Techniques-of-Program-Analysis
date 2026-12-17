# BG-12 · Biên bản rà soát cách viết số liệu (Vòng cuối — 17/12/2026)

Người rà soát: Lê Hoàng Duy (WS7) · Ngày: 17/12/2026 (hạn chốt: 12:00 18/12/2026) · Mốc dữ liệu: `main` (`9a4861c`, sau đợt gộp 11 PR + `#129`) cộng bản sửa `ch5_3.md` và `phu_luc_credit_ai.md` của WS7.

## 1. Phạm vi rà soát

Rà toàn văn **Chương 1 – Chương 8 và Phụ lục A** (18 tệp nguồn Markdown), gồm các phần mới so với vòng 1:
- **Mục 6.2 (`work/WS6-viet/bao_cao/ch6_bg09.md`):** cập nhật lý do phạm vi G2/G4, FPR trước sửa 0/19 (*hậu nghiệm*), diff 21 candidate (*hậu nghiệm*), kết quả P1 chạy lại CLI ngoại tuyến (*kiểm tích hợp ngoại tuyến, mô tả*), dẫn `#102` `bg09-best2` (*sau khi xem số*).
- **Mục 6.4 (`work/WS4-hao/bao_cao/ch6_bg10.md`) & mục 1.6 (`ch1.md`):** bản A từ phiếu P1 đã về 16/12 (`L1–L4 = 5, 5, 4, 5`, M1–M3).
- **Chương 8 (`work/WS1-hoang/bao_cao/ch8.md`):** toàn bộ mục 8.1–8.5 (gồm mục 8.5 về chuyển giao bộ phận và biên bản ghi nhận).
- **Phụ lục A (`work/WS7-duy/bao_cao/phu_luc_credit_ai.md`):** đủ 7/7 thành viên sau `#120` (Hoàng) và `#124` (Việt).

## 2. Kết quả theo 12 mục checklist (`BAN_GIAO.md` mục 6)

| # | Mục checklist | Trạng thái 17/12 | Kiểm chứng chi tiết |
|---|---|---|---|
| 1 | RQ2: không viết "KC tăng có ý nghĩa"; gộp +4,7 điểm là phụ, từng lượt chưa đạt p < 0,05 | **Đạt** | Khớp xuyên suốt `ch3_1_3_3.md`, `ch3.md`, `ch5_2.md`, `ch7.md`, `ch8.md` (8.1, 8.3). |
| 2 | RQ1: một con số 72/73 kèm phạm vi và người duyệt (BG-05); không còn 58/59 | **Đạt** | 0 xuất hiện `58/59` trên toàn bộ 18 tệp; `ch5_1.md`, `ch6_devbench.md`, `ch8.md` đều ghi đúng 72/73 kèm phạm vi E1 2 lượt + A+ và người duyệt/rà soát. |
| 3 | Cổng 1, cổng 2 (R2b), `context.table`: *trần lợi ích sau khi xem số*; cổng 1 ước lượng lạc quan | **Đạt** | Đầy đủ ở `ch3.md`, `ch6.md` (6.1.6), `ch7.md`, `ch8.md` (8.1). |
| 4 | +10,9 điểm M1 (`y1-mo-rong`) kèm báo động giả 25/320 vs 20/320 và nhãn chép lỗi 1 người duyệt | **Đạt** | Đầy đủ ở `ch3_1_3_3.md`, `ch5_2.md`, `ch8.md` (8.1, 8.3). |
| 5 | BG-17: giải thích KC 47,8% vs 31,3% bài gốc do chỉ 2 dự án | **Đạt** | `work/WS3-thuyanh/bao_cao/ch5_1.md` (mục 5.1.5, Bảng 5.4, `#117`) đã được ghép vào `ghep.py` (`#127`). |
| 6 | A vs A+: khác máy, tài khoản, ngày chạy; 6/45 instance bị chặn hạn mức A+ lượt 2 (BG-18) | **Đạt** | Đầy đủ ở `ch4.md`, `ch5_1.md`, `ch6.md` (6.1.2, 6.1.8), `ch7.md`, `ch8.md` (8.1). |
| 7 | Đồng thuận mã hoá: κ = 0,63 là "vừa phải", kèm số ca lệch trước/sau thống nhất (BG-16) | **Đạt** | Đầy đủ ở `ch3.md`, `ch6.md` (6.1.4), `ch7.md` (7.4.1). |
| 8 | Mỗi kết quả ghi loại bằng chứng (*theo giao thức*, *mô tả*, *sau khi xem số*) | **Đạt** | Khớp `EXPERIMENTS.md` trên ch1–ch8; `ch6_bg09.md`, `ch6_bg10.md`, `ch8.md` đều tách rạch ròi 3 loại bằng chứng và nhãn *kiểm tích hợp ngoại tuyến, mô tả* cho CLI. |
| 9 | Luôn báo cặp lợi và hại (bắt lỗi kèm báo động giả; Pass kèm KC; cải thiện kèm +63% token) | **Đạt** | Đầy đủ ở ch3, ch5, ch6, ch7, ch8. |
| 10 | Không đổi phép phân tích chính sau khi thấy số; phép mới ghi là phân tích phụ | **Đạt** | 4.5 khớp 5.2; mọi phép bổ sung (`bg09-best2`, đường sửa, diff 21 candidate, FPR trước sửa 0/19) đều ghi rõ *hậu nghiệm / sau khi xem số, mô tả*. |
| 11 | Quy tắc 10: mọi con số có script chạy lại được | **Đạt** | `make_tables.sh` đạt **26/26, 0 file đổi** trên `main` (16/12); `ch8_so.py --check` rc=0 (không số ngoài bảng số); `make_figures.py --check` rc=0; `replay.py` rc=0 (2/38, 15/38). |
| 12 | Quy tắc 9: không tên công ty, công cụ, đường dẫn repo công cụ | **Đạt** | Quét tự động toàn bộ 18 tệp chương báo cáo + Phụ lục A: **0 vi phạm**. |

## 3. Rà chi tiết các phần mới (6.2, 6.4, Chương 8 & 8.5, Đánh số bảng)

- **Mục 6.4 (`ch6_bg10.md` — BG-10):** Đạt đủ 6 yêu cầu diễn giải của Hoàng (`#54` ngày 16/12): nêu cải thiện trước (L1–L4 = 5, 5, 4, 5), đặt lý do L2 (giảm token) ngay cạnh số đo (+63% token), ghi rõ M1 không phải bằng chứng cho cổng 1 và cổng 3, gắn L4 với điều kiện M3 (cần dự án sẵn sàng quy trình AI), ghi khớp M2 với `[B §8 câu 1]`, nêu đủ giới hạn (1 người đánh giá, P1 là người phát triển công cụ, 2 ca N1/N3, N2 rỗng, N4 chưa xác định, benchmark công khai).
- **Mục 6.2 (`ch6_bg09.md` — BG-09 & CLI):** Ghi đúng nhãn *kiểm tích hợp ngoại tuyến, mô tả* cho lượt P1 chạy lại CLI (2/38, 15/38, không thực thi test hay chấm mutant, không ghi nhận xét hay thời gian không có trong log); giải thích phạm vi G2/G4 ghi rõ lý do bổ sung sau giao thức; phân tích diff 21 candidate và FPR trước sửa 0/19 ghi đúng *hậu nghiệm, mô tả*.
- **Chương 8 (`ch8.md`, gồm mục 8.5):** Toàn bộ số liệu khớp `ch8_so.md` (`ch8_so.py --check` rc=0). Mục 8.5 nêu rõ ba đầu ra chuyển cho bộ phận (UTQ-01 trên nhánh công cụ/PR draft, CLI v0.3 + lượt P1 chạy lại ngoại tuyến, đánh giá BG-10) và tách rõ biên bản xác nhận phạm vi khỏi đo hiệu quả triển khai thật.
- **Đánh số bảng toàn báo cáo (khớp `ghep.py`):**
  - Ch1: Bảng 1.1–1.2 · Ch2: Bảng 2.1–2.3 · Ch3: Bảng 3.1–3.2 · Ch4: Bảng 4.1–4.5
  - Ch5: Bảng 5.1–5.3 (5.1.1–5.1.4), Bảng 5.4 (5.1.5 BG-17), Bảng 5.5–5.7 (5.2), Bảng 5.8–5.9 (5.3)
  - Ch6: Bảng 6.1–6.5 (6.1), Bảng 6.6 (6.2), Bảng 6.7–6.9 (6.3), Bảng 6.10 (6.4)
  - Phụ lục A: Bảng A.1 (CRediT đủ 7/7 thành viên, đã bỏ placeholder của Hoàng).

## 4. Các điểm mở duy nhất chờ chốt trước 12:00 18/12

1. **Thuỳ Anh (`work/WS3-thuyanh/bao_cao/ch6.md:98`):** sửa câu `"nhóm đưa vào công cụ BA tạo sinh một luật gợi ý…"` thành `"nhóm viết một luật gợi ý trên nhánh của công cụ BA tạo sinh và gửi PR để bộ phận xem xét"` cho khớp mục 8.5 (và cập nhật số UTQ-01 ngoài mẫu ở 6.1.6 / 8.4 nếu kịp tối 17/12).
2. **Hoàng (`work/WS1-hoang/bao_cao/ch8.md:84`, mục 8.5):** điền hai chỗ `[…]` theo biên bản trưởng bộ phận ký ngày 18/12, hoặc thay bằng câu dự phòng đã ghi trong chú thích khi ghép nếu chưa ký kịp lúc dựng PDF cuối.
3. **Lưu (`work/WS5-luu/bao_cao/latex/ghep.py`):** dựng lại PDF sau khi PR WS7 (sửa Bảng 5.8–5.9 và Phụ lục A đủ 7/7) gộp, và dựng bản cuối sau khi hai mục trên chốt ngày 18/12.

Kết luận vòng cuối (tính tới 17/12): **chương 1–8 (trừ hai chỗ chờ chốt ngày 18/12 nêu trên) và Phụ lục A đã đạt toàn bộ 12 mục checklist BG-12, sẵn sàng để Lưu dựng bản PDF gần cuối.**
