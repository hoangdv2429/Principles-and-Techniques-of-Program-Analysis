# TASK · Ngô Văn Tấn Lưu · WS5 dữ liệu nền DevBench, mẫu báo cáo

Thư mục: `work/WS5-luu/` · Nhánh: `ws5-luu`. Đọc `AGENTS.md` trước.

## Việc 1 · Nhận việc (hạn 21/11)

- Điền sheet "Ý hiểu về 3 paper research", báo Hoàng là đã nhận việc. Việc này không làm trong repo.

## Việc 2 · Build 5 repo DevBench và đo dữ liệu nền (hạn 23/11)

- Clone DevEval đúng commit (ngoài thư mục repo này):
  `git clone https://github.com/open-compass/DevEval.git && git -C DevEval checkout bb593c1f`
- 5 repo: `DevEval/benchmark_data/java/{idcenter,java_heap,image-similarity,redis-cache,Actor_relationship_game}`.
  - Đọc `repo_config.json` của từng repo: thư mục test, `setup_shell_script.sh`, `unit_test_script.sh` nếu có.
  - Docker của DevEval dùng JDK 14. Dùng JDK 14 nếu được; nếu không thì ghi rõ bản đã dùng.
  - `redis-cache` cần Redis đang chạy để test.
- Đo độ phủ JaCoCo bằng Gradle init script (`work/WS5-luu/jacoco.init.gradle`), không sửa file build của repo.
- Viết `work/WS5-luu/build.sh` để chạy lại cả 5 repo.
- Đầu ra: `work/WS5-luu/build_baseline.csv`, các cột:
  `repo,build_ok,jdk,so_test,so_test_dat,thoi_gian_s,line_cov_pct,branch_cov_pct,ghi_chu`
- Xong khi: Hào dùng được bảng để chọn repo; `build.sh` chạy lại ra đúng bảng.

## Việc 3 · Mẫu Word báo cáo (hạn 26/11)

- Quy cách của trường:
  - Times New Roman 13, dãn dòng 1,5;
  - lề trên 3,5 cm, dưới 3 cm, trái và phải 2,5 cm;
  - số trang ở giữa chân trang;
  - mục tối đa 4 cấp;
  - đầu đề bảng ở trên bảng, đầu đề hình ở dưới hình;
  - trích dẫn dạng [x,y,z].
- Dùng style của Word cho heading, caption và mục lục, để cả nhóm viết vào mà không phải chỉnh tay.
- Đầu ra: `work/WS5-luu/mau_bao_cao.docx`, kèm một trang ví dụ có bảng, hình và trích dẫn.
- Xong khi: cả nhóm viết được mục của mình vào mẫu.

## Việc 4 · Cùng Hào đo JUnit (khi Hào có test)

- Chạy build và JaCoCo cho test của Hào bằng `build.sh` và init script của Việc 2. Phần ghi kết quả nằm trong `work/WS4-hao/rq1_devbench.csv` của Hào.

## Việc 5 · Slide M2 (hạn 24/11)

- 1–2 slide và lời nói khoảng 2–3 phút: bảng dữ liệu nền DevBench. Đặt ở `work/WS5-luu/m2/`.

## Sản phẩm cuối

`work/WS5-luu/README.md` liệt kê các sản phẩm trên, ngày làm, và phần nào dùng AI.
