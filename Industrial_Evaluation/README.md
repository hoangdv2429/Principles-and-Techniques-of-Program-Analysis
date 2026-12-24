# Industrial_Evaluation · Hồ sơ triển khai tại bộ phận

- **Người làm:** Đoàn Chính Hào (WS4). **Ngày:** 19/12/2026.
- **Đầu vào:** biên bản phỏng vấn ẩn danh và trả lời bổ sung (Hoàng); mã hoá chủ đề và TO-BE (Hào); hiện trạng và AS-IS (Lưu); case study DevBench (Hào, số đo của Lưu); lượt xác nhận bộ kiểm chứng và lần chạy lại của P1 (Việt); luật cổng 1 UTQ-01 (Hoàng, Thuỳ Anh); phiếu của P1 (Hoàng nhận, Lưu tổng hợp); biên bản ghi nhận ký ngày 18/12/2026 (bản ẩn danh ở `Confirmation/README.md`). Đường dẫn từng nguồn ghi trong từng tệp.
- **Cách chạy lại:** thư mục này không tính số mới. Mọi số chép từ tệp nguồn; `python3 -I -B Industrial_Evaluation/kiem_so.py` kiểm từng số có trong hồ sơ và có đúng trong tệp nguồn. Số gốc chạy lại bằng script của từng nguồn (ghi ở `thu_nghiem.md`).
- **Dùng trong:** báo cáo chương 1, mục 6.3, 6.4 và 8.5; bài báo, mục *Industrial Context* và *Industrial Evaluation*.
- **Quy ước:** đối tác gọi là "công ty" và "bộ phận", công cụ gọi là "công cụ BA tạo sinh". Không ghi tên công ty, tên công cụ, tên người hay đường dẫn repo của công cụ. P1 là người phát triển chính công cụ, P2 là người tập trung vào kiểm thử giao diện.

## Mục lục

| Tệp | Nội dung |
|---|---|
| [`khao_sat.md`](khao_sat.md) | Khảo sát: phỏng vấn 09/12, trả lời bổ sung 14/12, mã hoá chủ đề, bốn chỉ số hiện trạng |
| [`as_is_to_be.md`](as_is_to_be.md) | Quy trình hiện tại (AS-IS) và quy trình đề xuất với bộ kiểm chứng 4 cổng (TO-BE) |
| [`thu_nghiem.md`](thu_nghiem.md) | Thử nghiệm trên benchmark công khai: DevBench, lượt xác nhận cổng 2 và 4, luật cổng 1, lần chạy lại của P1 |
| [`danh_gia.md`](danh_gia.md) | Ý kiến ban đầu của bộ phận: phiếu của P1, ý của P2, biên bản ghi nhận ký 18/12 |
| [`pham_vi_bien_ban.md`](pham_vi_bien_ban.md) | Nửa trang giải thích phạm vi mức áp dụng trong biên bản 18/12, gửi thầy kèm bản gốc (Hoàng điền xong ngày 24/12) |
| [`nhat_ky.md`](nhat_ky.md) | Nhật ký triển khai theo ngày, mỗi dòng kèm minh chứng |
| [`kiem_so.py`](kiem_so.py) | Kiểm mọi số trong hồ sơ với tệp nguồn |

## Tự xếp mức triển khai

Thông báo của học phần chia bốn mức triển khai và yêu cầu kết luận đúng với mức đã làm. Nhóm tự xếp như sau, theo bản ký của biên bản ghi nhận (`Confirmation/README.md`).

| Mức | Tự xếp | Căn cứ |
|---|---|---|
| 1. Dùng dữ liệu, mã nguồn của doanh nghiệp | **Không** | Tài liệu yêu cầu, thiết kế và mã của bộ phận thuộc thoả thuận bảo mật. Biên bản xác nhận nhóm chỉ dùng repo mã nguồn mở công khai. |
| 2. Thực nghiệm có kịch bản trong môi trường doanh nghiệp | **Chưa đủ căn cứ** | P1 tự chạy lại CLI của bộ kiểm chứng ngày 16/12, trên máy khác máy chính (Python 3.15.3), nhưng trên dữ liệu công khai của lượt xác nhận và chỉ nhập lại kết quả có sẵn. Hồ sơ không ghi môi trường chạy. Nhóm không làm thí nghiệm trên dự án của công ty vì thoả thuận bảo mật. |
| 3. Người dùng thực tế tham gia | **Có, ở quy mô một người** | P1 cho ý kiến ban đầu về gói kết quả bằng phiếu (16/12) và tự chạy lại CLI (16/12). Phỏng vấn có hai người (09/12); P2 góp thêm một ý ngày 17/12. |
| 4. Tích hợp vào quy trình đang vận hành | **Bộ phận xác nhận, phạm vi hẹp** | Trưởng bộ phận ký biên bản ngày 18/12/2026, chọn mức "đã hoặc đang áp dụng vào quy trình", tính từ 15/12/2026. Phạm vi trong biên bản: chỉ **cổng 1** có mã trong công cụ, ở mức gợi ý cho người review; cổng 2, 3 và 4 mới có đặc tả và đề xuất vị trí trong quy trình, kèm kết quả thực nghiệm của cổng 2 và cổng 4. Các thay đổi nằm trong một PR của repo công cụ; tới 18/12/2026 chủ repo chưa gộp PR này, ngày 24/12/2026 chủ repo đã gộp phần dùng được vào nhánh chính. |

**Câu kết luận dùng chung** (báo cáo, slide, bài báo): bộ phận tự đánh giá mức "đã hoặc đang áp dụng vào quy trình" từ 15/12/2026, trong phạm vi cổng 1 ở mức gợi ý; cổng 2–4 mới là đặc tả và đề xuất. Không viết "cả bốn cổng đã áp dụng". Mức áp dụng là ý kiến của bộ phận, không phải số đo hiệu quả trên dự án của công ty: thời gian review và số cảnh báo đúng trên một module của công ty vẫn chưa đo.

**Khi nào sửa bảng này:** ngày 24/12/2026 đã sửa câu về PR ở mức 4, cùng mục 1.6, 6.1.6, 6.4.4 và 8.5 của báo cáo, vì chủ repo công cụ đã gộp. Nếu có thử nghiệm trên module của công ty thì xếp lại mức 2.

## Tóm tắt

Đề tài làm cùng một bộ phận đang phát triển công cụ BA tạo sinh. Vì thoả thuận bảo mật, mọi thí nghiệm chạy trên benchmark công khai. Nhóm khảo sát quy trình qua một buổi phỏng vấn chung với hai người và một vòng hỏi bổ sung, vẽ AS-IS, rồi đề xuất TO-BE chèn bộ kiểm chứng 4 cổng giữa đặc tả UT và test do agent sinh, giữ nguyên hai vòng review. Thử nghiệm gồm case study DevBench (đặc tả UT từ PRD văn xuôi), lượt xác nhận cổng 2 và 4 trên 38 cặp, và luật gợi ý cổng 1 đưa vào công cụ. Người phát triển chính công cụ cho ý kiến ban đầu về gói kết quả (một người, L1–L4 = 5, 5, 4, 5) và tự chạy lại CLI ra đúng số tham chiếu. Trưởng bộ phận ký biên bản ghi nhận ngày 18/12/2026, với phạm vi áp dụng như bảng trên.

## Giới hạn chung

- Một người đánh giá (P1), cũng là người phát triển công cụ, nên có lợi ích gắn với công cụ.
- Phỏng vấn một buổi chung; biên bản là ghi chép của người phỏng vấn, không có câu trích nguyên văn.
- Hoàng vừa là người phỏng vấn, vừa nhận phiếu, vừa là nguồn [H], vừa viết luật UTQ-01, nên các ý [H] là hiểu biết nội bộ của một người có lợi ích gắn với kết quả.
- Không có số đo hiệu quả trên dự án của công ty.

## Phần dùng AI

Claude Code soạn các tệp trong thư mục này ngày 19/12/2026 theo yêu cầu của Hào, từ các tệp nguồn đã có trên `main` (đã duyệt), và viết `kiem_so.py`. AI không tính số mới và không đọc dữ liệu E2, E2ctrl. Hào đọc, đối chiếu với nguồn và duyệt trước khi mở PR.
