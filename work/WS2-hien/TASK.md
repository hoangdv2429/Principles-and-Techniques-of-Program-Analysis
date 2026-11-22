# TASK · Nguyễn Thị Thu Hiền · WS2 tài liệu, thống kê, rà soát 1

Thư mục: `work/WS2-hien/` · Nhánh: `ws2-hien`. Đọc `AGENTS.md` trước. Hiền không dựng nhánh chạy, không chạy máy.

## Việc 1 · Dàn ý related work (hạn 22/11)

- Đầu vào: 3 bài gốc nhóm đã đọc (sheet "Ý hiểu về 3 paper research") và 11 bài ScienceDirect đã có danh sách.
- Tìm thêm bài cho ba nhóm còn trống: đặc tả kiểm thử do AI sinh; truy vết yêu cầu tới test; thực nghiệm trong công nghiệp với test sinh bằng LLM.
- Đầu ra:
  - `work/WS2-hien/related_work.md`: dàn ý theo nhóm. Mỗi bài 1–2 câu về đóng góp và liên hệ với đề tài.
  - `work/WS2-hien/refs.bib`.
- Mỗi bài phải có DOI hoặc arXiv id, và Hiền đã tự mở xem. AI không được thêm bài Hiền chưa kiểm tra là có thật.
- Sau 22/11: viết bản nháp mục related work từ dàn ý.

## Việc 2 · Giao thức phân tích E2 (hạn 22/11, chốt trước khi xem kết quả E2)

- Đầu vào: `work/WS1-hoang/e2-khung.md` (khung của Hoàng), `results/E2/README.md` (thiết kế: 30 instance nhánh B đạt ở cả 2 lượt E1, mỗi instance cài 1 mutant có sẵn) và `work/WS6-viet/e2-review.md` (rà soát thiết kế). Không mở E2 và E2ctrl cho tới khi nhãn được chốt (`AGENTS.md`, quy tắc 7).
- Giao thức phải trả lời:
  1. Một chỉ số chính và các chỉ số phụ theo khung, định nghĩa chính xác:
     - chính: tỷ lệ test chép lỗi vào oracle. Test trượt khi chạy trên code đúng mới chỉ là dấu hiệu; chỉ gán nhãn "chép lỗi" khi assertion khớp hành vi của mutant và trái yêu cầu (README E2). Giao thức ghi rõ cách gán nhãn và ai duyệt (`AGENTS.md`, quy tắc 8);
     - phụ: tỷ lệ test trượt trên code đúng; tỷ lệ test còn diệt được lỗi đã cài (mẫu số 30). KillComplete để nối với E1, không kiểm định.
  2. Mốc so sánh chính là lượt đối chứng E2ctrl (B gốc và A chỉ là mô tả phụ). Kiểm định theo khung mục 4: khoảng tin cậy chính xác cho tỷ lệ, McNemar chính xác cho cặp, không dùng bootstrap theo feature.
  3. Phân tích chính và phân tích thăm dò. Ví dụ: tách theo loại mutant (16/30 là ReturnValue: 14 `return None`, 1 `return null`, 1 `return false`; xem `results/E2/inputs/sample.tsv`) là chính hay thăm dò.
  4. Xử lý lượt sinh lỗi, lượt bị loại, và instance không chấm được.
  5. Với n = 30, khoảng tin cậy rộng cỡ nào. Kết luận nào sẽ không đưa ra.
- Đầu ra: `work/WS2-hien/e2-protocol.md`.
- Chốt nghĩa là PR chứa file này đã được gộp vào `main`. Sau đó mọi thay đổi ghi ở mục "Sửa đổi" cuối file, có ngày và lý do.
- Hiền viết giao thức từ khung của Hoàng (`work/WS1-hoang/e2-khung.md`). Khung chốt chỉ số chính, định nghĩa và kiểm định; Hiền chi tiết hoá thành giao thức chạy được, không đổi phần khung đã chốt. Chỗ nào thấy khung cần sửa thì báo Hoàng; thay đổi được Hoàng đồng ý ghi ở mục "Sửa đổi" cuối file, có ngày và lý do.
- Ngoại lệ quy tắc 1 (`AGENTS.md`): ngày 21/11 và 22/11 Hoàng cho AI trên máy chính sửa Việc 2 của file này.
- Ngoại lệ quy tắc 1 (`AGENTS.md`), một lần: ngày 22/11 Hoàng nhận sửa thay Hiền sau khi chốt và giao AI trên máy chính soạn, trong `e2-protocol.md` và dòng trạng thái tương ứng ở `README.md`: ghi 4 dòng đã duyệt, luật 1, hash script. Hoàng duyệt trước khi push.

## Việc 3 · Rà soát độc lập phân tích A+ (hạn 23/11, sau khi A+ mẫu vừa chấm xong)

- Đầu vào:
  - `instances.jsonl` của A+ dưới `results/Aplus2/`;
  - `instances.jsonl` của nhánh A ở `results/E1/` và `results/E1r2/` trên cùng 45 instance.
- Tự viết `work/WS2-hien/aplus_recompute.py`, tính: Pass và KillComplete của A và A+, số cặp lệch (instance A đạt mà A+ trượt và ngược lại).
- Chỉ sau khi có số của mình mới đọc `tools/aplus/compare.py` và kết quả của nó (`AGENTS.md`, quy tắc 6).
- Đầu ra: `work/WS2-hien/aplus_review.md`, ghi chỗ khớp, chỗ khác, và nguyên nhân nếu khác.

## Việc 4 · Phân loại nguyên nhân lượt trượt (hạn 30/11, Thuỳ Anh rà soát)

- Phạm vi: mọi dòng `passed = false` của E1 (2 lượt, nhánh A và B) và A+ (pilot và mẫu vừa). E1 lượt 1 có 29 lượt trượt (A 22, B 7), đều là `assertion_failure`.
- Đọc cho mỗi lượt trượt:
  - test sinh ra: `predictions.norm.jsonl`, trường `produced_files[].code`;
  - lỗi: `exec.jsonl`, trường `per_step[].error` và `stdout_tail`;
  - kịch bản: in trong `stdout_tail`; cần bản đầy đủ thì lấy từ Req2Test-Bench commit `c0d7138`.
- Nhãn: `hieu_sai_yeu_cau`, `sai_gia_tri_ky_vong`, `goi_sai_api`, `khac`. Định nghĩa từng nhãn, ví dụ thật và quy tắc khi một lượt hợp nhiều nhãn ghi trong `work/WS2-hien/fail_causes.md`.
- Đầu ra: `work/WS2-hien/fail_causes.csv`, các cột:
  `thi_nghiem,luot,nhanh,instance_id,outcome,nhan,giai_thich,bang_chung,de_xuat_boi,duyet_boi`
  - `bang_chung`: đoạn assert sai hoặc thông báo lỗi, ngắn.
  - `de_xuat_boi`: `ai` hoặc `nguoi`.
  - `duyet_boi`: tên Hiền, bắt buộc ở mọi dòng.
- Xong khi: mọi dòng có nhãn đã duyệt; mỗi nhãn có ví dụ dẫn chứng; chỗ Thuỳ Anh không đồng ý (`work/WS3-thuyanh/fail_causes_review.csv`) đã thống nhất hoặc ghi rõ là bất đồng.

## Việc 5 · Mã hoá lại 10% ca UT cho Thuỳ Anh

- Đầu vào: danh sách `work/WS3-thuyanh/recode_sample.csv` (không có nhãn) và `work/WS3-thuyanh/codebook.md`.
- Làm tay, không dùng AI, không mở `ut_codes.csv` của Thuỳ Anh (`AGENTS.md`, quy tắc 8).
- Đầu ra: `work/WS2-hien/ut_recode.csv`, các cột `thi_nghiem,feature,test_id,nhan`.

## Việc 6 · Slide M2 (hạn 24/11)

- 1–2 slide và lời nói khoảng 2–3 phút: related work, và giao thức E2 hoặc nguyên nhân lượt trượt (phần nào có trước). Đặt ở `work/WS2-hien/m2/`.

## Việc 7 · Gán nhãn và phân tích E2 (nhãn: hạn sáng 24/11; phân tích: chiều 24/11; **khi có gói thì làm trước các việc còn lại**)

Hoàng giao ngày 22/11. Ngoại lệ quy tắc 1 (`AGENTS.md`): Hoàng cho AI trên máy chính thêm việc này vào TASK.

- **Điều kiện bắt đầu:** giao thức đã gộp và Duy đã giao gói `work/WS7-duy/e2-goi/`.
- **Trước khi nhãn được chốt:** chỉ đọc gói ẩn danh. Không chạy `e2_analysis.py run` trên E2, không mở E2, E2ctrl, không hỏi Duy về số liệu. AI đề xuất nhãn chạy trong một phiên mới, ở thư mục ngoài repo chỉ có gói và tiêu chí gán nhãn của giao thức.
- **Các bước:**
  1. Gán nhãn vào `work/WS2-hien/e2_labels.csv`, các cột theo giao thức. AI được đề xuất, Hiền duyệt từng dòng (`duyet_boi`).
  2. Gán xong thì chỉ push `work/WS2-hien/e2_labels.sha256`. Tính hash sau khi đổi CRLF thành LF, để Windows và Linux ra cùng số:
     `python -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read().replace(b'\r\n',b'\n')).hexdigest())" work/WS2-hien/e2_labels.csv`
  3. Khi cả Hiền và Hoàng đã push hash thì mới push file nhãn và xem nhãn của nhau (`work/WS1-hoang/e2_labels.csv`). Kiểm hash khớp.
  4. Tính đồng thuận, rồi hai người thống nhất các ca lệch, vẫn trên mã ẩn danh. Ghi lại các ca đó.
  5. Ghi `work/WS2-hien/e2_labels_agreed.csv` (`ma_an,nhan_cuoi`, không có ca trượt thì chỉ có dòng tiêu đề) và mở PR. Gộp file này là chốt nhãn.
  6. Sau khi Duy công bố bảng giải mã: nối thành `work/WS2-hien/e2_labels_final.csv` và hai file nhãn riêng cho độ nhạy theo người gán, rồi chạy phân tích theo giao thức.
- **Đầu ra cuối:** `work/WS2-hien/e2_results.md`, có độ đồng thuận, các giới hạn và mọi sai khác so với giao thức.

## Sản phẩm cuối

`work/WS2-hien/README.md` liệt kê các sản phẩm trên, ngày làm, và phần nào dùng AI.
