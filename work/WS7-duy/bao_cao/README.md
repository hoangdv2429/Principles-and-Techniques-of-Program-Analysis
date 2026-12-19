# Chương báo cáo của Duy (BG-11)

- **Người viết:** Lê Hoàng Duy. **Ngày:** 14/12/2026.
- **File:**
  - `ch4.md`: chương 4, thiết kế thực nghiệm chung và ma trận đo hai tầng.
  - `ch7.md`: chương 7, thảo luận và threats to validity.
  - `ch3_1_3_3.md`: chương 3, mục 3.1 (bốn RQ) và 3.3 (đóng góp C1–C4); mục 3.2 do Hiền viết.
  - `ch5_3.md`: chương 5.3, kết quả RQ3.
  - `rq3_so.py`, `rq3_so.md`: P(KC | pass) và AUC cho 5.3.
- **Trạng thái:** cả bốn file (`ch3_1_3_3.md`, `ch4.md`, `ch5_3.md`, `ch7.md`) Duy đã duyệt 14/12; sửa theo rà soát 14/12 (15/12, #99); bổ sung threat 7.4.2–7.4.3 theo đánh giá lần 2 của giảng viên và đầu đề 5 bảng cho `ghep.py` (15/12); ngày 17/12 đã bỏ mã nội bộ (`BG-xx`, `y1-mo-rong`, `B-norun`, `Aplus2*`) và tên tệp/script khỏi phần thân (kể cả `phu_luc_credit_ai.md`), sửa câu chữ C4, và tách toàn bộ nguồn sang `phu_luc_nguon_ws7.md` theo thống nhất trên #54.
- **Phụ lục:**
  - `phu_luc_credit_ai.md`: bảng đóng góp CRediT và khai báo AI để ghép vào báo cáo (Phụ lục A).
  - `phu_luc_nguon_ws7.md`: bảng nguồn dữ liệu, commit giao thức và script tái lập tách ra từ các chương của Duy (17/12), để Lưu ghép vào phụ lục nguồn chung.
- **Đầu vào:** `PLAN.md`, `EXPERIMENTS.md`, `BAN_GIAO.md`, `DECISIONS.md`, `work/WS7-duy/dong_gop.md`, `stability.md`, `aplus_vs_noise.md`, `bg09/`, `work/WS6-viet/xac_nhan/ket_qua.md`, README các thí nghiệm.
- **Số liệu và cách chạy lại (quy tắc 10):**
  - `python3 -I work/WS7-duy/bao_cao/rq3_so.py > work/WS7-duy/bao_cao/rq3_so.md` (số chương 5.3).
  - Số lấy từ `dong_gop_so.py --check`, `stability.py --check`, `aplus_vs_noise.py --check` và `bg09/kiem_chung.py`, chạy từ gốc repo.
  - Số lấy từ file của người khác: chạy lại script của người đó bằng script của Duy (`rq3_so.py`, `dong_gop_so.py`), hoặc chỉ trỏ sang chương hay file chứa số, không chép (quy tắc 10; sửa 15/12 theo rà soát 14/12).
- **AI:** Claude Code (Opus 5.5) soạn nháp các chương và viết `rq3_so.py`. Duy duyệt và chịu trách nhiệm bản cuối.
