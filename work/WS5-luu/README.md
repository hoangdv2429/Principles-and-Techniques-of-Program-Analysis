# WS5 · Dữ liệu nền DevBench, mẫu báo cáo

Người làm: Ngô Văn Tấn Lưu · Nhánh: `ws5-luu` · Việc chi tiết: [TASK.md](TASK.md)

## Sản phẩm

| Việc | Sản phẩm | Ngày | Trạng thái |
|---|---|---|---|
| 2 | `build.sh`, `jacoco.init.gradle`, `build_baseline.csv` | 21/11/2026 | xong |
| 3 | `mau_bao_cao.docx` | | chưa làm |
| 4 | Chạy JaCoCo cho test của Hào | | chờ test của Hào |
| 5 | `m2/slides.pdf`, `m2/loi_noi.md` (slide và lời nói M2) | 21/11/2026 | xong |

## Việc 2 · Dữ liệu nền 5 repo DevBench

### Đầu vào

- DevEval, commit `bb593c1f`, 5 repo ở `benchmark_data/java/`: idcenter, java_heap, image-similarity, redis-cache, Actor_relationship_game.
- Chỉ chạy unit test (`./gradlew test`, thư mục `unit_tests` trong `repo_config.json`). Không chạy acceptance test.

### Môi trường

- Docker image `ws5-devbench-jdk14` từ [Dockerfile](Dockerfile): `adoptopenjdk:14-jdk-hotspot` (JDK 14.0.2, giống bản JDK 14 trong Docker của DevEval) và `redis-server` 5.0.7.
- Gradle lấy theo wrapper của từng repo (7.5.1 đến 8.5). JaCoCo 0.8.7 theo `build.gradle` của repo.
- Đã chạy trên macOS arm64 với Docker (colima).

### Cách chạy lại

```bash
git clone https://github.com/open-compass/DevEval.git ../DevEval   # đặt cạnh repo nhóm
git -C ../DevEval checkout bb593c1f
work/WS5-luu/build.sh                 # cả 5 repo
work/WS5-luu/build.sh redis-cache     # hoặc một repo
```

`build.sh` làm các bước sau:

1. Kiểm tra DevEval đúng commit, build image Docker.
2. Chép từng repo ra `~/.cache/ws5-devbench/` để không đụng vào DevEval.
3. Trong container, chạy [run_in_container.sh](run_in_container.sh):
   - `gradlew testClasses`: thành công thì `build_ok = 1`.
   - `gradlew test jacocoTestReport` với init script [jacoco.init.gradle](jacoco.init.gradle), đo thời gian.
4. [parse_results.py](parse_results.py) đọc JUnit XML và báo cáo XML của JaCoCo, ghi `build_baseline.csv`. Log ở `logs/`.

Init script bật JaCoCo và `ignoreFailures` cho task test, nên có test trượt vẫn ra báo cáo độ phủ. Không sửa file build nào của repo.

### Kết quả (21/11/2026)

| repo | build_ok | so_test | so_test_dat | thoi_gian_s | line_cov_pct | branch_cov_pct |
|---|---|---|---|---|---|---|
| idcenter | 1 | 4 | 4 | 6.1 | 54.2 | 48.0 |
| java_heap | 1 | 2 | 2 | 6.1 | 45.3 | 42.2 |
| image-similarity | 1 | 2 | 2 | 10.2 | 67.5 | 71.9 |
| redis-cache | 1 | 17 | 17 | 25.5 | 72.8 | 53.1 |
| Actor_relationship_game | 1 | 16 | 16 | 26.3 | 64.3 | 63.5 |

Chạy `build.sh` hai lượt. Số test và độ phủ khớp nhau, thời gian lệch 1–2 giây.

### Ý nghĩa các cột

| Cột | Nghĩa |
|---|---|
| `so_test` | Tổng số test case trong các file `build/test-results/test/TEST-*.xml` |
| `so_test_dat` | `so_test` trừ số test trượt, lỗi hoặc bị bỏ qua |
| `thoi_gian_s` | Thời gian chạy `gradlew test jacocoTestReport`, tính cả khởi động Gradle (dùng `--no-daemon`). Chỉ để tham khảo, mỗi lần chạy lệch vài giây. |
| `line_cov_pct`, `branch_cov_pct` | Counter `LINE` và `BRANCH` ở mức toàn báo cáo JaCoCo (`covered / (covered + missed)`), chỉ tính code trong `src/main` |

### Ghi chú

- **java_heap:** wrapper tải Gradle 8.0 từ mirror Tencent, mirror này timeout hoặc trả file zip hỏng. `build.sh` đổi URL sang `services.gradle.org`, cùng bản 8.0, trên bản sao. Cột `ghi_chu` có ghi lại việc này.
- **Actor_relationship_game:** test gọi TMDB API thật. Kết quả phụ thuộc mạng và API lúc chạy. Key lấy từ `setup_shell_script.sh` của repo.
- **redis-cache:** Redis được khởi động trong container trước khi chạy test, giống `unit_test_script.sh` của repo.

## Việc 5 · Slide M2

- `m2/slides.pdf`: 2 slide Beamer (16:9) về dữ liệu nền DevBench, khoảng 2 phút 30.
- `m2/loi_noi.md`: lời nói cho từng slide, câu chuyển ý, và câu hỏi có thể gặp.
- Số liệu trên slide không gõ tay. `m2/make_data.py` đọc `build_baseline.csv` và sinh `m2/gen/data.tex`, gồm các số tổng, bảng và biểu đồ. Sau đó `slides.tex` đọc file này.

Cách build lại (cần TeX Live có XeLaTeX, Beamer, TikZ; font TeX Gyre Heros đi kèm TeX Live):

```bash
cd work/WS5-luu/m2
python3 make_data.py
latexmk -xelatex slides.tex
```

## Phần dùng AI

Claude Code đã giúp viết `Dockerfile`, `jacoco.init.gradle`, `run_in_container.sh`, `build.sh`, `parse_results.py`, slide M2 (`m2/make_data.py`, `m2/slides.tex`), bản nháp lời nói `m2/loi_noi.md` và README này. Người làm tự chạy lại `build.sh`, đọc log và kiểm tra bảng trước khi mở PR.
