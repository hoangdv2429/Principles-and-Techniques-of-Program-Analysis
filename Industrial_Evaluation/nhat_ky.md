# Nhật ký triển khai tại bộ phận

Người làm: Đoàn Chính Hào · 19/12/2026 · Mỗi dòng kèm minh chứng trong repo. Chỉ ghi việc liên quan tới bộ phận; các thí nghiệm khác trên benchmark xem `EXPERIMENTS.md`. 23/12/2026 sửa theo góp ý lần 3 của thầy: dòng phiếu ghi là ý kiến ban đầu (AI soạn).

| Ngày (2026) | Việc | Ai | Minh chứng |
|---|---|---|---|
| 22/11 | Chọn 2 repo DevBench theo độ rõ PRD; chạy công cụ BA tạo sinh trên PRD của 2 repo | Hào chọn, Việt chạy | [`chon_repo.md`](../work/WS4-hao/chon_repo.md), `results/DevBench/RUNINFO.md` |
| 26/11 | Dịch 52 ca UT thành JUnit, Hào kiểm từng ca; sau đó Lưu đo chính thức (trước 01/12) | Hào, Lưu | [`junit/`](../work/WS4-hao/junit/), [`junit_hao/`](../work/WS5-luu/junit_hao/) |
| 01/12 | Chốt cách đếm lượt *sau* của java_heap (tổng 34, bỏ qua 12) | Hoàng duyệt | `DECISIONS.md`, 2026-12-01 |
| 07/12 | Chốt: công cụ là sản phẩm đang phát triển của bộ phận; tài liệu và mã của bộ phận thuộc thoả thuận bảo mật, nên chỉ chạy trên repo mã nguồn mở; không làm thí nghiệm trên dự án của công ty | Hoàng | `DECISIONS.md`, 2026-12-07 |
| 09/12 | Phỏng vấn một buổi chung với P1 và P2 | Hoàng | [`bien_ban_phong_van.md`](../work/WS1-hoang/phong_van/bien_ban_phong_van.md) |
| 11–12/12 | Mã hoá 27 đơn vị của biên bản thành 6 chủ đề; điền bảng TO-BE từ biên bản | Hào (AI đề xuất, Hào duyệt) | [`ma_hoa_chu_de.md`](../work/WS4-hao/khao_sat/ma_hoa_chu_de.md), [`to_be.md`](../work/WS4-hao/khao_sat/to_be.md) |
| 12/12 | Commit quy tắc chọn ca cho gói đánh giá (commit `8bfcb8e`), trước báo cáo kết quả tổng hợp; kết quả thô của 20 trong 38 cặp đã có trong kho từ 11/12 | Hào | [`pilot/README.md`](../work/WS4-hao/pilot/README.md) |
| 13/12 | Hình AS-IS và bảng hiện trạng | Lưu | [`as_is.md`](../work/WS5-luu/hien_trang/as_is.md), [`bang_hien_trang.md`](../work/WS5-luu/hien_trang/bang_hien_trang.md) |
| 14/12 | Hỏi bổ sung 7 câu: P1 trả lời câu 1, 5, 7; câu 2, 3, 4, 6 ghi nguồn [H] | Hoàng | [B §8], [`tra_loi_bo_sung_H_14-12.md`](../work/WS1-hoang/phong_van/tra_loi_bo_sung_H_14-12.md) |
| 14/12 | Việt kiểm kỹ thuật và duyệt gói đánh giá | Việt | [`pilot/goi/README.md`](../work/WS4-hao/pilot/goi/README.md) |
| 15/12 | Luật gợi ý cổng 1 (UTQ-01) ghi vào nhánh của repo công cụ (commit `eeb6b36`); giữ cổng 1 ở mức gợi ý, không chặn | Hoàng | [`cong1-cong-cu/README.md`](../work/WS1-hoang/cong1-cong-cu/README.md); `Confirmation/README.md` |
| 16/12 | Gửi gói cho P1; nhận phiếu (ý kiến ban đầu của một người chấm, cũng là người phát triển công cụ): L1–L4 = 5, 5, 4, 5, đồng ý dùng ẩn danh | Hoàng gửi và nhận | [`phieu_p1.md`](../work/WS1-hoang/bg10/phieu_p1.md), [`thu_p1.md`](../work/WS1-hoang/bg10/thu_p1.md) |
| 16/12 | P1 tự chạy lại CLI ngoại tuyến; cổng 2 là 2/38, cổng 4 là 15/38, khớp số tham chiếu | P1; Hoàng commit kết quả | [`replay_p1/summary.json`](../work/WS6-viet/gates_offline/replay_p1/summary.json) |
| 17/12 | Đo luật cổng 1 trên 50 ca ngoài mẫu: không có ca không kiểm được; báo 1/50, là báo nhầm | Thuỳ Anh | báo cáo mục 6.1.6, [`ch6.md`](../work/WS3-thuyanh/bao_cao/ch6.md) |
| 17/12 | PR chứa luật cổng 1 ở repo công cụ chuyển sang chờ review | Hoàng | [`cong1-cong-cu/README.md`](../work/WS1-hoang/cong1-cong-cu/README.md) |
| 17/12 | P2 góp ý về chi phí token | Hoàng ghi | [B §9] |
| 18/12 | Trưởng bộ phận ký biên bản ghi nhận: mức cao nhất ở mọi ô; "đã hoặc đang áp dụng vào quy trình" từ 15/12, phạm vi cổng 1 ở mức gợi ý | Hoàng nhận bản ký | [`Confirmation/README.md`](../Confirmation/README.md); báo cáo mục 8.5 |
| 19/12 | Viết lại mức triển khai ở mục 6.4.4, 1.6 theo bản ký; lập hồ sơ này | Hào | thư mục này |
| 20/12 | Đo lại luật cổng 1 trên 109 ca đặc tả sinh lại của hai feature đã dùng khi chọn luật: bắt 108/109; feature khác vẫn chưa đo | Thuỳ Anh | báo cáo mục 6.1.6, [`paths_109/ket_qua.md`](../work/WS3-thuyanh/utq01/paths_109/ket_qua.md) |
| 24/12 | Chủ repo công cụ gộp phần dùng được của PR chứa luật cổng 1 vào nhánh chính, qua PR #139 của repo công cụ; mã và test của nhóm giữ nguyên | Hoàng xác nhận | [`cong1-cong-cu/README.md`](../work/WS1-hoang/cong1-cong-cu/README.md) |
