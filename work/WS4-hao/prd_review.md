# Rà soát PRD 5 repo Java DevBench (WS4 · Việc 1)

Người làm: Đoàn Chính Hào · Ngày: 22/11/2026
Nguồn: DevEval commit `bb593c1f`, `benchmark_data/java/<repo>/docs/PRD.md`; đọc thêm `docs/UML_class.md` và `repo_config.json` để đối chiếu. Số dòng trong trích dẫn là số dòng của `PRD.md`.

> **Lưu ý về AI:** TASK.md quy định thang độ rõ và điểm chấm do Hào tự làm. Bản này có thang và điểm **do AI đề xuất** theo yêu cầu của Hào; Hào đã đọc lại và duyệt (22/11/2026), và duyệt các đính chính sau review MR #3 (26/11/2026). Phần nào AI đề xuất ghi ở mục cuối và trong README.

## Thang độ rõ (AI đề xuất, Hào duyệt)

Thang đánh giá PRD **dưới góc độ làm đầu vào cho công cụ BA để sinh đặc tả UT kiểm được**. Đây là thang tự xây dựng; các tiêu chí dựa trên ba nguồn sau.

### Cơ sở tham khảo

| Nguồn | Dùng cho | Ghi chú |
|---|---|---|
| ISO/IEC/IEEE 29148:2018, mục 5.2.5 (đặc tính của từng yêu cầu) và 5.2.6 (đặc tính của bộ yêu cầu) | Tên các tiêu chí: *singular*, *complete*, *unambiguous*, *verifiable*, *consistent* | Chuẩn chỉ định nghĩa đặc tính, không có thang điểm. Danh sách đặc tính chưa đối chiếu với văn bản chuẩn (bản xem trước miễn phí chỉ có mục lục); cần kiểm trước khi trích dẫn. |
| Femmer, Méndez Fernández, Wagner, Eder. *Rapid quality assurance with Requirements Smells.* Journal of Systems and Software 123 (2017) 190–213, doi:10.1016/j.jss.2016.02.047; arXiv:1611.08847 | Chỉ số C5: đếm "requirements smells" (loophole, từ mơ hồ, từ chủ quan, từ không kết thúc, so sánh thiếu mốc). Các smell của bài được rút ra từ ISO 29148 | Danh sách từ trong `prd_smells.py` là của nhóm, không phải bộ từ điển của công cụ Smella trong bài. Bài báo precision trung bình 59%: số đếm chỉ mang tính gợi ý. |
| Génova, Fuentes, Llorens, Hurtado. *A framework to measure and improve the quality of textual requirements.* Requirements Engineering 18(1) (2013) 25–41, doi:10.1007/s00766-011-0134-z | Cách làm: đo bằng chỉ số cấp thấp đếm được (chỉ số hình thái, chỉ số từ vựng), mỗi chỉ số phải chỉ ra được lỗi cụ thể | Chỉ dùng ý tưởng đo; không dùng công cụ RQA của bài. |

### Năm chỉ số

| Mã | Chỉ số | Đặc tính 29148 | Cách đo |
|---|---|---|---|
| C1 | Số yêu cầu chức năng tách được thành mệnh đề đơn | Singular | Đếm tay (danh sách ở từng mục bên dưới) |
| C2 | Tỷ lệ yêu cầu có đầu vào và đầu ra nêu cụ thể | Complete | Đếm tay |
| C3 | Tỷ lệ yêu cầu có tiêu chí phán đúng sai suy ra được: **(i)** chỉ từ PRD; **(ii)** từ PRD cộng ngữ nghĩa chuẩn của khái niệm được gọi tên (min-heap, Base62, đường đi ngắn nhất) | Verifiable, unambiguous | Đếm tay. Tách (i) và (ii) vì đề tài cần biết đặc tả UT bám PRD đến đâu (cột `dac_ta_dung_prd`). |
| C4 | Số mâu thuẫn nội bộ trong PRD | Consistent | Đếm tay (liệt kê ở từng mục bên dưới) |
| C5 | Mật độ smell trong mục Acceptance Criteria (smell / 100 từ) | Unambiguous, verifiable | `prd_smells.py`, kết quả ở `prd_smells.csv` |

Khả năng chạy test không cần dịch vụ ngoài **không** phải là chất lượng yêu cầu, nên không tính vào điểm. Tiêu chí này xét riêng khi chọn repo (`chon_repo.md`).

### Quy tắc ra điểm

| Mức | Điều kiện |
|---|---|
| 3 · Rõ | C3(ii) ≥ 70% **và** không có mâu thuẫn chạm vào yêu cầu được tính ở C3 |
| 2 · Rõ một phần | C3(ii) từ 40% đến dưới 70%; **hoặc** C3(ii) ≥ 70% nhưng có mâu thuẫn chạm vào yêu cầu được tính ở C3 (hạ một mức) |
| 1 · Mơ hồ | C3(ii) < 40% |

C3 quyết định điểm vì nó gần nhất với câu hỏi của đề tài: đặc tả UT có oracle không. C2 và C5 dùng để giải thích, không đổi điểm.

## Bảng tổng hợp

Số đếm tay đã kiểm lại (22/11/2026). C5 lấy từ `prd_smells.csv`.

| Repo | C1 | C2 | C3 (i) chỉ PRD | C3 (ii) PRD + ngữ nghĩa chuẩn | C4 | C5 (smell/100 từ) | Điểm | Lý do |
|---|---|---|---|---|---|---|---|---|
| idcenter | 9 | 1/9 | 6/9 (67%) | 7/9 (78%) | 3 | 3.0 | **2** | C3(ii) đạt 78% nhưng mâu thuẫn chạm vào yêu cầu CLI và Base62 nên hạ một mức. Kiểm được chủ yếu dưới dạng thuộc tính (không trùng, tăng dần, khứ hồi). |
| java_heap | 10 | 0/10 | 0/10 (0%) | 8/10 (80%) | 1 | 4.3 | **2** | PRD chỉ gọi tên thao tác, không nêu kỳ vọng nào; mọi oracle đến từ ngữ nghĩa chuẩn của heap. Mâu thuẫn "delete" chạm vào thao tác xoá nên hạ một mức. |
| image-similarity | 6 | 2/6 | 1/6 (17%) | 1/6 (17%) | 1 | 7.5 | **1** | Không có ngưỡng "giống nhau" nên hầu hết yêu cầu không phán được đúng sai. |
| redis-cache | 7 | 1/7 | 2/7 (29%) | 2/7 (29%) | 2 | 3.2 | **1** | Chỉ serializer khứ hồi là kiểm được. |
| Actor_relationship_game | 8 | 2/8 | 4/8 (50%) | 5/8 (63%) | 2 | 10.3 | **2** | Phần đồ thị và lớp dữ liệu kiểm được; Acceptance Criteria dày từ mơ hồ ("Effectively", "Accurately"). |

Không repo nào đạt mức 3. Điểm theo quy tắc mới trùng với điểm của bản nháp trước.

**Cách đếm C3 (để Hào kiểm lại):**
- idcenter (theo danh sách 9 yêu cầu ở mục 1): (i) có 1, 2, 3, 6, 8, 9; (ii) thêm 7 (Base62 chuẩn). Không đạt: 4 (khởi động lại khó viết thành unit test), 5 (không có ngưỡng "drift").
- java_heap: (i) không có yêu cầu nào; (ii) có 1–8 (ngữ nghĩa min-heap; riêng 3 theo thuật toán leftist heap chuẩn và chỉ khi các khoá khác nhau). Không đạt: 9 (đo thời gian), 10 (CLI không nêu đầu ra).
- image-similarity: (i) và (ii) chỉ có 5 (số dòng và định dạng đầu ra).
- redis-cache: (i) và (ii) có 2, 3 (serializer khứ hồi).
- Actor_relationship_game: (i) có 3, 4, 5, 7; (ii) thêm 6. Không đạt: 1, 2 (dữ liệu API không cố định), 8 (không có định dạng dòng).

**Cách đếm C2:** chỉ tính yêu cầu nêu cả đầu vào lẫn đầu ra cụ thể (tham số, định dạng hoặc ví dụ): idcenter có yêu cầu 9 (CLI); image-similarity có 3, 5; redis-cache có 7; Actor có 3, 8 (tên biến môi trường; tên trường và tên file đầu ra).

**Cách đếm C4:** idcenter: định dạng dòng (dòng 67 so với 69), số dòng 200 (dòng 72), Base62 số hay chuỗi (dòng 37 so với 97). java_heap: "delete" (dòng 13, 35 so với 62). image-similarity: cờ `p`/`h` (dòng 67–79). redis-cache: Maven so với Gradle (dòng 110), `DummyReadWriteLock` "thread-safe" (dòng 5). Actor: lệnh bước 3 (dòng 71), định nghĩa Connection Number (dòng 40 so với 105).

### Thông tin phụ để chọn repo (Việc 2)

Số đo thô bằng `find` + `wc -l`, chưa build. Cột LOC tính mọi file `.java` ngoài `src/test/` (có cả `acceptanceTest`). Số liệu chính thức về build và độ phủ lấy từ bảng của Lưu.

| Repo | LOC Java (thô) | File test đơn vị gốc | Phụ thuộc bên ngoài khi chạy test |
|---|---|---|---|
| idcenter | ~422 | 2 (`Base62Test`, `IdTest`) | Không |
| java_heap | ~629 | 2 (`FibonacciHeapTest`, `LeftistHeapTest`) | Không |
| image-similarity | ~460 | 2 (`ImagePHashTest`, `ImgHistogramTest`) | Ảnh trong `imgs/`, có thể cần Internet |
| redis-cache | ~809 | 3 test case + 5 lớp phụ trợ | Redis server |
| Actor_relationship_game | ~633 | 7 | TMDB API key, Internet |

---

## 1. idcenter

**Tóm tắt.** Bộ sinh ID: `IdWorker` (ID tăng dần, an toàn đa luồng), `SidWorker` (ID dựa trên timestamp), `Base62` (mã hoá/giải mã), `Main` (CLI sinh N ID ra file).

**Yêu cầu chức năng tách được (9):**
1. IdWorker sinh ID không trùng (kiểm trên ~1 triệu ID) (dòng 86).
2. IdWorker sinh ID tăng dần (dòng 87).
3. IdWorker an toàn đa luồng, không sinh trùng (dòng 26).
4. IdWorker giữ duy nhất và tăng dần sau khi khởi động lại (dòng 88).
5. SidWorker: ID phản ánh đúng timestamp lúc sinh (dòng 91).
6. SidWorker: nhiều ID trong cùng một ms vẫn duy nhất (dòng 92–93).
7. Base62 mã hoá đúng chuẩn Base62 (dòng 97).
8. Base62 giải mã lại đúng chuỗi gốc (dòng 98).
9. CLI `idworker|sidworker <n> <file>` ghi ID ra file đúng định dạng và số dòng (dòng 59–80).

**Đầu vào / đầu ra / lỗi.** CLI có tham số và ví dụ đầu ra cụ thể. Không nói gì về hành vi khi tham số sai, `n` âm, file không ghi được, hay đồng hồ chạy lùi.

**Chỗ mơ hồ / mâu thuẫn:**
- Định dạng dòng tự mâu thuẫn: "Each line contains the ID and timestamp, separated by a comma" (dòng 67), nhưng ví dụ là `IdWorker1: 15099502923776, timestamp: 1705978534134` (dòng 69), có tiền tố `IdWorker1:` và nhãn `timestamp:`.
- "should contain 200 lines" khi chạy với `100` (dòng 72). PRD không giải thích vì sao gấp đôi; ví dụ gợi ý có hai worker `IdWorker1`, `IdWorker2` nhưng không nói thành yêu cầu.
- Chức năng viết ở thể phỏng đoán: "possibly using a combination of time-based and counter-based algorithms" (dòng 24), "Potentially includes" (dòng 30), "Could offer ID generation in specific formats" (dòng 32).
- Base62: "encoding of the string" (dòng 97) trong khi mục tính năng nói mã hoá "numeric IDs" (dòng 37), nên không rõ đầu vào là số hay chuỗi. Không nêu bảng ký tự (`0-9A-Za-z` hay `0-9a-zA-Z`).
- "no significant drift" (dòng 91) không có ngưỡng.
- PRD không nêu cấu trúc bit của ID. `UML_class.md` có `workerIdBits`, `datacenterIdBits`, `sequenceBits`, `idepoch` (kiểu Snowflake) nhưng không cho giá trị, nên ca UT không có căn cứ để tính giá trị kỳ vọng cụ thể.

**Viết đầu vào cho công cụ BA: dễ hay khó?** Tương đối dễ. Tiêu chí nghiệm thu đã tách theo lớp và gần dạng kiểm được: không trùng, tăng dần, mã hoá–giải mã khứ hồi. Khó ở chỗ giá trị kỳ vọng cụ thể (ID nào, chuỗi Base62 nào) không suy ra được từ PRD, nên ca UT chủ yếu sẽ kiểm thuộc tính. Hai mâu thuẫn ở định dạng CLI dễ sinh câu hỏi khách hàng hoặc ca UT sai. Yêu cầu "sau khi khởi động lại" (dòng 88) khó viết thành unit test.

## 2. java_heap

**Tóm tắt.** So sánh Leftist Tree và Fibonacci Heap: cài đặt hai cấu trúc, đo thời gian insert, delete, meld; CLI nhận `NUM_ELEMENTS`.

**Yêu cầu chức năng tách được (10):**
1. Leftist Tree: Insert (dòng 61).
2. Leftist Tree: Extract min và delete (dòng 61).
3. Leftist Tree: Traverse trả về danh sách duyệt in-order (dòng 61).
4. Leftist Tree: Meld với một leftist tree khác (dòng 61).
5. Fibonacci Heap: Insert (dòng 62).
6. Fibonacci Heap: Delete Min (dòng 62).
7. Fibonacci Heap: Find Min (dòng 62).
8. Fibonacci Heap: Meld với một heap khác (dòng 62).
9. Đo thời gian insert, delete, meld cho cả hai cấu trúc (dòng 35).
10. CLI `java -jar ... [NUM_ELEMENTS]` (dòng 111–114).

**Đầu vào / đầu ra / lỗi.** Có danh sách thao tác nhưng không có chữ ký, kiểu phần tử, giá trị trả về khi cấu trúc rỗng. CLI không nêu định dạng đầu ra. Không có hành vi khi lỗi (ví dụ extract-min trên heap rỗng).

**Chỗ mơ hồ / mâu thuẫn:**
- "Extract minimal and delete" (dòng 61): một thao tác (extract-min) hay hai (extract-min và xoá phần tử bất kỳ)?
- Mục tiêu nói đo "delete" (dòng 13, 35) nhưng Fibonacci Heap trong PRD chỉ có "Delete Min" (dòng 62). `UML_class.md` lại có `delete(HeapNode x)`, `size()`, `potential()`, `totalLinks()`, `totalCuts()`: thiết kế có nhiều thao tác hơn PRD.
- "Traverse (returning a list of an in order traversal ...)" (dòng 61): in-order của heap không có thứ tự sắp xếp, nên không lấy được giá trị kỳ vọng chỉ từ PRD (C3(i)). Theo thuật toán leftist heap chuẩn (C3(ii)), kết quả xác định khi các khoá khác nhau; có khoá trùng thì phụ thuộc cách cài meld.
- Tên gọi lệch: PRD nói "Leftist Tree" và "Melding", UML dùng `LeftistHeap.merge()`.
- Tiêu chí nghiệm thu chỉ có "accurate and reproducible" (dòng 95) và yêu cầu build.gradle (dòng 96), không có tiêu chí chức năng nào.
- "Measure and report the time complexity" (dòng 71): đo thời gian thực hay báo độ phức tạp?

**Viết đầu vào cho công cụ BA: dễ hay khó?** Trung bình. Phần cấu trúc dữ liệu rất hợp với unit test: min-heap có ngữ nghĩa chuẩn, kỳ vọng tính tay được (insert 5, 3, 8 rồi extract-min ra 3). Nhưng PRD gần như không nêu kỳ vọng, nên công cụ sẽ phải dựa vào kiến thức chung về heap, tức là đặc tả UT không thực sự "từ PRD". Phần đo hiệu năng khó kiểm bằng unit test. Không phụ thuộc bên ngoài.

## 3. image-similarity

**Tóm tắt.** So sánh độ giống của hai ảnh bằng histogram màu RGB (`ImageHistogram`) hoặc perceptual hash (`ImagePHash`); CLI so sánh hàng loạt từ file đầu vào.

**Yêu cầu chức năng tách được (6):**
1. So sánh hai ảnh bằng histogram R, G, B (dòng 20–23).
2. So sánh hai ảnh bằng pHash (dòng 24–27).
3. CLI so sánh hàng loạt: `input.txt output.txt <p|h>` (dòng 67–79).
4. Đọc ảnh từ đường dẫn cục bộ và URL (dòng 83–84).
5. Ghi đầu ra `true|false`, tab, ảnh 1, tab, ảnh 2; số dòng bằng đầu vào (dòng 86–91).
6. Xử lý được nhiều định dạng, kích thước ảnh và đầu vào không hợp lệ (dòng 110–111).

**Đầu vào / đầu ra / lỗi.** CLI có ví dụ đầu vào và đầu ra. Lỗi chỉ nói chung chung ("proper error handling mechanisms", dòng 110–111), không nói đầu ra khi ảnh hỏng hay URL không truy cập được.

**Chỗ mơ hồ / mâu thuẫn:**
- Cờ bị đảo: bước 2 "batch image comparison using histograms" dùng cờ `p` (dòng 67–70), bước 3 "using hash calculation" dùng `h` (dòng 73–76); nhưng chú thích lại nói "`p` stands for Perceptual Hashing ... and `h` stands for Histogram" (dòng 79).
- Không có ngưỡng "similar": "accurately determine the similarity" (dòng 98–99) không nêu ngưỡng khoảng cách Hamming hay hệ số histogram, nên kỳ vọng `true/false` cho hai ảnh khác nhau không suy ra được từ PRD. `UML_class.md` có `calcSimilarity()` và `distance()` nhưng không ghi kiểu trả về (trong code là `double` và `int`), PRD không nói số đó được chuyển thành `true/false` thế nào.
- Đầu ra ví dụ dùng hai tab (dòng 88–89) nhưng không nói thành yêu cầu.
- Phụ thuộc Internet (dòng 46, 53) và URL bên ngoài (dòng 84): test có thể không ổn định.
- Nhiều tiêu chí không kiểm được bằng unit test: "high efficiency" (dòng 104), "configurability" (dòng 113), "extensibility" (dòng 116).
- Yêu cầu Java 8 (dòng 45) trong khi Docker DevEval dùng JDK 14.

**Viết đầu vào cho công cụ BA: dễ hay khó?** Khó. Ca hiển nhiên (một ảnh so với chính nó cho `true`) viết được, nhưng các ca còn lại cần ngưỡng mà PRD không có. Mâu thuẫn cờ `p`/`h` cần được nêu trong intake hoặc thành câu hỏi khách hàng.

## 4. redis-cache

**Tóm tắt.** Thư viện cache trên Redis: `RedisCache`, `DummyReadWriteLock`, hai serializer (`JDKSerializer`, `KryoSerializer`), cấu hình (`RedisConfig`, `RedisConfigurationBuilder`), `RedisCallback`; CLI đọc cặp key–value từ file.

**Yêu cầu chức năng tách được (7):**
1. `RedisCache` lưu và lấy dữ liệu cache (dòng 23–26); thao tác cụ thể không được nêu.
2. `JDKSerializer` tuần tự hoá và giải tuần tự không mất dữ liệu (dòng 28–32, 96–97).
3. `KryoSerializer` tuần tự hoá và giải tuần tự không mất dữ liệu (dòng 34–37, 96–97).
4. `RedisConfig` và `RedisConfigurationBuilder` tạo cấu hình (dòng 39–45, 98–99).
5. `RedisCallback` chạy thao tác tuỳ biến (dòng 47–49, 102–104).
6. `Serializer` là interface mở rộng được (dòng 51–53).
7. CLI `input.txt output.txt`: đầu ra cùng số dòng, giá trị lấy từ cache (dòng 74–86).

**Đầu vào / đầu ra / lỗi.** Chỉ CLI có ví dụ. Không lớp nào có chữ ký hay hành vi cụ thể trong PRD (get trả gì khi thiếu key, xoá, hết hạn, clear). `UML_class.md` có `putObject`, `getObject`, `removeObject`, `getSize`, nhưng PRD không nhắc. Không có hành vi khi lỗi (Redis không chạy, serialize thất bại).

**Chỗ mơ hồ / mâu thuẫn:**
- "The output file is the same as the input file, but with the values replaced by the values in the cache" (dòng 84): nếu chương trình vừa ghi các cặp đó vào cache thì đầu ra giống hệt đầu vào, nên không rõ phép thử là gì.
- "packaging should be completed using a Maven environment" (dòng 110) mâu thuẫn với các lệnh `./gradlew` (dòng 71–74) và yêu cầu build.gradle (dòng 105).
- `DummyReadWriteLock` được mô tả là "ensuring thread-safe operations" (dòng 5), nhưng tên "Dummy" và `DummyLock` trong UML gợi ý lock không làm gì: mâu thuẫn tiềm ẩn.
- "significant improvement in data retrieval speed compared to direct database queries" (dòng 94–95): không có cơ sở dữ liệu nào trong phạm vi, không có ngưỡng.
- Lỗi định dạng: link rác `[main](..%2Fsrc%2Fmain)` lẫn trong câu (dòng 36).
- Java 11 (dòng 57) so với JDK 14 của Docker DevEval; cần Redis chạy cục bộ (dòng 58).

**Viết đầu vào cho công cụ BA: dễ hay khó?** Khó. PRD chủ yếu là mô tả quảng bá theo tên lớp, gần như không có hành vi kiểm được. Chỉ phần serializer khứ hồi (serialize rồi deserialize ra đối tượng bằng nhau) là có tiêu chí rõ. Công cụ BA nhiều khả năng sinh nhiều câu hỏi khách hàng hoặc ca UT phải đoán API.

## 5. Actor_relationship_game

**Tóm tắt.** Lấy dữ liệu diễn viên/phim từ TMDB API, dựng đồ thị diễn viên, tìm đường ngắn nhất giữa các cặp diễn viên và ghi kết quả ra file.

**Yêu cầu chức năng tách được (8):**
1. `TMDBApi` lấy phim theo actor ID (dòng 12–15).
2. `TMDBApi` lấy danh sách diễn viên nổi tiếng (dòng 17–20).
3. API key đọc từ biến môi trường `TMDB_API_KEY` (dòng 11).
4. `Actor` lưu ID, tên, tập movie ID; `Movie` lưu ID, tiêu đề, tập actor ID (dòng 24–28).
5. `GraphCreation` dựng ActorGraph và lưu `actorGraph.ser` (dòng 30–32).
6. `ActorGraphUtil` nạp và lưu ActorGraph, ghi tên diễn viên ra `actors_list.txt` (dòng 34–35).
7. `GameplayInterface` tìm đường nối giữa mọi cặp diễn viên trong danh sách (dòng 37–39).
8. Đầu ra có Connection Number và Connection Path, ghi ra `actor_connection_results.txt` (dòng 40–41, 105–106).

**Đầu vào / đầu ra / lỗi.** Có định nghĩa Connection Number và ví dụ (dòng 105). Không có định dạng dòng của file kết quả; không có hành vi khi hai diễn viên không nối được, khi thiếu API key, hay khi API lỗi hoặc vượt hạn mức.

**Chỗ mơ hồ / mâu thuẫn:**
- Bước 3 "Gameplay Interface" lại gọi `./gradlew runActorGraphUtil` (dòng 71, 77), giống lệnh bước 2; nhiều khả năng phải là một task khác.
- Định nghĩa Connection Number không nhất quán: "if directly connected in a movie, connection number = 1" (dòng 40) và "The number of actors that actor1 needs to connect to actor2" với ví dụ A-B, B-C cho số 2 (dòng 105). Ví dụ khớp với "số cạnh", lời định nghĩa ("số diễn viên") thì không.
- "shortest path" (dòng 2) chỉ nói ở phần giới thiệu, không nhắc lại trong tiêu chí nghiệm thu ("Accurately finds and outputs actor connections", dòng 95).
- Danh sách phụ thuộc bị giới hạn cứng: "Must only use these depencencies" (dòng 49–57) gồm `java.util`, `java.io`, `java.nio`, `gson`, JUnit; nhưng `UML_class.md` cho `TMDBApi` dùng `OkHttpClient`, không có trong danh sách. Danh sách cũng không có thư viện mock.
- Không nói lấy bao nhiêu diễn viên nổi tiếng (trang 1 hay nhiều trang).
- Phụ thuộc TMDB API, key và Internet (dòng 51–52): test không chạy được offline nếu không có mock.
- Tiêu chí nghiệm thu dùng từ không đo được: "Effectively", "Appropriately", "Accurately" (dòng 84–95).

**Viết đầu vào cho công cụ BA: dễ hay khó?** Trung bình. Phần thuật toán đồ thị (đường ngắn nhất, Connection Number) kiểm được bằng unit test với đồ thị nhỏ dựng tay, và có định nghĩa kèm ví dụ. Phần TMDB và I/O phụ thuộc mạng và key, khó đưa vào unit test. Mâu thuẫn định nghĩa Connection Number nên được nêu thành câu hỏi khách hàng.

---

## Phần nào dùng AI

- **AI (Claude Code) làm:** tóm tắt từng PRD; tách và đếm yêu cầu chức năng; tìm chỗ mơ hồ và mâu thuẫn kèm số dòng trích dẫn, đối chiếu với `UML_class.md`; nhận xét "dễ hay khó" cho intake; **đề xuất thang độ rõ 1–3, các chỉ số C1–C5, quy tắc ra điểm và điểm cho 5 repo** (theo yêu cầu của Hào, khác với quy định "Hào tự làm" trong TASK.md); tra cứu ba nguồn tham khảo; viết `prd_smells.py`; đo LOC và đếm file test thô.
- **Chạy lại C5:** `python3 work/WS4-hao/prd_smells.py ../DevEval > work/WS4-hao/prd_smells.csv` (đường dẫn DevEval tuỳ máy).
- **Hào làm:** đọc lại 5 PRD để xác nhận, sửa hoặc xoá từng số đếm và từng chỗ mơ hồ; duyệt thang và điểm, sửa nếu không đồng ý; ghi rõ trong PR phần thang và điểm là AI đề xuất, Hào duyệt.
