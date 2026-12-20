# Biên bản phỏng vấn hiện trạng tại bộ phận (BG-07)

Người phỏng vấn: Đỗ Việt Hoàng · Ngày phỏng vấn: 09/12/2026 · Hình thức: họp trực tuyến trên nền tảng của công ty, khoảng 1 giờ · Nguồn: bản ghi hình cuộc họp; Hoàng nghe lại và ghi chép, AI máy chính (Claude Code) chỉ định dạng lại và ẩn danh từ ghi chép của Hoàng.

Ẩn danh: không ghi tên người, tên công ty, tên công cụ hay tên dự án (`AGENTS.md` quy tắc 9). Bản ghi gốc và ghi chép có tên không đưa vào repo.

## 1. Người tham gia

| Mã | Vai trò (viết chung) | Phần trả lời |
|---|---|---|
| P1 | Người phát triển chính công cụ BA tạo sinh, phụ trách bộ phận phát triển AI từ đầu | Trả lời phần lớn các câu hỏi |
| P2 | Người trong bộ phận, tập trung vào kiểm thử giao diện | Tham gia cùng buổi; đề nghị nhóm làm việc với P1 về công cụ vì P1 là người phát triển |

Đây là **một buổi phỏng vấn chung**, câu trả lời dưới đây ghi chung cho buổi, không tách theo từng người. Phần lớn nội dung về công cụ đến từ P1.

Đồng ý cho dùng nội dung ẩn danh trong báo cáo: **P1 và P2 đều đã đồng ý** (P1: ghi ngày 09/12; P2: Hoàng xác nhận, ghi bổ sung ngày 17/12).

## 2. Sáu câu hỏi gợi ý của giảng viên

| # | Câu hỏi | Trả lời (theo ghi chép) |
|---|---|---|
| 1 | Đặc tả UT do ai viết, mất bao lâu cho một màn hình hoặc module? | Tuỳ độ dài và quy mô dự án: chia thành các nhóm phát triển, theo các giai đoạn của quy trình công cụ. Mỗi màn hình tính theo tuần; màn hình quan trọng hoặc cần sửa cách xử lý dữ liệu có thể tới cả tháng nếu phát sinh lỗi hay thay đổi mô tả. |
| 2 | Tỷ lệ ca UT bị reviewer sửa hoặc trả lại? | Phụ thuộc dự án và chất lượng nhân sự; thường dưới 10% sau khi review với khách hàng (ước lượng). |
| 3 | Lỗi nào thường lọt qua UT, bị phát hiện ở IT/ST? | Edge case bị bỏ sót, hoặc các trường hợp kiểu fuzzy test bị bỏ sót ở UT, thường phát hiện ở IT và ST, rồi bổ sung ngược lại vào UT. Lỗi không chỉ nằm trong một module mà là lệch cách hiểu nghiệp vụ giữa các module. |
| 4 | Đặc tả UT do công cụ sinh đang được dùng thế nào? | Trong quy trình hiện tại, đặc tả UT được kỳ vọng là tài liệu để người đọc review: nêu UT dùng để làm gì, mô tả luồng nghiệp vụ và các hành vi cần kiểm. |
| 5 | Cần bằng chứng gì để tin test do agent sinh? | Bộ phận chưa làm phần này. Hiện chỉ dựa vào chạy đạt (pass) và độ phủ (coverage), chưa đánh giá thế nào là một bộ UT chất lượng. |
| 6 | Chi phí chờ và token bao nhiêu là chấp nhận được? | Chưa ước tính, vì công ty đang triển khai dần hạ tầng token nội bộ. |

## 3. Bốn số liệu hiện trạng

| Chỉ số | Trả lời | Ghi chú |
|---|---|---|
| Số dự án hoặc module đang dùng công cụ | 1 | Dự án nội bộ của bộ phận, phục vụ chính việc phát triển công cụ |
| Thời gian viết đặc tả UT | 3–8 ngày công cho mỗi UT | Hoàng xác nhận đơn vị là ngày công (09/12) |
| Thời gian viết UT code thủ công | Tính bằng tuần | Không có số cụ thể |
| Tỷ lệ ca UT bị sửa khi review | Khoảng 10% (ước lượng) | Khớp câu 2: "thường dưới 10%" |
| Lỗi lọt qua UT trong 3 tháng | Chưa đo | – |

## 4. Quy trình hiện tại (AS-IS)

- Các bước từ yêu cầu khách hàng tới UT code: không ghi trong buổi này (dùng mô tả quy trình tài liệu đã có của nhóm, slide lần 1).
- Ai làm: người làm kết hợp với AI.
- Công cụ: hệ thống quản lý công việc, kho mã nguồn, trợ lý lập trình AI.
- Review: BA lead, trưởng nhóm (TL) và khách hàng.
- Kiểm đặc tả UT có đúng điều kiện nghiệm thu không: được xem trong mỗi bước review của những người trên; không có bước kiểm riêng.

## 5. Ý kiến về TO-BE và bộ kiểm chứng 4 cổng

- Cả 4 cổng đều hữu ích để đánh giá chất lượng bộ UT đã sinh.
- Người chạy: TL. Có bước review của BA; kết quả đi ngược theo luồng cũ: BA → BA lead → TL → review với khách hàng.
- Điều kiện đưa vào quy trình: khách hàng phải đồng ý dùng quy trình sản xuất mới.

## 6. Ý khác và việc còn mở

- Bộ phận đang trong giai đoạn phát triển và chuyển đổi, nên ưu tiên là làm được trước, chưa tính tới đánh giá chất lượng đầu ra. Theo người được phỏng vấn, báo cáo của nhóm có giá trị tham khảo cao cho bộ phận.
- Câu trích nguyên văn: không có.

## 7. Ghi chú cho người dùng biên bản (Hào, Lưu)

- Chỉ có **1 buổi, 2 người, nội dung về công cụ chủ yếu từ 1 người**. Báo cáo ghi đúng như vậy, không khái quát cho cả bộ phận.
- Câu 1–6 đều có trả lời. Trong 4 số liệu: 3 có số (tỷ lệ sửa là ước lượng), 1 chưa đo. Bảng hiện trạng ghi đúng các trạng thái này, không ước đoán thêm (BAN_GIAO BG-07).

## 8. Trả lời bổ sung của P1 (14/12)

Nhóm gửi P1 7 câu hỏi bổ sung cùng tin 1 ngày 14/12 (`work/WS1-hoang/bg10/thu_p1.md`; danh sách câu hỏi do Hào gom ở `work/WS4-hao/khao_sat/cau_hoi_bo_sung.md`). **P1 trả lời câu 1, 5 và 7.** Hoàng chép lại, chỉ sửa lỗi gõ và viết đủ chữ viết tắt, không đổi ý. P1 đồng ý cho dùng câu trả lời ở dạng ẩn danh, như đã ghi trong tin 1.

| # | Câu hỏi | Trả lời của P1 |
|---|---|---|
| 1 | Với mỗi cổng kiểm tra, khi nào nên chặn (không cho đi tiếp), khi nào chỉ cảnh báo? | Khi có dấu hiệu spec chưa rõ ràng hoặc có thể sai: bắt buộc phải dừng lại và có người đủ thẩm quyền đọc và duyệt. Khi source of truth không bị ảnh hưởng thì có thể chỉ cảnh báo, vì sẽ có harness ngăn chặn sai sót lan rộng. |
| 5 | "3–8 ngày công cho mỗi UT": một UT ở đây là một màn hình, một module hay một tài liệu đặc tả UT? | Một UT cho một feature của module. |
| 7 | Tỷ lệ ca UT bị sửa khi review là "khoảng 10%" hay "thường dưới 10%"? | Khoảng 10%. |

**Câu 2, 3, 4 và 6 không phải lời P1.** Hoàng trả lời các câu này từ hiểu biết nội bộ (nguồn [H]), ghi riêng ở `tra_loi_bo_sung_H_14-12.md`. Không trích các câu đó như lời người được phỏng vấn.

Ghi chú cho người dùng biên bản (Hào, Lưu):
- Câu 5 trả lời điểm chưa rõ số 1 trong ch1 mục 1.3: đơn vị của "3–8 ngày công cho mỗi UT" là **một UT cho một feature của module** [B §8 câu 5].
- Câu 7 chốt điểm chưa rõ số 3: giữ "**khoảng 10%**" (vẫn là ước lượng) [B §8 câu 7]. Câu "thường dưới 10% sau khi review với khách hàng" ở §2 câu 2 giữ nguyên trong biên bản như lời nói trong buổi phỏng vấn.
- Câu 1 điền ô "ngưỡng chặn" của TO-BE (`work/WS4-hao/khao_sat/to_be.md`): chặn và cần người có thẩm quyền duyệt khi đặc tả có thể sai; chỉ cảnh báo khi nguồn chuẩn không bị ảnh hưởng [B §8 câu 1].
- Vẫn là ý kiến của một người (P1), không đại diện cho cả bộ phận (§7).

## 9. Trao đổi thêm với P2 về chi phí token (sáng 17/12/2026)

Hoàng kể lại ý của P2 khi trao đổi riêng, không phải trích nguyên văn: chi phí token chưa phải điều phải quá lo lắng; P2 muốn tập trung vào chất lượng của quy trình và của sản phẩm tạo ra trước. P2 đồng ý cho nhóm dùng ý này ở dạng ẩn danh (Hoàng xác nhận 17/12).

Phần "Hoàng đồng ý, và đề xuất các cách giảm chi phí để thử sau" là ý của Hoàng, không phải lời P2. Đây không phải nội dung phiếu đánh giá 16/12 của P1.
