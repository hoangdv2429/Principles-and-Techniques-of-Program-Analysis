# BG-12 · Biên bản rà soát cách viết số liệu (Vòng cuối — ĐÃ CHỐT 18/12/2026)

Người rà soát: Lê Hoàng Duy (WS7) · Ngày: 17/12/2026 (bản 1), **chốt cuối 18/12/2026** · Mốc dữ liệu: `main` (`d4ac32d`, sau khi gộp `#137`, `#138`, `#139`, `#144`, `#143`, `#133`, `#140`, `#141`, `#142`) cộng bản dọn câu chữ WS7 trên `ws7-duy` (`#136`).

## 1. Phạm vi rà soát

Rà toàn văn **Chương 1 – Chương 8 và Phụ lục A** (18 tệp nguồn Markdown), gồm toàn bộ các cập nhật chốt ngày 17–18/12:
- **Chương 2 (`work/WS2-hien/bao_cao/ch2.md`):** bổ sung trích dẫn NameRTS (`\cite{wang2026namerts}`, `#143`), khớp 39/39 mục `Reference/references.bib` và `work/WS2-hien/refs.bib`.
- **Mục 6.1.6 (`work/WS3-thuyanh/bao_cao/ch6.md`):** đã sửa câu dòng 98 khớp mục 8.5 (`"nhóm viết một luật gợi ý … trên nhánh của công cụ BA tạo sinh, gọi là UTQ-01, và gửi PR để bộ phận xem xét"`, `#137`) và bổ sung kết quả UTQ-01 ngoài mẫu 50 ca (`#138`: 0/50 `khong_kiem_duoc`, 1/50 báo nhầm `TC-UT-0013`, mô tả).
- **Mục 5.2 & 6.2 (`work/WS6-viet/bao_cao/ch5_2.md`, `ch6_bg09.md`):** đã chuẩn hoá câu chữ, bỏ mã nội bộ, tách nguồn sang `phu_luc_nguon.md` (`#142`); `make_figures.py --check` rc=0.
- **Mục 6.4 (`work/WS4-hao/bao_cao/ch6_bg10.md`) & mục 1.6 (`ch1.md`):** bản A từ phiếu P1 (`L1–L4 = 5, 5, 4, 5`, M1–M3).
- **Chương 8 (`work/WS1-hoang/bao_cao/ch8.md`):** đã bỏ 2 chỗ ngoặc vuông `[…]` ở mục 8.5 bằng câu dự phòng chưa ký (`#139`), sửa nguồn ý chi phí token sang P2 (`#144`), bỏ mã nội bộ (`#139`); `ch8_so.py --check` rc=0.
- **Chương 3.1/3.3, 4, 5.3, 7 và Phụ lục A (`work/WS7-duy/bao_cao/`):** đủ 7/7 thành viên, đã bỏ mã nội bộ, sửa câu C4 và tách nguồn sang `phu_luc_nguon_ws7.md` (`#136`).

## 2. Kết quả theo 12 mục checklist (`BAN_GIAO.md` mục 6)

| # | Mục checklist | Trạng thái 18/12 | Kiểm chứng chi tiết |
|---|---|---|---|
| 1 | RQ2: không viết "KC tăng có ý nghĩa"; gộp +4,7 điểm là phụ, từng lượt chưa đạt p < 0,05 | **Đạt** | Quét tự động toàn văn 18 tệp: **0 câu vi phạm**; khớp xuyên suốt ch3, ch5.2, ch7, ch8. |
| 2 | RQ1: một con số 72/73 kèm phạm vi và người duyệt (BG-05); không còn 58/59 | **Đạt** | Quét tự động: **0 xuất hiện `58/59`**; ch5.1, ch6.3, ch8 ghi đúng 72/73 kèm phạm vi E1 2 lượt + A+ và người duyệt/rà soát. |
| 3 | Cổng 1, cổng 2 (R2b), `context.table`: *trần lợi ích sau khi xem số*; cổng 1 ước lượng lạc quan | **Đạt** | Đầy đủ ở ch3.2, ch6 (6.1.6 kèm 50 ca ngoài mẫu `#138`), ch7, ch8 (8.1). |
| 4 | +10,9 điểm M1 (chỉ dẫn "kịch bản là chuẩn") kèm báo động giả 25/320 vs 20/320 và nhãn chép lỗi 1 người duyệt | **Đạt** | Đầy đủ ở ch3.3, ch5.2, ch7, ch8 (8.1, 8.3). |
| 5 | BG-17: giải thích KC 47,8% vs 31,3% bài gốc do chỉ 2 dự án | **Đạt** | `work/WS3-thuyanh/bao_cao/ch5_1.md` (mục 5.1.5, Bảng 5.4, `#117`) đã ghép vào `ghep.py` (`#127`, `#141`). |
| 6 | A vs A+: khác máy, tài khoản, ngày chạy; 6/45 instance bị chặn hạn mức A+ lượt 2 (BG-18) | **Đạt** | Đầy đủ ở ch4, ch5.1, ch6 (6.1.2, 6.1.8), ch7, ch8 (8.1). |
| 7 | Đồng thuận mã hoá: κ = 0,63 là "vừa phải", kèm số ca lệch trước/sau thống nhất (BG-16) | **Đạt** | Đầy đủ ở ch3.2, ch6 (6.1.4), ch7 (7.4.1). |
| 8 | Mỗi kết quả ghi loại bằng chứng (*theo giao thức*, *mô tả*, *sau khi xem số*) | **Đạt** | Khớp `EXPERIMENTS.md` trên ch1–ch8; mục 6.1.6 (UTQ-01 50 ca), 6.2, 6.4 và 8 đều ghi rõ loại bằng chứng và nhãn *kiểm tích hợp ngoại tuyến, mô tả* cho CLI. |
| 9 | Luôn báo cặp lợi và hại (bắt lỗi kèm báo động giả; Pass kèm KC; cải thiện kèm +63% token) | **Đạt** | Đầy đủ ở ch3, ch5, ch6, ch7, ch8. |
| 10 | Không đổi phép phân tích chính sau khi thấy số; phép mới ghi là phân tích phụ | **Đạt** | 4.5 khớp 5.2; mọi phân tích bổ sung (sinh hai lần, đường sửa, diff 21 candidate, FPR trước sửa 0/19) ghi rõ *hậu nghiệm / sau khi xem số, mô tả*. |
| 11 | Quy tắc 10: mọi con số có script chạy lại được | **Đạt** | `make_tables.sh` đạt **26/26, 0 file đổi**; `ch8_so.py --check` rc=0; `make_figures.py --check` rc=0; `replay.py` rc=0 (2/38, 15/38); `chay_luat.py` UTQ-01 50 ca khớp `ket_qua.md`. |
| 12 | Quy tắc 9: không tên công ty, công cụ, đường dẫn repo công cụ; không placeholder `[…]` | **Đạt** | Quét tự động toàn bộ 18 tệp chương báo cáo + Phụ lục A: **0 vi phạm quy tắc 9**, **0 placeholder còn sót**. |

## 3. Rà chi tiết các phần mới và đánh số bảng

- **Mục 6.1.6 (`ch6.md`):** đã đóng xong điểm mở 17/12 (sửa dòng 98 khớp mục 8.5, bổ sung kết quả UTQ-01 ngoài mẫu 50 ca `#138`).
- **Mục 6.2 (`ch6_bg09.md`) & 5.2 (`ch5_2.md`):** đã dọn mã nội bộ (`#142`); nhãn *kiểm tích hợp ngoại tuyến, mô tả* cho CLI và *hậu nghiệm, mô tả* cho các phân tích phụ giữ nguyên chuẩn.
- **Mục 6.4 (`ch6_bg10.md`):** đạt đủ 6 yêu cầu diễn giải của Hoàng (`#54` ngày 16/12).
- **Chương 8 (`ch8.md`, gồm mục 8.5):** đã bỏ 2 chỗ `[…]` bằng câu dự phòng chưa ký (`#139`), đính chính nguồn ý chi phí token sang P2 (`#144`), và toàn bộ số khớp `ch8_so.md` (`ch8_so.py --check` rc=0).
- **Đánh số bảng toàn báo cáo (34 bảng/hình, liên tục không nhảy số):**
  - Ch1: Bảng 1.1–1.2 · Ch2: Bảng 2.1–2.3 · Ch3: Bảng 3.1–3.2 · Ch4: Bảng 4.1–4.5
  - Ch5: Bảng 5.1–5.3 (5.1.1–5.1.4), Bảng 5.4 (5.1.5 BG-17), Bảng 5.5–5.7 (5.2), Bảng 5.8–5.9 (5.3)
  - Ch6: Bảng 6.1–6.5 (6.1), Bảng 6.6 (6.2), Bảng 6.7–6.9 (6.3), Bảng 6.10 (6.4)
  - Phụ lục A: Bảng A.1 (CRediT đủ 7/7 thành viên).

## 4. Ghi chú biên tập thuần câu chữ trước khi Lưu dựng PDF R3 (không ảnh hưởng 12 mục BG-12)

1. **Dọn mã nội bộ còn lại (theo góp ý 17/12 trên `#54`, hạn 18:00 T7 19/12):** quét tự động ngày 18/12 ghi nhận còn mã nội bộ (`BG-xx`, `y1-mo-rong`, `B-norun`, `Aplus2*`) ở 3 phần chưa dọn:
   - Hiền: `ch2.md` (2), `ch3.md` (19), `ch5_1.md` (2).
   - Thuỳ Anh: `ch5_1.md` (2), `ch6.md` (7).
   - Hào: `ch6_bg10.md` (7).
   *(Hoàng, Lưu, Việt, Duy: 0 mã nội bộ còn sót trong phần thân.)*
2. **Dựng lại PDF bản R3 (Lưu, hạn tối T7 19/12):** sau khi `#136` gộp và 3 phần trên dọn mã nội bộ, Lưu cập nhật anchor dòng 47 `ghep.py` (`sau_bang="trên hai nhánh control và gates"`), ghép trang `tom_tat.tex` (`#139`), ghép phụ lục nguồn (`work/WS6-viet/bao_cao/phu_luc_nguon.md`, `work/WS7-duy/bao_cao/phu_luc_nguon_ws7.md`) và dựng lại `Report/bao_cao_1TT_M3.pdf`.

**Kết luận BG-12 vòng cuối (18/12/2026):** **ĐẠT ĐỦ 12/12 MỤC CHECKLIST** trên toàn bộ Chương 1–8 và Phụ lục A (không còn điểm mở về số liệu, loại bằng chứng, quy tắc 9/10 hay placeholder `[…]`). Đóng BG-12.
