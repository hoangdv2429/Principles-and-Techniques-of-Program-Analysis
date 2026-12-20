# BG-13 · Phần tiếng Anh bản arXiv: RQ4, đặc tả UT (Thuỳ Anh)

- **Người phụ trách:** Đinh Thuỳ Anh (WS3).
- **Ngày:** 16/12/2026, cập nhật 20/12. Gộp #137 (17/12), #150 (19/12), #166 (20/12: thêm đo lại 109 ca, rút gọn để bài báo giữ 12 trang).
- **Phạm vi (#54):** RQ4 phần đặc tả UT: mã hoá 415 ca, A+ so với A, luật UTQ-01 (cổng 1); số ngoài mẫu nếu kịp. Phần cổng G2, G4 là của Việt (`work/WS6-viet/arxiv/verification_gates.md`).
- **Sản phẩm:** `rq4_ut_specs.md` (khoảng 790 từ kể cả bảng; rút gọn 18/12, thêm đoạn đo lại 109 ca 20/12, rút tiếp khoảng 90 từ theo #166 để bài báo giữ 12 trang). `ghep.py` của anh Hoàng (#123) lấy mọi `*.md` trừ README trong thư mục này, đặt ở mục Results sau RQ3.
- **Đầu vào:** `bao_cao/ch6.md` (mục 6.1), `bao_ve/data.json`, `ut_codes.csv`, `agreement.md`, `ut_vs_aplus.md`, `utq01/utq01_doi_chieu.md`, `utq01/ngoai_mau/ket_qua.md`, `utq01/paths_109/ket_qua.md`, `README.md`.
- **Kiểm số (quy tắc 10):** `python3 work/WS3-thuyanh/arxiv/kiem_so.py` từ gốc repo. Script tính lại từng số từ file nguồn và kiểm có trong `rq4_ut_specs.md`; phải ra `38/38 số khớp`.
- **Thuật ngữ:** theo bản của Duy và Việt: *UT specifications*, *run-to-run variability*, *KC@1*, *A+ (A + UT specs)*, *Gate 1 (G1)*.
- **Quy tắc 9:** chỉ dùng *the company*, *the department*, *a generative BA tool*.
- **Phần AI làm:** AI soạn bản tiếng Anh từ chương 6 đã duyệt và viết `kiem_so.py`; Thuỳ Anh đọc và duyệt.

## Mục "Relation to the Original Req2Test-Bench Study" (19/12/2026)

- **Yêu cầu:** anh Hoàng nhắn ở #54 (00:18 19/12): thông báo của thầy yêu cầu riêng đoạn này cho đề tài mở rộng, 200–300 từ, hạn tối T7 19/12. `ghep.py` của anh Hoàng (#123) đặt tệp này ở mục Experimental Design.
- **Sản phẩm:** `original_study.md`, 295 từ theo `ghep.py --check`. Gồm ba ý: phần kế thừa từ bài gốc, phần nhóm thay đổi, phạm vi so sánh được.
- **Đầu vào:** `doi_chieu_bai_goc.md` (sinh bởi `doi_chieu_bai_goc.py`) và `kiem_hinh3.md` (sinh bởi `kiem_hinh3.py`).
- **Kiểm số (quy tắc 10):** `python3 work/WS3-thuyanh/arxiv/kiem_so_goc.py` từ gốc repo, phải ra `13/13 số khớp`. Script tính lại trung bình 8 dự án, thứ hạng, Pass@1 và KillComplete gộp theo cỡ mẫu của nhóm, kiểm mẫu 180 ca có seed (`results/E1/README.md`), chênh giữa hai cách đọc Hình 3, rồi kiểm từng chuỗi có trong bản arXiv.
- **Phần AI làm:** AI soạn bản tiếng Anh từ `doi_chieu_bai_goc.md` và viết `kiem_so_goc.py`; Thuỳ Anh đọc và duyệt.
