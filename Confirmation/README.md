# Biên bản ghi nhận của bộ phận (bản ẩn danh)

- **Người làm:** Đỗ Việt Hoàng (WS1). **Ngày:** 18/12/2026.
- **Đầu vào:** bản ký của biên bản ghi nhận (bản giấy có tên đơn vị, tên người ký và chữ ký, không đưa vào repo); bản nháp Hoàng soạn ngày 17/12/2026 (để ngoài repo vì có tên thật).
- **Cách chạy lại:** tệp này không tính số nào. Các số mà biên bản nhắc tới lấy từ kết quả lượt xác nhận; chạy lại bằng `python3 -I -B work/WS1-hoang/bao_cao/ch8_so.py --check` (bảng số ở `work/WS1-hoang/bao_cao/ch8_so.md`, mục "RQ4 · BG-09").
- **Dùng trong báo cáo:** chương 8, mục 8.5.

## Tình trạng

| Mục | Tình trạng |
|---|---|
| Ngày ký | **18/12/2026** |
| Người ký | Trưởng bộ phận (tên, chức vụ và đơn vị ghi trên bản gốc) |
| Các ô được tích | Mức cao nhất ở cả ba chỗ có ô: ý 4, khả năng áp dụng, đồng ý công bố |
| Bản gốc | Gửi riêng cho giảng viên qua kênh riêng, trước 23:00 24/12/2026. Không đưa vào repo, bản arXiv hay slide |

## Nội dung (đã ẩn danh)

Tên biên bản: *Biên bản ghi nhận triển khai và đóng góp cho quá trình phát triển quy trình AI tại bộ phận*, gửi giảng viên phụ trách học phần IT5440.

- **Nhóm và đề tài:** nhóm M3, lớp IT5440, đề tài 1TT.
- **Thời gian:** tháng 11 đến tháng 12/2026. Phỏng vấn bộ phận ngày 09/12/2026. Người dùng của bộ phận đánh giá và chạy thử ngày 16/12/2026.
- **Sản phẩm được đánh giá:** các quality gate (bộ kiểm chứng test) đi kèm công cụ BA tạo sinh, cùng kết quả thực nghiệm của nhóm.

**Bộ phận xác nhận:**

1. Công cụ BA tạo sinh (quy trình AI sinh tài liệu thiết kế và đặc tả kiểm thử) là sản phẩm đang được bộ phận phát triển. Bộ phận đồng ý để nhóm thử nghiệm công cụ cho mục đích nghiên cứu.
2. Nhóm chỉ dùng repo mã nguồn mở công khai (Req2Test-Bench, DevBench), không dùng tài liệu hay mã nguồn của bộ phận và khách hàng (NDA).
3. Bộ phận đã xem các kết quả chính của nhóm: so sánh test sinh ra khi có và không có đặc tả UT của công cụ; đặc tả UT thường lặp lại bảng Examples của kịch bản; đề xuất bộ kiểm chứng 4 cổng đặt sau công cụ. Ở lượt xác nhận 38 ca trên dữ liệu công khai, khi dùng cổng 2 và cổng 4, số ca có test bắt được mọi lỗi cài mà test gốc của dự án bắt được tăng từ 15 lên 24, với khoảng 63% token nhiều hơn. Một người phát triển công cụ của bộ phận đã tự chạy lại phần kiểm ngoại tuyến và ra đúng số của nhóm.
4. ☑ Bộ phận đồng ý góp ý và đánh giá kết quả lượt thử nghiệm xác nhận bộ kiểm chứng (tháng 12/2026).

**Ý kiến của bộ phận về khả năng áp dụng:**

- ☑ Đã hoặc đang áp dụng vào quy trình
- ☐ Sẽ xem xét áp dụng
- ☐ Cần thử nghiệm thêm
- ☐ Chưa phù hợp

Mức "đã hoặc đang áp dụng" tính từ ngày 15/12/2026, khi kết quả của quality gate được ghi vào repo công cụ (commit `eeb6b36`). Cổng 1 đã có mã trong công cụ, ở mức gợi ý cho người review. Cổng 2, 3 và 4 có đặc tả và đề xuất vị trí trong quy trình, kèm kết quả thực nghiệm của cổng 2 và cổng 4.

**Công bố:** ☑ Bộ phận đồng ý để nhóm công bố số liệu tổng hợp trong báo cáo tiểu luận và bản arXiv, trong đó chỉ gọi đơn vị là "công ty" và "bộ phận", không nêu tên công ty, công cụ, dự án hay khách hàng.

## Đối chiếu với minh chứng trong repo

| Ý trong biên bản | Minh chứng |
|---|---|
| Phỏng vấn bộ phận 09/12/2026 | `work/WS1-hoang/phong_van/bien_ban_phong_van.md` (biên bản phỏng vấn ẩn danh) |
| Người dùng bộ phận đánh giá 16/12/2026 | `work/WS1-hoang/bg10/phieu_p1.md`; mục 6.4 (`work/WS4-hao/bao_cao/ch6_bg10.md`) |
| Người của bộ phận tự chạy lại phần kiểm ngoại tuyến | `work/WS1-hoang/bg10/thu_p1.md`; `work/WS6-viet/gates_offline/replay_p1/summary.json` |
| Lượt xác nhận: 15 lên 24 trên 38 ca, khoảng 63% token nhiều hơn | `work/WS6-viet/xac_nhan/ket_qua.md`; `work/WS1-hoang/bao_cao/ch8_so.md` |
| Cổng 1 có mã trong công cụ, ở mức gợi ý | `work/WS1-hoang/cong1-cong-cu/README.md`; commit `eeb6b36` nằm ở repo công cụ của bộ phận |

## Giới hạn

- **Mức áp dụng là ý kiến của bộ phận.** Nhóm chưa có số đo hiệu quả trên dự án thật của bộ phận, như thời gian review hay số cảnh báo đúng (chương 8, mục 8.4).
- **Tới 18/12/2026, PR chứa commit `eeb6b36` chưa được chủ repo công cụ gộp.** Ngày 24/12/2026, sau khi biên bản được ký, chủ repo gộp phần dùng được của PR vào nhánh chính (Hoàng xác nhận).
- **Chỉ cổng 1 có mã trong công cụ.** Không viết là cả bốn cổng đã chạy trong công cụ.
- **Người đánh giá ở bộ phận chỉ có một người** (P1), cũng là người phát triển công cụ.

## Phần dùng AI

Claude Code (Claude Opus 5.5) trên máy chính soạn tệp này ngày 18/12/2026. Đầu vào là bản nháp biên bản và kết quả ký do Hoàng báo cùng ngày: ký ngày 18/12, mọi ô ở mức cao nhất. AI đã bỏ tên người, tên đơn vị và tên công ty khỏi nội dung. Hoàng duyệt khi gộp.
