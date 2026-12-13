# BG-10 · Quyết định cách làm và lịch

Người viết: Đỗ Việt Hoàng (AI máy chính soạn nháp 13/12/2026; **Hoàng duyệt 13/12/2026, giữ nguyên câu chữ**) · Căn cứ: `BAN_GIAO.md` BG-10, `work/WS4-hao/pilot/README.md` (nhánh `ws4/hao`, commit `8bfcb8e`), lịch nộp 19/12 (#54).

## 1. BG-10 là gì, đang ở đâu

BG-10 là **đánh giá của người dùng bộ phận trên benchmark công khai**: một người phát triển công cụ ở bộ phận (P1) xem vài ca tiêu biểu của lượt xác nhận BG-09 rồi điền phiếu (Likert 5 mức cho L1–L4, 3 câu hỏi mở M1–M3, đồng ý sử dụng). Không phải pilot trên module thật (NDA, Hoàng chốt 07/12).

| Phần | Trạng thái 13/12 |
|---|---|
| Biên bản xác nhận của bộ phận | **Đã ký** (Hoàng giữ bản gốc ngoài repo) |
| Phiếu đánh giá, quy tắc chọn ca | Hào duyệt 12/12 (`8bfcb8e`), **chưa lên `main`**: Hào chưa mở PR (#47) |
| Gói gửi P1 (`work/WS4-hao/pilot/goi/`) | Chưa có; cần kết quả BG-09 |
| Phiếu trả lời, tổng hợp | Chưa có |

Hai điều kiện cứng:
- Quy tắc chọn ca phải có trên `main` **trước** `ket_qua.md` của BG-09 (#51). Nếu không, ca chọn sau khi thấy số, phải ghi là *sau khi xem số*.
- Gói lấy số nguyên từ `ket_qua.md` (trưa 17/12 muộn nhất), không tính lại.

## 2. Quyết định (Hoàng duyệt 13/12)

**Làm BG-10, gửi gói cho P1 chiều T5 17/12, nhận phiếu trước 10:00 T6 18/12. Không có phiếu đúng hạn thì báo cáo ghi BG-10 là kế hoạch đã duyệt trước, chưa có kết quả.**

Lý do:
- Biên bản xác nhận đã ký; thêm ý kiến của P1 trên kết quả thật làm phần "hiệu quả tại bộ phận" của RQ4 có dữ liệu, thay vì chỉ có kế hoạch.
- Phiếu ngắn (4 ý Likert, 3 câu mở) và tối đa 4 ca, P1 đọc được trong khoảng 30–45 phút.
- Rủi ro chỉ là thời gian của P1; phương án dự phòng không làm hỏng báo cáo.

Phương án không chọn: (a) bỏ BG-10 ngay, chỉ ghi kế hoạch: mất phần dữ liệu tầng bộ phận dù P1 có thể trả lời kịp; (b) chọn ca từ các lô python-docx đã chấm xong để gửi sớm hơn: lệch quy tắc chọn ca đã ghi (38 cặp) và thấy kết quả chính trước phân tích của Việt và đối chiếu của Duy, nên không làm.

## 3. Lịch

| Khi | Việc | Ai |
|---|---|---|
| **CN 13/12 (tối)** | Hào mở PR có `8bfcb8e`; anh gộp | Hào, Hoàng |
| **T2 14/12** | Gửi P1 **tin 1**: báo trước lịch, xin giữ 45 phút tối 17/12 hoặc sáng 18/12; kèm 7 câu hỏi bổ sung BG-07 | Hoàng |
| T2 14/12 | Việt báo Hào định dạng tệp kết quả từng cặp (KC_ngoài hai nhánh, cảnh báo cổng 4, nhãn báo động giả) | Việt |
| **T3 15/12** | Hào viết `pilot/chon_ca.py`, chạy thử **trên dữ liệu giả** cùng định dạng (không chạy trên kết quả thật); dựng khung `goi/` (trang giải thích cổng, chỗ trống cho số và ca) | Hào |
| T4 16/12 | Lưu dựng khung `tong_hop.md` theo phiếu | Lưu |
| **T5 17/12, khi `ket_qua.md` lên `main`** | Hào chạy `chon_ca.py`, điền gói; muộn nhất 15:00 | Hào |
| T5 17/12, 15:00–16:00 | Việt kiểm phần kỹ thuật của gói (đúng ca, đúng số, đúng báo cáo cổng) | Việt |
| **T5 17/12, trước 17:00** | Gửi P1 **tin 2** kèm gói và phiếu | Hoàng |
| **T6 18/12, 10:00** | Hạn nhận phiếu | P1 → Hoàng |
| T6 18/12, 10:00–11:00 | Anh chuyển nội dung phiếu (ẩn danh) cho Lưu; Lưu tổng hợp vào `tong_hop.md` (gửi Hào commit) | Hoàng, Lưu |
| T6 18/12, trước 12:00 | Hào viết đoạn BG-10 của chương 6; Lưu đưa vào bản Word | Hào, Lưu |
| T6 18/12, 12:00 | **Mốc dự phòng:** chưa có phiếu thì dùng câu dự phòng ở mục 4 | Hoàng |

Chỉ Hoàng liên hệ P1 (`BAN_GIAO.md` mục 2). Không đưa tên P1, tên công ty hay tên công cụ vào repo (quy tắc 9).

## 4. Cách viết trong báo cáo

**Có phiếu:** "Đánh giá của người dùng bộ phận trên benchmark công khai: một người phát triển công cụ ở bộ phận xem [n] ca tiêu biểu chọn theo quy tắc ghi trước khi có kết quả, và trả lời phiếu Likert 5 mức. Đây là ý kiến của một người, không khái quát cho cả bộ phận." Kèm điểm L1–L4 và trích ý chính M1–M3. Loại bằng chứng: *mô tả*.

**Không có phiếu đúng hạn:** "Đánh giá tại bộ phận được thiết kế và duyệt trước khi có kết quả lượt xác nhận (phiếu và quy tắc chọn ca, `work/WS4-hao/pilot/`, commit `8bfcb8e`); tại thời điểm nộp chưa có phiếu trả lời. Bộ phận đã ký biên bản xác nhận cho đề tài." Phiếu về sau ngày nộp thì đưa vào bản arXiv (21/12).

Threat cần ghi trong cả hai trường hợp: P1 là người phát triển công cụ BA tạo sinh, có thể thiên về công cụ của mình; bộ kiểm chứng là phần nhóm thêm vào, nên L1–L4 hỏi về bộ kiểm chứng, không hỏi về chất lượng công cụ.

## 5. Hoàng đã duyệt (13/12)

- [x] Quyết định ở mục 2 (gửi 17/12, hạn 10:00 18/12, mốc dự phòng 12:00 18/12).
- [x] Gửi 7 câu hỏi bổ sung cùng tin 1 (14/12) thay vì chờ gói, vì chương 1 cần trả lời trước 16/12. Câu 1 trùng M2 của phiếu: tin 2 nói P1 có thể trả lời M2 bằng "như câu 1 hôm trước".
- [x] Câu chữ hai tin nhắn trong `thu_p1.md`.
- [x] Sau khi duyệt: máy chính comment việc mới cho Hào (#47), Việt (#51), Lưu (#48), và nhờ Duy ghi `DECISIONS.md` "(Hoàng quyết 13/12) BG-10: gửi gói 17/12, hạn phiếu 10:00 18/12".
