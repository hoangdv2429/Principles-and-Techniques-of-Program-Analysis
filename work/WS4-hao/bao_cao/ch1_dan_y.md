# Chương 1 · Bối cảnh tại công ty và hiện trạng (dàn ý)

Người viết: Hào, Lưu (BAN_GIAO BG-11) · Dàn ý 07/12/2026 · AI (Claude Code) soạn dàn ý theo yêu cầu của Hào; Hào duyệt. **Chưa chia phần với Lưu**: cần thống nhất trước khi viết văn.

Cách gọi theo `DECISIONS.md` (07/12/2026, BG-23): "công cụ BA tạo sinh đang được bộ phận phát triển"; kết quả trên Req2Test-Bench và DevBench là "đánh giá công cụ của bộ phận trên benchmark công khai". Chỉ gọi là "triển khai tại doanh nghiệp" khi có BG-10 và biên bản ghi nhận. Không ghi tên công ty, tên người, tên dự án, tên hay đường dẫn repo của công cụ.

| Mục | Nội dung | Nguồn | Viết được chưa |
|---|---|---|---|
| 1.1 Bộ phận và công cụ | Bộ phận phát triển một công cụ BA tạo sinh: từ tài liệu yêu cầu, công cụ viết BRD, SRS, thiết kế cơ bản, thiết kế chi tiết và đặc tả kiểm thử (UT, IT, ST). Công cụ là sản phẩm đang phát triển của bộ phận. | `DECISIONS.md` 07/12 (BG-23); cấu trúc đầu ra trong `results/DevBench/` và `results/Aplus/` | **đã viết nháp** |
| 1.2 Vì sao cần đánh giá | Đặc tả UT do công cụ sinh sẽ được agent chuyển thành test; câu hỏi là đặc tả và test có đáng tin không, chi phí bao nhiêu. Nối với RQ4 (bản Hoàng duyệt 07/12). | `BAN_GIAO.md` BG-01 (RQ4) | **đã viết nháp** (BG-01 gộp ở PR #31) |
| 1.3 Hiện trạng có số liệu | Bốn chỉ số: số dự án hoặc module dùng công cụ; thời gian viết đặc tả UT và UT thủ công; tỷ lệ ca UT bị sửa khi review; lỗi lọt qua UT trong 3 tháng. Số nào biên bản không có thì ghi "không có". | Bảng của Lưu `work/WS5-luu/hien_trang/` (BG-07) | đã viết nháp (11/12) từ bảng của Lưu |
| 1.4 Quy trình AS-IS | Hình AS-IS và các chủ đề rút từ buổi phỏng vấn chung 09/12 (P1 người phát triển chính công cụ, P2 kiểm thử giao diện). | Hình AS-IS của Lưu `work/WS5-luu/hien_trang/as_is.md` (BG-07, chuyển cho Lưu 11/12); chủ đề từ `work/WS4-hao/khao_sat/ma_hoa_chu_de.md` | **đã viết nháp** (11/12); chờ chủ đề từ mã hoá của Hào |
| 1.5 Quy trình TO-BE | Hình TO-BE với 4 cổng; chi tiết từng cổng để chương 6. | `work/WS4-hao/khao_sat/to_be.md` | **đã viết nháp** (11/12) |
| 1.6 Phạm vi và giới hạn của bối cảnh | RF, DD và mã của bộ phận thuộc NDA, nên mọi thí nghiệm chạy trên repo mã nguồn mở; chỉ 1 buổi phỏng vấn, nội dung về công cụ chủ yếu từ P1, không khái quát cho cả bộ phận; khoảng cách giữa kịch bản Gherkin và tài liệu RF thật (BG-21 đã bỏ) nêu ở chương 7. | `DECISIONS.md` 07/12; `BAN_GIAO.md` BG-07, BG-21 | **đã viết nháp** |

## Việc tiếp

- [x] Thống nhất với Lưu (13/12): ai viết 1.3 (số liệu), ai viết 1.1, 1.2, 1.4–1.6.
- [x] Viết văn 1.1, 1.2, 1.6 (nháp 09/12, [`ch1.md`](ch1.md)), theo câu chữ RQ ở `PLAN.md` mục 5 (PR #31).
- [x] 1.4, 1.5 viết nháp từ biên bản (11/12).
- [x] 1.3 khi có bảng hiện trạng của Lưu; chèn chủ đề vào 1.4 khi Hào mã hoá xong (12/12) (hạn BG-07: 13/12; nháp chương: 20/12).
