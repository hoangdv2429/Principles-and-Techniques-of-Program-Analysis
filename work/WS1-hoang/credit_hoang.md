# BG-15 · Phần CRediT và khai báo AI của Đỗ Việt Hoàng

Người ghi: Đỗ Việt Hoàng · 16/12/2026 · AI máy chính soạn nháp từ `git log`, README các thư mục `work/WS1-hoang/`, `DECISIONS.md` và `BAN_GIAO.md`; Hoàng xác nhận 16/12/2026 (sửa Conceptualization, Methodology, nhận Visualization). Duy gom vào `work/WS7-duy/credit.md` (cột Hoàng) như phần của các thành viên khác.

## 1. Vai trò

| Vai trò | Việc cụ thể | Phần AI làm |
|---|---|---|
| Conceptualization | Chọn đề tài 1TT và hướng đánh giá triển khai tại bộ phận; chốt RQ1–RQ4 (RQ4 về triển khai, duyệt 07/12) và đóng góp C1–C4 (07/12) | Không dùng AI: Hoàng tự viết và chốt |
| Methodology | Thiết kế E1 (A so với B), A+, khung phân tích E2 (`e2-khung.md`); giao thức ý kiến 1 và ý kiến 1 mở rộng (`y-kien-1-2/`, `y1-mo-rong/`); cách chấm KC_ngoài trên G_i \ S_i cho BG-09 (`bg09-may-chinh/`); duyệt giao thức BG-08 (#29) và quyết định cách làm BG-10 (`bg10/quyet_dinh.md`) | Hoàng lên ý tưởng; AI máy chính cụ thể hoá thành giao thức và khung; Hoàng đọc và duyệt từng bản |
| Software | Công cụ chạy và chấm của nhóm (`tools/e1`, `tools/aplus`, `tools/e2`, `tools/overnight`); chấm theo mẫu `bg09-may-chinh/slice_eval.py`; luật UTQ-01 và test trong nhánh spec 45 của công cụ BA tạo sinh (`cong1-cong-cu/`); script số `bao_cao/ch8_so.py`, `bg09-best2/tinh.py` | AI máy chính viết mã và test; Hoàng duyệt phạm vi và chạy lại |
| Validation | Kiểm nhánh trước khi gộp (ba phép kiểm của máy chính, cộng quy tắc 10, 11); chạy lại CLI ngoại tuyến của Việt (#111) trên ba bản Python; đối chiếu phiếu P1 với bản đã gửi | AI chạy kiểm và soạn kết quả; Hoàng quyết gộp |
| Formal analysis | Ý kiến 1 mở rộng (320 cặp, `y1-mo-rong/`); ý kiến 1, 2 bước đầu (`y-kien-1-2/`); hai lần sinh so với bộ cổng (`bg09-best2/`, *sau khi xem số*); quan sát lượt trượt `context.table` (`quan_sat/`); phân tích ca E1 (`phan-tich-ca/`) | AI viết script, chạy và đề xuất nhãn; Hoàng duyệt giao thức và nhãn (45 nhãn M2 ngày 02/12) |
| Investigation | Chạy E1 và E1r2 trên máy chính (sinh test và chấm mutation, `results/E1/README.md`); đóng gói các lô giao thành viên sinh (`HANDOFF.md`) và chấm mutation trên máy chính, gồm toàn bộ BG-09 (50/50 request); phỏng vấn bộ phận (BG-07, 09/12); liên hệ P1 cho BG-10 (tin 1–3, nhận phiếu và kết quả chạy lại CLI) | AI máy chính đóng gói lô, chạy chấm, ghi receipt; phỏng vấn và liên hệ P1 do Hoàng làm |
| Resources | Máy chính và môi trường chấm; tài khoản ChatGPT Plus cho các lượt sinh; quyền thử nghiệm công cụ BA tạo sinh và liên hệ bộ phận; biên bản ghi nhận của bộ phận | – |
| Data curation | Kết quả thí nghiệm trong `results/` (receipt, `RUNINFO.md`, log vận hành); biên bản phỏng vấn ẩn danh (`phong_van/`); phiếu P1 ẩn danh (`bg10/phieu_p1.md`); mã hoá lại 41 ca UT Aplus2 (`recode_Aplus2/`) | AI định dạng và ẩn danh từ ghi chép của Hoàng; **41 ca mã hoá lại do Hoàng gán tay, không dùng AI** |
| Writing – original draft | Chương 8 (`bao_cao/ch8.md`); `BAN_GIAO.md`, `PHAN_CONG.md`, `HANDOFF.md`, `AGENTS.md`; lời nói slide M2; nháp trả lời câu hỏi bảo vệ | AI máy chính soạn nháp; Hoàng duyệt câu chữ (RQ4 chương 8 duyệt 16/12) |
| Writing – review & editing | Góp ý và duyệt chương 8 (mục 8.2, RQ4); góp ý rà soát các PR trước khi gộp (#109 và các PR BG-11) | AI soạn nhận xét; Hoàng quyết |
| Visualization | Slide M2 (`m2/`: slide mở đầu, E1, kết luận; số trên slide do `m2/make_data.py` sinh) | AI máy chính dựng slide và script số; Hoàng duyệt |
| Supervision | Trưởng nhóm: phân công (`PHAN_CONG.md`), duyệt giao thức, nhãn và các quyết định ghi "Hoàng duyệt/quyết" trong `DECISIONS.md` | – |
| Project administration | Điều phối tới 07/12 và bàn giao cho Duy (`BAN_GIAO.md`); lịch nộp và các quyết định 13–15/12 (#54); làm việc với bộ phận về biên bản ghi nhận; nộp báo cáo, bản arXiv và repo công bố | AI soạn lịch, tin nhắc việc; Hoàng quyết và gửi |

Nhận cả 13 vai trò của bảng. Hình của báo cáo do Lưu, Hào, Hiền, Việt làm; Visualization của Hoàng chỉ gồm slide M2.

## 2. Việc làm thay, ngoại lệ, chỗ cần ghi rõ

- 02/12: làm thay Thuỳ Anh Việc 3–6 của WS3 (`thay-thuyanh/`) và thay Hiền mã hoá lại Aplus2 (`recode_Aplus2/`), theo ngoại lệ `DECISIONS.md` 02/12. Bản chính thức của Việc 3–7 là của Thuỳ Anh (PR #25); thư mục của Hoàng chỉ giữ để đối chiếu.
- 14/12: ngoại lệ quy tắc 4, AI máy chính chạy **một** phiên Codex rà soát repo theo yêu cầu của Hoàng (`DECISIONS.md` 14/12). Không phải thí nghiệm, không sinh test.
- `bg10/quyet_dinh.md` bản 13/12 ghi nhầm biên bản "Đã ký"; đã đính chính 16/12 (#119).
- Từ 08/12 máy chính chạy phần việc của Hoàng khi Hoàng vắng (`AGENTS.md`, mục "Máy chính"); các việc đó vẫn do Hoàng đứng tên và duyệt.

## 3. Khai báo AI (một đoạn, dùng cho báo cáo)

Hoàng dùng Claude Code (Anthropic) trên máy chính để đóng gói các lô sinh test, chạy chấm mutation và ghi receipt; viết công cụ chạy và chấm của nhóm, luật UTQ-01 trong nhánh của công cụ BA tạo sinh và các script tính số; cụ thể hoá ý tưởng thí nghiệm của Hoàng thành giao thức; soạn nháp chương 8, tài liệu điều phối và tin nhắn; kiểm nhánh trước khi gộp. Một phiên Codex được dùng một lần để rà soát repo (14/12). RQ1–RQ4 và C1–C4 do Hoàng tự viết và chốt. Hoàng duyệt giao thức, nhãn và câu chữ, tự phỏng vấn bộ phận, tự liên hệ P1 và tự gán tay 41 ca mã hoá lại; Hoàng chịu trách nhiệm cho kết quả cuối. Mọi số trong các thư mục của Hoàng do script trong `work/WS1-hoang/` hoặc `tools/` sinh ra.

Phần máy chính cho mục 4 (khai báo AI chung) của `credit.md`: máy chính (Claude Code trên WSL của Hoàng) đóng gói lô, chấm mutation cho mọi thí nghiệm và BG-09, và chạy phiên Codex rà soát 14/12 theo ngoại lệ quy tắc 4.
