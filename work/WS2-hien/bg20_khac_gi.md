# BG-20 · Bảng "đề tài khác gì" so với 5 công trình gần nhất

Người làm: Nguyễn Thị Thu Hiền · Ngày: 11/12/2026; cập nhật 12/12/2026 · Việc: BG-20 (`BAN_GIAO.md`, hạn 15/12) · Trạng thái: đã kiểm lại 5/5 ô, Hiền duyệt 12/12/2026. Bảng đặt ở cuối chương 2.

Năm công trình đối chiếu: Req2Test-Bench \cite{qi2026req2test}, Konstantinou và cộng sự \cite{konstantinou2024oracles}, TestGen-LLM \cite{alshahwan2024testgen}, ACH của Meta \cite{harman2025mutation}, SWT-Bench \cite{mundler2024swtbench}.

| Tiêu chí | Req2Test-Bench | Konstantinou et al. | TestGen-LLM | ACH (Meta) | SWT-Bench | Đề tài |
|---|---|---|---|---|---|---|
| **Đầu vào** | Kịch bản Gherkin + chữ ký hàm (thân hàm bị che) | Mã nguồn hàm + tài liệu | Test người viết có sẵn + mã nguồn | Mã nguồn + mutant theo một vấn đề quan tâm | Issue thật + repo | Kịch bản Gherkin + đặc tả UT của công cụ BA (A+); nhánh A giấu code, nhánh B thấy code |
| **Oracle** | Agent tự viết assertion; chấm bằng test gốc | LLM sinh/phân loại oracle (ngoại lệ, assertion) | Giữ oracle của test có sẵn, sinh thêm test | Test sinh ra phải diệt mutant | Test vàng của bản sửa | Lấy từ kịch bản; E2 đo việc oracle chép hành vi code lỗi |
| **Cách đo** | Pass và kill-completeness trên mutant của test gốc | Độ chính xác oracle + khả năng bắt lỗi thật | Build, pass, coverage | Số mutant bị diệt, số test, chi phí | Tỷ lệ tái hiện issue + thay đổi coverage; test làm bộ lọc bản sửa | Pass@1, KillComplete@1, tỷ lệ theo khâu, tỷ lệ chép lỗi, chi phí cổng |
| **Có đo trên code có lỗi?** | Có mutant, không có lỗi thật | Có (hành vi thực tế vs mong đợi) | Không (cải thiện coverage) | Có mutant sinh theo vấn đề, không phải lỗi thật | Có (issue và bản sửa thật) | Có: E2 và y1-mo-rong cài mutant; E2 đo oracle chép lỗi (0/30 ca) |
| **Bối cảnh công nghiệp?** | Không (8 dự án mã nguồn mở) | Không (24 repo Java) | Có (Meta, Instagram/Facebook) | Có (Meta, 7 nền tảng) | Không (repo GitHub) | Chưa có kết quả. BG-10 (1 người phát triển công cụ tại bộ phận, trên benchmark công khai): gói gửi 15/12, hạn phiếu 10:00 18/12 |
| **Khác đề tài ở đâu** | Cùng benchmark, nhưng chỉ một chế độ thông tin và không có đặc tả UT | Oracle sinh từ code, không từ yêu cầu; không có bộ cổng | Bắt đầu từ test có sẵn, không từ kịch bản | Mutation dẫn hướng sinh test; đề tài dùng mutation để chấm | Có bản sửa đúng và test vàng; đề tài không có | Chuỗi yêu cầu → đặc tả UT → test, có 4 cổng và đo chi phí; kết quả âm vẫn báo |

> **Ghi chú ô E2 (0/30):** 0/30 là vì không có test nào trượt trên code đúng, nên chưa có ca để xét chép lỗi — không phải đã kiểm được oracle. Xem `e2_results.md`.

## Cách đọc bảng

- **Cột "Oracle" là chỗ khác biệt lớn nhất.** Req2Test-Bench và đề tài cùng lấy kịch bản làm chuẩn, nhưng đề tài có thêm đặc tả UT do công cụ BA sinh và đo riêng hiện tượng oracle chép hành vi code lỗi (E2). Konstantinou, TOGA và TestPilot sinh oracle từ code, nên không trả lời được câu hỏi "kịch bản là chuẩn thì oracle đổi thế nào".
- **Cột "Có đo trên code có lỗi" tách hai nhóm.** TestGen-LLM và SWT-Bench không cài lỗi vào code; ACH dùng mutant theo vấn đề; chỉ Konstantinou và đề tài so trực tiếp hành vi mong đợi với hành vi thực tế.
- **Cột "Bối cảnh công nghiệp" là điểm yếu của đề tài.** Meta có hai báo cáo triển khai thật; đề tài chưa có kết quả đánh giá của 1 người phát triển công cụ trên benchmark công khai (BG-10: gói gửi ngày 15/12, hạn phiếu 10:00 18/12), nên báo cáo phải gọi đúng tên, không gọi là "triển khai tại doanh nghiệp".
- **Cột cuối trả lời câu hỏi của giảng viên:** đề tài không cạnh tranh về quy mô công nghiệp, mà bổ sung phần đo lường: tách khâu hỏng, đo oracle chép lỗi, và lượng hoá chi phí của bộ kiểm chứng.

## Đã kiểm

1. 5/5 bài đã có tóm tắt ở `related_work.md` nhóm 10 (Konstantinou, TestGen-LLM, SWT-Bench do Thuỳ Anh gửi 12/12/2026; Req2Test-Bench và ACH đã có từ trước). AI đối chiếu lại từng ô với tóm tắt/abstract ngày 12/12/2026: số của Req2Test-Bench (5.086 instance; 82,8% pass; 33,8% kill-complete), TestGen-LLM (75/57/25/73), TestPilot (70,2/52,8 trên 25 gói npm), ACH (10.795 lớp; 9.095 mutant; 571 test) và Konstantinou (24 repo Java) đều khớp. Hiền duyệt 12/12/2026.
2. Bảng đã chèn vào `bao_cao/ch2.md` mục 2.6, đánh số Bảng 2.2 (sau khi thêm mục 2.1 và Bảng 2.1 về từ khoá ngày 15/12/2026).
3. Nếu Duy đổi câu chữ C1–C4 thì bảng vẫn giữ, chỉ sửa cột cuối cho khớp.
