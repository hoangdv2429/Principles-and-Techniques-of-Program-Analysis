# Khảo sát hiện trạng tại bộ phận

Người làm: Đoàn Chính Hào · 19/12/2026 · Tóm từ các tệp đã duyệt trên `main`; không tính số mới. Báo cáo: chương 1, mục 1.1 đến 1.4.

## 1. Cách khảo sát

| Bước | Ngày | Ai làm | Kết quả | Minh chứng |
|---|---|---|---|---|
| Phỏng vấn | 09/12/2026 | Hoàng phỏng vấn | Một buổi chung với 2 người của bộ phận: P1 là người phát triển chính công cụ, trả lời phần lớn câu hỏi; P2 tập trung vào kiểm thử giao diện. P1 và P2 đều đồng ý cho dùng nội dung ở dạng ẩn danh. | [`bien_ban_phong_van.md`](../work/WS1-hoang/phong_van/bien_ban_phong_van.md) mục 1–7, gọi tắt [B] |
| Hỏi bổ sung | 14/12/2026 | Hoàng gửi 7 câu | P1 trả lời câu 1, 5, 7 [B §8]. Câu 2, 3, 4, 6 do Hoàng trả lời từ hiểu biết nội bộ, ghi là nguồn [H], không phải lời P1. | [B §8]; [`tra_loi_bo_sung_H_14-12.md`](../work/WS1-hoang/phong_van/tra_loi_bo_sung_H_14-12.md) |
| Mã hoá chủ đề | 11–12/12/2026 | AI đề xuất mã, Hào duyệt từng mã | Biên bản tách thành 27 đơn vị, gom thành 6 chủ đề (phân tích chủ đề theo Braun và Clarke) | [`ma_hoa_chu_de.md`](../work/WS4-hao/khao_sat/ma_hoa_chu_de.md), Bảng 3 |
| Bảng hiện trạng | 13/12/2026 | Lưu | Bốn chỉ số hiện trạng, chép từ biên bản | [`bang_hien_trang.md`](../work/WS5-luu/hien_trang/bang_hien_trang.md); báo cáo mục 1.3 |
| Ý thêm của P2 | 17/12/2026 | Hoàng trao đổi riêng | Chi phí token chưa phải điều đáng lo nhất; nên tập trung vào chất lượng của quy trình và sản phẩm trước. P2 đồng ý dùng ở dạng ẩn danh. | [B §9] |

## 2. Bốn chỉ số hiện trạng

Chép từ bảng của Lưu (báo cáo, Bảng 1.1). Số nào biên bản không có thì ghi "không có".

| Chỉ số | Trả lời | Loại |
|---|---|---|
| Số dự án hoặc module đang dùng công cụ | 1 dự án nội bộ | có số |
| Thời gian viết đặc tả UT | 3–8 ngày công cho mỗi UT (một feature của module) | có số (khoảng) |
| Thời gian viết UT code thủ công | không có (biên bản ghi "tính bằng tuần") | không có số |
| Tỷ lệ ca UT bị sửa khi review | khoảng 10% | ước lượng |
| Lỗi lọt qua UT trong 3 tháng | không có | chưa đo |

Bảng chỉ cho biết bộ phận thấy chi phí viết đặc tả UT ở mức nào; nó không đủ để tính mức tiết kiệm khi dùng công cụ.

## 3. Sáu chủ đề

Từ Bảng 3 của `ma_hoa_chu_de.md` (báo cáo, mục 1.4):

1. **Viết UT tốn công, chỉ có ước lượng:** tính bằng ngày công đến tuần cho mỗi màn hình, có khi cả tháng; không có số đo [B §2 câu 1, §3, §4].
2. **Chất lượng UT được kiểm qua luồng review của người:** không có bước kiểm riêng; nếu dùng bộ kiểm chứng thì TL chạy và kết quả đi theo luồng review cũ [B §2 câu 2, §3, §4, §5].
3. **Lỗi lọt là ca biên và lệch nghiệp vụ, chưa đo** [B §2 câu 3, §3].
4. **Chưa có tiêu chí tin test do AI sinh:** chỉ dựa vào chạy đạt và độ phủ; cả 4 cổng được xem là hữu ích [B §2 câu 5, §5].
5. **Đưa vào quy trình phụ thuộc khách hàng và ưu tiên hiện tại:** khách hàng phải đồng ý quy trình mới; chi phí token chưa ước tính [B §2 câu 6, §5, §6].
6. **Công cụ trong quy trình hiện tại:** công cụ dùng ở 1 dự án nội bộ; đặc tả UT là tài liệu cho review [B §2 câu 4, §3, §4].

Chủ đề 1, 2, 5, 6 có trong hình AS-IS; chủ đề 3 (vòng IT/ST) không vẽ; chủ đề 4 là chỗ TO-BE thay đổi ([`doi_chieu_as_is.md`](../work/WS4-hao/khao_sat/doi_chieu_as_is.md) mục 3).

## 4. Giới hạn

- Một buổi phỏng vấn chung; nội dung về công cụ chủ yếu từ P1. Không khái quát cho cả bộ phận hay công ty.
- Biên bản là ghi chép của người phỏng vấn, không có câu trích nguyên văn. Các số là khoảng ước lượng hoặc đơn vị thô.
- Mã chủ đề do AI đề xuất và một người duyệt, nên không có số đồng thuận.
- Nguồn [H] là hiểu biết nội bộ của Hoàng, thành viên nhóm, chưa được bộ phận xác nhận độc lập.
