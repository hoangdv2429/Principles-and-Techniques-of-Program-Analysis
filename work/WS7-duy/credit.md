# BG-15 · Bảng đóng góp CRediT và khai báo AI của nhóm M3 (bản gom)

Người gom: Lê Hoàng Duy · Gom 15/12/2026; cập nhật đủ 7/7 thành viên ngày 17/12/2026 · Trạng thái: **đủ 7/7 thành viên (sau #120, #124), chờ cả nhóm xác nhận cuối trước khi nộp** (`BAN_GIAO.md` BG-15).

Bản này chỉ gom, không viết thay. Vai trò của từng người lấy nguyên từ file người đó tự ghi; Duy chỉ xếp vào ma trận và ghi chỗ lệch cần chính chủ sửa. Chi tiết, bằng chứng và phần AI làm nằm ở file của từng người.

## 1. Nguồn

| Người | File tự ghi | Trạng thái file | Còn phải làm |
|---|---|---|---|
| Đỗ Việt Hoàng | `work/WS1-hoang/credit_hoang.md` | Hoàng xác nhận 16/12 (#120 đã gộp) | Đã gom đủ 13 vai trò và khai báo phần máy chính |
| Lê Hoàng Duy | mục 3 của file này | Duy cập nhật 17/12 | Đã điền BG-12, BG-13, BG-14, BG-19 |
| Nguyễn Thị Thu Hiền | `work/WS2-hien/bg15_credit.md` | Hiền duyệt 12/12 | Đầu file còn ghi "hạn 24/12" (hạn cũ); không chặn |
| Đinh Thuỳ Anh | `work/WS3-thuyanh/bg15_credit.md` | cập nhật 15/12 (#103) | Đã sửa dòng Data curation (24 ca từng ca, 391 ca theo nhóm) |
| Đoàn Chính Hào | `work/WS4-hao/credit_hao.md` | cập nhật 14/12 | Không có chỗ lệch |
| Ngô Văn Tấn Lưu | `work/WS5-luu/credit_luu.md` | cập nhật 14/12 (#92) | 4 dòng "[cập nhật khi xong]" (ghép LaTeX/PDF, BG-10 `tong_hop.md` đã xong #126/#127; còn BG-13, BG-14) |
| Trần Tuấn Việt | `work/WS6-viet/bg15_credit.md` | cập nhật 16/12 (#124 đã gộp) | Đã bổ sung CLI v0.3, replay ngoại tuyến, diff 21 candidate, kiểm FPR hậu nghiệm |

## 2. Ma trận CRediT

x = người đó tự ghi vai trò này. "không" = người đó ghi rõ không nhận. Ô trống = không ghi. Đã gom đủ 7/7 thành viên (Hoàng nhận cả 13 vai trò, Visualization chỉ gồm slide M2).

| Vai trò | Hoàng | Duy | Hiền | Thuỳ Anh | Hào | Lưu | Việt |
|---|---|---|---|---|---|---|---|
| Conceptualization | x | | x | | | | |
| Methodology | x | | x | x | x | | x |
| Software | x | x | | | x | x | x |
| Validation | x | x | x | x | x | x | x |
| Formal analysis | x | x | x | | không (nhãn `dac_ta_dung_prd`, mã hoá biên bản) | x (BG-10) | x |
| Investigation | x | | x | | x | x | x |
| Resources | x | | | | | x | |
| Data curation | x | x | x | x | x | x | x |
| Writing – original draft | x | x | x | x | x | x | x |
| Writing – review & editing | x | x | x | x | | x | x |
| Visualization | x (slide M2) | | x | | x | x | |
| Supervision | x | | | | | | |
| Project administration | x | x (điều phối từ 08/12) | không | | x (BG-10) | | |

Kiểm theo quy tắc BG-15 ("người chỉ duyệt nhãn không đứng tên ở vai trò phân tích"):

- Hào ghi "không" cho Formal analysis ở hai chỗ chỉ duyệt nhãn: đúng quy tắc.
- Thuỳ Anh không ghi Formal analysis; nhãn UT ghi ở Data curation: đúng quy tắc.
- Hiền ghi Formal analysis cho tỷ lệ theo khâu 72/73 và KTC (tính bằng script), không phải cho việc duyệt nhãn: giữ. Nhãn `fail_causes` do AI đề xuất, Hiền duyệt 73/73, đã ghi ở phần AI của Hiền.
- Lưu giữ vai trò Formal analysis cho tổng hợp phiếu BG-10 vì phiếu P1 đã về ngày 16/12/2026 (`work/WS1-hoang/bg10/phieu_p1.md`, #113).

## 3. Phần của Duy

| Vai trò | Việc cụ thể | Phần AI làm |
|---|---|---|
| Software | `ops.py`, `stability.py`, `aplus_vs_noise.py`, `e2_pack.py`, `bg18_quota.py`, `check_experiments.py`, `dong_gop_so.py`, `bg09/kiem_chung.py`, `bao_cao/rq3_so.py` | AI (Claude Code) viết mã; Duy chạy lại, kiểm `--check` |
| Validation | Kiểm chứng độc lập độ ổn định 2 lượt E1 (tính trước, đối chiếu `E1rep` sau); BG-18 chốt 6/45 từ 3 nguồn; BG-09 tự tính số chính từ receipt gốc trước khi mở `ket_qua.md`, ghi biên bản đối chiếu (#82); chạy lại script của người khác (`fail_causes.py`, `tinh.py`, `e1_dat_chua_kc.py`, `cong4.py`); kiểm nhánh trước khi gộp | AI viết script và soạn biên bản; Duy xem số và chỗ lệch |
| Formal analysis | Bảng vận hành (token, thời gian, hạn mức); A+ so với mức dao động (*sau khi xem số*); P(KC \| pass) và AUC cho RQ3 | AI chọn định nghĩa ban đầu, viết script, soạn nháp; Duy duyệt |
| Data curation | `EXPERIMENTS.md` (BG-02); gói gán nhãn E2 mù lượt (seed và hash công bố trước, dựng lại khớp sau khi nhãn chốt) | AI dựng bảng từ README, `git log`, log chạy; Duy đọc lại cột loại bằng chứng |
| Writing – original draft | Đóng góp C1–C4 và ma trận đo (`dong_gop.md`, BG-04); chương 3 mục 3.1, 3.3; chương 4; chương 5.3; chương 7; lời nói slide M2 (`m2/script.md`); slide và lời nói bảo vệ BG-19 (`bao_ve/`, #100); phụ lục CRediT và khai báo AI (`bao_cao/phu_luc_credit_ai.md`); 5 mục tiếng Anh BG-13 (`arxiv/`, #109, cắt gọn #116) | AI soạn nháp; Duy duyệt từng chương, slide và bản tiếng Anh |
| Writing – review & editing | Sửa chương 4, 5.3, 7 và `dong_gop.md` theo rà soát 14/12 (#99), đánh giá lần 2 (#109) và rà soát #116; BG-12 rà cách viết số liệu vòng 1 (`bg12/ra_soat_vong1.md`) và vòng cuối (`bg12/ra_soat_vong_cuoi.md`) | AI sửa theo danh sách rà soát và hỗ trợ kiểm chéo; Duy duyệt |
| Project administration | Điều phối từ 08/12: kiểm và gộp PR, cập nhật `BAN_GIAO.md`, `EXPERIMENTS.md`, `DECISIONS.md`; gửi yêu cầu chấm cho máy chính (BG-09); gom CRediT đủ 7/7 người (BG-15); BG-14 `make_tables.sh` (đạt 26/26 trên `main` 16/12) và phối hợp Lưu/Hoàng làm sạch repo công bố | AI kiểm nhánh, soạn dòng trạng thái và tin nhắn; Duy quyết và gửi |

Không nhận: Conceptualization (C1–C4 do Hoàng chốt 07/12); Methodology của BG-08 (Việt thiết kế, Hoàng duyệt; Duy chỉ kiểm bản sửa và điều phối máy chính).

**Việc trễ, không làm hoặc người khác làm:**

- 11/12: dòng `DECISIONS.md` chuyển hình AS-IS từ Hào sang Lưu do Hoàng ghi thay phần ghi chép của Duy.
- Biên bản họp 11/12 (`hop/2026-12-11.md`) vẫn là nháp chuẩn bị, chưa điền phần lời người báo.
- BG-04 xong 13/12, sau hạn ban đầu 11/12.
- Rà soát 14/12 tìm ra chỗ nói quá ở chương 7, phần thống kê chương 4 chưa khớp script, và 6 chỗ số chưa tính lại; sửa 15/12 (#99).
- BG-09: Duy không kiểm độc lập chi phí và cảnh báo trước sửa (ghi ở `bg09/doi_chieu.md`).

**Khai báo AI (một đoạn, dùng cho báo cáo):** Duy dùng Claude Code (Anthropic) để viết các script tính số vận hành, độ ổn định, A+ so với mức dao động, RQ3, kiểm chứng BG-09 và kiểm `EXPERIMENTS.md`; đóng gói gán nhãn E2 mù lượt; soạn nháp `dong_gop.md`, các chương 3.1, 3.3, 4, 5.3, 7; kiểm nhánh trước khi gộp và soạn dòng trạng thái. Duy chạy lại mọi script, đối chiếu số với nguồn, duyệt từng chương và chịu trách nhiệm cho kết quả cuối. Mọi số do script trong `work/WS7-duy/` sinh ra và chạy lại được.

## 4. Khai báo AI chung (nháp cho báo cáo)

Mỗi thành viên dùng trợ lý AI (Claude Code của Anthropic; Việt dùng thêm Codex và ChatGPT) để viết script, đọc log, đề xuất nhãn ban đầu và soạn nháp văn bản. Mọi nhãn do AI đề xuất đều có người duyệt; phần mã hoá lại để đo đồng thuận do người làm tay, không dùng AI. Model trong thí nghiệm (sinh đặc tả UT, test và phiên sửa) là đối tượng nghiên cứu, chạy theo giao thức, không phải trợ lý viết. Người đứng tên mỗi phần chạy lại script, kiểm số và chịu trách nhiệm cho kết quả. Đoạn khai báo riêng của từng người nằm ở file của người đó và ở mục 3.

Phần máy chính (theo `work/WS1-hoang/credit_hoang.md`, #120): máy chính (Claude Code trên WSL của Hoàng) đóng gói lô, chấm mutation cho mọi thí nghiệm và BG-09, và chạy phiên Codex rà soát 14/12 theo ngoại lệ quy tắc 4.

## 5. Việc tiếp theo

1. Lưu điền nốt 2 dòng cuối (BG-13, BG-14) khi xong; các vai trò trong ma trận đã đủ 7/7 thành viên.
2. Cả nhóm xác nhận ma trận ở buổi tập bảo vệ tối 18/12; Duy ghi ngày xác nhận vào đầu file.

## Phần dùng AI

Claude Code (Claude Opus 5.5) đọc 5 file CRediT của thành viên, `BAN_GIAO.md`, `DECISIONS.md` và README của Duy, dựng ma trận và soạn nháp mục 3. Duy duyệt trước khi gửi nhóm.
