# BG-10 · Đánh giá của người dùng bộ phận trên kết quả BG-09

- **Người làm:** Hào chủ trì; Lưu tổng hợp phiếu; Việt trả lời câu hỏi kỹ thuật về lượt chạy (`BAN_GIAO.md` BG-10). Hoàng gửi gói cho P1 và thu ý kiến; thành viên khác không liên hệ bộ phận.
- **Ngày:** khung lập 11/12/2026. Hạn BG-10: 23/12/2026.
- **Đầu vào:** kết quả lượt xác nhận BG-09 của Việt (`work/WS6-viet/xac_nhan/`, kết quả cuối ở `ket_qua.md`, có biên bản đối chiếu của Duy). Repo mã nguồn mở python-docx và algorand-sdk của Req2Test-Bench.
- **Trạng thái (14/12):** gói đã dựng ở `goi/` theo lịch kéo sớm (#54, `work/WS1-hoang/bg10/quyet_dinh.md` mục 3b), sau khi `ket_qua.md` lên `main` (#83). Chờ Việt kiểm phần kỹ thuật, rồi Hoàng gửi P1.
- **Cách gọi trong báo cáo:** "đánh giá của người dùng bộ phận trên benchmark công khai", không gọi là "triển khai tại doanh nghiệp". Ghi rõ chỉ có 1 người đánh giá (P1, người phát triển công cụ; `DECISIONS.md` 09/12).
- **AI:** ngày 11/12, Claude Code soạn nháp phiếu (chép đúng các ý của BG-10) và quy tắc chọn ca dưới đây; Hào duyệt.

## Tệp

| Tệp | Nội dung | Trạng thái |
|---|---|---|
| [`phieu_danh_gia.md`](phieu_danh_gia.md) | Phiếu: Likert 5 mức cho 4 ý (L1–L4), 3 câu hỏi mở (M1–M3), đồng ý sử dụng | Hào duyệt 12/12/2026 |
| [`chon_ca.py`](chon_ca.py) | Áp quy tắc chọn ca; có lệnh sinh dữ liệu giả để thử | chạy thử trên dữ liệu giả 14/12 (`1c4038f`), rồi trên kết quả thật |
| [`dung_goi.py`](dung_goi.py) | Dựng tệp số liệu và tệp từng ca của gói | 14/12 |
| [`goi/`](goi/README.md) | Gói gửi P1: giải thích, số tổng hợp, 2 ca (N1, N3) | chờ Việt kiểm |
| [`tong_hop.md`](tong_hop.md) | Lưu tổng hợp phiếu trả lời | khung của Lưu (PR #89, 14/12), Hào chép sang; Lưu điền từ phiếu P1 ngày 16/12 (#126) |

## Gói gửi P1 (theo BG-10)

1. **Số tổng hợp** của cả lượt, lấy nguyên từ `ket_qua.md` của Việt, không tính lại: Pass, KC (chỉ số chính KC_ngoài, kèm KTC), số cảnh báo cổng 4, báo động giả, chi phí (token, thời gian sinh, thời gian chấm). Mỗi số ghi loại bằng chứng: *theo giao thức* cho chỉ số chính, *mô tả* cho chỉ số phụ (`work/WS6-viet/xac_nhan/giao_thuc.md` mục 6).
2. **Vài ca tiêu biểu**, mỗi ca gồm: đặc tả UT (phần ca liên quan), test sinh ra ở hai nhánh, báo cáo cổng 2, báo cáo cổng 4.
3. Một trang giải thích ngắn: cổng 2 và cổng 4 kiểm gì, KC_ngoài là gì.
4. Phiếu đánh giá.

Gói không có tên công ty, tên công cụ hay đường dẫn repo của công cụ (quy tắc 9).

## Quy tắc chọn ca (Hào duyệt 12/12/2026, commit trước báo cáo kết quả tổng hợp của BG-09)

> **Đính chính 24/12/2026.** Bản trước ghi "commit trước khi có kết quả BG-09", câu này không đúng. Khi quy tắc được viết (11–12/12) và duyệt (12/12, `8bfcb8e`), kho đã có kết quả thô theo lô của 20 cặp python-docx (`af07bac8`, 11/12 20:55), gồm cả hai ca N1 và N3 được chọn sau đó. Bảng KC_ngoài và báo cáo tổng hợp `ket_qua.md` có ngày 14/12. Quy tắc chọn bằng hàm băm, không chọn tay. Các tệp trong `goi/` (và `dung_goi.py` dựng ra chúng), thư gửi P1 `work/WS1-hoang/bg10/thu_p1.md` và `quyet_dinh.md` giữ nguyên bản lúc đó, nên vẫn còn câu cũ.

Chọn ca sau khi đã thấy kết quả dễ thành chọn ca đẹp. Vì vậy quy tắc được ghi trước, và mỗi nhóm có cả ca lợi lẫn ca hại (checklist BAN_GIAO mục 6: luôn báo cặp lợi và hại).

Xếp **38 cặp** instance của BG-09 (hai ID `v2algodclient_responses` :55, :95 bị loại, xem #38; còn **34** nếu `v2indexerclient_paths` không qua QA) vào các nhóm theo KC_ngoài cuối của hai nhánh, và cảnh báo cổng 4:

| Nhóm | Điều kiện | Cho P1 thấy |
|---|---|---|
| N1 | gates đạt KC_ngoài, control không | cổng giúp |
| N2 | control đạt KC_ngoài, gates không | cổng không giúp hoặc làm hại |
| N3 | cả hai không đạt KC_ngoài, gates còn cảnh báo cổng 4 | cổng báo đúng nhưng sửa chưa được |
| N4 | cảnh báo giả của cổng 4 theo hợp đồng scenario (giao thức BG-08 mục 5, định nghĩa 2; nhãn Việt đã duyệt). Định nghĩa 1 (theo KC) bằng 0 theo định nghĩa nên không dùng | cái giá của cổng 4 |

- Mỗi nhóm lấy **1 ca**: instance có SHA256(`BG10|<instance_id>`) nhỏ nhất trong nhóm. Nhóm rỗng thì ghi "không có ca", không lấy ca từ nhóm khác.
- Tối đa 4 ca, để P1 đọc hết được.
- Ghi số ca của mỗi nhóm vào gói, để P1 biết ca minh hoạ đại diện cho bao nhiêu ca.
- Script chọn ca viết khi đã biết định dạng tệp kết quả của BG-09, đặt ở `pilot/chon_ca.py`. Script chỉ dùng quy tắc trên.

## Việc còn lại

- [x] Hào duyệt phiếu và quy tắc chọn ca (12/12/2026); commit trước khi `ket_qua.md` của BG-09 có trên `main`.
- [x] Viết `chon_ca.py`, chạy thử trên dữ liệu giả (14/12).
- [x] Chạy trên kết quả thật, dựng `goi/` (14/12): N1 9 ca, N2 0 ca, N3 2 ca, N4 chưa xác định (chưa có nhãn hợp đồng).
- [x] Việt kiểm phần kỹ thuật của gói (#85); gửi Hoàng.
- [x] Gửi kèm các câu hỏi bổ sung của BG-07 (`../khao_sat/cau_hoi_bo_sung.md`).
- [x] Lưu tổng hợp phiếu vào `tong_hop.md` (#126); Hào viết phần BG-10 của chương 6 (mục 6.4, #125). Phiếu về 16/12.
