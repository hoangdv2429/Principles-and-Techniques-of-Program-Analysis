# BG-15 · Đóng góp và khai báo AI của Hào (nháp)

Người làm: Đoàn Chính Hào · Nháp 07/12/2026, cập nhật 12/12/2026 và 14/12/2026 · AI (Claude Code) soạn từ `README.md` và `DECISIONS.md` theo yêu cầu của Hào. **Hào sửa cho đúng thực tế trước khi gửi Duy** (gom vào `work/WS7-duy/credit.md`).

Ghi theo BAN_GIAO BG-15: ghi đúng thực tế, kể cả việc không làm; người chỉ duyệt nhãn không đứng tên ở vai trò "phân tích".

## Vai trò (CRediT)

| Vai trò | Việc cụ thể | Phần AI làm |
|---|---|---|
| Investigation (điều tra) | Rà soát PRD 5 repo DevBench, đọc lại từng chỗ mơ hồ và mâu thuẫn (Việc 1) | AI tóm tắt PRD, tách yêu cầu, gợi ý chỗ mơ hồ |
| Methodology (phương pháp), phần case study | Tiêu chí chọn repo; quy ước mức ánh xạ và nhãn `dac_ta_dung_prd` | AI đề xuất thang độ rõ, điểm, quy ước nhãn; Hào duyệt (22/11, 26/11) |
| Data curation (dữ liệu) | Đầu vào cho công cụ BA của idcenter, java_heap (Việc 3) | AI viết dòng giới thiệu và script chép PRD |
| Software (phần mềm) | 52 phương thức JUnit, `run.sh`, `parse_rq1.py`, `bao_cao/so_lieu.py` | AI viết mã; Hào kiểm nghĩa từng JUnit |
| Validation (kiểm chứng) | Kiểm nghĩa 52 JUnit so với ca UT gốc; duyệt nhãn; đối chiếu bản của mình với số chính thức của Lưu (khớp 52/52) | AI đối chiếu từng JUnit với đặc tả và PRD |
| Writing, original draft (viết bản đầu) | Chương 6 phần DevBench (mục 6.3) và BG-10 (mục 6.4, từ phiếu P1 16/12); chương 1 cùng Lưu (mục 1.3 từ bảng hiện trạng của Lưu); slide và lời nói bảo vệ phần của Hào; phần tiếng Anh của bài báo (bối cảnh công ty, DevBench, đánh giá tại bộ phận); hồ sơ triển khai `Industrial_Evaluation/` và phụ lục nguồn của chương 1, mục 6.3, 6.4 (19/12) | AI soạn nháp chương 6 (07/12, 16/12), chương 1 (09/12, 11/12), slide và phần tiếng Anh (16/12), bản sửa theo biên bản ký và bản dọn mã nội bộ, `Industrial_Evaluation/` và `kiem_so.py` (19/12); Hào duyệt |
| Visualization (hình) | Hình và bảng TO-BE (BG-07); đối chiếu hình AS-IS của Lưu với TO-BE và bảng mã hoá; sửa TO-BE theo vòng review UT code của AS-IS bản 13/12 (14/12); Hình 1.2 bằng TikZ cho báo cáo (15/12) | AI dựng hình TO-BE (07/12, 11/12, sửa 14/12, TikZ 15/12) và bảng đối chiếu (11/12); Hào duyệt |
| Formal analysis (phân tích), BG-07 | **Không ghi** cho mã hoá biên bản phỏng vấn: mã do AI đề xuất cho từng đơn vị, Hào duyệt và sửa từng mã (12/12); theo BG-15, người chỉ duyệt nhãn không đứng tên "phân tích" | AI tách biên bản thành 27 đơn vị, đề xuất mã định trước, mã cho từng đơn vị và nháp 6 chủ đề; Hào duyệt |
| Project administration (điều phối), BG-10 | Chủ trì gói đánh giá cho người dùng bộ phận: phiếu, quy tắc chọn ca (duyệt 12/12, trước báo cáo kết quả tổng hợp), gói gửi P1 (14/12, PR #85) | AI soạn nháp phiếu và quy tắc chọn ca (11/12), nháp trang giải thích của gói (14/12); Hào duyệt |
| Software (phần mềm), BG-10 | `pilot/chon_ca.py` (chọn ca theo quy tắc đã duyệt, chạy thử trên dữ liệu giả trước), `pilot/dung_goi.py` (dựng gói, số chép nguyên từ `ket_qua.md` của Việt) | AI viết mã (14/12); Hào duyệt; Việt kiểm phần kỹ thuật của gói |
| Formal analysis (phân tích) | **Không ghi** cho nhãn `dac_ta_dung_prd`: nhãn do AI đề xuất, Hào duyệt | – |

## Việc không làm, trễ hoặc người khác làm

- Việc 5 (slide M2): không làm, Hào quyết định (README WS4).
- Số chính thức của JUnit do Lưu đo (WS5 Việc 4, PR #19); số của Hào là bản đối chiếu.
- Đính chính sau review MR #3 (22/11) do AI máy chính soạn theo yêu cầu của Hoàng; Hào duyệt 26/11.
- Việc 4 khác quy định của TASK.md ở một điểm: nhãn `dac_ta_dung_prd` do AI đề xuất thay vì Hào tự làm; Hào duyệt từng nhãn (ghi ở README WS4).

- BG-07: Hào và Lưu không phỏng vấn; Hoàng phỏng vấn và viết biên bản. **Hình AS-IS chuyển từ Hào sang Lưu ngày 11/12** vì phần của Hào chưa đẩy lên, chưa mở PR khi gần hạn (`DECISIONS.md` 11/12, issue #41); Lưu làm hình, Hào đối chiếu. Bảng mã định trước được commit (`4bec7ac`, 10/12 22:26) sau khi biên bản đã lên `main` (10/12 08:35), và Hào xác nhận đã đọc biên bản trước khi commit, nên bảng mã có thể chịu ảnh hưởng của biên bản (ghi ở `khao_sat/ma_hoa_chu_de.md`).
- BG-07 mã hoá: ban đầu giao Hào làm tay (`DECISIONS.md` 11/12); thực tế AI đề xuất mã cho từng đơn vị, Hào duyệt và sửa từng mã (12/12). Hoàng hỏi lại để Duy ghi `DECISIONS.md` (issue #47).
- BG-10: gói gửi P1 và thu ý kiến do Hoàng làm (thành viên khác không liên hệ bộ phận); Lưu tổng hợp phiếu, Việt trả lời câu hỏi kỹ thuật và kiểm gói. Quy tắc chọn ca lên `main` trước `ket_qua.md`; script chọn ca viết và chạy sau khi đã có số (lịch kéo sớm 14/12), nhưng chạy thử trên dữ liệu giả trước (commit `1c4038f`). Nhóm N4 (cảnh báo giả theo hợp đồng) chưa xác định được vì chưa có nhãn được duyệt.
- PR sửa sau #46 mở trễ: hạn 13/12, mở #76 tối 13/12 sau hai lần nhắc.

## Khai báo AI (một đoạn, dùng cho báo cáo)

Hào dùng Claude Code (Anthropic) để tóm tắt PRD, đề xuất thang và điểm độ rõ, dịch ca UT sang JUnit, viết script đo và đếm, đề xuất nhãn `dac_ta_dung_prd`, soạn nháp chương 6 phần DevBench và chương 1, dựng hình TO-BE và bảng đối chiếu với hình AS-IS của Lưu, đề xuất bảng mã định trước, mã cho từng đơn vị biên bản phỏng vấn và nháp chủ đề, soạn nháp phiếu đánh giá cho người dùng bộ phận, và viết script chọn ca, dựng gói BG-10. Hào đọc lại PRD, duyệt từng điểm, từng nhãn và từng mã, kiểm nghĩa từng JUnit, và chịu trách nhiệm cho kết quả cuối. Mọi con số do script trong `work/WS4-hao/` sinh ra và chạy lại được.
