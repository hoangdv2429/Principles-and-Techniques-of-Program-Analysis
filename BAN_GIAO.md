# Bàn giao giai đoạn cuối (08–28/12/2026)

Người viết: Đỗ Việt Hoàng · Ngày: 07/12/2026 · Trạng thái repo lúc viết: `main` `4b0cca0`.

**Cập nhật 17/12 (Hoàng duyệt, #132): lịch mới thay lịch 19/12 — nộp R3 23:00 CN 20/12 (`IT5440-R3-20261220`), nộp bản cuối 23:00 T4 23/12 (`IT5440-FINAL-20261223`), bảo vệ dự kiến sáng T7 26/12; mốc 12:00 18/12 cho nội dung báo cáo giữ nguyên. Chi tiết lịch, phân công và ngoại lệ quyền ghi thư mục gốc mới ở mục 9 và `work/WS1-hoang/ke-hoach-nop-cuoi.md`.**

Từ 08/12, **Lê Hoàng Duy điều phối nhóm** thay Hoàng. Hoàng đi làm thủ tục xin chữ ký và dấu cho biên bản ghi nhận của bộ phận, vẫn trả lời tin nhắn nhưng chậm. **Máy chính vẫn chạy phần việc của Hoàng** trong thời gian này (mục 2). File này là nguồn việc chính của giai đoạn cuối: mỗi người tìm mã việc có tên mình ở mục 4 và làm như việc trong `TASK.md`.

Cách dùng với Claude Code hoặc Codex: mở ở gốc repo, nói *"Đọc `BAN_GIAO.md`, làm việc BG-xx của tôi."* AI tự nạp `AGENTS.md`; mọi quy tắc cũ vẫn giữ.

## 1. Vì sao có giai đoạn này

Giảng viên đánh giá sơ bộ trên ảnh chụp repo ngày 03/12: **6,4/10, mức C/D**. Giảng viên nhận xét phần thực nghiệm mạnh nhất trong các bài đã đánh giá, và đã tính lại các số chính: đều khớp. Điểm bị kéo xuống vì nội dung 5 chưa xong.

| Tiêu chí | Điểm | Thiếu chính |
|---|---|---|
| 1. Tài liệu, từ khoá | 7,0 | Quy trình tìm có hệ thống; mảng oracle và sinh test công nghiệp |
| 2. RQ, hiện trạng, quy trình tại công ty | 5,5 | RQ về triển khai; khảo sát có số liệu; AS-IS/TO-BE vận hành được |
| 3. Cấu trúc theo RQ, thử nghiệm công cụ | 8,0 | Chưa có văn bản báo cáo theo RQ |
| 4. Đóng góp, triết lý, đo lường | 6,5 | Mục triết lý khoa học; đóng góp chưa chốt |
| 5. Báo cáo thực nghiệm tại công ty, chuẩn arXiv | 5,0 | Chưa có báo cáo, bản arXiv, pilot, xác nhận |

Thang của hướng TT: **A (8,5–10)** cần báo cáo hoàn chỉnh, thấy được hiệu quả triển khai ở công ty, **có xác nhận**, đủ để nộp arXiv. Làm hết việc P0 thì đủ điều kiện mức B (7–8,4). Lên A cần thêm pilot tại bộ phận có biên bản xác nhận (BG-10).

Bản đánh giá gốc: Hoàng gửi trong nhóm chat. **Không commit** vào repo, vì có nhận xét về từng thành viên.

## 2. Vai trò điều phối của Duy

**Duy được làm:**

- Kiểm tra và gộp PR vào `main` bằng merge commit, với 3 phép kiểm của mục "Máy chính" trong `AGENTS.md`: nhánh chỉ sửa thư mục của người đó, không có file đăng nhập, đúng model và cấu hình. Thêm 2 phép kiểm: mỗi con số mới có script chạy lại ra đúng số (quy tắc 10); mỗi sản phẩm có `README.md` (quy tắc 11).
- Sửa các file gốc: `README.md`, `PLAN.md`, `PHAN_CONG.md`, `BAN_GIAO.md` (cột trạng thái, chuyển người), `EXPERIMENTS.md` (mới), `DECISIONS.md`. Dòng mới trong `DECISIONS.md` ghi "(Duy điều phối)".
- Thêm hoặc chuyển việc trong `TASK.md` của người khác khi việc trễ. Ghi lý do vào `DECISIONS.md`. Không âm thầm làm hộ.
- Chủ trì họp 15 phút hai lần mỗi tuần. Mỗi người báo ba dòng: đã làm, sẽ làm, đang vướng. Biên bản ở `work/WS7-duy/hop/`.

**Duy không làm, chờ Hoàng:**

- Đổi câu chữ RQ1–RQ4 hoặc đóng góp C1–C4 sau khi đã chốt.
- Duyệt giao thức hay lượt chạy nào tốn hạn mức ChatGPT Plus; dùng lượt reset hạn mức.
- Mọi việc liên hệ bộ phận: phỏng vấn, pilot, biên bản ghi nhận.
- Đổi chế độ công khai của repo, đăng Zenodo, nộp arXiv.

**Máy chính vẫn chạy phần việc của Hoàng** (WSL của Hoàng, AI máy chính theo mục "Máy chính" của `AGENTS.md`):

- Chấm mutation mọi lô mới, trước hết là lượt xác nhận BG-09.
- Đóng gói lô chạy, kiểm tra nhánh trước khi gộp khi Duy cần.
- Việc của Hoàng trong mục 4 và 5, có AI hỗ trợ như trước: chương 8, ghép bản arXiv.
- **Duy là đầu mối gửi yêu cầu cho máy chính**: chấm lô nào (nhánh, run-id), kiểm nhánh nào, hạn cần có kết quả. Gửi trong nhóm chat. Máy chính ghi lại việc đã chạy như trước, trong `DECISIONS.md` và README của thí nghiệm.
- Máy chính không tự quyết việc trong danh sách "chờ Hoàng" ở trên, và không làm thay việc của thành viên khác.

**AI trên máy Duy** chỉ được kiểm tra nhánh, cập nhật bảng trạng thái và gom bảng đóng góp. Không thiết kế thí nghiệm mới, không viết phân tích hay chương báo cáo thay thành viên, không chạy Codex hay benchmark.

**Báo Hoàng:** mỗi tối một tin 3 dòng (gộp gì, trễ gì, cần quyết gì). Việc trong danh sách "chờ Hoàng" thì báo ngay.

## 3. Đã có gì (07/12)

| Phần | Ở đâu | Trạng thái |
|---|---|---|
| E1 (A so với B, 2 lượt, 720 lượt sinh) | `results/E1/`, `results/E1r2/`, `results/E1rep/` | xong |
| A+ (pilot, mẫu vừa, lượt 2) | `results/Aplus/`, `results/Aplus2/`, `results/Aplus2r2/` | xong |
| E2 và đối chứng, nhãn đã chốt | `results/E2/`, `results/E2ctrl/`, `work/WS2-hien/e2_results.md` | xong |
| Ý kiến 1 mở rộng (320 cặp, giao thức commit trước) | `work/WS1-hoang/y1-mo-rong/` | xong |
| Nhánh không chạy test, prompt mới (sơ bộ) | `work/WS1-hoang/y-kien-1-2/` | xong |
| Thử cổng 1, 2, 4 và sửa `context.table` trên dữ liệu cũ | `work/WS1-hoang/quan_sat/` | xong, **chỉ là trần lợi ích** |
| Nguyên nhân lượt trượt (73/73, rà soát đồng ý) | `work/WS2-hien/fail_causes.md`, `work/WS3-thuyanh/fail_causes_review.csv` | xong |
| Mã hoá 415 ca UT, đồng thuận 51 ca (κ 0,63) | `work/WS3-thuyanh/` | xong, còn 9 ca lệch |
| Case study DevBench (JUnit, JaCoCo) | `work/WS4-hao/`, `work/WS5-luu/` | xong |
| Vận hành, độ ổn định, A+ so với mức dao động | `work/WS7-duy/` | xong |
| Related work bản 2, `refs.bib` (22 mục) | `work/WS2-hien/` | thiếu mảng, thiếu mục |
| Mẫu Word báo cáo | `work/WS5-luu/mau_bao_cao.docx` | xong |
| Báo cáo tiểu luận, bản arXiv | `Paper/` | **chưa có** |

## 4. Việc theo mã

P0 = bắt buộc trước khi nộp. P1 = cần để lên A. P2 = điểm cộng để lên trên 9 (mục 8). Cột "Trạng thái" do Duy cập nhật.

| Mã | Mức | Việc | Người | Hạn | Cần có trước | Trạng thái |
|---|---|---|---|---|---|---|
| BG-01 | P0 | Chốt 4 RQ, sửa ở mọi nơi | Duy, Hiền | 09/12 | – | **Xong 09/12.** RQ4 Hoàng duyệt 07/12; related work (#28), `README.md` gốc và `PLAN.md` mục 5 (#31) đã sửa; 2 chỗ RQ4 cũ ở `work/WS1-hoang/m2/` ghi chú là bản cũ theo ý Hoàng (giữ nguyên bản đã trình bày) |
| BG-02 | P0 | `EXPERIMENTS.md` ở gốc repo | Duy | 10/12 | – | **Xong 09/12.** `EXPERIMENTS.md` 28 dòng, `check_experiments.py` đạt; Duy đã đọc lại cột loại bằng chứng. Cập nhật 3 dòng BG-08, 09, 10 khi có kết quả |
| BG-03 | P0 | Mục triết lý và phương pháp luận | Hiền | 11/12 | – | **Xong**, gộp #39 (12/12) |
| BG-04 | P0 | Đóng góp C1–C4, bảng loại bằng chứng | Duy | 13/12 (cũ: 11/12) | BG-02 | **Xong 13/12**: #43 gộp (`work/WS7-duy/dong_gop.md`, số kiểm bằng `dong_gop_so.py`); Hoàng duyệt phần còn lại ở comment #43 (12/12) |
| BG-05 | P0 | Một con số RQ1 chính thức | Hiền | 09/12 | – | Xong 08/12, gộp #28. Duy chạy lại `fail_causes.py`: 72/73 |
| BG-06 | P0 | Từ khoá, chuỗi truy vấn, 8–12 bài mới, `refs.bib` | Hiền, Thuỳ Anh | 13/12 | – | **Xong 12/12**, gộp #42 (12 bài) |
| BG-07 | P0 | Khảo sát hiện trạng, AS-IS/TO-BE | Hào, Lưu | 13/12 | Biên bản phỏng vấn của Hoàng | Hoàng đã phỏng vấn (09/12, một buổi chung; người phát triển công cụ trả lời về công cụ). Biên bản ẩn danh: `work/WS1-hoang/phong_van/bien_ban_phong_van.md` (P1 đồng ý 09/12). Bảng hiện trạng xong 11/12 (Lưu, #40). Hình AS-IS chuyển từ Hào sang Lưu 11/12 (issue #41), xong 11/12 (#44), chờ Hào đối chiếu. Còn: mã hoá chủ đề, TO-BE (Hào) . Phần của Hào gộp #46 (đối chiếu AS-IS, #55); #41 chờ Hào đóng. Hoàng gửi P1 7 câu hỏi bổ sung 14/12 |
| BG-08 | P0 | Giao thức lượt xác nhận cổng 2 và 4 | Việt, Duy | 11/12 | Hoàng duyệt | **Xong**, gộp #29 (09/12) |
| BG-09 | P0 | Chạy lượt xác nhận và phân tích | Việt; Duy kiểm chứng | sinh xong tối 15/12; `ket_qua.md` muộn nhất trưa 17/12 (trong nửa ngày sau lô cuối chấm); script Duy 14/12, đối chiếu tối 17/12 (cũ: sinh 16/12, phân tích 20/12) | BG-08 gộp; máy chính chấm | **Xong (anh Hoàng duyệt cuối 16/12).** `work/WS6-viet/xac_nhan/ket_qua.md` (#83): 38 cặp, KC_ngoài control 15/38, gates 24/38, hiệu +9/38, p = 0,0156, KTC [+11,1; +36,8] điểm; có báo động giả và chi phí. Duy đối chiếu độc lập khớp (`work/WS7-duy/bg09/doi_chieu.md`, #82; dẫn ở #84). Phân tích hậu nghiệm sinh hai lần (#102) đã gộp 16/12 |
| BG-10 | P1 | Đánh giá của người dùng bộ phận trên kết quả BG-09 | Hào, Lưu, Việt | gói gửi P1 16/12; phiếu đã về 16/12 (trước hạn 10:00 18/12) | BG-09; Hoàng gửi gói và thu ý kiến | **Xong (biên bản đã ký 18/12, #148).** Phiếu P1 đã về 16/12 (`#113`, L1–L4 = 5, 5, 4, 5, đủ M1–M3, đồng ý ẩn danh); Lưu tổng hợp xong `tong_hop.md` (`#126`); P1 tự chạy lại CLI ngoại tuyến khớp 2/38 và 15/38 (`#118`, `#122`); trưởng bộ phận đã ký biên bản ghi nhận 18/12 ở mức cao nhất (phạm vi cổng 1 gợi ý, cổng 2–4 đặc tả/đề xuất, PR kho công cụ chưa gộp tới 18/12; bản ẩn danh ở `Confirmation/README.md` `#148`, mục 8.5 xong, hồ sơ `Industrial_Evaluation/` và cập nhật 1.6/6.4 xong ở `#152`) |
| BG-11 | P0 | Viết các chương báo cáo | theo mục 5 | nháp PR tối 15/12; sửa rà soát 17–18/12; dựng PDF cuối trước 17:00 20/12 | BG-01 đến BG-05 | **Đủ nội dung và đã dọn sạch mã nội bộ trên `main` (20/12):** ch1–ch8 (gồm 8.5 đã ký `#148`, 1.6/6.4 theo bản ký `#152`, 6.2 sơ đồ kiến trúc `#151`, dọn mã nội bộ `#136`, `#142`, `#149`, `#150`, `#152`) + Phụ lục A + Phụ lục B đủ 5 phần nguồn (`#153`, sửa 2 cảnh báo `phu_luc_nguon_ws7.md` ngày 20/12). Chờ Lưu dựng lại bản PDF cuối sau các PR `#149–#152` và bản sửa `phu_luc_nguon_ws7.md` |
| BG-12 | P0 | Rà soát cách viết số liệu từng chương | Duy | vòng 1 từ 16/12; xong trước 12:00 18/12 (cũ: 22/12) | BG-11 | **Xong (chốt cuối 18/12):** `work/WS7-duy/bg12/ra_soat_vong_cuoi.md` đạt **12/12 mục checklist** trên toàn bộ ch1–ch8 và Phụ lục A (0 vi phạm quy tắc 9, 0 `58/59`, 0 `[…]`, 34 bảng/hình liên tục) |
| BG-13 | P0 | Bản arXiv tiếng Anh 10–12 trang | cả nhóm, Hoàng ghép | PR phần tiếng Anh **tối T5 17/12**; nháp LaTeX `Paper/` tối T7 19/12 (**hoãn tự nộp arXiv** tới khi thầy duyệt, quyết định 17/12) | BG-11 | **Đủ toàn bộ phần tiếng Anh trên `main` (20/12):** gồm cả `architecture.md` (`#151`) và `original_study.md` (`#150`), đã dọn mã nội bộ & rút gọn (`#136`, `#142`, `#149`, `#150`, `#152`). Hoàng/máy chính đang ghép lại bản LaTeX hai cột trong `Paper/` (`#123`) và rút về ≤12 trang (hoãn tự nộp chờ thầy duyệt) |
| BG-14 | P0 | Làm sạch repo, Zenodo, tag | Lưu, Duy; Hoàng đăng Zenodo | repo nộp riêng tư lọc lịch sử (T6 18/12); tag R3 20/12, FINAL 23/12 (**hoãn Zenodo & công khai** tới khi thầy duyệt, quyết định 17/12) | – | (Hoàng quyết 17/12, #132) Đổi sang **repo nộp riêng tư giữ lịch sử commit đã lọc**; hoãn Zenodo và công khai repo tới khi thầy duyệt. Đã lên `main`: `Code/` V1.0 & `USAGE.md` (`#133`, `#147`), `INSTALL.md` & `Dockerfile` (`#146`, `#153`), `REVIEW_RESPONSE.md` & `Reference/` (`#143`, `#149`), `Report/` (`#141`, `#153`), `Confirmation/` (`#148`), `Industrial_Evaluation/` (`#152`), tệp gốc Duy (`#136`). Còn: `Research/` (`#154`), `Paper/` (`#123`), `Presentation/` (`#130`), dựng repo nộp riêng tư & tag R3 20/12. **`make_tables.sh` đạt 26/26, 0 file đổi** |
| BG-15 | P0 | Bảng đóng góp CRediT và khai báo AI | mỗi người; Duy gom | gửi Duy và Duy gom 16/12 (cũ: 24/12) | – | **Xong (đủ 7/7 thành viên, 18/12):** đã hoàn tất cả 7 tệp cá nhân (gồm `#120` Hoàng, `#124` Việt, `#141` Lưu) và gom vào `CONTRIBUTIONS.md`, `AI_USAGE.md` (`#136`), `phu_luc_credit_ai.md` và `arxiv/credit_ai.md` |
| BG-16 | P1 | Thống nhất 9 ca mã hoá lệch | Thuỳ Anh, Hiền | 12/12 | – | Xong 08/12, gộp #30. Kappa 0,632 trước, 1,000 sau thống nhất (cao do cách tính) |
| BG-17 | P1 | Đối chiếu số theo dự án với bài Req2Test gốc | Thuỳ Anh | 15/12 (kiểm trên PDF) (cũ: 14/12) | – | **Xong 13/12.** Gộp #30 (08/12): số nhóm khớp khi tính lại. Gộp #60 (13/12): Thuỳ Anh kiểm lại số theo dự án trên ảnh Hình 3 của PDF bài gốc (`work/WS3-thuyanh/kiem_hinh3.md`), khớp số đọc từ vector, chênh tối đa 0,3 điểm (python-docx Pass 87,9%, KC 56,0%; Algorand SDK Pass 78,2%, KC 45,7%) |
| BG-18 | P1 | Kiểm lại số lượt A+ lượt 2 bị chặn hạn mức | Duy | 10/12 | – | Xong 08/12: **6/45** (`work/WS7-duy/bg18_quota.py`, 3 nguồn khớp); dòng 21/11 của `DECISIONS.md` ghi 4 là sai, đã đính chính; ghi ở `EXPERIMENTS.md` |
| BG-19 | P0 | Slide bảo vệ và lời nói | mỗi người phần mình; Hoàng ghép | R3: CN 20/12 (đổi ngày sang 26/12, thêm slide công cụ & ca bỏ sót lỗi); tập lần 1 **T3 22/12**, bảo vệ **sáng T7 26/12** | BG-11 | **Đủ 7/7 phần (17/12):** Lưu (`#92`), Thuỳ Anh (`#103`), Việt (`#101`, `#124`), Duy (`#100`), Hiền (`#115`), Hào (`#125`), hỏi–đáp bảo vệ (`#121`); Hoàng đã mở nháp deck ghép cả nhóm (`#130`, cần cập nhật ngày 26/12 và không giả định mức triển khai cao nhất ở R3) |
| BG-20 | P2 | Bảng "đề tài khác gì" so với 5 công trình gần nhất | Hiền | 14/12 (cũ: 15/12) | BG-06 | **Xong**, Bảng 2.2 ở `work/WS2-hien/bao_cao/ch2.md` |
| BG-21 | P2 | ~~Đối chiếu một tài liệu RF/DD thật (đã ẩn danh) với kịch bản Gherkin~~ | Hào | – | – | bỏ 07/12: RF, DD thuộc NDA |
| BG-22 | P2 | Một lượt với model khác, kiểm độ tổng quát của C1, C3 | Việt | 23/12 | BG-09 xong; Hoàng duyệt hạn mức | **Hướng phát triển** (Hoàng quyết 13/12): không chạy trước khi nộp; nêu ở chương 7 (threats: chỉ một model) và chương 8 |
| BG-23 | P0 | Ghi rõ công cụ BA là sản phẩm nội bộ của công ty hay dự án cá nhân | Hoàng | 10/12 | – | xong 07/12: sản phẩm của bộ phận (`DECISIONS.md`) |

### BG-01 · Chốt 4 RQ (Duy, Hiền)

Dùng bộ RQ này ở `README.md`, `PLAN.md` mục 5, related work, báo cáo, bài arXiv và slide. Bỏ hẳn RQ4 cũ (lan truyền thay đổi, E3) ở mọi nơi.

| RQ | Câu hỏi | Chỉ số | Dữ liệu |
|---|---|---|---|
| RQ1 | Khi agent chuyển yêu cầu thành test chạy được, test hỏng ở khâu nào trên thang sinh → biên dịch → nối → thực thi → oracle, với tỷ lệ bao nhiêu? | Tỷ lệ theo khâu, Pass@1 | E1, A+, DevBench |
| RQ2 | Thấy code (đúng hoặc có lỗi) và chỉ dẫn "kịch bản là chuẩn" thay đổi Pass, KC, tỷ lệ bắt lỗi cài và tỷ lệ chép lỗi ra sao? | Pass, KC, M1, chép lỗi, báo động giả | E1 2 lượt, E2, y1-mo-rong |
| RQ3 | Trong các test đã đạt, Pass và độ phủ dự báo KC tới đâu; mutant sống vì test không chạy tới hay chạy tới mà không kiểm? | P(KC \| pass), AUC, mutant sống theo vùng | E1, A+, cổng 4 |
| RQ4 | Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao? | KC A, A+, A+ sau cổng; token, thời gian; Likert | Aplus2, Aplus2r2, BG-09, BG-10 |

- Duy sửa `README.md`, `PLAN.md`. Hiền sửa related work (bỏ "Khoảng trống → RQ4" cũ, nối khoảng trống mảng công nghiệp với RQ4 mới).
- **Hoàng đã duyệt câu chữ RQ4 ngày 07/12, sửa đuôi ngày 09/12** (bản trong bảng trên: "người phát triển công cụ" thay "2 người phụ trách công cụ").
- **Xong khi:** `grep -rn "RQ4" --include=*.md .` chỉ còn RQ4 mới.

### BG-02 · `EXPERIMENTS.md` (Duy)

Một bảng ở gốc repo, mỗi dòng một thí nghiệm hoặc phân tích: tên, RQ, thư mục, giao thức (file và commit), kết quả (file), **loại bằng chứng**, trạng thái.

- Loại bằng chứng chỉ có 3 giá trị: *theo giao thức* (giao thức commit trước khi sinh hoặc chấm), *mô tả*, *sau khi xem số*.
- Phủ đủ: E1, E1r2, E1rep, Aplus, Aplus2, Aplus2r2, E2, E2ctrl, DevBench, y-kien-1-2, y1-mo-rong, các file trong `work/WS1-hoang/quan_sat/`, và BG-09, BG-10 khi có.
- **Xong khi:** mọi đường dẫn trong bảng tồn tại; mọi dòng ở `quan_sat/` ghi *sau khi xem số*.

### BG-03 · Triết lý và phương pháp luận (Hiền)

Đầu ra: `work/WS2-hien/triet_ly.md`, dài 1–1,5 trang, thành mục 3.2 của báo cáo. Nội dung:

1. Phần đánh giá (RQ1–RQ3) theo **hậu thực chứng**: đo được nhưng có sai số, nên kết luận có khoảng tin cậy và có thể bị bác bỏ. Nêu các thực hành đã có: đối chứng cặp, đổi một biến, lặp để đo mức dao động, viết "chưa phát hiện được" thay cho "không có tác dụng".
2. **Bác bỏ được** (Popper): mỗi giả thuyết có điều kiện bác bỏ viết trước. Ví dụ: "đặc tả UT giúp test bắt lỗi" bị bác bỏ nếu khác biệt KC giữa A+ và A không vượt mức dao động giữa hai lượt cùng nhánh.
3. **Đăng ký trước**: giao thức E2 và y1-mo-rong commit trước khi sinh test. Nêu rõ đây là lựa chọn để tách phân tích xác nhận khỏi phân tích thăm dò.
4. Bộ kiểm chứng 4 cổng theo **Design Science Research** (Hevner và cộng sự 2004; Peffers và cộng sự 2007): vấn đề → mục tiêu → thiết kế cổng → trình diễn trên dữ liệu cũ (trần lợi ích) → đánh giá trên dữ liệu mới (BG-09) và tại bộ phận (BG-10).
5. **Tam giác hoá**: số định lượng được giải thích bằng đọc từng ca và mã hoá đặc tả UT; dữ liệu định tính giải thích số, không thay số.

- **Xong khi:** có trích dẫn cho Popper, Hevner, Peffers trong `refs.bib`; mỗi nguyên tắc chỉ ra một thực hành có thật trong repo, kèm đường dẫn.

### BG-04 · Đóng góp C1–C4 (Duy soạn, Hoàng chốt)

Đầu ra: `work/WS7-duy/dong_gop.md`. **Hoàng chốt 07/12** bốn đóng góp theo bản gợi ý của giảng viên dưới đây:

| Mã | Đóng góp | RQ | Bằng chứng |
|---|---|---|---|
| C1 | Bằng chứng có lặp rằng cho agent thấy code chủ yếu giúp test nối đúng framework/API, không làm oracle mạnh hơn: Pass +7,5 điểm, KC +4,7 điểm | RQ1, RQ2 | E1, E1r2, E1rep, phân tích ca |
| C2 | Nhãn của benchmark che khâu thất bại thật (100% ghi assertion_failure; 93% lượt trượt python-docx thực ra là lỗi nối) và một luật tĩnh có trần lợi ích | RQ1, RQ3 | `fail_causes`, `quan_sat/` |
| C3 | Trên code có lỗi cài, chỉ dẫn "kịch bản là chuẩn" tăng tỷ lệ bắt lỗi 10,9 điểm mà không tăng chép lỗi | RQ2 | y1-mo-rong |
| C4 | Đánh giá đặc tả UT của một công cụ BA công nghiệp bằng KillComplete và mức dao động giữa lượt, giải thích nguyên nhân, kèm bộ kiểm chứng 4 cổng | RQ4 | Aplus, Aplus2, Aplus2r2, 415 ca UT, BG-09 |

- Ghi chú của Hoàng: **C1** nhấn mạnh điều quan trọng là agent phải được cho chạy test. **C2** là phần đang làm: luật tĩnh của cổng 2 được kiểm trên dữ liệu mới ở BG-09; khi có kết quả thì cập nhật phần "trần lợi ích" bằng số xác nhận.
- Duy không đổi ý chính của C1–C4. Duy chỉ thêm số, nguồn số và loại bằng chứng, rồi gửi Hoàng xem lại câu chữ một lần.
- Mỗi đóng góp ghi rõ phần nào là *theo giao thức*, phần nào là *sau khi xem số* (lấy từ BG-02).
- Kèm **ma trận đo hai tầng** (tầng benchmark và tầng bộ phận) cho chương 4: chỉ số → định nghĩa → RQ → nguồn → phép phân tích. Dùng bảng mẫu ở Kịch bản 4 của bản đánh giá: Pass@1 và tỷ lệ theo khâu; KillComplete@1; M1, chép lỗi, báo động giả; P(KC \| pass) và AUC; mức dao động giữa lượt; độ nhạy và chi phí cổng (chỉ trên dữ liệu mới); chi phí vận hành; hiệu quả tại bộ phận (BG-10).
- **Xong khi:** `dong_gop.md` có đủ số, nguồn và loại bằng chứng, Hoàng đã xem câu chữ; sau đó không đổi.

### BG-05 · Số RQ1 chính thức (Hiền)

- Dùng **72/73 lượt trượt hỏng ở khâu gọi API hoặc framework**. Phạm vi: E1 hai lượt và A+. Hiền phân loại, Thuỳ Anh rà soát và đồng ý 73/73.
- Bỏ con số sơ bộ 58/59 của slide M2 ở mọi chỗ sẽ đưa vào báo cáo.
- Ghi phạm vi, người phân loại, người rà soát ngay đầu `work/WS2-hien/fail_causes.md`.

### BG-06 · Tài liệu (Hiền; Thuỳ Anh đọc một nửa số bài mới)

1. **Bảng từ khoá** 5 nhóm (bài toán, tác tử, oracle, đo chất lượng, công nghiệp), Anh và Việt.
2. **Chuỗi truy vấn** chạy trên Scopus, IEEE Xplore, ACM DL, arXiv. Ghi ngày tìm và số kết quả. Mẫu: `("LLM" OR "large language model" OR "agent") AND ("test generation" OR "test oracle") AND ("requirement*" OR "specification" OR "Gherkin" OR "BDD")`.
3. **Sơ đồ lọc**: tìm được → sau tiêu đề → sau tóm tắt → giữ lại.
4. **8–12 bài bổ sung**. Tự kiểm lại thông tin xuất bản trước khi trích:
   - Konstantinou, Degiovanni, Papadakis, arXiv 2410.21136 (oracle bám hành vi thực tế hay mong đợi)
   - Foster và cộng sự, Mutation-Guided LLM-based Test Generation at Meta, arXiv 2501.12862
   - Alshahwan và cộng sự, TestGen-LLM, FSE 2024 Industry
   - Barr và cộng sự, The Oracle Problem in Software Testing: A Survey, TSE 2015
   - Schäfer và cộng sự, TestPilot, TSE 2024
   - Mündler và cộng sự, SWT-Bench, NeurIPS 2024
   - Runeson và Höst, hướng dẫn case study, EMSE 2009
5. `refs.bib` đủ mọi mục có trích; bỏ ISO/IEC/IEEE 29148 nếu không dùng.
6. Bài [10], [14], [16]: người đọc toàn văn rồi viết lại câu tóm tắt do AI viết từ abstract.

- **Xong khi:** mỗi bài mới có một câu nối với RQ cụ thể; `refs.bib` không còn mục nào được trích mà thiếu.

### BG-07 · Khảo sát hiện trạng (Hào, Lưu)

Cập nhật 09/12: công cụ là sản phẩm đang phát triển của bộ phận. Hoàng phỏng vấn **một buổi chung** ngày 09/12 với 2 người (gọi là P1, P2; không ghi tên): P1 là người phát triển công cụ và trả lời phần lớn câu hỏi; P2 tập trung vào kiểm thử giao diện và đề nghị nhóm làm việc với P1 về công cụ. Biên bản ẩn danh ở `work/WS1-hoang/phong_van/bien_ban_phong_van.md`; P1 đã đồng ý cho dùng (09/12). Hào và Lưu **không phỏng vấn thêm**, làm từ biên bản đó. Báo cáo ghi rõ chỉ có 1 buổi và nội dung về công cụ chủ yếu từ 1 người, không khái quát cho cả bộ phận.

- **Hào:** mã hoá chủ đề từ biên bản của Hoàng, hình và bảng TO-BE. Đầu ra `work/WS4-hao/khao_sat/`. Đối chiếu hình AS-IS của Lưu với bảng mã hoá và hình TO-BE (điều kiện xong của issue #41).
  - Cập nhật 11/12: hình AS-IS chuyển sang Lưu (`DECISIONS.md` 11/12, issue #41).
  - Câu hỏi giảng viên gợi ý (để đối chiếu biên bản có trả lời được chưa; câu nào chưa có thì ghi lại, Hoàng hỏi bổ sung nếu được): ai viết đặc tả UT và mất bao lâu cho một màn hình hoặc module; tỷ lệ ca UT bị reviewer sửa; lỗi nào thường lọt qua UT; đặc tả UT do công cụ sinh đang được dùng thế nào; cần bằng chứng gì để tin test do agent sinh; chi phí chờ và token bao nhiêu là chấp nhận được.
  - TO-BE: mỗi cổng ghi ai chạy, công cụ, ngưỡng chặn, kết quả đi đâu, xử lý ngoại lệ, cách bộ phận nghiệm thu.
- **Lưu:** hình AS-IS (từ 11/12, issue #41; đầu ra `work/WS5-luu/hien_trang/as_is.md`, nguồn biên bản §4, §6 và slide 3, 4, 32 của báo cáo tiến độ lần 1) và bảng số liệu hiện trạng lấy từ biên bản. Số nào biên bản không có thì ghi "không có", không ước đoán. Đầu ra `work/WS5-luu/hien_trang/`.
  - Bốn chỉ số: số dự án hoặc module đang dùng công cụ; thời gian viết đặc tả UT và UT thủ công; tỷ lệ ca UT bị sửa khi review; lỗi lọt qua UT trong 3 tháng. Chỉ lấy số tổng hợp, không lấy dữ liệu khách hàng.
- **Xong khi:** có biên bản phỏng vấn ẩn danh, bảng mã hoá chủ đề, bảng hiện trạng, hai hình quy trình. Không ghi tên công ty, tên người, tên dự án (quy tắc 9).

### BG-08 · Giao thức lượt xác nhận cổng 2 và cổng 4 (Việt, Duy)

Mục đích: đo bộ kiểm chứng trên dữ liệu **chưa dùng**, để kết quả không còn là "trần lợi ích sau khi xem số". Đầu ra `work/WS6-viet/xac_nhan/giao_thuc.md`.

Giao thức phải có:

1. Danh sách instance lấy từ phần chưa dùng của tập eval Req2Test (python-docx, algorand-sdk). Có script chứng minh không trùng `instance_id` nào của E1, E1r2, Aplus*, E2*, y-kien-1-2, y1-mo-rong. Không đủ khoảng 40 instance thì báo Hoàng.
2. Hai nhánh: không cổng, có cổng 2 (luật tĩnh và chạy thử test trong sandbox) và cổng 4 (chấm k = 10 mutant ngẫu nhiên, cảnh báo khi có mutant sống). Cùng máy, cùng tài khoản, xen nhau theo lô.
3. **Một** chỉ số chính, **một** phép kiểm định chính, quy tắc quyết định viết trước. Mọi phép khác ghi là thăm dò.
4. Chỉ số phụ bắt buộc: báo động giả của cổng 4, chi phí (token, thời gian sinh, thời gian chấm).
5. Cấu hình: Codex 0.161.0, gpt-6.1-sol, reasoning high, tài khoản Plus của Việt, không dùng lượt reset.

- **Xong khi:** giao thức đã gộp vào `main` (commit này là mốc "viết trước") và Hoàng đã duyệt. Chưa gộp thì không sinh test.

### BG-09 · Chạy lượt xác nhận (Việt; Duy kiểm chứng độc lập)

- Việt sinh test theo giao thức, như các lô trong `HANDOFF.md`. Đẩy nhánh, mở PR.
- Chấm mutation trên máy chính: khi nhánh của Việt đã gộp, Duy gửi yêu cầu chấm cho máy chính (nhánh, run-id).
- Việt phân tích đúng phép đã viết trước. Duy tự tính lại số chính từ dữ liệu gốc trước khi mở kết quả của Việt (quy tắc 6), rồi ghi chỗ khớp và chỗ khác.
- **Xong khi:** `work/WS6-viet/xac_nhan/ket_qua.md` có số chính, khoảng tin cậy, báo động giả, chi phí, và biên bản đối chiếu của Duy.

### BG-10 · Pilot tại bộ phận (Hào chủ trì, Lưu, Việt)

**Hoàng chốt 07/12:** RF, DD và mã của bộ phận thuộc NDA, nên không có pilot trên module thật. Thay bằng **đánh giá của người dùng bộ phận trên dữ liệu công khai**:

- Sau BG-09, Hào chuẩn bị một gói từ kết quả lượt xác nhận trên repo mã nguồn mở: vài ca tiêu biểu gồm đặc tả UT, test sinh ra, báo cáo cổng 2 và cổng 4, kèm số tổng hợp (Pass, KC, cảnh báo, báo động giả, chi phí).
- Hoàng gửi gói cho người phát triển công cụ ở bộ phận (P1) và thu ý kiến. Thành viên khác không liên hệ bộ phận (mục 2).
- Phiếu: Likert 5 mức (độ tin vào test có cổng, mức hữu ích của báo cáo cổng, chi phí chấp nhận được, khả năng đưa vào quy trình) và 3 câu hỏi mở (cổng nào nên giữ, ngưỡng chặn, cái gì còn thiếu để dùng thật).
- Lưu tổng hợp phiếu; Việt trả lời câu hỏi kỹ thuật về lượt chạy. Đầu ra `work/WS4-hao/pilot/`.
- Báo cáo gọi là "đánh giá của người dùng bộ phận trên benchmark công khai", không gọi là "triển khai tại doanh nghiệp". Ghi rõ chỉ có 1 người đánh giá.
- Ý kiến này được nêu trong biên bản ghi nhận Hoàng xin của bộ phận.

Phần dưới là thiết kế pilot ban đầu, **không làm** vì NDA, giữ để tra cứu.

Chỉ làm khi Hoàng báo bộ phận đồng ý. Nếu tới **15/12** chưa có đồng ý thì bỏ BG-10; báo cáo ghi rõ "đánh giá trên benchmark công khai, mô phỏng quy trình của công ty", không gọi là "triển khai tại doanh nghiệp".

- Bối cảnh: 1 team 3–5 người, 1–2 module có đặc tả UT do công cụ sinh, mã được phép chạy nội bộ, 5–10 ngày.
- So 3 cách trên cùng module: dev viết UT thủ công (mốc); agent sinh test từ đặc tả; agent sinh test qua 4 cổng.
- Đo: thời gian người làm, số ca UT bị sửa, Pass, độ phủ (JaCoCo), mutation (PIT), số cảnh báo cổng và tỷ lệ cảnh báo đúng, Likert 5 mức và 3 câu hỏi mở.
- Mã của bộ phận không ra khỏi bộ phận. Chỉ đưa vào repo số tổng hợp. Đầu ra `work/WS4-hao/pilot/`.

### BG-11 · Viết báo cáo (theo chương)

Viết bằng markdown trong thư mục của mình, ở `work/WS<n>-<tên>/bao_cao/chX.md`. Lưu ghép vào mẫu Word `work/WS5-luu/mau_bao_cao.docx` theo quy cách của trường: Times New Roman 13, dãn dòng 1,5, hình và bảng đánh số theo chương, có trang cam kết trung thực. Mỗi RQ viết theo khung: phương pháp → kết quả → trả lời, có tô đoạn tương ứng trên thang kết quả.

| Chương | Nội dung | Người |
|---|---|---|
| 1 | Bối cảnh tại công ty, hiện trạng có số liệu | Hào, Lưu (từ BG-07) |
| 2 | Công trình liên quan và khoảng trống | Hiền |
| 3 | RQ, triết lý, đóng góp | Duy (RQ, đóng góp), Hiền (triết lý) |
| 4 | Thiết kế thực nghiệm chung: benchmark, nhánh, agent, chỉ số, thống kê, mức dao động | Duy |
| 5.1 | Kết quả RQ1 | Hiền, Thuỳ Anh |
| 5.2 | Kết quả RQ2 (E1, E2, y1-mo-rong) | Việt; Hoàng duyệt |
| 5.3 | Kết quả RQ3 (P(KC \| pass), cổng 4) | Duy |
| 6 | RQ4: đặc tả UT, bộ kiểm chứng 4 cổng, lượt xác nhận, pilot | Thuỳ Anh (A+, đặc tả UT), Việt (BG-09), Hào (DevBench, BG-10) |
| 7 | Thảo luận và threats to validity; kể lại việc nhóm tự sửa kết luận RQ1 lần 1 ("khó ở oracle" → thực ra lỗi nối) như bài học về độ tin cậy của nhãn benchmark | Duy |
| 8 | Kết luận: mỗi RQ một câu trả lời có số | Hoàng |

- **Xong khi:** mỗi chương qua checklist ở mục 6 (Duy kiểm, BG-12).

### BG-13 · Bản arXiv tiếng Anh (cả nhóm, Hoàng ghép)

10–12 trang, mẫu ACM hoặc IEEE, đặt ở `Paper/arxiv/`. Mỗi người viết phần tiếng Anh tương ứng chương của mình. Tên gợi ý: *Seeing the Code Helps Tests Run, Not Check: An Empirical Study of LLM Agents Generating Tests from Requirements and Industrial UT Specifications*.

Bố cục: Abstract (150–250 từ) · Introduction (RQ1–RQ4, C1–C4) · Background and Related Work · Study Design · Results theo RQ · The Verification Gates · Discussion · Threats to Validity · Data Availability · Author Contributions (CRediT) và khai báo AI.

### BG-14 · Làm sạch repo (Lưu, Duy)

- Xoá tên công ty, tên và đường dẫn repo của công cụ khỏi `PLAN.md`, `EXTERNAL.md`, `DECISIONS.md` và mọi file sẽ công bố (quy tắc 9).
- Lịch sử git vẫn giữ tên cũ, nên bản công bố là **một repo mới chỉ có một commit**, không phải repo này.
- Tách dữ liệu nặng (khoảng 650 MB; `gold_run.jsonl` 7,3 MB lặp ở ít nhất 18 thư mục) sang Zenodo; repo công bố chỉ giữ tệp kết quả cần thiết.
- `make_tables.sh`: một lệnh dựng lại mọi bảng số từ dữ liệu trong repo, không gọi model.
- Gắn tag `v1.0-report` cho trạng thái dùng để viết báo cáo.

### BG-15 · Bảng đóng góp CRediT (mỗi người, Duy gom)

- Mỗi người tự ghi vai trò của mình: ý tưởng, phương pháp, chạy thí nghiệm, phân tích, kiểm chứng, viết, và phần AI làm.
- Ghi đúng thực tế, kể cả việc được làm thay hay trễ hạn đã có trong `DECISIONS.md`. Người chỉ duyệt nhãn không đứng tên ở vai trò "phân tích".
- Cả nhóm xác nhận trong buổi họp. Đầu ra `work/WS7-duy/credit.md`.

### BG-16, BG-17, BG-18 · Việc nhỏ

- **BG-16 (Thuỳ Anh, Hiền):** thống nhất 9 ca mã hoá lệch, báo κ trước và sau thống nhất trong `work/WS3-thuyanh/agreement.md`.
- **BG-17 (Thuỳ Anh):** KC của nhóm là 47,8%, của GPT-6 Sol trong bài gốc là 31,3%. Đối chiếu với số theo từng dự án (python-docx, algorand-sdk) trong bài Req2Test, để người đọc không hiểu nhầm là cấu hình của nhóm tốt hơn. Đầu ra `work/WS3-thuyanh/doi_chieu_bai_goc.md`.
- **BG-18 (Duy):** giảng viên ghi 6/45 instance của A+ lượt 2 bị chặn hạn mức rồi sinh lại; `DECISIONS.md` ngày 21/11 ghi 4 lượt. Kiểm lại từ `results/Aplus2r2/`, chốt một con số, ghi vào `EXPERIMENTS.md`.

### BG-20 đến BG-23 · Việc để lên trên 9

- **BG-20 (Hiền):** bảng "đề tài khác gì" so với 5 công trình gần nhất (gợi ý: Req2Test-Bench, Konstantinou và cộng sự, TestGen-LLM, ACH của Meta, SWT-Bench). Cột: đầu vào, oracle, cách đo, có đo trên code có lỗi không, có bối cảnh công nghiệp không. Đưa vào cuối chương 2.
- **BG-21 (bỏ 07/12, RF và DD thuộc NDA):** ~~lấy một tài liệu RF hoặc DD thật đã ẩn danh (Hoàng xin), viết lại một chức năng thành kịch bản Gherkin, ghi chỗ định dạng khác nhau và thông tin bị mất. Đầu ra `work/WS4-hao/rf_vs_gherkin.md`, thành phụ lục. Không có tài liệu tới 15/12 thì bỏ.~~ Threats to validity vẫn nêu khoảng cách Gherkin và RF, dựa trên mô tả của Hoàng.
- **BG-22 (Việt):** một lượt với một model khác trên một phần nhỏ của E1 và y1-mo-rong, để xem C1 và C3 có giữ không. Tốn hạn mức, nên cần giao thức commit trước như BG-08 và Hoàng duyệt (mục 2). Chấm mutation trên máy chính, Duy gửi yêu cầu như BG-09. Chỉ làm khi BG-09 xong và còn hạn mức; kết quả ghi là *thăm dò*.
- **BG-23 (Hoàng):** giảng viên hỏi công cụ BA là sản phẩm nội bộ của công ty hay dự án mã nguồn mở cá nhân. Câu trả lời đổi cách viết chương 1, chương 6 và chữ "triển khai tại doanh nghiệp". Hoàng ghi câu trả lời vào `DECISIONS.md` trước 10/12.

## 5. Ai làm gì (tóm tắt theo người)

| Người | Việc |
|---|---|
| Duy | Điều phối; BG-01, 02, 04, 08, 09 (kiểm chứng), 12, 14, 15, 18; chương 3, 4, 5.3, 7 |
| Hiền | BG-01 (related work), 03, 05, 06, 16, 20; chương 2, 3 (triết lý), 5.1 |
| Thuỳ Anh | BG-06 (đọc bài), 16, 17; chương 5.1, 6 (A+, đặc tả UT) |
| Hào | BG-07 (mã hoá biên bản, TO-BE, đối chiếu AS-IS), 10 (chủ trì); chương 1, 6 (DevBench, pilot) |
| Lưu | BG-07 (bảng hiện trạng, hình AS-IS), 10 (tổng hợp phiếu), 14; chương 1; ghép báo cáo Word |
| Việt | BG-08, 09, 10, 22; chương 5.2, 6 (lượt xác nhận) |
| Hoàng | BG-23; biên bản ghi nhận của bộ phận; biên bản phỏng vấn ẩn danh (BG-07); gửi gói BG-10 cho bộ phận và thu ý kiến; duyệt BG-01, 04, 08; chương 8; ghép arXiv; Zenodo. **Máy chính:** chấm mutation, đóng gói lô, kiểm nhánh theo yêu cầu của Duy |

## 6. Checklist viết số liệu (BG-12)

Giảng viên không thấy số bịa. Các lỗi nằm ở cách diễn giải. Mọi chương phải qua các dòng sau:

- [ ] **RQ2:** không viết "KC tăng có ý nghĩa". Viết: "KC tăng 4,7 điểm khi gộp 2 lượt (KTC 95% [+0,6; +9,0]); từng lượt riêng chưa đạt p < 0,05" (p = 0,096 và 0,064). Phép gộp là phân tích phụ, không định trước.
- [ ] **RQ1:** chỉ một con số, 72/73, kèm phạm vi và người duyệt (BG-05).
- [ ] **Cổng 1, cổng 2 (R2b), sửa `context.table`:** ghi là *trần lợi ích sau khi xem số*, không trình bày như hiệu quả của bộ kiểm chứng. Riêng cổng 1 (Pass A+ 57,1% → 85,7% trên 7 instance) là ước lượng lạc quan, vì 7 instance được chọn sau khi thấy A+ kém ở đó.
- [ ] **+10,9 điểm bắt lỗi** (y1-mo-rong) luôn đi kèm cái giá: báo động giả 25/320 (E2p) so với 20/320 (E2o), và nhãn chép lỗi do AI đề xuất, một người duyệt.
- [ ] **KC 47,8% so với 31,3% của bài gốc:** giải thích là do chỉ 2 dự án (BG-17).
- [ ] **A so với A+:** giữ câu khác máy, tài khoản, ngày chạy; số instance bị chặn hạn mức rồi sinh lại theo BG-18.
- [ ] **Đồng thuận mã hoá:** κ 0,63 viết là "vừa phải", kèm số ca lệch trước và sau thống nhất (BG-16).
- [ ] Mỗi kết quả ghi loại bằng chứng: *theo giao thức*, *mô tả* hay *sau khi xem số* (lấy từ `EXPERIMENTS.md`).
- [ ] Luôn báo cặp lợi và hại: bắt lỗi kèm báo động giả; Pass kèm KC.
- [ ] Không đổi phép phân tích chính sau khi thấy số; phép mới ghi là phân tích phụ.
- [ ] Mọi con số có script trong thư mục của người viết, chạy lại ra đúng số (quy tắc 10).
- [ ] Gọi đối tác là "công ty" hoặc "bộ phận", công cụ là "công cụ BA tạo sinh" (quy tắc 9).

## 7. Hoàng làm trước khi đi

- [x] Duy là collaborator có quyền Write trên GitHub, gộp được PR (kiểm 07/12).
- [ ] Chuyển repo sang private cho tới khi xong BG-14. Ngày 07/12 repo đang **công khai**; giảng viên vẫn xem được nếu đã được mời làm collaborator.
- [ ] Bật bảo vệ nhánh `main`: bắt buộc qua PR, không cho push thẳng (07/12 chưa bật).
- [x] Gửi bản đánh giá gốc của giảng viên vào nhóm chat.
- [x] Gộp commit có file này cùng bản sửa `AGENTS.md`, `PHAN_CONG.md` (`9f80033`).
- [x] Phỏng vấn bộ phận: Hoàng đã phỏng vấn (09/12, một buổi chung). Biên bản ẩn danh đã có (`work/WS1-hoang/phong_van/`, P1 đồng ý 09/12).
- [x] Chốt hình thức BG-10: người dùng bộ phận đánh giá kết quả BG-09 trên dữ liệu công khai (07/12).
- [x] Xin biên bản ghi nhận của bộ phận: Hoàng đã có (09/12). Bản gốc giữ ngoài repo, không commit.
- [x] Trả lời BG-23 trong `DECISIONS.md` (07/12).

## 8. Checklist "đủ để nộp" và mốc 9

Danh sách "đủ để nộp" của giảng viên, kèm mã việc. Duy đánh dấu khi mã việc tương ứng xong.

- [ ] Báo cáo tiểu luận theo mẫu và bản thảo arXiv 10–12 trang (BG-11 đã có PDF ở `Report/`, chờ dựng lại bản cuối sau dọn mã nội bộ; BG-13 đã đủ 7/7 phần trên `main`, chờ ghép LaTeX `Paper/`)
- [x] 4 RQ thống nhất ở mọi nơi, có RQ về triển khai tại công ty, mỗi RQ có câu trả lời có số (BG-01, chương 8)
- [x] Mục triết lý khoa học; đóng góp C1–C4 gắn RQ và bằng chứng (BG-03, BG-04)
- [x] Mỗi kết quả ghi loại bằng chứng; câu "KC tăng có ý nghĩa" đã sửa; số RQ1 thống nhất (BG-02, BG-05, BG-12 chốt 18/12)
- [x] Bảng từ khoá, chuỗi truy vấn, ≥ 8 bài bổ sung; `refs.bib` đủ (BG-06, `Reference/` `#143`)
- [x] Số liệu hiện trạng tại bộ phận, hình AS-IS/TO-BE (BG-07, ch1)
- [x] Kết quả xác nhận bộ kiểm chứng trên dữ liệu chưa dùng (BG-08, BG-09)
- [x] Pilot tại bộ phận kèm biên bản xác nhận, hoặc ghi rõ phạm vi mô phỏng (BG-10 xong: phiếu P1, CLI replay, `Industrial_Evaluation/` `#152`, và biên bản ghi nhận do trưởng bộ phận ký ngày 18/12 `#148` ở `Confirmation/README.md`)
- [ ] Repo đã làm sạch tên công ty và công cụ; có `EXPERIMENTS.md`, DOI dữ liệu, tag (BG-02 xong, `make_tables.sh` 26/26; chờ repo nộp lọc lịch sử & tag R3 20/12; hoãn Zenodo/công khai theo quyết định 17/12)
- [x] Bảng đóng góp CRediT đúng phần việc từng người, có khai báo AI (BG-15 đủ 7/7, `CONTRIBUTIONS.md`, `AI_USAGE.md`, Phụ lục A)

Đủ 10 dòng trên với P0 thì vào mức B; có pilot và biên bản ký thì đủ điều kiện mức A (8,5–10). Để lên khoảng 9, theo nhận xét của giảng viên, cần thêm (ước tính của nhóm, giảng viên không hứa điểm):

- [x] Mọi việc P1 xong: BG-16, BG-17, BG-18 và BG-10 (phiếu P1, CLI replay, biên bản do trưởng bộ phận ký ngày 18/12 ở `#148`, `Confirmation/README.md`) đều đã xong.
- [x] Ma trận đo hai tầng trong chương 4 (BG-04, Bảng 4.5).
- [x] Việc P2: BG-20 đã xong (Bảng 2.2 ch2); BG-22 ghi rõ hướng phát triển (ch7, ch8); BG-21 bỏ vì NDA.
- [x] `make_tables.sh` dựng lại mọi bảng số mà không gọi model, người ngoài nhóm chạy thử được (BG-14, 26/26).
- [x] Ý kiến 1 mở rộng và các phân tích cổng có mặt trong báo cáo và bản arXiv, đúng loại bằng chứng (BG-11, BG-12).

## 9. Kế hoạch nộp R3 (20/12), bản cuối (23/12) và ngoại lệ quyền ghi thư mục gốc

Cập nhật ngày **17/12/2026** (Hoàng duyệt ở `work/WS1-hoang/ke-hoach-nop-cuoi.md`, #132; Duy điều phối ghi theo quyết định 5 trong `DECISIONS.md` 17/12). Lịch này thay lịch nộp 19/12.

### 9.1. Mốc chính

| Mốc | Việc |
|---|---|
| **T5 17/12 (tối)** | Đủ phần bài báo tiếng Anh (Thuỳ Anh, Lưu); chốt 5 quyết định và ngoại lệ quyền ghi thư mục gốc (Duy) |
| **T6 18/12 (12:00)** | Khoá nội dung báo cáo (BG-12 vòng cuối, câu `ch6.md:98`, mục 8.5); ký biên bản (nếu kịp); tạo repo nộp riêng tư lọc lịch sử và mời giảng viên |
| **T7 19/12** | **12:00:** hoàn thiện mã V1.0 trong `Code/` (Việt). **Tối 19/12:** hoàn thiện tài liệu cài/dùng/tái lập, hồ sơ triển khai, `REVIEW_RESPONSE.md`, `Report/` (PDF + Word), nháp LaTeX `Paper/`, `CONTRIBUTIONS.md`, `AI_USAGE.md`, `README.md` gốc |
| **CN 20/12** | **12:00:** Thuỳ Anh hoàn tất cài & thử công cụ trên máy sạch. **17:00 ngừng nhận PR.** **23:00** nộp lần 3, tag `IT5440-R3-20261220` trên repo nộp |
| **T2 21/12 – T3 22/12** | Nhận góp ý R3 từ giảng viên (21/12); sửa theo góp ý và tập bảo vệ/trình diễn lần 1 (22/12) |
| **T4 23/12** | **12:00 ngừng nhận PR.** **18:00** gắn tag `IT5440-FINAL-20261223`; gửi xác nhận doanh nghiệp cho giảng viên qua kênh riêng trước **23:00** |
| **T5–T6 24–25/12** | Tập bảo vệ lần 2 trên máy sẽ dùng (không sửa tag) |
| **Sáng T7 26/12** | Bảo vệ và nghiệm thu công cụ trực tiếp (dự kiến) |

### 9.2. Phân công và ngoại lệ quyền ghi thư mục gốc (ngoại lệ quy tắc 1 của `AGENTS.md`)

Theo quyết định số 5 ngày 17/12 (`DECISIONS.md`), mỗi thành viên dưới đây **được phép tạo và chỉnh sửa** đúng các thư mục và tệp gốc gắn với tên mình để phục vụ cấu trúc nộp cuối, **bên cạnh** `work/WS<n>-<tên>/`. Quy tắc bảo vệ giữ nguyên: **không di chuyển hay đổi tên tệp cũ**, không sửa thư mục gốc của người khác, không sửa CLI v0.3 đã khoá hash (`work/WS6-viet/gates/`), không đưa tệp đăng nhập hay tên thật của người ký vào repo. Mọi PR vẫn đi qua nhánh cá nhân và kiểm 5 phép trước khi gộp.

| Người | Thư mục / tệp gốc được phép ghi (ngoại lệ quy tắc 1) | Nội dung chính | Hạn |
|---|---|---|---|
| **Trần Tuấn Việt** | `Code/`, `USAGE.md` | Mã V1.0 chép từ CLI v0.3 + adapter Behave + dự án mẫu + test + bảng chức năng xong/thử nghiệm/dự kiến; hướng dẫn dùng & 3 kịch bản (thường, biên, không kết luận được); sơ đồ kiến trúc công cụ cho báo cáo | `Code/`: 12:00 T7 19/12 · `USAGE.md` & sơ đồ: tối T7 19/12 |
| **Ngô Văn Tấn Lưu** | `INSTALL.md`, `Dockerfile` (cho công cụ), `Report/` | Hướng dẫn cài đặt và Dockerfile cho công cụ V1.0; dựng lại PDF sau `#131` và đặt bản PDF + bản Word vào `Report/` | Tối T7 19/12 |
| **Lê Hoàng Duy** | `REPRODUCE.md`, `Experiments/`, `CONTRIBUTIONS.md`, `AI_USAGE.md`, `README.md` (gốc) | Hướng dẫn tái lập 3 mức (`REPRODUCE.md`); mục lục `Experiments/` trỏ về dữ liệu cũ + bảng đối chiếu từng kết luận; `CONTRIBUTIONS.md` có link commit; `AI_USAGE.md`; viết lại `README.md` gốc theo mục 7 thông báo | Tối T7 19/12 (BG-12 vòng cuối: 12:00 T6 18/12) |
| **Đoàn Chính Hào** | `Industrial_Evaluation/` | Hồ sơ triển khai, khảo sát, AS-IS/TO-BE, thử nghiệm, đánh giá và phần tự xếp mức triển khai theo mục 5 của `ke-hoach-nop-cuoi.md` (chưa ghi "đã áp dụng vào quy trình" khi chưa có biên bản ký) | Tối T7 19/12 |
| **Nguyễn Thị Thu Hiền** | `Reference/`, `REVIEW_RESPONSE.md`, `Research/` | `Reference/` (`references.bib`, tổng quan, thêm bài NameRTS vào trích dẫn báo cáo); `REVIEW_RESPONSE.md` (đối chiếu 2 đợt đánh giá của thầy); nháp Research Blueprint 2–3 trang (7 mục) trong `Research/` | `Reference/`: T6 18/12 · `REVIEW_RESPONSE.md`: tối T7 19/12 · `Research/`: CN 20/12 |
| **Đinh Thuỳ Anh** | *(làm trong `work/WS3-thuyanh/`, hoặc thêm biên bản thử máy sạch vào `Code/` nếu Việt dẫn chiếu)* | Phần arXiv RQ4 đặc tả UT (tối 17/12); sửa câu `ch6.md:98` và UTQ-01 ngoài mẫu nếu kịp (12:00 18/12); cài và thử công cụ trên máy sạch theo `INSTALL.md` với 3 kịch bản + 1 đầu vào tự chọn | 12:00 CN 20/12 (thử máy sạch) |
| **Đỗ Việt Hoàng / Máy chính** | `Paper/`, `Confirmation/`, `Supplementary/`, `Presentation/` | Chuyển bài báo sang LaTeX 10–12 trang (`Paper/`); tình trạng và nội dung ẩn danh biên bản xác nhận (`Confirmation/`, bản ký thật gửi riêng); phụ lục cắt bớt nếu bài báo vượt 12 trang (`Supplementary/`); slide ghép bảo vệ (`Presentation/`); dựng repo nộp riêng tư lọc lịch sử, mời giảng viên, chạy bộ kiểm và gắn tag | Nháp `Paper/` tối T7 19/12; repo nộp T6 18/12; tag R3 20/12, FINAL 23/12 |

**Đổi người ngày 20/12 (Hoàng quyết, #54):** Hoàng và máy chính nhận `Report/` cùng `work/WS5-luu/bao_cao/latex/` của Lưu, và `Research/`, `REVIEW_RESPONSE.md` cùng các chỗ cần sửa trong `work/WS2-hien/` của Hiền, để kịp lần nộp 3. Commit cũ của hai bạn giữ nguyên. Máy chính cũng được sửa dòng `Research/` trong `README.md` gốc và dòng của Hoàng trong `AI_USAGE.md`.

*Lưu ý chung:* Hoãn tự nộp arXiv, đăng Zenodo và công khai repo tới khi giảng viên duyệt (`DECISIONS.md` 17/12). Bản Data Availability của Lưu viết theo hướng công bố sau khi được duyệt, chưa ghi DOI.
