# WS4 · Case study DevBench

Người làm: Đoàn Chính Hào · Nhánh: `ws4-hao` · Việc chi tiết: [TASK.md](TASK.md)

## Sản phẩm

| Việc | Sản phẩm | Ngày | Trạng thái |
|---|---|---|---|
| 1 | [`prd_review.md`](prd_review.md): rà soát PRD 5 repo, thang và điểm độ rõ; [`prd_smells.py`](prd_smells.py) và [`prd_smells.csv`](prd_smells.csv): đếm smell (chỉ số C5) | 22/11/2026 | xong, Hào đã duyệt (22/11) |
| 2 | [`chon_repo.md`](chon_repo.md): chọn `idcenter` và `java_heap` | 22/11/2026 | xong, Hào đã duyệt giữ 2 repo (22/11) |
| 3 | [`intake/idcenter.md`](intake/idcenter.md), [`intake/java_heap.md`](intake/java_heap.md): đầu vào cho công cụ BA | 22/11/2026 | xong; Việt đã chạy công cụ BA (commit `e812718`) |
| 4 | [`junit/idcenter/`](junit/idcenter/), [`junit/java_heap/`](junit/java_heap/), [`run.sh`](run.sh), [`parse_rq1.py`](parse_rq1.py), [`rq1_devbench.csv`](rq1_devbench.csv), [`do_phu.csv`](do_phu.csv) | 25/11/2026 | JUnit xong 2 repo; Lưu đã đo chính thức (PR #19), khớp bản đối chiếu 52/52 ca và độ phủ; `dac_ta_dung_prd` do AI đề xuất, Hào đã duyệt (26/11) |
| 5 | `m2/`: slide và lời nói M2 | | không làm (Hào quyết định) |

## Đầu vào

- DevEval, commit `bb593c1f`, clone ngoài repo này (`E:\Master\HPC\DevEval`). 5 repo ở `benchmark_data/java/`.
- `work/WS5-luu/build_baseline.csv` (commit `023d542`, đã gộp vào `main` ở `08c1ac3`).

## Cách dựng lại intake

Intake theo đúng khuôn `results/Aplus/intake/*.md`: một dòng `Product:` giới thiệu sản phẩm, một dòng `Requirement:` nêu nguồn, rồi chép nguyên văn toàn bộ `docs/PRD.md`. PRD được bọc trong khối ` ````markdown ` (4 dấu backtick) vì bản thân PRD có khối code 3 dấu backtick. Không sửa chỗ mơ hồ hay mâu thuẫn trong PRD; việc phát hiện chúng là của công cụ BA.

PRD được lấy thẳng từ git để giữ xuống dòng LF, tránh `core.autocrlf` trên Windows đổi sang CRLF:

```bash
git -C ../DevEval show bb593c1f:benchmark_data/java/idcenter/docs/PRD.md
```

Phần PRD trong intake giống hệt bản gốc, chỉ thêm một ký tự xuống dòng ở cuối vì bản gốc không có.

## Việc 4: JUnit từ ca UT và độ phủ

**Đầu vào:** đặc tả UT do công cụ BA tạo sinh, Việt chạy (commit `e812718`, đã gộp vào `main`):
- [`results/DevBench/masterba/idcenter/json/test_ut/DOC-TEST_UT-0001.v1.json`](../../results/DevBench/masterba/idcenter/json/test_ut/DOC-TEST_UT-0001.v1.json): 20 ca;
- [`results/DevBench/masterba/java_heap/json/test_ut/DOC-TEST_UT-0001.v1.json`](../../results/DevBench/masterba/java_heap/json/test_ut/DOC-TEST_UT-0001.v1.json): 32 ca.

**JUnit:** mỗi ca một phương thức tên `TC_UT_xxxx` (ứng với test_id `TC-UT-xxxx`). Không sửa giá trị kỳ vọng.
- idcenter: [`Ws4UtIdcenterTest.java`](junit/idcenter/src/test/java/com/sohu/idcenter/Ws4UtIdcenterTest.java), ghi chú từng ca ở [`junit/idcenter/ghi_chu.csv`](junit/idcenter/ghi_chu.csv).
- java_heap: [`Ws4UtJavaHeapTest.java`](junit/java_heap/src/test/java/test/Ws4UtJavaHeapTest.java), ghi chú từng ca ở [`junit/java_heap/ghi_chu.csv`](junit/java_heap/ghi_chu.csv).
- Cột `muc_anh_xa` trong `ghi_chu.csv`:
  - `du`: dịch thẳng;
  - `dien_giai`: phải hiểu thêm một chỗ của đặc tả, cách hiểu ghi ở cột `ghi_chu`;
  - `mot_phan`: chỉ kiểm được một phần kỳ vọng;
  - `khong_anh_xa`: code không có API mà ca cần (kho bản ghi, công cụ phân tích, test double...). Phương thức vẫn có, mang test_id, nhưng đánh `@Disabled` kèm lý do; `parse_rq1.py` tính là không biên dịch, không chạy, không đạt.
- `rq1_devbench.csv` có thêm cột `muc_anh_xa` ở cuối (sau review PR #16), ngoài 8 cột TASK.md quy định.
- Cột `dac_ta_dung_prd` (đặc tả có đúng PRD không, xét riêng với chuyện test có khớp code) **do AI đề xuất theo yêu cầu của Hào, Hào đã duyệt (26/11/2026)**. Quy tắc:
  - `co`: kỳ vọng lần được về PRD, trực tiếp hoặc qua ngữ nghĩa chuẩn của khái niệm PRD gọi tên (min-heap, leftist heap), và không trái PRD;
  - `khong`: đặc tả thêm hành vi mà PRD không có cơ sở;
  - `khong_ro`: PRD mâu thuẫn hoặc mơ hồ đúng ở chỗ ca đó kiểm, nên không phán được.
- Kết quả: idcenter `co` 18, `khong_ro` 2; java_heap `co` 25, `khong_ro` 4, `khong` 3. Các ca không phải `co`:
  - idcenter TC-UT-0011, 0013 (`khong_ro`): đặc tả đòi đúng N ID; PRD dòng 45 ("a specified number of IDs") ủng hộ, dòng 72 (100 cho 200 dòng) thì trái.
  - java_heap TC-UT-0019, 0020 (`khong_ro`): đặc tả đo 5 tổ hợp, bỏ "Leftist delete" vì coi là chưa rõ; PRD dòng 35 đòi đo delete cho cả hai cấu trúc, nhưng dòng 61 ("Extract minimal and delete") mơ hồ.
  - java_heap TC-UT-0029, 0030 (`khong_ro`): ghi Leftist delete là chưa giải quyết; cùng chỗ mơ hồ ở PRD dòng 61.
  - java_heap TC-UT-0022, 0023, 0024 (`khong`): ràng buộc bản ghi thời gian (thiếu trường, thao tác "traversal", cấu trúc "Binary Search Tree") không có trong PRD.

**Phân công đo (Hào chốt 25/11/2026):**
- Lưu (Việc 4 trong `work/WS5-luu/TASK.md`) chạy build và JaCoCo cho JUnit của Hào. **Số của Lưu là số chính thức.**
- `run.sh` build và đo theo đúng cách của Lưu: dùng nguyên `work/WS5-luu/Dockerfile`, `run_in_container.sh`, `jacoco.init.gradle` (chỉ đọc, không sửa). Khác `build.sh` của Lưu ở 2 chỗ: chép thêm JUnit của WS4 vào lượt "sau", và ghi kết quả vào `work/WS4-hao/`.
- Số dưới đây do AI của Hào chạy bằng `run.sh`, là **bản đối chiếu**.
- So với số chính thức của Lưu ([`work/WS5-luu/junit_hao/`](../WS5-luu/junit_hao/), PR #19, 30/11/2026): khớp từng ca 52/52 và khớp độ phủ dòng, nhánh cả 4 lượt. Chỗ khác duy nhất là cách đếm số test lượt "sau" của java_heap: Lưu đếm 34 test (22 đạt, 12 bỏ qua do `@Disabled`), còn `do_phu.csv` ghi `so_test` = 22. Theo `DECISIONS.md` (01/12/2026), khi báo cáo ghi **tổng 34 ca, bỏ qua 12, 22 ca chạy và đạt**, không ghi gọn thành 22.

**Chạy lại** (cần Docker và DevEval @ `bb593c1f`):

```bash
DEVEVAL=/e/Master/HPC/DevEval bash work/WS4-hao/run.sh        # cả idcenter và java_heap
```

Mỗi repo chạy 2 lượt trên bản sao sạch lấy từ git của DevEval: `truoc` (chỉ test gốc) và `sau` (test gốc cộng JUnit của WS4). `parse_rq1.py` đọc JUnit XML và báo cáo JaCoCo, ghi `rq1_devbench.csv` và `do_phu.csv`; log ở `logs/`.

**Kết quả đối chiếu (25/11/2026, chạy 2 lần, giống nhau trừ số ID trong `ly_do_truot`):**

| Repo | Ca UT | Biên dịch | Chạy | Đạt | Độ phủ dòng trước → sau | Độ phủ nhánh trước → sau |
|---|---|---|---|---|---|---|
| idcenter | 20 | 20 | 20 | 18 | 54,2% → 74,0% (71 → 97 / 131) | 48,0% → 64,0% (24 → 32 / 50) |
| java_heap | 32 | 20 | 20 | 20 | 45,3% → 72,3% (121 → 193 / 267) | 42,2% → 66,7% (38 → 60 / 90) |

- Lượt "trước" khớp `work/WS5-luu/build_baseline.csv` cả 2 repo (idcenter 4/4, dòng 54,2%, nhánh 48,0%; java_heap 2/2, dòng 45,3%, nhánh 42,2%).
- **Biên dịch 20/32 của java_heap là quy ước, không phải lỗi biên dịch.** Cả 32 phương thức đều biên dịch được; 12 ca `khong_anh_xa` chỉ có phương thức rỗng đánh `@Disabled`, nên được tính là không biên dịch, không chạy, không đạt.
- **"Đạt" gộp nhiều mức ánh xạ.** Tách theo cột `muc_anh_xa` (đã thêm vào `rq1_devbench.csv`):

  | Repo | Đạt | `du` | `dien_giai` | `mot_phan` |
  |---|---|---|---|---|
  | idcenter | 18 | 10 | 2 | 6 |
  | java_heap | 20 | 6 | 10 | 4 |

  Ca `mot_phan` chỉ kiểm phần quan sát được, nên "đạt" của chúng yếu hơn "đạt" của ca `du`.
- idcenter trượt TC-UT-0011, 0013: lệnh `idworker` ghi 2 dòng mỗi lượt (`IdWorker1`, `IdWorker2`) nên N = 100 cho 200 ID, đặc tả đòi đúng N.
- java_heap: 12 ca `khong_anh_xa` (TC-UT-0017, 0018, 0021 đến 0030). Code chỉ có hai heap và `HeapPerformanceTest`. 20 ca còn lại đều đạt.

**Sửa trong quá trình làm (đều không đổi giá trị kỳ vọng):**
- idcenter TC-UT-0003, 0004: bản đầu tạo instance mới ngay, không chờ. Nếu cùng mili giây thì ID trùng và ca trượt, nên kết quả phụ thuộc thời điểm chạy. Đã sửa: chờ đồng hồ sang mili giây kế tiếp rồi mới tạo instance mới (một lần khởi động lại thật không xong trong cùng mili giây). Hai ca này chuyển từ trượt sang đạt.
- idcenter TC-UT-0015 đến 0018: bản đầu chỉ kiểm dòng có chữ "timestamp" và có một số bất kỳ. Đã sửa: kiểm từng dòng đúng dạng `IdWorkerK: <id>, timestamp: <t>` (hoặc `SidWorker: <id>`) với giá trị dương.
- `run.sh`: `git archive` thêm `-c core.autocrlf=false` vì Git cho Windows đổi `gradlew` sang CRLF. Script của Lưu cũng bị CRLF trên bản checkout Windows, nên `run.sh` bỏ `\r` vào file tạm trong container trước khi chạy, không sửa file của Lưu.

**Điểm yếu còn lại của JUnit (Hào đã kiểm 26/11/2026; giữ làm giới hạn khi báo cáo):**
- java_heap TC-UT-0002, 0005: `Node` là private nên không dựng được cây có cấu trúc cho trước, phải dựng bằng `insert` 4, 7, 2, 9, 5. Kỳ vọng `[7, 4, 2, 9, 5]` ban đầu dò theo `merge()` của code. Đối chiếu 26/11: dò bằng thuật toán leftist heap chuẩn (merge vào nhánh phải, đổi nhánh khi npl trái < npl phải) cũng ra cây `2(4(7), 5(9))`, nên kỳ vọng suy ra được mà không cần code, chỉ phụ thuộc quy ước khi npl bằng nhau (không đổi nhánh). Nếu dùng hai ca này trong báo cáo thì nêu điều kiện này.
- java_heap: Fibonacci Heap không có phép duyệt phần tử, nên tập phần tử đọc bằng `findMin` và `deleteMin` tới khi rỗng. Ca kiểm `insert` hay `meld` vì vậy cũng phụ thuộc `deleteMin` đúng.
- java_heap TC-UT-0010, 0015: đặc tả đòi dựng heap có phần tử trùng mà không qua `insert`; code chỉ dựng được bằng `insert`.
- Ca `mot_phan` (idcenter 11 đến 18; java_heap 19, 20, 31, 32) chỉ kiểm phần quan sát được, nên "đạt" ở đây yếu hơn đạt của ca `du`.

**Sửa sau review PR #16 (Hoàng, 28/11/2026):**
- Thêm cột `muc_anh_xa` vào `rq1_devbench.csv`; thêm chú thích biên dịch 20/32 và bảng tách "đạt" theo mức ánh xạ.
- Ghi lại điều kiện của kỳ vọng TC-UT-0002, 0005 (README và `junit/java_heap/ghi_chu.csv`).
- Cập nhật trạng thái Việc 3 và Việc 5.
- Không đổi JUnit, giá trị kỳ vọng hay số biên dịch, chạy, đạt, độ phủ.

## Giai đoạn cuối (`BAN_GIAO.md`, từ 08/12/2026)

| Mã | Sản phẩm | Ngày | Trạng thái |
|---|---|---|---|
| BG-11 | [`bao_cao/ch6_devbench.md`](bao_cao/ch6_devbench.md): chương 6 phần DevBench; số ở [`bao_cao/so_lieu.md`](bao_cao/so_lieu.md), sinh bởi [`bao_cao/so_lieu.py`](bao_cao/so_lieu.py) | 07/12/2026, sửa 09/12, 12/12, 15/12, 19/12, 20/12 | 20/12: nói rõ 40 ở Bảng 6.8 là số ca chạy, sửa "ca UT do người dịch" (soát chéo, #54), không đổi số; 19/12: đưa đường dẫn ra [`bao_cao/phu_luc_nguon.md`](bao_cao/phu_luc_nguon.md) và mục "Nguồn số" (#54), không đổi số; 15/12: đổi số mục thành 6.3.x và số bảng thành 6.7–6.9 theo thứ tự ghép (đánh giá lần 2, #54); 12/12 thêm bảng thang kết quả (nay Bảng 6.9) (thang kết quả, số biên dịch thực tế) và đoạn đối chiếu với 72/73 của Req2Test-Bench; `EXPERIMENTS.md` xếp DevBench vào RQ1 (*mô tả*), chờ Duy chốt đặt ở chương 5.1 hay 6 |
| BG-11 | [`bao_cao/ch1.md`](bao_cao/ch1.md): chương 1, nháp mục 1.1–1.6; dàn ý ở [`bao_cao/ch1_dan_y.md`](bao_cao/ch1_dan_y.md) | 09/12/2026, sửa 11/12, 13/12, 15/12, 19/12, 20/12, 22/12 | 22/12: §1.5 cập nhật câu UTQ-01 theo phép đo lại 109 ca của Thuỳ Anh (bắt 108/109; feature khác chưa đo); 20/12: §1.5 thêm ngưỡng mặc định của cổng 2 và 4 (theo cấu hình mặc định của CLI), sửa câu "không sửa công cụ" (soát chéo, #54); 19/12: §1.5 sửa câu đo ngoài mẫu (UTQ-01 đã đo 50 ca, chưa rõ khả năng bắt trên dữ liệu mới); §1.6 viết lại mức triển khai theo biên bản ký 18/12; bỏ đường dẫn trong đoạn sáu chủ đề; 15/12: §1.5 thêm trả lời 14/12 [B §8], [H] và Hình 1.2; §1.6 thêm giới hạn nguồn [H] và hai bản đoạn "Đánh giá tại bộ phận" (chọn theo phiếu BG-10); Hình 1.2 ở [`bao_cao/hinh/`](bao_cao/hinh/README.md) (TikZ); chia phần 13/12: Lưu giữ 1.3, 1.4 (`work/WS5-luu/bao_cao/`), Hào giữ 1.1, 1.2, 1.5, 1.6 và đoạn sáu chủ đề trong 1.4 |
| BG-07 | [`khao_sat/ma_hoa_chu_de.md`](khao_sat/ma_hoa_chu_de.md): khung mã hoá chủ đề, 15 mã định trước, Bảng 1 đã điền; [`khao_sat/doi_chieu_as_is.md`](khao_sat/doi_chieu_as_is.md): đối chiếu hình AS-IS của Lưu (chuyển cho Lưu 11/12, issue #41) với TO-BE và bảng mã hoá; [`khao_sat/to_be.md`](khao_sat/to_be.md): TO-BE 4 cổng; [`khao_sat/cau_hoi_bo_sung.md`](khao_sat/cau_hoi_bo_sung.md): 7 câu nhờ Hoàng hỏi bổ sung | 07/12/2026; điền từ biên bản 11/12; mã hoá 12/12 | Mã hoá xong 12/12: AI đề xuất mã cho từng đơn vị, **Hào duyệt và sửa từng mã** (phụ lục, Bảng 2, 3); đối chiếu AS-IS xong (mục 3: không có điểm cần Lưu sửa), vòng IT/ST không vẽ; 7 câu bổ sung đã gửi Hoàng 12/12; ô ngưỡng chặn, ngoại lệ của TO-BE biên bản không nêu |
| BG-15 | [`credit_hao.md`](credit_hao.md): vai trò CRediT và khai báo AI | 07/12/2026 | đã gửi Duy; Duy gom vào phụ lục CRediT (#131); 17/12 bổ sung việc 14–16/12 |
| BG-10 | [`pilot/`](pilot/README.md): phiếu đánh giá (Likert 4 ý, 3 câu mở), quy tắc chọn ca | 11/12/2026, duyệt 12/12 | phiếu và quy tắc đã duyệt (`8bfcb8e`, trước báo cáo tổng hợp BG-09; kết quả thô của 20 cặp đã có từ 11/12); gói gửi P1 16/12, phiếu về 16/12 (`work/WS1-hoang/bg10/phieu_p1.md`) |
| BG-10 | [`bao_cao/ch6_bg10.md`](bao_cao/ch6_bg10.md): mục 6.4, đánh giá của P1 trên gói BG-10 | 14/12/2026, sửa 15/12, 16/12, 19/12, 20/12, 22/12 | 22/12: câu UTQ-01 ở M2 theo phép đo lại 109 ca; 20/12: sửa tên nhóm N2 (soát chéo, #54); 19/12: thêm câu P1 tự chạy lại CLI; 6.4.4 và 6.4.5 viết lại mức triển khai theo biên bản ký 18/12 (`Confirmation/README.md`: chỉ cổng 1 có mã trong công cụ, PR công cụ chưa gộp); bỏ 7 mã nội bộ, đường dẫn chuyển sang mục "Nguồn số" và phụ lục nguồn; 16/12: viết 6.4.3 và 6.4.5 từ phiếu P1 (`work/WS1-hoang/bg10/phieu_p1.md`), bỏ bản dự phòng; ch1 mục 1.6 chọn đoạn có phiếu |
| BG-19 | [`bao_ve/`](bao_ve/README.md): 4 slide (bối cảnh, TO-BE, DevBench, BG-10) và lời nói | 16/12/2026, sửa 19/12, 20/12, 22/12 | 22/12: câu UTQ-01 ở slide 2, lời nói và hỏi đáp theo phép đo lại 109 ca; 20/12: slide 4 rút còn 4 ý ngắn (soát chéo, #54); 19/12: sửa câu "chưa đo ngoài mẫu" theo Hoàng (#54), thêm dòng biên bản ký và câu hỏi đáp về phạm vi áp dụng, bỏ mã nội bộ; đã gộp (#125); Hoàng ghép slide chung (#130); bảo vệ dự kiến sáng 26/12 |
| BG-13 | [`arxiv/`](arxiv/README.md): phần tiếng Anh (bối cảnh công ty, DevBench, BG-10), khoảng 840 từ | 16/12/2026, sửa 19/12, 20/12, 22/12 | 22/12: "on new data" thành "on other features", khớp mục RQ4 của bài báo; 20/12: "No dedicated step" (soát chéo, #54); 19/12: bỏ mã nội bộ, rút gọn khoảng 12%, sửa câu UTQ-01 ngoài mẫu; đã gộp (#125); Hoàng ghép (#123); arXiv hoãn tới khi thầy đồng ý (quyết định 17/12) |
| Phụ lục nguồn | [`bao_cao/phu_luc_nguon.md`](bao_cao/phu_luc_nguon.md): đường dẫn dữ liệu và mã của chương 1, mục 6.3, 6.4 (theo #54, để Lưu ghép vào phụ lục dữ liệu và mã nguồn chung) | 19/12/2026 | mới |
| Góp ý lần 3 | [`gop_y_lan3/`](gop_y_lan3/README.md): bảng giải trình từng mục, nhãn 11 lượt trượt A+ lượt 2, giải thích V1.0 với `environment.py`, script đếm và kiểm số | 23/12/2026 | chờ chủ từng phần duyệt; Thuỳ Anh đã duyệt chương 6 và 11 nhãn |
| Hồ sơ triển khai | [`Industrial_Evaluation/`](../../Industrial_Evaluation/README.md) (thư mục gốc, ngoại lệ mục 9.2 của `BAN_GIAO.md`): khảo sát, AS-IS/TO-BE, thử nghiệm, đánh giá, nhật ký, tự xếp mức triển khai theo bản ký 18/12; `kiem_so.py` kiểm mọi số với tệp nguồn | 19/12/2026, sửa 22/12 | 22/12: thêm phép đo lại UTQ-01 109 ca vào `thu_nghiem.md`, `as_is_to_be.md`, `nhat_ky.md` và `kiem_so.py` (27 số); mới |

**Chạy lại số của chương 6** (chỉ cần Python 3, từ gốc repo):

```bash
python work/WS4-hao/bao_cao/so_lieu.py
```

Script đọc `prd_review.md`, `rq1_devbench.csv`, `do_phu.csv`, số chính thức của Lưu (`work/WS5-luu/junit_hao/`) và kết quả lượt chạy công cụ BA trong `results/DevBench/` (đặc tả UT, log 4 giai đoạn, `timings.tsv`); ghi `bao_cao/so_lieu.md`. Script dừng nếu bản đối chiếu của Hào lệch số chính thức của Lưu.

**Đính chính khi soạn chương 6 (07/12/2026):** trước đây nhóm hiểu là công cụ không hỏi lại về mâu thuẫn 100/200 dòng của PRD idcenter. Log bước SRS cho thấy công cụ **có** nêu câu hỏi mở đúng chỗ này (REQ-0017, REQ-0021, REQ-0022); câu hỏi không được trả lời trong lượt chạy, và đặc tả UT vẫn chốt "đúng N ID". Hai ca trượt TC-UT-0011, 0013 truy về đúng REQ-0017. Chi tiết ở `bao_cao/so_lieu.md` và chương 6.

## Phần dùng AI

- Việc 1: AI tóm tắt PRD, tách yêu cầu, tìm chỗ mơ hồ, và **đề xuất thang và điểm độ rõ** theo yêu cầu của Hào. TASK.md quy định phần thang và điểm do Hào tự làm; Hào duyệt lại và chịu trách nhiệm cho điểm cuối.
- Việc 2: AI soạn bản nháp lý do chọn và loại từ bảng của Lưu và `prd_review.md`. Hào duyệt quyết định.
- Việc 3: AI viết dòng `Product:` và script chép PRD. Hào kiểm tra intake trước khi gửi Việt.
- Việc 4: AI dịch 52 ca UT (idcenter 20, java_heap 32) sang JUnit, chọn mức `muc_anh_xa`, viết cột `ghi_chu`, `run.sh` và `parse_rq1.py`. AI đối chiếu từng JUnit với đặc tả và PRD, và **đề xuất cột `dac_ta_dung_prd`** theo yêu cầu của Hào (26/11/2026), khác với quy định "Hào tự làm" trong TASK.md; Hào đã duyệt nhãn và nghĩa từng JUnit (26/11/2026), chịu trách nhiệm cho nhãn cuối.
- Giai đoạn cuối (07/12/2026): AI viết `bao_cao/so_lieu.py`, soạn nháp `bao_cao/ch6_devbench.md`, dàn ý `bao_cao/ch1_dan_y.md`, khung `khao_sat/ma_hoa_chu_de.md` và `khao_sat/to_be.md`, nháp `credit_hao.md`; ngày 09/12 AI soạn nháp `bao_cao/ch1.md` (mục 1.1, 1.2, 1.6) sau khi bộ RQ được gộp vào `PLAN.md`, rà lại dữ kiện chương 6 với đặc tả UT, `ghi_chu.csv` và PRD (sửa 4 chỗ diễn đạt, không đổi số), và đề xuất bảng mã định trước cho BG-07. Ngày 11/12 AI đọc biên bản phỏng vấn ẩn danh và slide báo cáo tiến độ lần 1, điền `khao_sat/to_be.md` và Bảng 1 của `khao_sat/ma_hoa_chu_de.md` (chỉ vị trí câu trả lời, không gán mã), sửa `bao_cao/ch1.md` theo biên bản và câu chữ RQ4 ngày 09/12, viết mục 1.3 từ bảng hiện trạng của Lưu (đối chiếu từng số với biên bản §3), gom câu hỏi bổ sung cho Hoàng (`khao_sat/cau_hoi_bo_sung.md`), tách biên bản thành 27 đơn vị mã hoá chép nguyên chữ (phụ lục `ma_hoa_chu_de.md`, không gán mã), rà ch1, AS-IS, TO-BE với biên bản và `EXPERIMENTS.md` (sửa 1 chỗ trích sai nguồn, 1 loại bằng chứng, thêm ý [B §6]), cập nhật `credit_hao.md`; sau khi hình AS-IS chuyển cho Lưu (11/12), bỏ bản AS-IS nháp của mình (chưa commit) và soạn `khao_sat/doi_chieu_as_is.md` (dò lại từng ý của Lưu với biên bản và slide), soạn nháp phiếu và quy tắc chọn ca BG-10 (`pilot/`); Hào duyệt. Ngày 12/12 AI đề xuất mã cho 27 đơn vị biên bản kèm lý do, sắp lại bảng, điền cột "Đơn vị", "Ai nói" của Bảng 2, soạn nháp 6 chủ đề và mục 3 của `khao_sat/doi_chieu_as_is.md`; Hào duyệt và sửa từng mã (phần này ban đầu giao làm tay, `DECISIONS.md` 11/12; Hoàng hỏi lại để Duy ghi `DECISIONS.md`, #47). Cũng ngày 12/12 AI thêm vào `bao_cao/so_lieu.py` bảng thang kết quả (lấy số biên dịch thực tế từ số đo của Lưu) và soạn Bảng 6.D.3 cùng đoạn đối chiếu Req2Test-Bench ở chương 6; Hào duyệt. AI phát hiện câu hỏi mở của công cụ trong log SRS khi kiểm lại dữ kiện cho chương 6. Ngày 14–15/12 AI cập nhật `khao_sat/to_be.md` và `bao_cao/ch1.md` theo trả lời bổ sung 14/12, vẽ Hình 1.2 bằng TikZ (`bao_cao/hinh/`), dựng khung `bao_cao/ch6_bg10.md`, đổi số mục và số bảng chương 6 theo thứ tự ghép và soạn đoạn giới hạn nguồn [H] ở 1.6 theo đánh giá lần 2; Hào duyệt. Hào duyệt từng câu trước khi nộp; mã chủ đề ở BG-07 do AI đề xuất, Hào duyệt và sửa từng mã.
- Đính chính 22/11/2026 sau review MR #3, do AI máy chính soạn theo yêu cầu của Hoàng, Hào đã duyệt (26/11/2026):
  - `chon_repo.md`: số phương thức công khai, quyền truy cập của `nextId()`, lưu ý Java 8, nguồn bảng của Lưu;
  - `prd_review.md`: điều kiện của Traverse ở C3(ii), kiểu trả về trong UML của image-similarity, một số dòng trích dẫn;
  - `README.md`: nguồn bảng của Lưu.
  Không đổi thang, số đếm C1–C5, điểm, lựa chọn repo hay intake.
