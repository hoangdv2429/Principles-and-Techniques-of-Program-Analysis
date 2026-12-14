# BG-09 · Biên bản đối chiếu độc lập (Duy)

- **Người làm:** Lê Hoàng Duy. **Ngày:** 14/12/2026.
- **Đối chiếu:** số của Duy (`kiem_chung.txt`, `kiem_chung.json`; script `kiem_chung.py`) với `work/WS6-viet/xac_nhan/ket_qua.md` và `analyze_final.py` của Việt, PR #83 (đầu nhánh `06afcf5`).
- **Thứ tự (quy tắc 6):** script của Duy viết và chạy trước. Số chốt nằm ở PR #82, mở 04:20:53Z 14/12, chạy trên `main` `c81432e`. PR #83 của Việt mở sau đó, lúc 04:32:22Z. Duy chỉ mở `ket_qua.md` và `analyze_final.py` sau khi đã chốt số.

## Tóm tắt

Mọi số đếm và p khớp hoàn toàn. Chỉ cận trên KTC 95% khác ở chữ số thập phân thứ ba: Duy 0,3667, Việt 0,3684. Bootstrap là bốc ngẫu nhiên 10.000 lần. Hai script cùng seed nhưng duyệt các cụm feature theo thứ tự khác nhau, nên mỗi lần bốc ra cụm khác. Hai thứ tự đều đúng giao thức. Đổi thứ tự của Duy cho giống Việt thì ra đúng 0,3684. Mức lệch nhỏ hơn 1/38, cả hai khoảng đều không chứa 0, nên kết luận không đổi.

## 1. Số chính (38 cặp, 13 cụm feature)

| Chỉ số | Duy | Việt | Khớp |
|---|---|---|---|
| Pass control / gates | 33/38 / 38/38 | 33/38 / 38/38 | khớp |
| KC_ngoài control / gates | 15/38 / 24/38 | 15/38 / 24/38 | khớp |
| Hiệu KC_ngoài (gates − control) | +9/38 = +0,2368 | +9/38 = +23,68 điểm | khớp |
| Chênh theo cặp (+1 / 0 / −1) | 9 / 29 / 0 | 9 / 29 / 0 | khớp |
| Hoán dấu cụm, chính xác | 7/13 cụm khác 0; p = 0,015625 | 7 cụm; p = 2/128 = 0,015625 | khớp |
| KTC 95% bootstrap cụm trong project | [+0,1111; +0,3667] | [+11,11; +36,84] điểm | **cận trên khác**, xem mục 2 |
| Kết luận theo luật viết trước | có bằng chứng cải thiện KC_ngoài | có bằng chứng cải thiện KC_ngoài | khớp |

## 2. Chỗ khác: cận trên KTC 0,3667 so với 0,3684

Cả hai script đều làm đúng giao thức mục 6: bootstrap cụm feature trong từng project, 10.000 lần, `random.Random(20261207)`, thứ hạng 250 và 9750. Chỗ khác duy nhất là thứ tự duyệt cụm trong mỗi project khi bốc mẫu:

- Duy: theo thứ tự xuất hiện trong `heldout.ids`.
- Việt: theo tên file feature đã sắp xếp.

Cùng seed nhưng duyệt cụm theo thứ tự khác thì bốc ra mẫu khác. Kiểm lại: cho `kiem_chung.json` của Duy sắp cụm theo tên như Việt thì ra đúng [0,1111; 0,3684]. Giao thức không quy định thứ tự này, nên cả hai đều hợp lệ. Độ lệch (0,0017, chưa tới 1/38) chỉ là sai số Monte Carlo và không đổi kết luận: cả hai khoảng đều không chứa 0. **Đề nghị:** báo cáo dùng số của Việt ([+11,11; +36,84]) vì `ket_qua.md` là nguồn chính, và thêm một câu ghi rằng KTC phụ thuộc thứ tự duyệt cụm ở mức thập phân thứ ba.

## 3. Chỉ số phụ đã đối chiếu

| Chỉ số | Duy | Việt | Khớp |
|---|---|---|---|
| KC toàn bộ G_i control / gates | 15/38 / 24/38 | 15/38 / 24/38 | khớp |
| Recall ngoài mẫu, trung bình trên test pass | 0,8235 (n=33) / 0,9705 (n=38) | 82,35% (n=33) / 97,05% (n=38) | khớp |
| Theo project, KC_ngoài | python-docx 7 → 12; algorand-sdk 8 → 12 | 7 → 12; 8 → 12 | khớp |
| Số cặp instance–mutant đã chấm full | 3069 / 3227 (đếm dòng `mutation.jsonl`) | 3069 / 3227 | khớp |
| Độ nhạy 40 cặp (2 ID loại tính 0 ở cả hai nhánh) | +9/40 = +0,2250 | không báo | Duy thêm, chỉ mô tả |

Duy không kiểm độc lập các phần sau: chi phí token và BA (mục 4 của `ket_qua.md`), số cổng 2 và 4 trước khi sửa, báo động giả (mục 3). Các phần này lấy từ log vận hành mà script của Duy không đọc.

## 4. Chạy script của Việt

`ket_qua.md` mục 6 ghi "chưa chạy end-to-end script trên checkout đầy đủ". Duy đã chạy `python3 -B work/WS6-viet/xac_nhan/analyze_final.py` trên worktree tạm (nhánh `ws6-viet` `06afcf5` gộp với `main` `c81432e`): rc 0, ra `n` 38, `delta` 0,23684, `p` 0,015625, `ci95` [0,1111; 0,3684]. Các số này khớp với `ket_qua.md`. Việt vẫn cần tự chạy trên máy mình như đã ghi.

## 5. Kết luận đối chiếu

Số chính của BG-09 khớp giữa hai người tính độc lập: 9/38, p = 0,015625, cùng kết luận. Khác duy nhất là cận trên KTC ở thập phân thứ ba, đã giải thích ở mục 2. Đề nghị `ket_qua.md` dẫn tới biên bản này thay dòng "chờ Duy đối chiếu".

## AI

Claude Code (Opus 5.5) so số, tìm nguyên nhân lệch KTC và soạn biên bản. Duy duyệt.
