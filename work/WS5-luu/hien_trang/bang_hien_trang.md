# Bảng số liệu hiện trạng (BG-07)

Nguồn duy nhất: `work/WS1-hoang/phong_van/bien_ban_phong_van.md` (một buổi phỏng vấn chung ngày 09/12/2026, 2 người P1 và P2; nội dung về công cụ chủ yếu từ P1; §8 là trả lời bổ sung của P1 ngày 14/12). Riêng ghi chú dòng 2b chép thêm trả lời bổ sung của Hoàng [H] (`work/WS1-hoang/phong_van/tra_loi_bo_sung_H_14-12.md`), không phải lời P1. Số nào biên bản không có thì ghi "không có", không ước đoán.

Sửa 14/12/2026 theo biên bản §8 (P1 trả lời câu hỏi bổ sung 5 và 7).

## Bảng 1. Bốn chỉ số hiện trạng

| # | Chỉ số | Giá trị | Loại | Nguồn | Ghi chú |
|---|---|---|---|---|---|
| 1 | Số dự án hoặc module đang dùng công cụ | 1 dự án | có số | §3 | Dự án nội bộ của bộ phận, phục vụ chính việc phát triển công cụ; không phải dự án cho khách hàng |
| 2a | Thời gian viết đặc tả UT | 3–8 ngày công cho mỗi UT; một UT cho một feature của module | có số (khoảng) | §3; §2 câu 1; §8 câu 5 | Đơn vị ngày công do Hoàng xác nhận (09/12). Đơn vị UT do P1 trả lời bổ sung (§8 câu 5, 14/12). Câu 1 nói thêm: mỗi màn hình tính theo tuần, màn hình quan trọng có thể tới cả tháng |
| 2b | Thời gian viết UT code thủ công | không có | không có số | §3 | Biên bản chỉ ghi "tính bằng tuần". P1 không trả lời câu hỏi bổ sung 6; Hoàng trả lời [H] (14/12): "UT theo module, có thể tính bằng tuần", chỉ rõ đơn vị, không thêm số |
| 3 | Tỷ lệ ca UT bị sửa khi review | khoảng 10% | ước lượng | §3; §2 câu 2; §8 câu 7 | P1 chốt "khoảng 10%" khi được hỏi bổ sung (§8 câu 7, 14/12). Câu 2 trong buổi phỏng vấn: "thường dưới 10% sau khi review với khách hàng", phụ thuộc dự án và chất lượng nhân sự |
| 4 | Lỗi lọt qua UT trong 3 tháng | không có | chưa đo | §3 | Chỉ có mô tả định tính (§2 câu 3): edge case và trường hợp kiểu fuzzy test bị bỏ sót, lệch cách hiểu nghiệp vụ giữa các module; thường phát hiện ở IT/ST |

Tóm tắt: trong 4 chỉ số, 2 có số (chỉ số 1, 2a), 1 là ước lượng (chỉ số 3), 1 chưa đo (chỉ số 4); thời gian viết UT code thủ công (2b) không có số.

## Giới hạn khi dùng bảng

- Chỉ có 1 buổi, 2 người, phần về công cụ chủ yếu từ 1 người. Không khái quát cho cả bộ phận hay công ty.
- Bộ phận dùng công cụ trên 1 dự án nội bộ, nên các số trên chưa phản ánh dự án cho khách hàng.
- Tỷ lệ 10% là ước lượng của người được phỏng vấn, không phải số đo.

## Điểm chưa rõ trong biên bản

Ba điểm được hỏi bổ sung ngày 14/12 (câu 5, 6, 7 của `work/WS4-hao/khao_sat/cau_hoi_bo_sung.md`):

- Đã rõ: "mỗi UT" ở chỉ số 2a là một UT cho một feature của module (§8 câu 5).
- Đã rõ: chỉ số 3 giữ "khoảng 10%", vẫn là ước lượng (§8 câu 7). Câu "thường dưới 10%" ở §2 câu 2 giữ nguyên trong biên bản như lời nói trong buổi phỏng vấn.
- Vẫn chưa có số: chỉ số 2b. P1 không trả lời câu 6; trả lời của Hoàng [H] chỉ nói đơn vị là module.
