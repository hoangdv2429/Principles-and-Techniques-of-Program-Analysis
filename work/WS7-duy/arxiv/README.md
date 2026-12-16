# BG-13 · Phần tiếng Anh bản thảo arXiv (phần của Duy)

- **Người phụ trách:** Lê Hoàng Duy (WS7).
- **Ngày:** 15/12/2026; cắt gọn và sửa theo góp ý `#109`/`#54` ngày 16/12/2026 (hạn PR: tối T5 17/12/2026, theo quyết định Hoàng 15/12 trên `#54`).
- **Độ dài:** đã cắt gọn 5 mục nội dung từ ~4.460 từ xuống ~2.630 từ văn bản (2.749 token `wc -w` tính cả ký hiệu bảng; giữ đủ mọi số liệu, KTC, nguồn và loại bằng chứng; sửa đủ phạm vi `B-norun` ở C1 và Discussion, bổ sung dẫn `#102` `bg09-best2` ở Threats, giữ vai trò *Formal analysis* của Lưu ở BG-10 và ghi rõ 24/391 ca UT ở AI Disclosure).
- **Phạm vi phân công (`#54`, BG-13):**
  - `introduction_rq_contributions.md`: mục Introduction (RQ1–RQ4, đóng góp C1–C4; ghép cùng bối cảnh của Hào/Lưu).
  - `study_design.md`: mục Study Design (benchmark, nhánh, cấu hình, chỉ số, thống kê từng thí nghiệm, mức dao động, ma trận đo hai tầng, tái lập).
  - `rq3.md`: mục Results — RQ3 (`P(KC | pass)`, AUC, mutant sống theo vùng, cổng 4 trên dữ liệu chưa dùng BG-09).
  - `discussion_threats.md`: mục Discussion và Threats to Validity (tổng hợp theo thang kết quả, bài học tự sửa kết luận RQ1, gợi ý cho bộ phận, 4 nhóm threats đã gồm 2 threat BG-09 và vai trò kép tầng bộ phận theo đánh giá lần 2).
  - `credit_ai.md`: mục Author Contributions (CRediT) và AI Usage Disclosure (cột của Hoàng để trống chờ chính chủ tự điền trước khi nộp).
- **Đầu vào:** `work/WS7-duy/bao_cao/ch3_1_3_3.md`, `ch4.md`, `ch5_3.md`, `ch7.md`, `phu_luc_credit_ai.md`, `work/WS7-duy/credit.md`, `work/WS7-duy/dong_gop.md`, `work/WS6-viet/xac_nhan/ket_qua.md`, và `work/WS6-viet/arxiv/` (đồng bộ thuật ngữ).
- **Cách tái lập số (quy tắc 10):** mọi con số khớp hoàn toàn bản tiếng Việt và được kiểm bằng `work/WS7-duy/dong_gop_so.py --check`, `stability.py --check`, `aplus_vs_noise.py --check`, `bao_cao/rq3_so.py`, `bg09/kiem_chung.py` (tích hợp trong `work/WS7-duy/bg14/make_tables.sh`). Không thêm thí nghiệm hay phép kiểm định mới.
- **Quy tắc 9:** chỉ dùng *"the company"*, *"the department"*, *"a generative BA tool"*; không nêu tên công ty, tên công cụ hay đường dẫn repo công cụ.
- **Phần dùng AI:** trợ lý AI soạn bản nháp tiếng Anh từ các chương tiếng Việt đã duyệt của Duy và đồng bộ thuật ngữ với phần arXiv của WS6; Duy đọc lại, kiểm số liệu và chịu trách nhiệm bản cuối trước khi Hoàng ghép bản arXiv chung.
