# Phân công nhóm M3, đề tài 1TT

Cập nhật 20/11/2026; bổ sung 07/12/2026. File này ghi ai làm gì, ở đâu, hạn khi nào.

**Từ 08/12/2026:** Lê Hoàng Duy điều phối nhóm thay Hoàng. Việc và hạn của giai đoạn cuối (08–28/12) nằm ở `BAN_GIAO.md` mục 4; bảng "Việc và hạn" dưới đây là của giai đoạn trước, giữ để tra cứu. Việc chi tiết của từng người nằm trong `work/WS<n>-<tên>/TASK.md`. Quy tắc cho AI nằm trong `AGENTS.md`. Trạng thái từng việc được cập nhật ở buổi họp, không ghi ở đây.

## Người, thư mục, nhánh

| Người | Phần | Thư mục | Nhánh | Trình bày ở M2 (25/11) |
|---|---|---|---|---|
| Đỗ Việt Hoàng | WS1 · điều phối, máy chính (chấm mutation), gộp nhánh, báo cáo tổng | `work/WS1-hoang/` | `ws1-hoang` | Mở đầu, kết luận |
| Trần Tuấn Việt | WS6 · máy chạy thứ hai, E2 | `work/WS6-viet/` | `ws6-viet`; lô chạy: `<lô>-zeki` | Chạy trên máy thứ hai, thiết kế E2 |
| Nguyễn Thị Thu Hiền | WS2 · tài liệu và thống kê, rà soát 1 | `work/WS2-hien/` | `ws2-hien` | Related work, nguyên nhân lượt trượt |
| Đinh Thuỳ Anh | WS3 · chất lượng đặc tả UT, rà soát 2 | `work/WS3-thuyanh/` | `ws3-thuyanh` | Đặc tả UT của công cụ thêm được gì |
| Lê Hoàng Duy | WS7 · số liệu vận hành, độ ổn định; điều phối từ 08/12 | `work/WS7-duy/` | `ws7-duy` | Hiệu quả triển khai, mức dao động |
| Đoàn Chính Hào | WS4 · case study DevBench | `work/WS4-hao/` | `ws4-hao` | Case study DevBench |
| Ngô Văn Tấn Lưu | WS5 · dữ liệu nền DevBench, mẫu báo cáo | `work/WS5-luu/` | `ws5-luu` | Dữ liệu nền DevBench |

## Cách làm

1. Clone repo, tạo nhánh của mình: `git switch -c ws<n>-<tên>`.
2. Mở Claude Code hoặc Codex ở thư mục gốc repo. AI tự nạp `AGENTS.md`. Bảo nó: "Đọc `work/WS<n>-<tên>/TASK.md` và làm việc 1."
3. Tự kiểm tra kết quả trước khi commit. Bạn đứng tên phần này, không phải AI.
4. Commit bằng tài khoản GitHub của mình, push nhánh, mở PR vào `main`. Trong PR ghi: đã làm gì, kiểm tra thế nào, AI làm phần nào.
5. Hoàng (từ 08/12: Duy) kiểm tra rồi gộp bằng merge commit. Có nhận xét thì sửa trên cùng nhánh.

## Việc và hạn

| Hạn | Việc | Người | Cần có trước |
|---|---|---|---|
| 20/11 tối | Chấm mutation A+ mẫu vừa, lượt 1 | Máy chính | – |
| 21/11 | Họp khởi động 30 phút | Hoàng | – |
| 21/11 | Điền sheet ý hiểu 3 paper, xác nhận nhận việc | Lưu | – |
| 21/11 | Viết `results/Aplus2/README.md` | Việt | – |
| 21/11 | Chạy lô `aplus2r2` theo `HANDOFF.md` (chỉ sinh test) | Việt | – |
| 22/11 | Dàn ý related work | Hiền | – |
| 22/11 | Giao thức phân tích E2, chốt trước khi xem kết quả E2 | Hiền | `results/E2/README.md` |
| 22/11 | Rà soát thiết kế E2, rồi chạy lô `e2` (chỉ sinh test) | Việt | – |
| 22/11 | Bộ mã hoá ca UT; mã hoá xong `tbl-cell-access` | Thuỳ Anh | – |
| 22/11 | Bảng vận hành v1 | Duy | – |
| 22/11 | Đọc PRD của 5 repo DevBench, chấm độ rõ | Hào | – |
| 23/11 | Build 5 repo DevBench, bảng dữ liệu nền | Lưu | – |
| 23/11 | Chọn repo case study, viết đầu vào cho công cụ BA | Hào | Bảng của Lưu |
| 23/11 | Kiểm chứng độc lập độ ổn định 2 lượt E1 | Duy | – |
| 23/11 | Rà soát độc lập phân tích A+ | Hiền | A+ chấm xong |
| 24/11 | So A+ với mức dao động giữa 2 lượt của A | Duy | A+ chấm xong |
| 24/11 | Mã hoá hết 86 ca UT của pilot | Thuỳ Anh | Bộ mã hoá |
| 24/11 | 1–2 slide và lời nói phần mình, đặt ở `work/WS<n>-<tên>/m2/` | Cả nhóm | – |
| 24/11 | Ghép slide M2, tập dượt một lượt | Hoàng | Slide từng người |
| 25/11 | Báo cáo M2, mỗi người trình bày phần mình | Cả nhóm | – |
| 26/11 | Mẫu Word báo cáo theo quy cách của trường | Lưu | – |
| 28/11 | Mã hoá đặc tả UT của A+ mẫu vừa | Thuỳ Anh | Bộ mã hoá |
| 30/11 | Phân loại nguyên nhân lượt trượt (E1 2 lượt và A+) | Hiền, Thuỳ Anh rà soát | – |
| Khi Việt đẩy nhánh | Chấm A+ lượt 2 và E2 | Máy chính | Nhánh của Việt |
| Khi Hào gửi đầu vào | Chạy công cụ BA trên PRD repo DevBench | Việt | Đầu vào của Hào |
| Khi có đặc tả UT | Chuyển ca UT thành JUnit; đo biên dịch, chạy, đạt, JaCoCo | Hào, Lưu | Đặc tả UT của repo |
| Chờ ngày nộp | Viết mục báo cáo của mình theo mẫu | Mỗi người | Mẫu báo cáo |

## Để đóng góp của từng người hiện rõ

- Repo: commit bằng tài khoản của mình, trên nhánh của mình, vào thư mục của mình; PR được gộp bằng merge commit. Hoàng không commit thay.
- Mỗi sản phẩm có `README.md`: người làm, ngày, đầu vào, cách chạy lại, AI làm phần nào.
- M2: mỗi người nói 2–3 phút về phần của mình.
- Báo cáo và bài arXiv có bảng đóng góp theo vai trò (ý tưởng, phương pháp, chạy thí nghiệm, phân tích, kiểm chứng, viết). Mỗi người tự ghi, cả nhóm xác nhận.
- Họp 15 phút hai lần mỗi tuần, mỗi người báo ba dòng: đã làm, sẽ làm, đang vướng. Biên bản ở `work/WS1-hoang/hop/` (từ 08/12: `work/WS7-duy/hop/`, Duy chủ trì).
- Trễ hạn thì báo trong nhóm. Việc trễ được chuyển người và ghi lại, không âm thầm làm hộ.
