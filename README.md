# Sinh test từ yêu cầu bằng LLM agent: đặc tả UT và code giúp gì?

Tiểu luận môn IT5440 "Nguyên lý và kỹ thuật phân tích chương trình" (HUST, kỳ 2026.1) · Nhóm M3, đề tài 1TT · Hướng đánh giá triển khai thực tế tại công ty Z.

## Đề tài trong một đoạn

Một LLM agent đọc yêu cầu (kịch bản Gherkin) rồi viết test. Chúng em đo test đó **bắt lỗi** tốt tới đâu, không chỉ là chạy đạt, khi cho agent thêm thông tin:

- **A:** chỉ có yêu cầu, phần code cần kiểm bị che.
- **A+:** như A, cộng đặc tả unit test do công cụ BA tạo sinh của công ty viết từ yêu cầu.
- **B:** thấy toàn bộ code.
- **E2:** như B nhưng code có cài sẵn một lỗi. Test có phát hiện lỗi, hay chép theo lỗi?

Thước đo chính: Pass@1 và KillComplete@1 của benchmark Req2Test-Bench (test đạt **và** diệt mọi mutant mà test gốc diệt được). Phần bổ sung: case study trên 2 repo Java của DevBench.

## Câu hỏi nghiên cứu

| RQ | Câu hỏi | Dữ liệu |
| --- | --- | --- |
| RQ1 | Khi agent chuyển yêu cầu thành test chạy được, test hỏng ở khâu nào trên thang sinh → biên dịch → nối → thực thi → oracle, với tỷ lệ bao nhiêu? | E1, A+, DevBench |
| RQ2 | Thấy code (đúng hoặc có lỗi) và chỉ dẫn "kịch bản là chuẩn" thay đổi Pass, KC, tỷ lệ bắt lỗi cài và tỷ lệ chép lỗi ra sao? | E1 2 lượt, E2, y1-mo-rong |
| RQ3 | Trong các test đã đạt, Pass và độ phủ dự báo KC tới đâu; mutant sống vì test không chạy tới hay chạy tới mà không kiểm? | E1, A+, cổng 4 |
| RQ4 | Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và 2 người phụ trách công cụ ở bộ phận đánh giá khả năng áp dụng ra sao? | Aplus2, Aplus2r2, BG-09, BG-10 |

Giai đoạn cuối (08–28/12/2026): việc theo mã BG-01 đến BG-23 ở [`BAN_GIAO.md`](BAN_GIAO.md), cột trạng thái do Duy cập nhật.

## Tìm gì ở đâu

| Thư mục | Nội dung |
| --- | --- |
| [`Reference/`](Reference/) | Tài liệu tham khảo (29 tài liệu, kèm PDF), thông báo của giảng viên |
| [`Code/`](Code/) | Bản đồ mã nguồn: công cụ chạy thí nghiệm, script phân tích của từng người |
| [`Paper/`](Paper/) | Báo cáo tiểu luận và các phần đã viết |
| [`Presentation/`](Presentation/) | Slide các buổi báo cáo |
| `results/` | Dữ liệu thô của mọi lượt chạy (mỗi thí nghiệm có `README.md`) |
| `tools/` | Script chạy sinh test và chấm mutation |
| `work/WS<n>-<tên>/` | Phần việc của từng thành viên, mỗi thư mục có `README.md` |

Bốn thư mục đầu là mục lục, trỏ tới file thật trong `results/`, `tools/`, `work/`. Giữ nguyên chỗ cũ để mọi script chạy lại được.

## Nhóm

| Thành viên | Phần |
| --- | --- |
| Đỗ Việt Hoàng | Điều phối đến 07/12, máy chính, chấm mutation (WS1) |
| Nguyễn Thị Thu Hiền | Tài liệu, thống kê (WS2) |
| Đinh Thuỳ Anh | Chất lượng đặc tả UT (WS3) |
| Đoàn Chính Hào | Case study DevBench (WS4) |
| Ngô Văn Tấn Lưu | Dữ liệu nền DevBench, mẫu báo cáo (WS5) |
| Trần Tuấn Việt | Máy chạy thứ hai, thiết kế E2 (WS6) |
| Lê Hoàng Duy | Số liệu vận hành, độ ổn định (WS7); điều phối nhóm từ 08/12 |

Phân công chi tiết: [`PHAN_CONG.md`](PHAN_CONG.md). Mọi quyết định có ghi ngày: [`DECISIONS.md`](DECISIONS.md).

## Cách làm việc

- Mỗi người làm trên nhánh `ws<n>-<tên>`, mở PR, gộp bằng merge commit để giữ tác giả từng commit.
- Dùng AI có kiểm soát theo [`AGENTS.md`](AGENTS.md): người phụ trách duyệt mọi nhãn và đứng tên sản phẩm; README mỗi sản phẩm ghi rõ phần nào AI làm.
- Mọi con số trong báo cáo có script chạy lại ra đúng số đó.
- Sinh test: Codex 0.161.0, gpt-6.1-sol (reasoning high), tài khoản ChatGPT Plus; không dùng API trả tiền.
