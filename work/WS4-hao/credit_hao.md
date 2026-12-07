# BG-15 · Đóng góp và khai báo AI của Hào (nháp)

Người làm: Đoàn Chính Hào · Nháp 07/12/2026 · AI (Claude Code) soạn từ `README.md` và `DECISIONS.md` theo yêu cầu của Hào. **Hào sửa cho đúng thực tế trước khi gửi Duy** (gom vào `work/WS7-duy/credit.md`).

Ghi theo BAN_GIAO BG-15: ghi đúng thực tế, kể cả việc không làm; người chỉ duyệt nhãn không đứng tên ở vai trò "phân tích".

## Vai trò (CRediT)

| Vai trò | Việc cụ thể | Phần AI làm |
|---|---|---|
| Investigation (điều tra) | Rà soát PRD 5 repo DevBench, đọc lại từng chỗ mơ hồ và mâu thuẫn (Việc 1) | AI tóm tắt PRD, tách yêu cầu, gợi ý chỗ mơ hồ |
| Methodology (phương pháp), phần case study | Tiêu chí chọn repo; quy ước mức ánh xạ và nhãn `dac_ta_dung_prd` | AI đề xuất thang độ rõ, điểm, quy ước nhãn; Hào duyệt (22/11, 26/11) |
| Data curation (dữ liệu) | Đầu vào cho công cụ BA của idcenter, java_heap (Việc 3) | AI viết dòng giới thiệu và script chép PRD |
| Software (phần mềm) | 52 phương thức JUnit, `run.sh`, `parse_rq1.py`, `bao_cao/so_lieu.py` | AI viết mã; Hào kiểm nghĩa từng JUnit |
| Validation (kiểm chứng) | Kiểm nghĩa 52 JUnit so với ca UT gốc; duyệt nhãn; đối chiếu bản của mình với số chính thức của Lưu (khớp 52/52) | AI đối chiếu từng JUnit với đặc tả và PRD |
| Writing, original draft (viết bản đầu) | Chương 6 phần DevBench; chương 1 cùng Lưu | AI soạn nháp chương 6 (07/12); Hào duyệt |
| Visualization (hình) | Hình AS-IS, TO-BE (BG-07) | AI dựng khung TO-BE |
| Formal analysis (phân tích) | **Không ghi** cho nhãn `dac_ta_dung_prd`: nhãn do AI đề xuất, Hào duyệt | – |

## Việc không làm, trễ hoặc người khác làm

- Việc 5 (slide M2): không làm, Hào quyết định (README WS4).
- Số chính thức của JUnit do Lưu đo (WS5 Việc 4, PR #19); số của Hào là bản đối chiếu.
- Đính chính sau review MR #3 (22/11) do AI máy chính soạn theo yêu cầu của Hoàng; Hào duyệt 26/11.
- Việc 4 khác quy định của TASK.md ở một điểm: nhãn `dac_ta_dung_prd` do AI đề xuất thay vì Hào tự làm; Hào duyệt từng nhãn (ghi ở README WS4).

## Khai báo AI (một đoạn, dùng cho báo cáo)

Hào dùng Claude Code (Anthropic) để tóm tắt PRD, đề xuất thang và điểm độ rõ, dịch ca UT sang JUnit, viết script đo và đếm, đề xuất nhãn `dac_ta_dung_prd`, và soạn nháp chương 6 phần DevBench. Hào đọc lại PRD, duyệt từng điểm và từng nhãn, kiểm nghĩa từng JUnit, và chịu trách nhiệm cho kết quả cuối. Mọi con số do script trong `work/WS4-hao/` sinh ra và chạy lại được.
