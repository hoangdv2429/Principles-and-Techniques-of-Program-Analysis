# TASK · Đoàn Chính Hào · WS4 case study DevBench

Thư mục: `work/WS4-hao/` · Nhánh: `ws4-hao`. Đọc `AGENTS.md` trước.

Ngoại lệ quy tắc 1 (`AGENTS.md`), một lần: ngày 22/11 Hoàng giao AI trên máy chính đính chính lỗi trong `README.md`, `chon_repo.md`, `prd_review.md` sau review MR #3, không đổi thang, điểm, intake.

Câu hỏi của phần này (RQ1 trên DevBench): ca UT do công cụ BA tạo sinh, khi chuyển thành JUnit, chạy được và đạt tới đâu?

## Chuẩn bị

- Clone DevEval đúng commit (ngoài thư mục repo này, vì `DevEval/` nằm trong `.gitignore`):
  `git clone https://github.com/open-compass/DevEval.git && git -C DevEval checkout bb593c1f`
- 5 repo Java: `DevEval/benchmark_data/java/{idcenter,java_heap,image-similarity,redis-cache,Actor_relationship_game}`. Mỗi repo có `docs/PRD.md` và `repo_config.json`.
- Cần JDK (Docker của DevEval dùng JDK 14) và Gradle wrapper có sẵn trong repo.

## Việc 1 · Đọc PRD của 5 repo (hạn 22/11, làm song song khi Lưu build)

- Đầu vào: `docs/PRD.md` của 5 repo; cần thì xem thêm `docs/UML_class.md` và `docs/architecture_design.md`. Việc này không cần build.
- Với mỗi repo, ghi:
  - số yêu cầu chức năng tách ra được;
  - yêu cầu có nêu cụ thể đầu vào, đầu ra và hành vi khi lỗi hay không;
  - chỗ mơ hồ hoặc mâu thuẫn, kèm trích dẫn ngắn từ PRD;
  - viết đầu vào cho công cụ BA từ PRD này dễ hay khó, vì sao.
- Chấm điểm độ rõ theo thang 1–3. Hào tự định nghĩa thang và ghi ở đầu file.
- Đầu ra: `work/WS4-hao/prd_review.md`, có bảng tổng hợp gồm repo, điểm độ rõ, lý do.
- Phần Hào tự làm, không giao cho AI: định nghĩa thang và chấm điểm. AI được tóm tắt PRD và gợi ý chỗ mơ hồ, nhưng Hào phải tự đọc lại để xác nhận.

## Việc 2 · Chọn repo (hạn 23/11)

- Đầu vào: bảng của Lưu (`work/WS5-luu/build_baseline.csv`) và `work/WS4-hao/prd_review.md`.
- Chọn 1–2 repo theo các tiêu chí: build được, test gốc chạy được, PRD đủ rõ để viết yêu cầu, kích thước vừa.
- Đầu ra: `work/WS4-hao/chon_repo.md`, ghi lý do chọn và lý do loại các repo còn lại.

## Việc 3 · Đầu vào cho công cụ BA (hạn 23/11)

- Viết `work/WS4-hao/intake/<repo>.md` từ `docs/PRD.md` của repo, theo đúng khuôn của `results/Aplus/intake/*.md`.
- Mở PR, rồi báo Việt chạy. Việt sẽ đặt kết quả ở `results/DevBench/masterba/<repo>/`.

## Việc 4 · Chuyển ca UT thành JUnit (khi có đặc tả UT; Lưu cùng làm phần build và đo)

- Đầu vào: `results/DevBench/masterba/<repo>/json/test_ut/DOC-TEST_UT-*.json`. Mỗi ca có `test_id`, `input`, `expected`, `steps`.
- Mỗi ca UT thành đúng một phương thức JUnit, tên có `test_id`. Mã nguồn đặt ở `work/WS4-hao/junit/<repo>/`.
- Viết `work/WS4-hao/run.sh`: chép test vào bản DevEval, chạy Gradle, đo JaCoCo.
- Không sửa giá trị kỳ vọng cho khớp với code. Test trượt là kết quả cần đo, không phải lỗi cần sửa. Chỉ được sửa lỗi dịch thuần tuý (sai cú pháp, sai tên lớp) và phải ghi lại.
- Đầu ra: `work/WS4-hao/rq1_devbench.csv`, các cột:
  `repo,test_id,bien_dich,chay,dat,ly_do_truot,dac_ta_dung_prd,ghi_chu`
  - `dac_ta_dung_prd` (`co`, `khong`, `khong_ro`) do Hào tự đánh giá, tách khỏi chuyện test có khớp code hay không.
- Kèm bảng độ phủ JaCoCo trước và sau khi thêm test.
- Phần Hào tự làm, không giao cho AI: đánh giá `dac_ta_dung_prd`; kiểm tra mỗi JUnit đúng nghĩa ca UT gốc.
- Xong khi: có tỷ lệ ca UT thành test biên dịch được, chạy được, đạt; `run.sh` chạy lại ra đúng bảng.

## Việc 5 · Slide M2 (hạn 24/11)

- 1–2 slide và lời nói khoảng 2–3 phút: repo đã chọn, đầu vào cho công cụ BA, kế hoạch đo. Đặt ở `work/WS4-hao/m2/`. Gọi công cụ là "công cụ BA tạo sinh".

## Sản phẩm cuối

`work/WS4-hao/README.md` liệt kê các sản phẩm trên, ngày làm, và phần nào dùng AI.
