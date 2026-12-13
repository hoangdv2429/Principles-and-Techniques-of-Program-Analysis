# Chương 6 (phần DevBench): đặc tả UT của công cụ BA tạo sinh trên tài liệu yêu cầu dạng PRD

Người viết: Đoàn Chính Hào · Bản nháp 07/12/2026, rà soát dữ kiện 09/12/2026, thêm bảng thang kết quả và đối chiếu Req2Test-Bench 12/12/2026 · AI (Claude Code) soạn nháp theo yêu cầu của Hào; Hào duyệt từng câu và chịu trách nhiệm bản cuối.

> **Ghi chú cho người điều phối (xoá khi ghép):**
> 1. `PLAN.md` mục 5 (BG-01) và `EXPERIMENTS.md` (dòng DevBench) xếp DevBench vào **RQ1**, là case study bổ sung; bảng chương (BAN_GIAO BG-11) vẫn giao phần DevBench cho **chương 6**. Bản nháp viết để dùng được cả hai chỗ: mục 6.D.3 có tô đoạn trên thang RQ1, chương 5.1 trích được; mục 6.D.4 nối sang RQ4. Cần Duy chốt đặt ở chương 5.1 hay giữ ở chương 6.
> 2. Loại bằng chứng: *mô tả*, khớp `EXPERIMENTS.md` (08/12). Riêng gợi ý luật ở mục 6.D.4 là *sau khi xem số*. Đề nghị Duy thêm `work/WS4-hao/bao_cao/so_lieu.md` vào cột đầu ra của dòng DevBench.
> 3. Mọi con số lấy từ [`so_lieu.md`](so_lieu.md), sinh bởi [`so_lieu.py`](so_lieu.py). Đánh số mục, bảng ở đây là tạm (6.D = phần DevBench).

## 6.D.1 Mục đích

Ở Req2Test-Bench, yêu cầu đầu vào là kịch bản Gherkin, đã có cấu trúc Given/When/Then. Tài liệu yêu cầu thường gặp hơn là văn xuôi: mục tiêu, mô tả chức năng, tiêu chí nghiệm thu, đôi khi mơ hồ hoặc tự mâu thuẫn. Phần này đánh giá công cụ BA tạo sinh đang được bộ phận phát triển trên benchmark công khai DevBench, với đầu vào là PRD (product requirements document), và hỏi:

- Ca UT trong đặc tả do công cụ sinh, khi chuyển thành JUnit, chạy được và đạt tới đâu, và hỏng ở khâu nào?
- Đặc tả UT có bám đúng PRD không, nhất là ở chỗ PRD mơ hồ hoặc mâu thuẫn?

Đây là đánh giá công cụ của bộ phận trên benchmark công khai, không phải triển khai tại doanh nghiệp.

## 6.D.2 Phương pháp

**Chọn repo.** DevBench (repo DevEval, commit `bb593c1f`) có 5 repo Java, mỗi repo có `docs/PRD.md`. Cả 5 repo build và chạy được test gốc trong Docker JDK 14.0.2 (bảng dữ liệu nền của Lưu, `work/WS5-luu/build_baseline.csv`). Hào chấm độ rõ PRD theo thang 1–3, với chỉ số quyết định là C3(ii): tỷ lệ yêu cầu suy ra được kỳ vọng (oracle) từ PRD cộng ngữ nghĩa chuẩn của khái niệm PRD gọi tên (`prd_review.md`). Thang và điểm do AI đề xuất, Hào duyệt ngày 22/11/2026.

*Bảng 6.D.1. Độ rõ PRD và quyết định chọn repo.*

| Repo | C3(ii) có oracle | Điểm độ rõ | Phụ thuộc khi chạy test | Quyết định |
|---|---|---|---|---|
| java_heap | 8/10 (80%) | 2 | không | chọn |
| idcenter | 7/9 (78%) | 2 | không | chọn |
| Actor_relationship_game | 5/8 (63%) | 2 | API TMDB thật, khoá API, Internet | loại |
| redis-cache | 2/7 (29%) | 1 | Redis server | loại |
| image-similarity | 1/6 (17%) | 1 | ảnh mẫu, có thể cần Internet | loại |

Hai repo được chọn đứng đầu C3(ii) và chạy test không cần dịch vụ ngoài. Chúng khác kiểu nhau: idcenter là bộ sinh ID kèm lệnh dòng lệnh, PRD có tiêu chí nghiệm thu kiểm được; java_heap là hai cấu trúc heap, PRD chỉ gọi tên thao tác, mọi kỳ vọng phải dựa vào ngữ nghĩa chuẩn của heap.

**Đầu vào cho công cụ.** Mỗi repo một file đầu vào: một dòng giới thiệu sản phẩm, rồi chép nguyên văn `docs/PRD.md` (`work/WS4-hao/intake/`). Không sửa chỗ mơ hồ hay mâu thuẫn; phát hiện chúng là việc của công cụ.

**Lượt chạy công cụ.** Việt chạy một lượt cho mỗi repo ngày 22/11/2026, model gpt-6.1-sol, mức suy luận medium, 4 giai đoạn (BRD, SRS, thiết kế cơ bản, thiết kế chi tiết kèm đặc tả kiểm thử). Kết quả ở `results/DevBench/`. Công cụ sinh 20 ca UT cho idcenter và 32 ca cho java_heap. Lượt chạy tốn 322.168 token trong 11,7 phút (idcenter) và 306.144 token trong 14,3 phút (java_heap). Trong lượt chạy không ai trả lời câu hỏi của công cụ: log bước SRS ghi `exchanges`, `reasked`, `escalations` đều bằng 0.

**Chuyển ca UT thành JUnit.** Mỗi ca UT thành đúng một phương thức JUnit 5 mang `test_id`. Quy tắc viết trước khi có đặc tả (`TASK.md` Việc 4): không sửa giá trị kỳ vọng cho khớp code; test trượt là kết quả, không phải lỗi cần sửa; chỉ sửa lỗi dịch thuần tuý và ghi lại. Mỗi ca được gán một mức ánh xạ:

- `du`: dịch thẳng;
- `dien_giai`: phải hiểu thêm một chỗ của đặc tả, cách hiểu ghi kèm;
- `mot_phan`: chỉ kiểm được phần quan sát được của kỳ vọng;
- `khong_anh_xa`: code không có thành phần mà ca đòi; phương thức vẫn có nhưng đánh `@Disabled` kèm lý do.

AI (Claude Code) dịch 52 ca và đề xuất mức ánh xạ; Hào kiểm nghĩa từng JUnit so với ca UT gốc (26/11/2026). Như vậy phần này đo **đặc tả UT**, không đo một agent sinh test: bước dịch do người kiểm, không tự động.

**Đặc tả có đúng PRD không.** Mỗi ca được gán nhãn `dac_ta_dung_prd`, xét riêng với chuyện test có khớp code: `co` (kỳ vọng lần được về PRD, trực tiếp hoặc qua ngữ nghĩa chuẩn, và không trái PRD), `khong` (đặc tả thêm hành vi PRD không có cơ sở), `khong_ro` (PRD mơ hồ hoặc mâu thuẫn đúng ở chỗ ca kiểm). AI đề xuất nhãn, Hào duyệt từng nhãn (26/11/2026).

**Đo.** Mỗi repo chạy hai lượt trên bản sạch của DevEval: *trước* (chỉ test gốc) và *sau* (test gốc cộng JUnit mới), Gradle và JaCoCo trong Docker JDK 14.0.2, dùng script của Lưu. Số chính thức do Lưu đo (`work/WS5-luu/junit_hao/`); bản đối chiếu của Hào (`run.sh`) khớp 52/52 ca và khớp độ phủ cả 4 lượt. Ca `khong_anh_xa` được tính là không biên dịch, không chạy, không đạt (quy ước; thực tế cả 52 phương thức đều biên dịch được).

**Loại bằng chứng:** *mô tả*. Cách đo viết trước khi có đặc tả, nhưng không có giả thuyết hay phép kiểm định viết trước; một lượt công cụ cho mỗi repo.

## 6.D.3 Kết quả

*Bảng 6.D.2. Ca UT thành JUnit: chạy, đạt và độ phủ.*

| Repo | Ca UT | Chạy | Đạt | Trượt | Không ánh xạ | Độ phủ dòng trước → sau | Độ phủ nhánh trước → sau |
|---|---|---|---|---|---|---|---|
| idcenter | 20 | 20 | 18 | 2 | 0 | 54,2% → 74,0% (+19,8 điểm) | 48,0% → 64,0% (+16,0 điểm) |
| java_heap | 32 | 20 | 20 | 0 | 12 | 45,3% → 72,3% (+27,0 điểm) | 42,2% → 66,7% (+24,5 điểm) |
| Cả hai | 52 | 40 (76,9%) | 38 (73,1%) | 2 | 12 | | |

Lượt *sau* của java_heap, theo cách đếm của JUnit: tổng 34 test, 22 chạy và đạt, bỏ qua 12 (`@Disabled`).

*Bảng 6.D.3. Số ca còn lại sau mỗi khâu trên thang kết quả.*

| Repo | Sinh | Biên dịch | **Nối** | Thực thi | **Đạt oracle** | Không đạt, trong đó dừng ở nối |
|---|---|---|---|---|---|---|
| idcenter | 20 | 20 | 20 | 20 | 18 | 2, trong đó 0 |
| java_heap | 32 | 32 | 20 | 20 | 20 | 12, trong đó 12 |
| Cả hai | 52 | 52 | 40 | 40 | 38 | 14, trong đó 12 |

**Trên thang kết quả** (sinh → biên dịch → nối → thực thi → oracle), hai đoạn có ca rơi là **nối** và **oracle**: 52 ca được sinh và cả 52 phương thức biên dịch được; 12 ca dừng ở khâu nối, vì đặc tả gắn với thành phần code không có; 40 ca thực thi; 2 ca trượt ở khâu oracle; 38 ca đạt (95,0% số ca chạy). Cột "Biên dịch" ở đây là số thực tế (lượt *sau* của Lưu có thêm đúng 20 và 32 test); Bảng 6.D.2 và `rq1_devbench.csv` theo quy ước TASK.md tính 12 ca `khong_anh_xa` là không biên dịch, nên ghi 40.

**Kết quả 1. Khâu hỏng chính là nối, không phải oracle.** Cả 12 ca không ánh xạ được đều thuộc java_heap. Đặc tả đòi các thành phần mà code không có: cấu trúc bên trong bước đo hiệu năng (TC-UT-0017, 0018), kho bản ghi thời gian và ràng buộc của bản ghi (0021 đến 0024), module so sánh hiệu năng và công cụ phân tích (0025 đến 0028), module mô tả và so sánh khả năng thao tác (0029, 0030). Code chỉ có hai heap và một lớp đo thời gian trả về bảng tên → thời gian. PRD có đòi đo và so sánh hiệu năng (ví dụ dòng 35: "Implement measurement methods to record the time of insert, delete, and meld operations"), nhưng công cụ biến các mục tiêu đó thành module chức năng có giao diện riêng, trong khi bản cài đặt tham chiếu không làm vậy. Trong 12 ca này, 7 ca vẫn đúng PRD (`co`), 3 ca thêm ràng buộc không có trong PRD (`khong`, TC-UT-0022 đến 0024: kho bản ghi phải loại bản ghi thiếu trường, bản ghi có thao tác "traversal" và bản ghi có cấu trúc "Binary Search Tree"), 2 ca rơi vào chỗ PRD mơ hồ (`khong_ro`).

**Kết quả 2. Hai ca trượt nằm đúng ở mâu thuẫn của PRD mà công cụ đã phát hiện.** TC-UT-0011 và TC-UT-0013 của idcenter kỳ vọng lệnh `idworker` với số lượng N sinh *đúng N ID*. Code sinh 2N (mỗi lượt ghi hai dòng `IdWorker1`, `IdWorker2`), nên test báo `expected: <100> but was: <200>`. PRD tự mâu thuẫn ở chỗ này: dòng 45 nói "generates a specified number of IDs", dòng 72 nói lệnh với 100 phải cho file 200 dòng. Truy vết trong kết quả của công cụ (`verifies` → `refines` → `realizes` → `derives_from`) đưa cả hai ca về đúng yêu cầu REQ-0017, và ở bước SRS công cụ đã nêu đúng mâu thuẫn này thành câu hỏi mở:

> "REQ-0017, REQ-0021, REQ-0022: How does the IdWorker count parameter relate to the specified batch size and output lines, given that a count of 100 must produce a file containing 200 lines and each IdWorker output line must contain a generated ID and its timestamp?"

Câu hỏi không được trả lời trong lượt chạy, nhưng đặc tả UT ở bước sau vẫn chọn một cách hiểu ("exactly N IDs") và để hai ca ở trạng thái `active`, không đánh dấu phụ thuộc câu hỏi mở. Vì PRD không phân xử được, hai ca này được gán `khong_ro`: trượt không chứng minh đặc tả sai, mà cho thấy đặc tả đã chốt một phía của mâu thuẫn.

java_heap cho trường hợp ngược lại. Công cụ cũng hỏi PRD muốn thao tác xoá nào của Leftist Tree (câu hỏi mở số 1, ứng với PRD dòng 61 "Extract minimal and delete"), và lần này đặc tả UT giữ chỗ mở đó: TC-UT-0019, 0020 đo 5 tổ hợp thao tác, bỏ tổ hợp xoá của Leftist Tree; TC-UT-0029 ghi xoá của Leftist Tree là "unresolved", TC-UT-0030 ghi là "remains open". Cùng một công cụ, cùng một lượt chạy, câu hỏi mở lúc được mang xuống đặc tả UT, lúc bị chốt ngầm.

**Kết quả 3. "Đạt" gộp nhiều mức kiểm.** Trong 38 ca đạt, 16 ca dịch thẳng (`du`), 12 ca phải diễn giải (`dien_giai`), 10 ca chỉ kiểm được một phần kỳ vọng (`mot_phan`: 6 ở idcenter, 4 ở java_heap). Ở idcenter, các ca này kiểm lệnh dòng lệnh: test không quan sát được thành phần nào được gọi bên trong, và code không nhận ID cho trước, nên chỉ kiểm được tiền tố và dạng của từng dòng đầu ra. Ca `mot_phan` đạt là bằng chứng yếu hơn ca `du` đạt.

**Kết quả 4. Phần lớn đặc tả bám đúng PRD.** 43/52 ca `co`, 6 ca `khong_ro`, 3 ca `khong`. Mọi ca `du` và `dien_giai` đều `co`; 9 ca không phải `co` nằm hết ở nhóm `mot_phan` (4) và `khong_anh_xa` (5). Nói cách khác, chỗ đặc tả lệch PRD cũng là chỗ khó chuyển thành test.

**Độ phủ.** JUnit từ đặc tả UT tăng độ phủ dòng thêm 19,8 điểm (idcenter) và 27,0 điểm (java_heap), độ phủ nhánh thêm 16,0 và 24,5 điểm. Phần này chưa chấm mutation, nên chưa biết test bắt lỗi tới đâu; độ phủ chỉ cho biết test chạy tới code nào.

## 6.D.4 Trả lời

Trên PRD văn xuôi của hai repo DevBench, 40/52 ca UT do công cụ BA tạo sinh thành JUnit chạy được và 38 ca đạt; độ phủ dòng tăng 19,8 và 27,0 điểm. Khâu hỏng chính là **nối**: 12/52 ca đòi thành phần mà bản cài đặt không có, vì công cụ biến mục tiêu đo đạc của PRD thành module chức năng. Hai ca trượt ở khâu oracle đều bắt nguồn từ một mâu thuẫn trong PRD mà công cụ **đã phát hiện và hỏi** ở bước SRS, nhưng đặc tả UT vẫn chốt một cách hiểu mà không đánh dấu.

**So với Req2Test-Bench.** Ở Req2Test-Bench, 72/73 lượt trượt hỏng ở khâu gọi API hoặc framework (E1 hai lượt và A+; Hiền phân loại, Thuỳ Anh rà soát và đồng ý 73/73). Trên DevBench, 12/14 ca không đạt cũng dừng ở khâu nối. Cùng khâu nhưng khác cơ chế: ở Req2Test-Bench, agent gọi sai một API có thật; ở DevBench, đặc tả UT viết từ PRD khi chưa thấy code, và đòi thành phần mà bản cài đặt không có. Hai số đếm trên đơn vị khác nhau (lượt trượt của agent, ca UT do người dịch), nên chỉ so được hướng, không so được tỷ lệ.

Điều này gợi ý một luật cho cổng 1 (đặc tả) của bộ kiểm chứng: ca UT kiểm một yêu cầu còn câu hỏi mở thì đánh dấu "cần xác nhận" thay vì để `active`. Làm theo truy vết hiện có của công cụ thì luật quá rộng: nó bắt được cả 2 ca trượt, nhưng đánh dấu cả 20/20 ca idcenter (và 14/32 ca java_heap), vì mỗi ca truy về nhiều yêu cầu và gần như yêu cầu nào của idcenter cũng chạm một câu hỏi mở. Muốn dùng được, luật phải so nội dung câu hỏi với đúng đại lượng ca kiểm (ở đây là số ID sinh ra), không chỉ so mã yêu cầu. Đây là gợi ý *sau khi xem số*, trên 2 repo, chưa kiểm trên dữ liệu mới.

## 6.D.5 Giới hạn

- **Quy mô.** 2 repo nhỏ, mỗi repo một lượt công cụ: không đo được mức dao động giữa lượt, không khái quát cho PRD khác. Đây là case study.
- **Bước dịch do AI làm, một người kiểm.** Mức ánh xạ và nhãn `dac_ta_dung_prd` do AI đề xuất, Hào duyệt; không có người thứ hai gán nhãn độc lập, nên không có số đồng thuận. Người dịch khác có thể xếp một số ca `mot_phan` thành `khong_anh_xa` hoặc ngược lại.
- **Quy ước đếm.** Trong `rq1_devbench.csv` và Bảng 6.D.2, ca `khong_anh_xa` được tính là không biên dịch, dù thực tế biên dịch được; Bảng 6.D.3 dùng số thực tế và xếp 12 ca này vào khâu nối. Lượt *sau* của java_heap phải ghi đủ "tổng 34, bỏ qua 12, 22 chạy và đạt" (`DECISIONS.md`, 01/12/2026).
- **Chưa có mutation.** Chỉ có độ phủ JaCoCo; không so được với KillComplete ở Req2Test-Bench.
- **Kỳ vọng phụ thuộc quy ước.** Với java_heap TC-UT-0002 và 0005, lớp `Node` là private nên cây được dựng bằng chuỗi `insert`; kỳ vọng `[7, 4, 2, 9, 5]` ban đầu được dò theo `merge()` của chính code. Khi đối chiếu (26/11/2026), dò bằng thuật toán leftist heap chuẩn cũng ra cùng cây, nên kỳ vọng suy ra được mà không cần code, nhưng vẫn phụ thuộc quy ước không đổi nhánh khi npl bằng nhau (`junit/java_heap/ghi_chu.csv`).
- **Phụ thuộc thời gian.** ID của idcenter phụ thuộc đồng hồ; bản dịch đầu của TC-UT-0003, 0004 tạo instance mới ngay, nên kết quả phụ thuộc thời điểm chạy. Ngày 25/11/2026 hai ca được sửa để chờ sang mili giây kế tiếp trước khi tạo instance mới, vì một lần khởi động lại thật không xong trong cùng mili giây; kỳ vọng không đổi, và hai ca chuyển từ trượt sang đạt. Số trong chương là sau khi sửa (`junit/idcenter/ghi_chu.csv`).
- **Đo không mù.** Lưu đã đọc README của Hào trước khi đo; số của Lưu do script riêng đọc thẳng JUnit XML và báo cáo JaCoCo.
- **Benchmark công khai.** DevEval công khai, nên model có thể đã thấy các repo này khi huấn luyện. Công cụ chỉ nhận PRD, không nhận code, nên ảnh hưởng nếu có là lên cách hiểu PRD.

## Nguồn số

| Số trong chương | Ở đâu trong `so_lieu.md` |
|---|---|
| C3(ii), điểm độ rõ (Bảng 6.D.1) | "Chọn repo" |
| 20 và 32 ca UT, token, thời gian, `exchanges`/`reasked`/`escalations` = 0 | "Lượt chạy công cụ BA tạo sinh" |
| 52/40/38/2/12, 76,9%, 73,1%, 95,0% | "Kết quả từng ca" |
| Bảng 6.D.3: 52/52/40/40/38, 12/14 dừng ở nối | "Thang kết quả" |
| 72/73 của Req2Test-Bench | không tính ở đây: `work/WS2-hien/fail_causes.md` (BG-05) |
| 16/12/10 ca đạt theo mức; 43/6/3; 7/3/2 trong 12 ca không ánh xạ; 4 và 5 ca không phải `co` | "Kết quả từng ca", bảng "Mức ánh xạ × `dac_ta_dung_prd`" |
| REQ-0017, câu hỏi mở nguyên văn, câu hỏi số 1 của java_heap | "Câu hỏi mở ở bước SRS", bảng ca trượt và ca không phải `co` |
| 20/20, 14/32 ca bị đánh dấu nếu luật dựa trên truy vết | bảng "Nếu đánh dấu cần xác nhận…" |
| 6 và 4 ca `mot_phan` đạt | "Kết quả từng ca", cột đạt theo mức ánh xạ |
| Độ phủ và mức tăng (điểm) | "Độ phủ JaCoCo" |
| Khớp 52/52; 34/22/12 | "Đối chiếu với số chính thức của Lưu" |

Phụ thuộc bảng (Bảng 6.D.1, cột "Phụ thuộc khi chạy test") và các trích dẫn PRD lấy từ `chon_repo.md`, `prd_review.md` và PRD gốc trong DevEval `bb593c1f`.
