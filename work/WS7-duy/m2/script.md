# Lời nói M2 · phần của Lê Hoàng Duy (WS7)

Deck chung: `bao-cao-tien-do-2-1TT-25-11-v4.pptx` (Hoàng dựng). Số theo `main` `861025c` cộng `work/WS1-hoang/phan-tich-ca/ket_qua.md` (25/11).

Duy nói slide **9, 13, 15, 21**; phụ lục 35–36 chỉ mở khi được hỏi. Tổng khoảng 2 phút 15 giây. Chữ **đậm** là số cần nhấn.

---

## Slide 9 · Ai chạy gì (~20 giây)

> Em là Duy. Bảng này là việc từ 19/11, mỗi dòng ghi ai làm và chạy ở máy nào. Mỗi việc có thư mục, script chạy lại và README ghi phần AI làm. Các slide kết quả sau do chính người làm trình bày.

---

## Slide 13 · Thấy code (~40 giây)

> So A với B: cho agent thấy code. Hai lượt E1 rất giống nhau, em đã kiểm độc lập.
>
> Thấy code thì **đoạn nối tốt lên**, tức test gắn kịch bản vào code đúng hơn: gọi đúng hàm, dựng đúng dữ liệu. Nhờ đó ít lượt trượt hơn, Pass tăng từ **88 lên 96 phần trăm**. Cả **16** lượt B còn trượt cũng là lỗi nối, không phải sai oracle.
>
> Nhưng **đoạn kiểm không kỹ hơn**: trên instance cả hai cùng đạt, KC gần bằng nhau, **86–86** và **90–91**. KC tăng chủ yếu vì B chạy đạt thêm. Log cho thấy ở B, **218/218** phiên chạy được test đều đạt. Đây là quan sát, nên em nói "gắn với", không nói "do".

---

## Slide 15 · Thêm đặc tả UT (~35 giây)

> Thêm đặc tả UT, câu bộ phận cần nhất. 45 instance, mỗi nhánh hai lượt.
>
> Hai lượt A khác nhau **1–2** instance, hai lượt A+ khác nhau **7–10**; còn A với A+ khác nhau trung bình **4–5,5**, không vượt mức tự dao động. KC gộp của cả hai đều **46,7%**.
>
> Ngoại lệ duy nhất là v2algodclient_paths: A **10/12**, A+ **6/12**, slide sau Thuỳ Anh giải thích. Với 45 instance, cần ít nhất **6** instance lệch cùng chiều mới đạt ngưỡng, nên em chỉ nói "**chưa phát hiện được** khác biệt".

---

## Slide 21 · Bộ phận dùng thế nào (~40 giây)

> Lấy đúng ca *_paths. **Đã thấy**: kịch bản kiểm đường dẫn request, nhưng đặc tả UT chuyển sang kiểm dữ liệu trả về, **64/64** ca lệch.
>
> **Cổng 1 sẽ báo** cho BA chỗ lệch này, ở tầng BRD và SRS. Đây là minh hoạ, chưa chạy thật.
>
> **Sẽ đo**: **102** ca lệch trước khi sửa, đếm lại sau khi sửa, chạy lại A so với A+ ít nhất hai lượt.
>
> Bốn cổng báo cho BA, dev và người duyệt. Chi phí lớn nhất là chấm mutation Java, khoảng **2 giờ** mỗi 10 instance, nên cổng 4, phần em làm, chấm chọn lọc theo lô.

---

## Nếu bị hỏi

| Câu hỏi | Trả lời ngắn |
|---|---|
| A có bị cấm chạy test không? (13) | Không. Nhưng chạy tới thân hàm bị che thì dừng với "implementation hidden". |
| So KC trên cặp cùng đạt có thiên lệch? (13) | Có thể; chỉ dùng để phân rã mô tả, không phải ước lượng nhân quả. |
| Sao A+ dao động nhiều hơn A? (15) | KC 9 so với 1 (p = 0,021); một phần do instance bị chặn hạn mức rồi sinh lại. Bỏ chúng còn 4 so với 1 (p = 0,375), hậu kiểm. A+ chạy khác máy, tài khoản. |
| Sao không có kiểm định chính? (15) | Kiểm định hoán vị gần như không có instance mang thông tin (0 Pass, 1 KC), p = 1 vô nghĩa; báo số đếm. |
| Chi phí cụ thể? (21 → phụ lục 36) | Mỗi 10 instance: sinh 1,5–6,7 phút; chấm 3 phút (python-docx) đến khoảng 2 giờ (algorand-sdk); một lô 5 giờ thì chờ hạn mức 4 giờ 38. |
| κ B · Pass chỉ 0,35? (phụ lục 35) | B đạt gần hết nên kappa mất tác dụng; B · Pass chỉ khác 10/180, gần A 7/180. |

---

## Nguồn số

| Số | File | Kiểm lại |
|---|---|---|
| Dao động, κ (13, 35) | `../stability.md` | `python work/WS7-duy/stability.py --check` |
| A+ so với nhiễu (15) | `../aplus_vs_noise.md` | `python work/WS7-duy/aplus_vs_noise.py --check` |
| Chi phí (21, 36) | `../ops.md` | `python work/WS7-duy/ops.py --check` |

Số khác trên slide 13, 15, 21 (16 lượt trượt nối, 218/218, 86–86, 10/12 và 6/12, 64/64, 102) lấy từ `work/WS1-hoang/phan-tich-ca/ket_qua.md`, `work/WS3-thuyanh/ut_codes.csv` và phần kiểm hậu thực nghiệm của Việt; Duy trình bày, không tự tính lại.
