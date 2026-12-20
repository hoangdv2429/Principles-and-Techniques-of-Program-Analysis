# Khai báo sử dụng công cụ AI (AI Usage Disclosure)

Người tổng hợp: Lê Hoàng Duy (WS7) · Ngày: 17/12/2026 · Phạm vi: toàn bộ nhóm M3 (7/7 thành viên) và máy chính.

Tệp này khai báo minh bạch vai trò của các mô hình và trợ lý AI trong đề tài 1TT, môn IT5440, đồng bộ với Phụ lục A của báo cáo ([`work/WS7-duy/bao_cao/phu_luc_credit_ai.md`](work/WS7-duy/bao_cao/phu_luc_credit_ai.md)) và [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md).

## 1. Phân biệt hai vai trò của AI trong đề tài

1. **Mô hình AI là đối tượng thực nghiệm (không phải trợ lý viết báo cáo):**
   - Agent sinh và sửa mã kiểm thử: `Codex CLI 0.161.0`, model `gpt-6.1-sol`, mức suy luận `high` (tài khoản ChatGPT Plus).
   - Công cụ BA tạo sinh (sản phẩm nội bộ đang phát triển của bộ phận, dùng như hộp đen trên benchmark công khai): cùng model `gpt-6.1-sol`, mức suy luận `medium`.
   - Các mô hình này chạy theo giao thức đóng băng và log vận hành được lưu nguyên trong `results/` và `work/`.
2. **Trợ lý AI hỗ trợ lập trình, xử lý dữ liệu và soạn thảo:**
   - Các thành viên sử dụng trợ lý AI (chủ yếu Claude / Claude Code của Anthropic; riêng Trần Tuấn Việt dùng thêm Codex và ChatGPT; máy Duy dùng thêm Antigravity cho các đợt rà soát cuối) để hỗ trợ viết script phân tích offline, đọc và lọc log, đề xuất nhãn định tính ban đầu, dựng hình/bảng và soạn nháp văn bản.
   - **Máy chính (WSL của Đỗ Việt Hoàng):** Claude Code đóng gói các lô sinh test, chạy chấm mutation cho mọi thí nghiệm và BG-09, kiểm nhánh trước khi gộp; và chạy **một phiên Codex chỉ đọc** ngày 14/12/2026 để rà soát kho mã theo ngoại lệ quy tắc 4 ([`DECISIONS.md`](DECISIONS.md) ngày 14/12 — không phải thí nghiệm, không sinh test, không đổi số liệu).

## 2. Nguyên tắc kiểm soát tính trung thực

- **Không bịa số — tái lập offline 100% cho số liệu thực nghiệm:** mọi số liệu thực nghiệm và thống kê trong báo cáo, bài báo và slide đều do script Python 3 trong kho mã tính lại trực tiếp từ dữ liệu thô và biên nhận chấm mà không gọi LLM (`bash work/WS7-duy/bg14/make_tables.sh` đạt 26/26, 0 tệp đổi; `ch8_so.py --check` rc=0). Riêng các con số ước lượng hiện trạng do đối tác nêu trong phỏng vấn và 4 điểm Likert (`5, 5, 4, 5`) của người phát triển công cụ được chép nguyên văn từ [`bien_ban_phong_van.md`](work/WS1-hoang/phong_van/bien_ban_phong_van.md) và [`phieu_p1.md`](work/WS1-hoang/bg10/phieu_p1.md).
- **Con người duyệt mọi nhãn định tính:** mọi nhãn do AI đề xuất đều có thành viên đứng tên duyệt trước khi chốt (73/73 ca trượt RQ1: Hiền duyệt, Thuỳ Anh rà soát độc lập đồng ý 73/73; 415 ca UT: Thuỳ Anh quyết định bộ mã và duyệt chốt — trong đó 24 ca duyệt từng ca, 391 ca duyệt theo nhóm, 24 ca quan trọng và 9 ca lệch đọc lại từng ca; 45 nhãn M2 `y1-mo-rong`: Hoàng duyệt từng ca; 27 đơn vị biên bản phỏng vấn & 52 ca DevBench: Hào duyệt từng mục; 21 diff candidate BG-09: Việt duyệt từng ca).
- **Đo đồng thuận hoàn toàn thủ công, không dùng AI:** 51 ca mã hoá lại để đo hệ số đồng thuận liên người đánh giá ($\kappa = 0,63$) được Hiền (10 ca pilot) và Hoàng (41 ca mẫu vừa) gán nhãn hoàn toàn bằng tay, không dùng AI và không xem nhãn của Thuỳ Anh.
- **Trách nhiệm học thuật:** mỗi sản phẩm đều có `README.md` ghi rõ phần việc AI hỗ trợ; thành viên đứng tên phần việc tự kiểm mã, chạy lại script, duyệt câu chữ và chịu trách nhiệm cuối cùng.

## 3. Tóm tắt phạm vi sử dụng AI theo từng thành viên

| Thành viên | Công cụ AI sử dụng | Phạm vi AI hỗ trợ | Phần thành viên trực tiếp quyết định và kiểm chứng |
|---|---|---|---|
| **Đỗ Việt Hoàng** (WS1) | Claude Code (máy chính); 2 phiên Codex chỉ đọc để rà soát (14/12 và 20/12) | Đóng gói lô, chạy chấm mutation và ghi receipt; viết công cụ chạy/chấm (`tools/`), luật UTQ-01 và script số; cụ thể hoá ý tưởng thành giao thức; soạn nháp chương 8 và tài liệu điều phối; kiểm nhánh | Tự viết và chốt RQ1–RQ4, C1–C4 (không dùng AI); duyệt giao thức, nhãn (45 nhãn M2) và câu chữ; tự phỏng vấn bộ phận, liên hệ P1, và tự gán tay 41 ca mã hoá lại không dùng AI |
| **Nguyễn Thị Thu Hiền** (WS2) | Claude Code | Soạn nháp tổng quan, triết lý, chương 2, mục 3.2, mục 5.1, bảng so sánh 5 công trình, phần bài báo tiếng Anh; đề xuất nhãn `fail_causes` ban đầu | Duyệt 73/73 nhãn `fail_causes`; tự mã hoá lại thủ công 10 ca UT pilot không dùng AI; thống nhất 9/9 ca lệch với Thuỳ Anh; tự kiểm lại mọi số liệu từ script |
| **Đinh Thuỳ Anh** (WS3) | Claude (Claude Code, claude.ai) | Đề xuất nhãn ban đầu cho 415 ca UT; viết script kiểm tra, đối chiếu bài gốc và UTQ-01; dựng bảng, slide và nháp chương 5.1, 6 | Thiết kế codebook và luật ranh giới; duyệt chốt 415 ca UT (24 từng ca, 391 theo nhóm, đọc lại 24 ca quan trọng); rà soát độc lập 73/73 ca trượt; thống nhất 9 ca lệch |
| **Đoàn Chính Hào** (WS4) | Claude Code | Tóm tắt PRD DevBench, đề xuất thang độ rõ và nhãn `dac_ta_dung_prd`; hỗ trợ dịch 52 ca UT sang JUnit; viết script đếm và chọn ca BG-10; soạn nháp chương 1, 6.3, 6.4, hình TO-BE và đề xuất mã 27 đơn vị biên bản | Đọc lại PRD, duyệt từng điểm độ rõ, từng nhãn và từng mã; kiểm nghĩa từng phương thức JUnit đối chiếu đặc tả gốc; đối chiếu AS-IS/TO-BE; duyệt toàn bộ văn bản |
| **Ngô Văn Tấn Lưu** (WS5) | Claude Code | Viết script build/đo DevBench (Docker/Gradle/JaCoCo) và đo 52 JUnit; script sinh mẫu Word/LaTeX (`ghep.py`), kiểm quy cách, quét tên; soạn hình AS-IS, mục 1.3–1.4, khung tổng hợp phiếu BG-10 và slide | Chạy lại mọi script, đọc log đo và đối chiếu khớp 52/52 JUnit với Hào; đối chiếu từng dòng hiện trạng và phiếu P1 với nguồn gốc; kiểm bản PDF đầu ra và duyệt từng câu |
| **Trần Tuấn Việt** (WS6) | Codex, ChatGPT | Viết script kiểm dữ liệu E2, pipeline BG-09, `analyze_final.py`, `so_lieu.py`, biểu đồ SVG, CLI v0.3, `replay.py`, `repair_paths.py`, `check_pre_g4.py`; đề xuất nhãn diff 21 candidate; soạn nháp mục 5.2, 6.2, slide và phần tiếng Anh | Thiết kế BG-08 dưới duyệt Hoàng; chạy kiểm chứng đầu-cuối các script trên dữ liệu gốc; tự chạy replay ngoại tuyến; duyệt nhãn từng ca trong 21 diff candidate; review kỹ thuật gói BG-10 |
| **Lê Hoàng Duy** (WS7) | Claude Code, Antigravity | Viết script vận hành, ổn định, A+ so dao động, RQ3, kiểm chứng độc lập BG-09, `make_tables.sh`, gói gán nhãn E2 mù; soạn nháp đóng góp C1–C4, chương 3.1/3.3, 4, 5.3, 7, phần tiếng Anh và biên bản rà soát BG-12; hỗ trợ kiểm nhánh điều phối | Chạy lại và kiểm `--check` mọi script; tự kiểm chứng độc lập số chính BG-09 trước khi mở kết quả Việt; đối chiếu loại bằng chứng trong `EXPERIMENTS.md`; duyệt văn bản và chịu trách nhiệm các PR điều phối |

Chi tiết khai báo gốc của từng thành viên nằm trong các tệp CRediT liệt kê ở [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) và trong mục `Phần dùng AI` của từng `README.md` con.
