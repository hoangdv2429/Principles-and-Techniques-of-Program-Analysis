# Kế hoạch nộp lần 3 (20/12) và bản cuối (23/12)

- **Người làm:** Đỗ Việt Hoàng, Claude Code (máy chính) soạn. **Ngày:** 17/12/2026.
- **Trạng thái: Hoàng duyệt chiều 17/12/2026**, cả năm quyết định ở mục 2. Duy ghi phân công và ngoại lệ quyền ghi vào `BAN_GIAO.md`.
- **Đầu vào:** thông báo TT của thầy (nhận 17/12); hướng dẫn tiểu luận, mục I.4; đánh giá lần 2 của thầy (15/12); trạng thái `main` ở `72dd5f0`.
- **Đã kiểm hôm nay trên máy chính:** `make_tables.sh` đạt 26/26 bước, không số nào đổi.

## 1. Điều gì đổi

| | Trước | Theo thông báo mới |
|---|---|---|
| Nộp | 19/12 | **23:00 CN 20/12**, tag `IT5440-R3-20261220` |
| Góp ý | không có | T2 21/12 |
| Bản cuối | không có | **23:00 T4 23/12**, tag `IT5440-FINAL-20261223`, kèm xác nhận của doanh nghiệp |
| Bảo vệ | 19/12 | **Sáng T7 26/12** (dự kiến), kèm nghiệm thu công cụ trực tiếp |
| arXiv | tự nộp 19/12 | **Không tự nộp.** Thầy duyệt nội dung, tác giả, dữ liệu và phương án công bố trước |
| Công cụ | bản nguyên mẫu kèm báo cáo | **Công cụ V1.0 chấm riêng.** Công cụ và tái lập: 2,0 điểm, mục lớn nhất |

Mốc 12:00 18/12 cho nội dung báo cáo **giữ nguyên**. Thời gian có thêm dành cho công cụ, gói tái lập và hồ sơ triển khai.

## 2. Năm quyết định (Hoàng duyệt 17/12)

| # | Câu hỏi | Quyết định | Lý do |
|---|---|---|---|
| 1 | Repo nộp dựng thế nào? | **Repo nộp riêng, để riêng tư, mời thầy; giữ lịch sử commit đã lọc** thay cho bản một commit. Không có `BAN_GIAO.md`, `bao_ve/`, `temp/` (như Hoàng quyết 16/12) và tệp kế hoạch này. Nhóm vẫn làm ở repo này; hai tag gắn ở repo nộp. | Thầy chấm đóng góp từng người qua commit, bản một commit làm mất minh chứng đó. Để riêng tư thì chưa phải sửa 748 tệp có tên công cụ; việc đó làm trước khi công khai. |
| 2 | arXiv, Zenodo, repo công khai? | **Hoãn cả ba** tới khi thầy đồng ý. | Thông báo cấm tự gửi bài trước khi thầy duyệt. DOI Zenodo và repo công khai cũng là công bố và khó rút lại. |
| 3 | Công cụ V1.0 là gì? | **Bộ kiểm chứng test** (CLI của Việt, nay v0.3). Chỉ thêm một adapter Behave và một dự án mẫu nhỏ để chạy trọn quy trình. | Công cụ BA là sản phẩm của bộ phận, không phải nhóm xây. CLI hiện chưa kèm adapter nào nên chưa chạy thật được trên dữ liệu mới, mà thầy sẽ thử đúng điều này. |
| 4 | Viết mức triển khai thế nào? | Theo đúng bản ký. Chưa ký thì dùng câu dự phòng ở mục 8.5. | Xem mục 5. |
| 5 | Ai được ghi vào thư mục gốc mới? | Duy thêm ngoại lệ vào `BAN_GIAO.md`, theo cột "Người" ở mục 3. | `AGENTS.md` chỉ cho ghi trong `work/WS<n>/`. Ngoại lệ ghi ở `BAN_GIAO.md` là đủ. |

**Đã thử phương án 1 trên bản chép tạm (17/12):** giữ đủ 673 commit và tác giả, ba mục nội bộ biến khỏi cả lịch sử, `make_tables.sh` 26/26, replay ra 2/38 và 15/38, quét lịch sử không thấy khoá hay tệp đăng nhập. Hai điểm cần xử lý: mã commit đổi, nên các mã đã ghi trong tài liệu (ví dụ commit giao thức BG-09) cần kèm bảng đối chiếu cũ – mới; link tới `BAN_GIAO.md` và issue sẽ không mở được.

**Cần hỏi thầy sớm:** tài khoản GitHub để mời vào repo nộp. Hai lời mời vào repo nhóm hồi 28/11 hết hạn mà chưa được nhận, nên có thể sai tài khoản hoặc thư bị trôi.

## 3. Còn thiếu gì, ai làm

Không di chuyển hay đổi tên tệp cũ. Thư mục mới chứa sản phẩm cuối và mục lục trỏ về chỗ cũ. Dữ liệu thô (522 MB) ở nguyên `results/`.

| Mục chấm (điểm) | Đã có | Còn thiếu | Người | Hạn |
|---|---|---|---|---|
| **Công cụ và tái lập (2,0)** | CLI v0.3, 15 test đơn vị; replay BG-09 ra 2/38 và 15/38, P1 cũng chạy được | `Code/` V1.0: mã nguồn, adapter Behave, dự án mẫu, test, bảng chức năng xong / thử nghiệm / dự kiến | Việt | 12:00 T7 19/12 |
| | README của CLI | `USAGE.md` và 3 kịch bản: thường, biên, không kết luận được; mỗi kịch bản có đầu vào và kết quả mong đợi | Việt | tối T7 19/12 |
| | Dockerfile DevBench | `INSTALL.md`, Dockerfile cho công cụ | Lưu | tối T7 19/12 |
| | `make_tables.sh`, `EXPERIMENTS.md` | `REPRODUCE.md` ba mức; `Experiments/` (mục lục); **bảng đối chiếu từng kết luận** | Duy | tối T7 19/12 |
| | | Cài trên máy sạch, chạy với dữ liệu mới. Người thử không phải người viết. | Thuỳ Anh | 12:00 CN 20/12 |
| **Thực nghiệm (1,5)** | Chương 4–6, BG-09 | Số bảng `ch5_3.md` đã sửa, BG-12 vòng cuối đã rà bản 17/12 (#131); còn chốt lại sau khi có câu `ch6.md` dòng 98 và mục 8.5 | Duy | 12:00 T6 18/12 |
| **Lý thuyết, phương pháp (1,5)** | Chương 2, 3 | Sơ đồ kiến trúc và mô-đun công cụ trong báo cáo | Việt | tối T7 19/12 |
| **Bài toán, RQ, nhu cầu (1,0)** | Chương 1, 3 | Không có việc mới | – | – |
| **Triển khai, xác nhận (1,0)** | Phỏng vấn, AS-IS, TO-BE, phiếu P1, P1 chạy CLI | `Industrial_Evaluation/`: hồ sơ triển khai, nhật ký, câu tự xếp mức triển khai | Hào | tối T7 19/12 |
| | Bản nháp biên bản | Bổ sung nội dung, lấy chữ ký (mục 5) | Hoàng | T6 18/12; muộn nhất 23/12 |
| **Bài báo (1,0)** | Bản ghép khoảng 7.800 từ (#123) | Phần RQ4 đặc tả UT (Thuỳ Anh); Data Availability (Lưu) | Thuỳ Anh, Lưu | tối T5 17/12 |
| | | Chuyển sang LaTeX theo 11 phần, 10–12 trang, biên dịch trên Overleaf; `Paper/` | Hoàng, máy chính | nháp tối T7 19/12 |
| **Bảo vệ từng người (1,0)** | Slide nháp 40 trang (#130) | Đổi ngày sang 26/12; thêm slide công cụ và slide "ca đạt nhưng bỏ sót lỗi"; kịch bản trình diễn | Hoàng; mỗi người đọc lại phần mình | R3: CN 20/12 |
| **Tổng quan (0,5)** | Chương 2 có từ khoá, sàng lọc | `Reference/` có `references.bib` và tổng quan; thêm bài NameRTS vào danh mục trích của báo cáo | Hiền | T6 18/12 |
| **Toàn vẹn (0,5)** | Phụ lục CRediT và AI đủ 7/7 người (#131) | `CONTRIBUTIONS.md` có link commit, `AI_USAGE.md` | Duy | tối T7 19/12 |
| | Hai bản đánh giá của thầy | `REVIEW_RESPONSE.md`: từng nhận xét, cách xử lý, minh chứng, trạng thái | Hiền | tối T7 19/12 |
| **Định hướng tiếp** | Mục 8.4 | `Research/`: Research Blueprint 2–3 trang, 7 mục; mỗi người tự đăng ký có tiếp tục hay không | Hiền soạn, Hoàng duyệt | CN 20/12 |
| **Nộp** | Đã thử lọc lịch sử | Tạo repo nộp, mời thầy, bảng đối chiếu mã commit | Máy chính, Hoàng | T6 18/12 |
| | PDF 99 trang | Dựng lại PDF; xuất bản Word; `Report/` | Lưu | T7 19/12 |
| | README gốc | Viết lại theo mục 7 của thông báo | Duy | T7 19/12 |

Slide "ca đạt nhưng bỏ sót lỗi" (thầy nêu riêng cho 1TT) dùng ca `par-access-inner-content.feature:7`. Hai lượt của nhánh B tự dựng tài liệu: test đạt nhưng sót 6 mutant. Hai lượt của nhánh A mở tài liệu mẫu và diệt hết. Nguồn: `phan-tich-ca/ket_qua.md`.

## 4. Lịch

| Ngày | Phải xong |
|---|---|
| **T5 17/12** | Hoàng chốt 5 quyết định và hỏi thầy tài khoản GitHub. Duy ghi phân công. Đủ các phần bài báo. Bổ sung biên bản trước khi ký. |
| **T6 18/12** | Ký biên bản. 12:00 khoá nội dung báo cáo. Khung thư mục gốc lên `main`. Tạo repo nộp và mời thầy. |
| **T7 19/12** | 12:00 mã V1.0. Tối: tài liệu cài, dùng, tái lập; hồ sơ triển khai; bài báo LaTeX bản đầu. |
| **CN 20/12** | 12:00 thử trên máy sạch xong. **17:00 ngừng nhận PR.** Máy chính gộp, chạy bộ kiểm, đẩy sang repo nộp. 21:00 gắn tag R3. Gửi thông báo nộp trước 23:00. |
| **T2 21/12** | Nhận góp ý. Trong ngày chia việc theo từng dòng của `REVIEW_RESPONSE.md`. |
| **T3 22/12** | Sửa theo góp ý. Tập bảo vệ và trình diễn lần 1. |
| **T4 23/12** | 12:00 ngừng nhận PR. 18:00 gắn tag FINAL. Gửi xác nhận cho thầy qua kênh riêng trước 23:00. |
| **T5–T6 24–25/12** | Tập lần 2 trên máy sẽ dùng. Mỗi người tự giải thích phần mã của mình. Không sửa tag. |
| **T7 26/12** | Bảo vệ và nghiệm thu. |

**Bộ kiểm trước mỗi tag (máy chính):** test của công cụ đạt; replay ra 2/38 và 15/38; `make_tables.sh` 26/26; bài báo biên dịch được; link trong các tệp gốc không gãy; không có khoá, mật khẩu hay tên người ký; số trong bài báo, báo cáo, slide khớp nhau; thầy mở được repo nộp.

**Nếu không kịp 20/12**, được lùi sang bản cuối: bản Word, Dockerfile, Research Blueprint, rút bài báo về đúng 12 trang. Không được lùi: công cụ chạy được trên dự án mẫu, `INSTALL.md`, `USAGE.md`, `REPRODUCE.md`, bảng đối chiếu kết luận, báo cáo PDF.

## 5. Biên bản và mức triển khai

> **Cập nhật 18/12/2026: biên bản đã ký.** Trưởng bộ phận ký ngày 18/12, tích mức cao nhất ở mọi ô: ý 4 (góp ý và đánh giá lượt xác nhận), "đã hoặc đang áp dụng vào quy trình" tính từ 15/12/2026, đồng ý công bố số liệu tổng hợp ẩn danh. Mục 8.5 và `Confirmation/` viết theo bản ký. **Còn thiếu một minh chứng:** PR #84 của repo công cụ (commit `eeb6b36`) vẫn chưa gộp; cần chủ repo công cụ gộp trước 23/12, nếu không thì giữ câu "chủ repo chưa gộp PR". Bảng dưới là hiện trạng ngày 17/12, trước khi ký.

Thông báo chia bốn mức và yêu cầu kết luận đúng với mức đã làm. Bằng chứng hiện có:

| Mức | Hiện trạng |
|---|---|
| 1. Dùng dữ liệu, mã của doanh nghiệp | **Không.** Bị NDA; biên bản cũng ghi như vậy. |
| 2. Thực nghiệm có kịch bản trong môi trường doanh nghiệp | **Chưa đủ căn cứ.** P1 đã chạy lại CLI theo hướng dẫn, nhưng hồ sơ chưa ghi chạy ở môi trường nào. Hoàng hỏi P1. |
| 3. Người dùng thực tế tham gia | **Có, ở quy mô một người.** P1 đánh giá gói BG-09 và tự chạy CLI, trên dữ liệu công khai. |
| 4. Tích hợp vào quy trình đang vận hành | **Chưa có bằng chứng.** PR của luật UTQ-01 còn là bản nháp, chưa gộp vào công cụ. |

Slide nháp #130 đang giả định mức cao nhất. Giả định đó dùng để tập thì được, nhưng **không được nằm trong tag R3**. Muốn viết "đã áp dụng vào quy trình" thì biên bản phải ghi áp dụng cái gì, từ ngày nào, và có minh chứng đi kèm.

**Biên bản (bản bổ sung soạn chiều 17/12, để ngoài repo).** Theo Hoàng:

- **Sản phẩm được đánh giá:** các quality gate đi kèm công cụ BA tạo sinh, cùng kết quả thực nghiệm của nhóm.
- **Thời điểm áp dụng** (nếu người ký chọn "đang áp dụng"): từ 15/12/2026, khi kết quả quality gate được ghi vào repo công cụ (commit `eeb6b36`).
- Đã thêm: tên thành viên, mốc 09/12 và 16/12, kết quả lượt xác nhận, tên báo cáo. Đã sửa lỗi gõ ở mục 4.
- Người ký tự điền số liên hệ, ngày ký và tự tích các ô.

Commit `eeb6b36` đang nằm trên nhánh, PR chưa gộp. Để chữ "đang áp dụng" có minh chứng, PR cần được chủ repo công cụ gộp trước 23/12. Nếu chưa gộp thì báo cáo và slide viết là "đã đưa vào repo công cụ, đang chờ gộp".

Bản ký chứa tên thật, nên gửi riêng cho thầy. Trong repo, `Confirmation/` chỉ ghi tình trạng và nội dung đã ẩn danh.

## 6. Không làm trong đợt này

- Không thêm thí nghiệm, không chạy model khác (BG-22), không chạy lại BG-09.
- Không làm adapter Java chạy thật. Ghi là "dự kiến"; phần Java chỉ có replay.
- Không sửa CLI v0.3 đã khoá hash. V1.0 là bản chép mới trong `Code/`.
- Không đổi tên thư mục. Việc xoá tên công ty và công cụ làm trước khi công khai repo, sau khi thầy duyệt phương án công bố.
- UTQ-01 ngoài mẫu: có kết quả trước 12:00 18/12 thì đưa vào; không thì giữ ở "việc tiếp theo".

## 7. Rủi ro chính

| Rủi ro | Cách xử lý |
|---|---|
| Việt giữ nhiều việc nhất, ở mục điểm cao nhất | Lưu làm phần cài đặt, Thuỳ Anh làm phần thử. Tối T6 18/12 chưa có adapter thì Hoàng quyết cho máy chính viết nháp, Việt duyệt. |
| Người ký đổi lịch | Hạn cuối là 23/12. Bản R3 ghi "chưa ký" kèm minh chứng đã gửi. |
| Công cụ chỉ chạy trên máy người viết | Thử trên máy sạch sáng CN 20/12, còn nửa ngày để sửa. |
| Thầy chưa nhận được lời mời | Mời từ T6 18/12 và nhờ thầy xác nhận đã mở được, không đợi tới lúc nộp. |
| Bài báo quá 12 trang | Cắt phần DevBench và chi tiết chi phí sang `Supplementary/`. |

## Phần dùng AI

Claude Code (Claude Opus 5.5) đọc thông báo, đối chiếu với repo và soạn kế hoạch này ngày 17/12. Hoàng duyệt cùng ngày.
