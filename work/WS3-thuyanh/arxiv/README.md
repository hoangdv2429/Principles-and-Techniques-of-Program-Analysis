# BG-13 · Phần tiếng Anh bản arXiv: RQ4, đặc tả UT (Thuỳ Anh)

- **Người phụ trách:** Đinh Thuỳ Anh (WS3).
- **Ngày:** 16/12/2026. Hạn PR tối T5 17/12 (anh Hoàng chốt ở #54, 15/12).
- **Phạm vi (#54):** RQ4 phần đặc tả UT: mã hoá 415 ca, A+ so với A, luật UTQ-01 (cổng 1); số ngoài mẫu nếu kịp. Phần cổng G2, G4 là của Việt (`work/WS6-viet/arxiv/verification_gates.md`).
- **Sản phẩm:** `rq4_ut_specs.md` (khoảng 800 từ kể cả bảng, rút gọn 18/12). `ghep.py` của anh Hoàng (#123) lấy mọi `*.md` trừ README trong thư mục này, đặt ở mục Results sau RQ3.
- **Đầu vào:** `bao_cao/ch6.md` (mục 6.1), `bao_ve/data.json`, `ut_codes.csv`, `agreement.md`, `ut_vs_aplus.md`, `utq01/utq01_doi_chieu.md`, `utq01/ngoai_mau/ket_qua.md`, `README.md`.
- **Kiểm số (quy tắc 10):** `python3 work/WS3-thuyanh/arxiv/kiem_so.py` từ gốc repo. Script tính lại từng số từ file nguồn và kiểm có trong `rq4_ut_specs.md`; phải ra `35/35 số khớp`.
- **Thuật ngữ:** theo bản của Duy và Việt: *UT specifications*, *run-to-run variability*, *KC@1*, *A+ (A + UT specs)*, *Gate 1 (G1)*.
- **Quy tắc 9:** chỉ dùng *the company*, *the department*, *a generative BA tool*.
- **Phần AI làm:** AI soạn bản tiếng Anh từ chương 6 đã duyệt và viết `kiem_so.py`; Thuỳ Anh đọc và duyệt.
