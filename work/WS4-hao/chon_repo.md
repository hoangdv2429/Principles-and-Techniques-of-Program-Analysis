# Chọn repo cho case study DevBench (WS4 · Việc 2)

Người làm: Đoàn Chính Hào · Ngày: 22/11/2026

**Kết luận: chọn 2 repo, `idcenter` và `java_heap`.**

## Đầu vào

- `work/WS5-luu/build_baseline.csv` của Lưu, commit `023d542` (21/11/2026), đã gộp vào `main` ở `08c1ac3`. Chạy trong Docker JDK 14.0.2.
- `work/WS4-hao/prd_review.md` (điểm độ rõ PRD, phụ thuộc bên ngoài).

## Bảng đối chiếu

| Repo | Build | Test gốc đạt | Line / branch cov (%) | Độ rõ PRD | Phụ thuộc khi chạy test | LOC thô | Quyết định |
|---|---|---|---|---|---|---|---|
| idcenter | có | 4/4 | 54.2 / 48.0 | 2 | không | ~422 | **chọn** |
| java_heap | có | 2/2 | 45.3 / 42.2 | 2 | không | ~629 | **chọn** |
| Actor_relationship_game | có | 16/16 | 64.3 / 63.5 | 2 | TMDB API thật, key, Internet | ~633 | loại |
| image-similarity | có | 2/2 | 67.5 / 71.9 | 1 | ảnh trong `imgs/`, có thể cần Internet | ~460 | loại |
| redis-cache | có | 17/17 | 72.8 / 53.1 | 1 | Redis server | ~809 | loại |

Tiêu chí của TASK.md: build được, test gốc chạy được, PRD đủ rõ để viết yêu cầu, kích thước vừa. Cả 5 repo đều đạt hai tiêu chí đầu, nên quyết định dựa vào độ rõ PRD, phụ thuộc bên ngoài và kích thước.

## Lý do chọn

**idcenter**
- PRD có tiêu chí nghiệm thu tách sẵn theo từng lớp và kiểm được: không trùng, tăng dần, Base62 mã hoá rồi giải mã ra lại (PRD dòng 84–98).
- Không phụ thuộc mạng hay dịch vụ ngoài, nên `run.sh` chạy lại được ổn định.
- Nhỏ (~422 dòng), độ phủ gốc 54.2% nên còn chỗ để đo test mới thêm được bao nhiêu.
- PRD có hai mâu thuẫn ở định dạng đầu ra CLI (dòng 67 và 69; dòng 72). Đây là dữ liệu tốt để xem công cụ BA có phát hiện và hỏi lại không.

**java_heap**
- Thao tác của hai cấu trúc được liệt kê rõ (dòng 61–62). Ngữ nghĩa min-heap chuẩn, nên giá trị kỳ vọng của ca UT dễ kiểm tay.
- Không phụ thuộc bên ngoài, độ phủ gốc thấp nhất (45.3%).
- PRD gần như không nêu giá trị kỳ vọng. Nhờ vậy đo được cột `dac_ta_dung_prd`: ca UT nào bám PRD, ca nào dựa vào kiến thức chung về heap.
- Lưu ý từ bảng của Lưu: wrapper Gradle phải đổi mirror sang `services.gradle.org`. `run.sh` cần làm giống `build.sh` của Lưu.

Hai repo khác kiểu nhau: một bộ sinh ID và CLI, một bộ cấu trúc dữ liệu. Nhờ vậy case study không chỉ dựa vào một loại PRD.

## Lý do loại

- **Actor_relationship_game:** độ rõ PRD đạt 2 và build tốt, nhưng test gọi TMDB API thật. Kết quả phụ thuộc mạng, hạn mức API và dữ liệu TMDB lúc chạy (README của Lưu). Như vậy `run.sh` không chắc chạy lại ra đúng bảng, trái tiêu chí "xong khi" của Việc 4. Ngoài ra, PRD chỉ cho phép một số thư viện (dòng 49–57), không có thư viện mock, nên ca UT cho phần TMDB khó viết thành unit test cô lập.
- **image-similarity:** độ rõ PRD đạt 1. Hành vi cốt lõi ("hai ảnh có giống không") không có ngưỡng, nên đặc tả UT không có căn cứ phán đúng sai, trừ ca một ảnh so với chính nó. Cờ `p`/`h` cũng mâu thuẫn ngay trong PRD (dòng 67–79).
- **redis-cache:** độ rõ PRD đạt 1, gần như chỉ mô tả theo tên lớp. Cần Redis chạy khi test, và là repo lớn nhất (~809 dòng).

## Đối chiếu với chỉ số C3 (oracle suy ra được)

Theo `prd_review.md`, tỷ lệ yêu cầu có oracle suy ra được từ PRD cộng ngữ nghĩa chuẩn (C3(ii)) là: java_heap 80%, idcenter 78%, Actor_relationship_game 63%, redis-cache 29%, image-similarity 17%. Hai repo được chọn đứng đầu chỉ số này, nên quyết định không đổi.

Hai repo bổ sung nhau ở chỉ số C3(i) (chỉ từ PRD): idcenter 67%, java_heap 0%. Trên idcenter đo được đặc tả UT khi PRD có tiêu chí rõ; trên java_heap đo được đặc tả UT khi công cụ phải tự dựa vào kiến thức chung.

**Phương án dự phòng:** nếu một trong hai repo hỏng ở bước chuyển sang JUnit, Actor_relationship_game là lựa chọn thứ ba. Khi đó chỉ dùng phần đồ thị (`ActorGraph`, `Actor`, `Movie`), không dùng phần gọi TMDB.

## Đánh giá lại: giữ 2 repo hay 1 (22/11, xem thêm code)

Đã xem API công khai và test gốc của hai repo (`grep` các phương thức `public` trong `src/main`).

| | idcenter | java_heap |
|---|---|---|
| Phương thức công khai (không tính constructor và lớp lồng) | ít: 10, gồm `Base62.encode(long)`, `Base62.decode(String)`, 6 ở `IdWorker` (`getId()`, `getIdTimestamp(long)`, `getWorkerId()`, `getDatacenterId()`, `getTime()`, `toString()`), `SidWorker.nextSid()` (static), `Main.main`; `IdWorker` có thêm 4 constructor | nhiều hơn: 20, gồm 11 ở `FibonacciHeap`, 7 ở `LeftistHeap`, 2 ở `HeapPerformanceTest`; thêm lần lượt 2, 1, 1 constructor |
| Tên trong PRD khớp code? | PRD chỉ nêu tên lớp, không nêu tên phương thức. `nextId()` trong UML là public (`+`) nhưng trong code là `private`; code công khai là `getId()` | Fibonacci khớp (`insert`, `deleteMin`, `findMin`, `meld`). Leftist lệch: PRD "Melding", "Traverse", code `merge`, `in_order`, `extract_min` |
| Kết quả có tất định? | Không: ID phụ thuộc thời gian; chỉ ca kiểm thuộc tính mới ổn định | Có |
| Số `@Test` gốc | 4 | 2 |

Code giải thích được hai chỗ mơ hồ của PRD idcenter: `Main` ghi 2 dòng cho mỗi lượt (`IdWorker1`, `IdWorker2`), nên `100` cho 200 dòng; `Base62.encode` nhận `long`. PRD vẫn tính là mơ hồ vì công cụ BA chỉ đọc PRD.

**Kết luận: giữ 2 repo, nhưng làm Việc 4 theo thứ tự idcenter rồi java_heap, có điểm dừng.**

- **Vì sao vẫn giữ 2:**
  - Đối chiếu C3(i) 67% với 0% là kết quả riêng của case study; 1 repo không cho thấy được.
  - Chi phí thêm ở phía Việt nhỏ (thêm 1 lượt chạy công cụ BA; A+ mất 6–22 phút mỗi lượt).
  - Hai repo cùng nhỏ, không phụ thuộc dịch vụ ngoài. Nếu một repo hỏng ở bước ánh xạ API, vẫn còn repo kia.
- **Vì sao idcenter trước:** nếu chỉ kịp một repo, idcenter đáng giá hơn cho RQ1 vì PRD có tiêu chí nghiệm thu thật. Đổi lại, idcenter khó chuyển sang JUnit hơn: tên phương thức không có trong PRD, và ID phụ thuộc thời gian. Các ca không ánh xạ được ghi vào `ly_do_truot`, không sửa đặc tả.
- **java_heap sau:** tất định và tên Fibonacci khớp PRD, nên nhanh hơn khi `run.sh` đã chạy được trên idcenter.
- **Điểm dừng:** nếu đến 29/11 chưa xong bảng `rq1_devbench.csv` cho idcenter, bỏ Việc 4 trên java_heap. Ghi vào báo cáo là phần chưa làm, giữ intake và đặc tả UT làm dữ liệu.
- **Chưa biết:** số ca UT công cụ BA sẽ sinh cho mỗi repo. Khi Việt chạy xong, đếm số ca để kiểm lại điểm dừng.

## Rủi ro đã biết

- Cả hai repo đều nhỏ, mỗi repo chỉ 2 file test gốc. Kết quả RQ1 trên DevBench chỉ là case study, không khái quát được.
- Đặc tả UT có thể đặt tên lớp hay method khác code thật. Khi chuyển sang JUnit, những ca không ánh xạ được vào API có sẵn sẽ được ghi riêng ở cột `ly_do_truot`, không sửa đặc tả cho khớp code.
- `build.gradle` của idcenter đặt `sourceCompatibility` 1.8: khi chuyển ca UT sang JUnit, chỉ dùng cú pháp Java 8, dù chạy trên JDK 14 (đọc từ file build, chưa build thử).
- Với idcenter, ID phụ thuộc thời gian. Ca UT có giá trị kỳ vọng cụ thể (một ID nhất định) sẽ không ổn định. Chỉ ca kiểm thuộc tính mới chạy lại ra cùng kết quả.

## Phần nào dùng AI

AI (Claude Code) đọc bảng của Lưu, đối chiếu với `prd_review.md` và soạn bản nháp lý do chọn và loại. Hào duyệt quyết định chọn `idcenter` và `java_heap`, và duyệt giữ 2 repo sau lần đánh giá lại (22/11/2026).
