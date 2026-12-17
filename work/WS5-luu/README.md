# WS5 · Dữ liệu nền DevBench, mẫu báo cáo

Người làm: Ngô Văn Tấn Lưu · Nhánh: `ws5-luu` · Việc chi tiết: [TASK.md](TASK.md)

## Sản phẩm

| Việc | Sản phẩm | Ngày | Trạng thái |
|---|---|---|---|
| 2 | `build.sh`, `jacoco.init.gradle`, `build_baseline.csv` | 21/11/2026 | xong |
| 3 | `mau_bao_cao.docx`, `mau/` (script sinh mẫu) | 30/11/2026 | xong, trễ 4 ngày so với hạn 26/11 |
| 4 | `junit_hao/`: số chính thức cho JUnit của Hào, so với bản đối chiếu của Hào | 30/11/2026 | xong; khớp 52/52 ca và độ phủ |
| 5 | `m2/slides.pdf`, `m2/loi_noi.md` (slide và lời nói M2) | 21/11/2026 | xong |
| BG-07 | `hien_trang/bang_hien_trang.md` (bảng 4 chỉ số hiện trạng từ biên bản phỏng vấn; xem `hien_trang/README.md`) | 11/12/2026 | Lưu đã duyệt 11/12/2026; gộp #40 |
| BG-07 (issue #41) | `hien_trang/as_is.md` (hình AS-IS và bảng các bước, từ biên bản §4, §6 và slide báo cáo lần 1) | 11/12/2026 | Lưu đã duyệt 11/12/2026; gộp #44. Hào đối chiếu 12/12/2026: không có điểm cần sửa (`work/WS4-hao/khao_sat/doi_chieu_as_is.md` §3); 13/12/2026 sửa theo trả lời bổ sung của Hoàng (4 điểm chưa rõ: review tuần tự, tài liệu bị trả lại, review UT code, cách viết UT code). 14/12/2026 đối chiếu trả lời bổ sung của P1 (biên bản §8): không câu nào về hình, giữ nguyên; `bang_hien_trang.md`, mục 1.3 và slide 1 BG-19 sửa theo câu 5, 7 |
| BG-11 chương 1 | `bao_cao/ch1_1.3.md` (mục 1.3 hiện trạng có số liệu), `bao_cao/ch1_1.4.md` (mục 1.4 AS-IS: hình, bảng các bước, điểm nguồn không nêu) | 12/12/2026 | nháp, thay mục 1.3 và 1.4 trong `work/WS4-hao/bao_cao/ch1.md` khi ghép |
| BG-11 khung Word (#48) | `bao_cao/bao_cao.docx` (khung báo cáo, đủ đề mục chương 1–8 theo bảng BG-11), `mau/kiem_quy_cach.py` (kiểm quy cách tự động) | 13/12/2026 | khung xong; ghép chương từ 15/12. Cần mở bằng Word, cập nhật field để xem mục lục và ngắt trang |
| BG-11 bản ghép LaTeX (#48) | `bao_cao/latex/` (`ghep.py` ghép markdown của cả nhóm bằng pandoc, ra `main.pdf`; danh sách chỗ lệch ở `gen/canh_bao.md`) | 14/12/2026 | bản ghép đầu, đủ chương 1–7 đã gộp, chương 8 và mục BG-10 để trống. Đổi từ Word sang LaTeX: Hoàng đồng ý 14/12. AI viết script và khung; Lưu kiểm PDF |
| BG-14 (#48) | `bg14/README.md` (danh sách file còn tên và đề xuất dữ liệu tách sang Zenodo), `bg14/tim_ten.py`, `bg14/du_lieu_nang.py` và các file `.tsv` | 13/12/2026 | gửi Duy (hạn 16/12). Chỉ liệt kê, chưa sửa file gốc. AI viết script và soạn danh sách; Lưu duyệt. Thư mục `bg14/` là tài liệu nội bộ, loại khỏi bản công bố |
| BG-10 (#54) | `bg10/tong_hop.md` (tổng hợp phiếu đánh giá của P1) | 14/12/2026 (khung); 16/12/2026 (điền) | điền từ `work/WS1-hoang/bg10/phieu_p1.md` (nhận 16/12): L1–L4 = 5, 5, 4, 5, chép nguyên M1–M3, ghi chú theo 6 điểm của Hoàng (#54); Hào chép sang `work/WS4-hao/pilot/tong_hop.md`. AI dựng khung, chép phiếu và soạn nháp phần tóm tắt; câu chép nguyên được kiểm bằng script so với phiếu; Lưu duyệt |
| BG-19 (#54) | `bao_ve/slides.pptx` (3 slide: hiện trạng, AS-IS, dữ liệu nền DevBench), `bao_ve/loi_noi.md`, `bao_ve/make_slides.py` | 14/12/2026 | xong bản đầu, PR trước tối 16/12; Hoàng ghép. Số do script đọc từ `bao_cao/ch1_1.3.md`, `build_baseline.csv`, `junit_hao/so_sanh_ca_ut.csv`. AI viết script, vẽ hình, soạn nháp lời nói; Lưu duyệt |
| BG-15 | `credit_luu.md` (vai trò CRediT và khai báo AI của Lưu) | 13/12/2026, cập nhật 14/12/2026 | gửi Duy (hạn 15/12). Còn 4 dòng "[cập nhật khi xong]" (ghép Word, tổng hợp phiếu BG-10, repo công bố BG-14, arXiv BG-13), báo Duy khi xong. AI soạn từ README, `DECISIONS.md` và lịch sử commit; Lưu duyệt |

## BG-11 · Chương 1, mục 1.3 và 1.4

- Đầu vào: biên bản phỏng vấn ẩn danh `work/WS1-hoang/phong_van/bien_ban_phong_van.md`; `hien_trang/bang_hien_trang.md`; `hien_trang/as_is.md` (slide báo cáo tiến độ lần 1, slide 3, 4, 32); nháp `work/WS4-hao/bao_cao/ch1.md` của Hào.
- Chạy lại: không có script. Không có số tự tính; mọi số chép từ biên bản và ghi nguồn (§ của biên bản hoặc số slide).
- Đầu mỗi file có ghi chú "xoá khi ghép": chỗ khác với nháp của Hào, phần giữ của Hào (bốn điểm hiện trạng, đoạn sáu chủ đề do Hào mã hoá), và việc khi ghép vào Word.
- Phần dùng AI: Claude Code đối chiếu nháp 1.3, 1.4 của Hào với bảng hiện trạng, hình AS-IS và biên bản, rồi soạn nháp hai mục; Lưu duyệt từng câu.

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

## Việc 3 · Mẫu Word báo cáo

File: [`mau_bao_cao.docx`](mau_bao_cao.docx). Mở bằng Microsoft Word. Khi Word hỏi *"update the fields"*, chọn **Yes** để tạo mục lục, danh mục bảng và danh mục hình.

### Quy cách đã áp dụng

Theo `Reference/thong-bao/HuongDanTieuLuan 2026.pdf`, mục III.1:

| Quy cách | Cách làm trong mẫu |
|---|---|
| Times New Roman 13, căn hai bên, dãn dòng 1,5, cách đoạn trên 6 pt | Style `Normal` (thụt dòng đầu 1 cm) |
| Lề trên 3,5 cm, dưới 3 cm, trái và phải 2,5 cm; khổ A4 | Cài sẵn ở cả 3 phần (section) |
| Số trang ở giữa chân trang | Footer có field `PAGE`. Trang bìa không có số, phần đầu đánh i, ii, iii, nội dung chính đánh lại từ 1 |
| Tối đa 4 cấp, đánh số dạng 4.1.2.3 | `Heading 1` đến `Heading 4`, tự đánh số `CHƯƠNG 1`, `1.1`, `1.1.1`, `1.1.1.1` |
| Chương 16 đậm; mục 14 hoa đậm; tiểu mục 14 đậm; tiểu mục con 14 nghiêng | Định dạng của 4 style heading tương ứng |
| Bảng, hình đánh số theo chương, căn giữa | Style `Caption` với field `STYLEREF 1 \s` và `SEQ Bảng`/`SEQ Hình`, ví dụ "Bảng 5.1" |
| Đầu đề bảng ở trên, đầu đề hình ở dưới | Theo cách đặt trong trang ví dụ |
| Công thức đánh số (5.1) ở lề phải | Style `Công thức`: tab giữa cho công thức, tab phải cho số |
| Trích dẫn dạng [x,y,z]; danh mục tài liệu theo mẫu | Style `Tài liệu tham khảo` tự đánh [1], [2]…; tác giả trên 3 người ghi "và cộng sự" |
| Bố cục: bìa, cam kết, mục lục, danh sách bảng, hình, từ viết tắt, nội dung, phụ lục, tài liệu tham khảo | Đủ các phần theo đúng thứ tự này |

Trang ví dụ là Chương 5, mục 5.1 "Dữ liệu nền DevBench". Trang này có đề mục đủ 4 cấp, Bảng 5.1, Hình 5.1, công thức (5.1), tham chiếu chéo và trích dẫn [2], [1,2], [1,3], [4]. Số liệu lấy từ `build_baseline.csv` (Việc 2), không gõ tay.

### Cách dùng (cho cả nhóm)

- **Viết mục:** chọn style trong Home > Styles: `Heading 2` cho mục, `Heading 3` cho tiểu mục, `Heading 4` cho tiểu mục con, `Normal` cho thân bài. Không gõ số đề mục bằng tay. Mỗi nhóm tiểu mục có ít nhất 2 mục.
- **Bảng mới:** chép đầu đề "Bảng 5.1…" và bảng mẫu, rồi sửa nội dung. Chữ trong bảng dùng style `Nội dung bảng`.
- **Hình mới:** chèn hình vào một đoạn style `Hình`, chép đầu đề "Hình 5.1…" đặt dưới hình.
- Muốn dùng References > Insert Caption thì tạo nhãn mới `Bảng` hoặc `Hình`, bấm Numbering và chọn *Include chapter number*, *Heading 1*, dấu chấm. Word sẽ sinh đúng field như mẫu.
- **Nhắc tới bảng, hình:** dùng References > Cross-reference, kiểu *Only label and number*, để số tự cập nhật.
- **Trích dẫn:** gõ [x,y,z] theo số trong danh mục tài liệu tham khảo. Số tài liệu chung của nhóm theo `Reference/README.md`.
- **Cập nhật số:** Ctrl+A rồi F9 (trên Mac là Cmd+A rồi F9 hoặc Fn+F9). Số bảng, hình, mục lục sẽ cập nhật theo.
- Các chương 1–4 và 6 là khung tạm. Đề cương chương do Hoàng chốt.

### Cách tạo lại

```bash
python3 work/WS5-luu/mau/make_figure.py     # vẽ Hình 5.1 từ build_baseline.csv (cần xelatex, pdftoppm)
python3 work/WS5-luu/mau/make_template.py   # sinh mau_bao_cao.docx và bao_cao/bao_cao.docx, chỉ dùng thư viện chuẩn Python
python3 work/WS5-luu/mau/kiem_quy_cach.py   # kiểm quy cách cả hai file; thoát mã 1 nếu có mục không đạt
python3 work/WS5-luu/mau/xuat_pdf.py        # xuất bao_cao/bao_cao.pdf (cần LibreOffice), đã cập nhật mục lục
```

- [`mau/make_template.py`](mau/make_template.py) ghép XML của file Word (styles, numbering, field) rồi nén thành `.docx`. Không cần cài `python-docx`.
- [`mau/make_figure.py`](mau/make_figure.py) sinh [`mau/gen/hinh_do_phu.tex`](mau/gen/hinh_do_phu.tex) (TikZ, chữ Times New Roman 13), rồi xuất ra [`mau/hinh_do_phu.png`](mau/hinh_do_phu.png) ở 300 dpi.
- Chạy lại cho ra file giống hệt từng byte (đã kiểm tra bằng md5).
- Từ 13/12/2026 script sinh thêm `bao_cao/bao_cao.docx`: cùng style, bìa có tên đề tài (lấy từ `README.md` của repo), lời cam đoan, mục lục, danh mục bảng, hình, từ viết tắt, rồi chương 1–8 theo bảng `BAN_GIAO.md` BG-11. Mỗi chương có một đoạn ghi người viết và file nguồn, xoá khi ghép. Mục cấp 2 chỉ có ở chương đã có nháp (1, 2, 3, 5). `mau_bao_cao.docx` không đổi (cùng SHA-256 trước và sau khi sửa script).
- [`mau/kiem_quy_cach.py`](mau/kiem_quy_cach.py) đọc XML trong `.docx` và kiểm: Times New Roman 13; dãn dòng 1,5; khổ A4 và lề 3,5 / 3 / 2,5 / 2,5 cm ở mọi section; số trang giữa chân trang; đề mục tối đa 4 cấp; có lời cam đoan; đầu đề bảng ở trên, hình ở dưới; số bảng, hình theo chương; tài liệu tham khảo dạng [n]. Đã thử trên một bản cố ý làm sai 4 chỗ (dãn dòng, lề trái, đề mục cấp 5, bảng thiếu đầu đề): script báo đủ 4 chỗ. Không kiểm được trích dẫn [x,y,z] trong thân bài và mục lục sau khi cập nhật field: phải mở Word xem.
- [`mau/xuat_pdf.py`](mau/xuat_pdf.py) xuất PDF bằng LibreOffice (`brew install --cask libreoffice`) để xem bản ghép mà không cần Word. Chế độ headless không tự cập nhật mục lục, và Python đi kèm LibreOffice bị macOS chặn khi chạy riêng, nên script cài macro `m3_xuat_pdf.py` vào hồ sơ người dùng LibreOffice (`~/Library/Application Support/LibreOffice/4/user/Scripts/python/`) rồi để `soffice` chạy macro: cập nhật field và mục lục hai lượt, xuất PDF. File PDF không commit, chạy lại để có. Đã xem bản xuất ngày 13/12: bìa, lời cam đoan, mục lục đủ chương 1–8 và mục cấp 2, số trang La Mã ở phần đầu và số thường từ chương 1.

### Ghi chú

- Hướng dẫn ghi tiêu đề mục "kích thước 24", lớn hơn cả tiêu đề chương (16). Đây có thể là lỗi gõ, nên mẫu dùng 14 cho cùng cỡ với tiểu mục. Cần hỏi lại giảng viên.
- Hướng dẫn ghi tiểu mục con "chữ thường in nghiêng". Mẫu làm theo chữ: nghiêng, không đậm. Trang mẫu của chính file hướng dẫn lại dùng đậm nghiêng.
- Số chương không có dấu chấm cuối (`CHƯƠNG 5`, `5.1`). Lý do: field `STYLEREF 1 \s` giữ dấu phân cách, nên `CHƯƠNG 5.` sẽ làm đầu đề thành "Bảng 5..1".
- Máy làm mẫu không có Word hay LibreOffice. Đã kiểm tra XML hợp lệ (`xmllint`) và xem bản xem nhanh của macOS (Quick Look), nhưng bản này không chia trang. Cần mở bằng Word, cập nhật field, rồi xem lại ngắt trang, số trang và số bảng, hình trước khi cả nhóm dùng.

## Việc 4 · Đo JUnit của Hào (số chính thức)

### Đầu vào

- JUnit của Hào: `work/WS4-hao/junit/{idcenter,java_heap}/src`, lấy từ `main` @ `522667a`, file sửa lần cuối ở `8d29859`. idcenter có 20 ca, java_heap có 32 ca, mỗi ca một phương thức `TC_UT_xxxx`.
- DevEval @ `bb593c1f`. Môi trường giống Việc 2: Docker `ws5-devbench-jdk14`, JDK 14.0.2, `jacoco.init.gradle`.

### Cách chạy lại

```bash
work/WS5-luu/junit_hao/run.sh            # khoảng 1 phút cho 2 repo x 2 lượt
python3 work/WS5-luu/junit_hao/so_sanh.py
```

- `run.sh` gọi `build.sh` 2 lượt. Lượt `truoc` chỉ có test gốc. Lượt `sau` thêm JUnit của Hào qua biến `EXTRA_SRC`.
- `build.sh` có thêm 3 biến không bắt buộc: `EXTRA_SRC`, `OUT_CSV`, `LOG_DIR`. Không đặt biến nào thì `build.sh` chạy như Việc 2.
- [`parse_junit.py`](junit_hao/parse_junit.py) đọc JUnit XML và báo cáo JaCoCo, rồi ghi:
  - [`ket_qua_ca_ut.csv`](junit_hao/ket_qua_ca_ut.csv): kết quả từng ca, lấy thẳng từ JUnit (`dat`, `truot`, `loi`, `bo_qua`);
  - [`do_phu.csv`](junit_hao/do_phu.csv): số test và độ phủ dòng, nhánh, có cả tử số và mẫu số.
- [`so_sanh.py`](junit_hao/so_sanh.py) chỉ đọc `work/WS4-hao/rq1_devbench.csv` và `do_phu.csv`, rồi ghi [`so_sanh_ca_ut.csv`](junit_hao/so_sanh_ca_ut.csv).
- `truoc.csv`, `sau.csv` là bảng cùng dạng `build_baseline.csv`. Log nằm ở `junit_hao/logs/`.

### Kết quả chính thức (30/11/2026)

| Repo | Ca UT | Chạy | Đạt | Trượt | Bỏ qua (`@Disabled`) | Độ phủ dòng trước → sau | Độ phủ nhánh trước → sau |
|---|---|---|---|---|---|---|---|
| idcenter | 20 | 20 | 18 | 2 | 0 | 54,2% → 74,0% (71 → 97 / 131) | 48,0% → 64,0% (24 → 32 / 50) |
| java_heap | 32 | 20 | 20 | 0 | 12 | 45,3% → 72,3% (121 → 193 / 267) | 42,2% → 66,7% (38 → 60 / 90) |

- Cả 2 repo biên dịch được ở cả 2 lượt. Lượt `truoc` khớp `build_baseline.csv`.
- idcenter trượt TC-UT-0011 và TC-UT-0013, cùng lỗi `expected: <100> but was: <200>`.
- java_heap có 12 ca đánh `@Disabled` (TC-UT-0017, 0018, 0021 đến 0030), nên JUnit báo bỏ qua.
- Đã chạy 2 lần. `ket_qua_ca_ut.csv` và `do_phu.csv` giống hệt nhau từng byte. Chỉ thời gian chạy lệch dưới 1 giây.

### So với bản đối chiếu của Hào

- **Từng ca: khớp 52/52.** So theo quy ước của Hào: ca `@Disabled` tính là không biên dịch, không chạy, không đạt. Lý do trượt của 2 ca idcenter giống hệt chữ trong `ly_do_truot` của Hào.
- **Độ phủ: khớp cả 4 dòng** (2 repo x 2 lượt), khớp cả tử số và mẫu số của LINE và BRANCH.
- **Chỗ khác duy nhất là cách đếm số test,** không phải kết quả đo. Lượt `sau` của java_heap: JUnit đếm 34 test (22 đạt, 12 bỏ qua), còn `do_phu.csv` của Hào ghi `so_test` = 22, tức không đếm ca bị bỏ qua. Khi đưa vào báo cáo nên ghi rõ đang dùng cách đếm nào.
- Không sửa file nào của Hào. Việc ghi số chính thức vào `rq1_devbench.csv` là phần của Hào.
- Lưu ý: trước khi chạy, Lưu đã đọc README của Hào, nên đây không phải phép đo mù. Số của Lưu do script riêng của Lưu đọc thẳng từ JUnit XML và báo cáo JaCoCo, không dùng `parse_rq1.py`.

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

Việc 3: Claude Code viết `mau/make_template.py`, `mau/make_figure.py`, nội dung mẫu (lời cam đoan, chữ ở trang ví dụ, danh mục tài liệu) và mục này của README. Người làm mở mẫu bằng Word để kiểm tra quy cách trước khi gộp.

BG-11 khung Word (13/12/2026): Claude Code thêm phần sinh `bao_cao/bao_cao.docx` vào `mau/make_template.py`, viết `mau/kiem_quy_cach.py` và thử nó trên bản cố ý làm sai; tên chương và mục lấy từ `BAN_GIAO.md` BG-11 và các nháp chương đã có; viết `mau/xuat_pdf.py`. Lưu xem bản PDF và duyệt.

Việc 4: Claude Code thêm biến `EXTRA_SRC`, `OUT_CSV`, `LOG_DIR` vào `build.sh`, viết `junit_hao/run.sh`, `parse_junit.py`, `so_sanh.py` và mục này của README. Người làm xem log và đối chiếu số trước khi mở PR.
