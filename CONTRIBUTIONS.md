# Đóng góp thành viên (CRediT) và minh chứng commit

Người gom: Lê Hoàng Duy (WS7) · Ngày: 17/12/2026 (cập nhật 22/12/2026; 23/12/2026 ghi ai hoàn tất phần chuyển người ngày 20/12, theo góp ý lần 3 của thầy) · Phạm vi: đủ **7/7 thành viên** nhóm M3, đề tài 1TT, môn IT5440.

Mỗi thành viên tự ghi nhận vai trò và bằng chứng trong tệp riêng của mình; toàn bộ công việc được đẩy bằng tài khoản cá nhân trên nhánh riêng (`ws<n>-<tên>`) và gộp vào `main` bằng merge commit để bảo toàn tác giả từng commit. Chi tiết sử dụng công cụ AI xem tại [`AI_USAGE.md`](AI_USAGE.md).

> **Lưu ý về mã commit:** các mã commit rút gọn dưới đây lấy trực tiếp từ lịch sử kho mã này (đây cũng là kho mã dùng cho lần nộp 3 và bản cuối). Có thể kiểm trực tiếp đóng góp theo từng tác giả bằng `git shortlog -sne` và `git log -- <đường dẫn>`.

## 1. Ma trận đóng góp theo chuẩn CRediT

Ký hiệu: **x** = thành viên tự ghi nhận vai trò; **không** = thành viên ghi rõ không nhận vai trò theo quy tắc tách bạch duyệt nhãn khỏi phân tích; ô trống = không ghi nhận.

| Vai trò CRediT | Đỗ Việt Hoàng (WS1) | Lê Hoàng Duy (WS7) | Nguyễn Thị Thu Hiền (WS2) | Đinh Thuỳ Anh (WS3) | Đoàn Chính Hào (WS4) | Ngô Văn Tấn Lưu (WS5) | Trần Tuấn Việt (WS6) |
|---|---|---|---|---|---|---|---|
| Conceptualization | x | | x | | | | |
| Methodology | x | | x | x | x | | x |
| Software | x | x | | | x | x | x |
| Validation | x | x | x | x | x | x | x |
| Formal analysis | x | x | x | | không | x (BG-10) | x |
| Investigation | x | | x | | x | x | x |
| Resources | x | | | | | x | |
| Data curation | x | x | x | x | x | x | x |
| Writing – original draft | x | x | x | x | x | x | x |
| Writing – review & editing | x | x | x | x | | x | x |
| Visualization | x (slide M2) | | x | | x | x | |
| Supervision | x | | | | | | |
| Project administration | x | x (từ 08/12) | không | | x (BG-10) | | |

**Quy tắc phân vai minh bạch:** người chỉ duyệt nhãn do AI đề xuất không đứng tên ở *Formal analysis* cho phần nhãn đó (Hào ghi "không" ở nhãn `dac_ta_dung_prd` và mã hoá biên bản; Thuỳ Anh ghi nhãn 415 ca UT ở *Data curation*; Hiền nhận *Formal analysis* cho phép tính tỷ lệ theo khâu 72/73 và KTC bằng script; Lưu giữ *Formal analysis* cho tổng hợp phiếu BG-10 sau khi phiếu P1 đã về ngày 16/12).

**Phần chuyển người ngày 20/12:** bảng trên giữ vai trò như từng thành viên tự ghi; ai hoàn tất phần việc của Lưu và Hiền sau ngày 20/12 ghi theo commit ở mục 3.

## 2. Minh chứng sản phẩm và commit tiêu biểu theo từng thành viên

| Thành viên | Phần sở hữu chính | Tệp tự khai báo | Commit tiêu biểu (kho mã nhóm) & sản phẩm |
|---|---|---|---|
| **Đỗ Việt Hoàng** (WS1) | Trưởng nhóm; máy chính (chấm mutation); thiết kế E1/A+/y1-mo-rong/BG-09; phỏng vấn & liên hệ bộ phận; Chương 8; ghép bài báo & slide | [`work/WS1-hoang/credit_hoang.md`](work/WS1-hoang/credit_hoang.md) | `0997f59` (20/11, E1r2 & [`tools/e1/`](tools/e1/)); `5ad8816` (02/12, [`work/WS1-hoang/y1-mo-rong/`](work/WS1-hoang/y1-mo-rong/) duyệt 45/45 nhãn M2); `5118d91` (15/12, [`work/WS1-hoang/bg09-best2/`](work/WS1-hoang/bg09-best2/)); `5821a09` (16/12, [`work/WS1-hoang/bg10/phieu_p1.md`](work/WS1-hoang/bg10/phieu_p1.md)); `f2479b1` (16/12, [`work/WS1-hoang/bao_cao/ch8.md`](work/WS1-hoang/bao_cao/ch8.md)); `000f66d` (16/12, xác nhận CRediT) |
| **Nguyễn Thị Thu Hiền** (WS2) | Tổng quan tài liệu & `refs.bib`; giao thức E2; mục triết lý (3.2); phân loại 73 ca trượt RQ1 (5.1); bảng so sánh 5 công trình | [`work/WS2-hien/bg15_credit.md`](work/WS2-hien/bg15_credit.md) | `816832b` (23/11, [`work/WS2-hien/e2-protocol.md`](work/WS2-hien/e2-protocol.md)); `16c1e7f` (07/12, [`work/WS2-hien/fail_causes.md`](work/WS2-hien/fail_causes.md)); `b1a523e` (12/12, tổng quan 12 bài & [`refs.bib`](work/WS2-hien/refs.bib)); `5f2c73e` (15/12, [`bao_cao/ch5_1.md`](work/WS2-hien/bao_cao/ch5_1.md)); `4830b19` (16/12, cắt gọn [`work/WS2-hien/arxiv/`](work/WS2-hien/arxiv/) & cập nhật BG-10) |
| **Đinh Thuỳ Anh** (WS3) | Bộ mã hoá & nhãn 415 ca UT; rà soát độc lập 73 ca trượt; thống nhất 9 ca lệch (κ); đối chiếu bài Req2Test gốc; luật UTQ-01; Chương 6.1 | [`work/WS3-thuyanh/bg15_credit.md`](work/WS3-thuyanh/bg15_credit.md) | `859019c` (08/12, [`doi_chieu_bai_goc.md`](work/WS3-thuyanh/doi_chieu_bai_goc.md)); `32be01d` (08/12, [`ut_codes.csv`](work/WS3-thuyanh/ut_codes.csv) & [`agreement.md`](work/WS3-thuyanh/agreement.md)); `07c0deb` (15/12, [`bao_cao/ch6.md`](work/WS3-thuyanh/bao_cao/ch6.md) & [`utq01/do_utq01.py`](work/WS3-thuyanh/utq01/do_utq01.py)); `845ae9c` (16/12, Bảng 5.4 ở [`bao_cao/ch5_1.md`](work/WS3-thuyanh/bao_cao/ch5_1.md)) |
| **Đoàn Chính Hào** (WS4) | Case study DevBench (PRD, 52 JUnit, Chương 6.3); mã hoá biên bản phỏng vấn & TO-BE (Chương 1); chủ trì gói đánh giá BG-10 (Chương 6.4) | [`work/WS4-hao/credit_hao.md`](work/WS4-hao/credit_hao.md) | `2aa1be3b` (22/11, [`chon_repo.md`](work/WS4-hao/chon_repo.md)); `9f66c92` (14/12, [`work/WS4-hao/pilot/`](work/WS4-hao/pilot/)); `cc56cfe` (15/12, [`khao_sat/to_be.md`](work/WS4-hao/khao_sat/to_be.md)); `c8ced77` (15/12, Hình 1.2 TikZ); `a3fd7f9` & `88a3f7d` (16/12, [`bao_cao/ch6_bg10.md`](work/WS4-hao/bao_cao/ch6_bg10.md), [`work/WS4-hao/arxiv/`](work/WS4-hao/arxiv/) & slide) |
| **Ngô Văn Tấn Lưu** (WS5) | Dữ liệu nền DevBench (Docker JDK 14, JaCoCo) & đo chính thức 52 JUnit; hiện trạng & Hình AS-IS (1.3–1.4); ghép LaTeX PDF; tổng hợp phiếu BG-10; danh sách làm sạch | [`work/WS5-luu/credit_luu.md`](work/WS5-luu/credit_luu.md) | `dee0303` (21/11, [`build_baseline.csv`](work/WS5-luu/build_baseline.csv)); `175e335` (13/12, [`work/WS5-luu/bg14/README.md`](work/WS5-luu/bg14/README.md)); `2bfd0a5` (14/12, [`hien_trang/as_is.md`](work/WS5-luu/hien_trang/as_is.md) & mục 1.3); `956e6e3` (16/12, [`bg10/tong_hop.md`](work/WS5-luu/bg10/tong_hop.md)); `f70910e` (16/12, [`bao_cao/latex/ghep.py`](work/WS5-luu/bao_cao/latex/ghep.py) & `main.pdf`) |
| **Trần Tuấn Việt** (WS6) | Máy chạy thứ hai (Aplus2r2, E2, BA DevBench); thiết kế & chạy lượt xác nhận BG-08/BG-09; Chương 5.2 & 6.2; CLI v0.3, replay ngoại tuyến & công cụ V1.0; phân tích đường sửa & diff 21 candidate | [`work/WS6-viet/bg15_credit.md`](work/WS6-viet/bg15_credit.md) | `49aecee` (09/12, [`xac_nhan/giao_thuc.md`](work/WS6-viet/xac_nhan/giao_thuc.md)); `8660f0b` (15/12, [`gates/gates.py`](work/WS6-viet/gates/gates.py)); `40d438c` (16/12, [`test_diff/analyze_diff.py`](work/WS6-viet/test_diff/analyze_diff.py)); `0723523` (16/12, [`xac_nhan/ket_qua.md`](work/WS6-viet/xac_nhan/ket_qua.md) & `check_pre_g4.py`); `0aafed1` (17/12, [`gates_offline/replay.py`](work/WS6-viet/gates_offline/replay.py)); `d9e09bf` (17/12, biểu đồ `rq2-e1.svg`) |
| **Lê Hoàng Duy** (WS7) | Số liệu vận hành, độ ổn định 2 lượt E1, A+ so dao động; gói gán nhãn E2 mù; `EXPERIMENTS.md`, đóng góp C1–C4, đối chiếu độc lập BG-09; Chương 3.1/3.3, 4, 5.3, 7; `make_tables.sh`, BG-12, BG-15; điều phối từ 08/12 | [`work/WS7-duy/credit.md`](work/WS7-duy/credit.md) | `cb08df9` (21/11, [`ops.py`](work/WS7-duy/ops.py), [`stability.py`](work/WS7-duy/stability.py)); `01e1373` (24/11, [`aplus_vs_noise.py`](work/WS7-duy/aplus_vs_noise.py)); `3db409c` (14/12, [`bg09/doi_chieu.md`](work/WS7-duy/bg09/doi_chieu.md)); `27132f7` (15/12, [`bg14/make_tables.sh`](work/WS7-duy/bg14/make_tables.sh)); `460dca4` (15/12, [`bao_cao/ch4.md`](work/WS7-duy/bao_cao/ch4.md), [`ch7.md`](work/WS7-duy/bao_cao/ch7.md)); `f552c55` (16/12, [`work/WS7-duy/arxiv/`](work/WS7-duy/arxiv/)); `aeb3b7a` (17/12, [`bao_cao/phu_luc_credit_ai.md`](work/WS7-duy/bao_cao/phu_luc_credit_ai.md)) |

## 3. Ghi nhận minh bạch việc chuyển giao, làm thay và ngoại lệ

Mọi việc chuyển giao hoặc làm thay đều được ghi công khai trong [`DECISIONS.md`](DECISIONS.md) và trong tệp tự khai báo của từng thành viên:

- **Mã hoá lại 41 ca UT mẫu vừa (02/12):** Đỗ Việt Hoàng làm tay thay Nguyễn Thị Thu Hiền (`work/WS1-hoang/recode_Aplus2/`); Hiền mã hoá lại 10 ca pilot. Cả hai không dùng AI và không xem nhãn của Thuỳ Anh.
- **Bản đối chiếu WS3 (02–03/12):** Hoàng dựng bản tạm `work/WS1-hoang/thay-thuyanh/` để kịp mốc 02/12; Thuỳ Anh hoàn thành bản chính thức tại `work/WS3-thuyanh/` (03/12), bản của Hoàng chỉ giữ để đối chiếu.
- **Chuyển Hình AS-IS (11/12):** chuyển từ Hào sang Lưu (`work/WS5-luu/hien_trang/as_is.md`) do gần hạn; Hào đối chiếu lại với TO-BE và bảng mã hoá.
- **Điều phối từ 08/12:** Lê Hoàng Duy nhận vai trò điều phối thay Hoàng; máy chính vẫn chạy phần chấm mutation, đóng gói lô và kiểm nhánh hỗ trợ.
- **Chuyển phần việc còn lại trước hạn nộp lần 3 (20/12):** phần còn lại của Ngô Văn Tấn Lưu (`Report/`, `work/WS5-luu/bao_cao/latex/` dựng lại PDF và bản Word báo cáo) và của Nguyễn Thị Thu Hiền (`Research/`, cập nhật `REVIEW_RESPONSE.md`) được chuyển cho Đỗ Việt Hoàng và máy chính thực hiện để kịp mốc nộp, theo `BAN_GIAO.md` §9.2 và [`DECISIONS.md`](DECISIONS.md) (dòng ngày 20/12); các commit gốc của Lưu và Hiền vẫn được giữ nguyên. Ai hoàn tất từng phần, theo `git log --since=2026-12-20 -- <đường dẫn>` (đối chiếu ngày 23/12/2026):
  - `Report/` và `work/WS5-luu/bao_cao/latex/` (dựng lại PDF, thêm bản Word): **Đỗ Việt Hoàng** hoàn tất trên máy chính, AI (Claude Code) chạy: `f762127`, `360fa99`, `d488628`, `edb055e`, `6e23b7e`, `0bdf914`, `49142eb`, `8226acc` (20/12), trên khung và các bản dựng tới 19/12 của Lưu.
  - `Research/`: **Hoàng** (máy chính) sắp lại theo bảy nội dung của giảng viên (`f762127`, 20/12) và trả lại ghi công (`29e0cc2`, 21/12); **Hiền** tự chỉnh và rút gọn theo góp ý (`452bc8c`, 20/12; `3816bbc`, 21/12).
  - `REVIEW_RESPONSE.md`: **Hoàng** (máy chính) cập nhật trạng thái (`f762127`, `360fa99`, 20/12); **Hiền** sửa một dòng (`452bc8c`, 20/12). Bản cập nhật cho lần nộp cuối nằm trong PR #179 của Hoàng, chưa gộp tới 23/12.
  - Các chỗ cần sửa trong `work/WS2-hien/`: **Hoàng** (máy chính) sửa chương 2, phụ lục nguồn WS2, `arxiv/rq1.md`, mục 5.1.3, slide và lời nói, `README.md` (`f762127`, `54ce67a`, `64e512f`, `86f0fa8`, `29e0cc2`); **Lưu** cũng sửa `arxiv/rq1.md` (`964a829`, 20/12); **Hiền** sửa `README.md` (`452bc8c`). PR #179 của Hoàng thêm đoạn đầu mục 3.2 (chưa gộp tới 23/12).

## Phần dùng AI

Trợ lý AI hỗ trợ tổng hợp ma trận từ 7 tệp CRediT cá nhân và trích danh sách commit thực tế bằng `git log`; Lê Hoàng Duy kiểm tra từng mã commit và chịu trách nhiệm bản cuối. Ngày 23/12/2026, AI (Claude Code, trên máy Hào, theo góp ý lần 3 của thầy) soạn phần "ai hoàn tất" của mục chuyển người 20/12 từ `git log`; Duy cần kiểm lại.
