# Bộ mã hoá ca UT (WS3)

## 1. Câu hỏi

Đặc tả UT do công cụ BA tạo sinh **thêm được gì** so với kịch bản gốc (feature file kèm bảng Examples)?

## 2. Gán nhãn

Đọc một ca UT, rồi hỏi 5 câu trong bảng dưới **theo thứ tự từ câu 1 đến câu 5**. Câu nào trả lời **"có"** trước thì ca nhận nhãn của câu đó, không cần hỏi các câu sau.

| # | Câu hỏi | Nếu "có" thì nhãn là |
|---|---|---|
| 1 | Ca này **không thể biến thành một phép kiểm tra cụ thể** cho đúng điều kịch bản gốc yêu cầu kiểm? *Ví dụ: kịch bản yêu cầu kiểm đường dẫn URL, nhưng ca lại kiểm thứ khác; hoặc ca viết mơ hồ, không nói rõ kết quả.* | `khong_kiem_duoc` |
| 2 | Kết quả mong đợi trong ca **ngược với** kết quả mà kịch bản gốc ghi? *Ví dụ: kịch bản nói "không thấy ảnh", ca lại nói "có ảnh".* | `mau_thuan` |
| 3 | Ca thử một **đầu vào sai** và mong chương trình **báo lỗi**, mà kịch bản gốc chưa có trường hợp này? *Ví dụ: đọc ô (5,5) trong bảng 3×3, mong báo lỗi.* | `ca_loi` |
| 4 | Ca thử một **đầu vào đúng nhưng mới**, mà kịch bản gốc chưa có? *Ví dụ: kịch bản chỉ thêm bình luận vào danh sách rỗng, ca lại thêm vào danh sách đã có bình luận.* | `ca_bien` |
| 5 | Không rơi vào 4 câu trên: ca chỉ **chép lại** đầu vào và kết quả đã có sẵn trong kịch bản gốc. | `lap_examples` |

*Kịch bản gốc* là file trong thư mục `intake/`. Trong đó, bảng **Examples** liệt kê các cặp "đầu vào → kết quả đúng", còn bước **Then** nói điều cần kiểm.

Thứ tự này chính là **quy tắc ưu tiên** (mục 5).

## 3. Phạm vi và cách đọc

- **Đơn vị:** một ca UT (một phần tử của `content.items`), định danh bằng `thi_nghiem` + `feature` + `test_id`. Mỗi ca nhận đúng một nhãn.
- **Căn cứ so sánh:** *toàn bộ* file `results/<thí nghiệm>/intake/<feature>.md`, gồm mọi scenario và mọi dòng Examples, không chỉ scenario của instance đang xét.
- **Đọc trong ca:** `input`, `expected`, `steps`, `precondition`. Không xem mã nguồn sản phẩm, không xem test sinh ra, không xem kết quả chạy.
- **"Đối tượng kiểm"** của kịch bản là thứ bước `Then` kiểm (ví dụ: chuỗi văn bản của ô, đường dẫn URL, giá trị thuộc tính).

## 4. Các nhãn

### 4.1 `lap_examples`: chỉ nói lại Examples

- **Định nghĩa:** mọi đầu vào và mọi kỳ vọng của ca đều đã có trong Examples hoặc `Then` của kịch bản. Ca chỉ đổi lời, gộp hoặc tách các dòng sẵn có.
- **Dấu hiệu:** tìm được dòng Examples có cùng đầu vào và cùng kết quả.
- **Vẫn là `lap_examples`:**
  - ca trùng nội dung với ca khác (cùng dòng Examples, chỉ khác mục detail design được kiểm);
  - ca gộp nhiều dòng Examples vào một ca;
  - ca kiểm lỗi mà lỗi đó *đã có* trong Examples.
- **Ví dụ:** `Aplus` · `tbl-cell-access` · `TC-UT-0002`. Input "3×3 table containing a horizontal span", kỳ vọng `1 2 3 4 4 6 7 8 9`, trùng dòng 17 của intake.
- **Mẫu `ly_do`:** "Khớp dòng Examples dòng N (…). Không thêm đầu vào hay kỳ vọng mới."

### 4.2 `ca_bien`: thêm ca hợp lệ mới

- **Định nghĩa:** ca đưa vào ít nhất một giá trị hoặc tổ hợp đầu vào **hợp lệ** mà Examples chưa có.
- **Dấu hiệu:** giá trị rỗng, 0, vắng mặt; nhỏ nhất, lớn nhất; tập con rỗng hoặc đầy đủ; tổ hợp các tuỳ chọn mà Examples chỉ thử riêng lẻ; phần tử "gần giống" để phân biệt.
- ✔ *Thuỳ Anh quyết:* giá trị hợp lệ mới **ở giữa** miền (ví dụ `limit=7` khi Examples có 1 và 60) cũng là `ca_bien`. Trong `ly_do` ghi "giá trị hợp lệ mới, không ở mép". Giữ 5 nhãn như `TASK.md`.
- **Không nhầm với:** `ca_loi` (đầu vào bị cấm). Giá trị lạ nhưng *được phép* vẫn là `ca_bien`.
- **Ví dụ:** `Aplus2` · `cmt-mutations` · `TC-UT-0005`. Kịch bản gốc chỉ có `Given a Comments object with 0 comments` (dòng 12 và 22 intake). Ca UT có precondition "The comment collection contains one existing comment", tức thêm bình luận vào danh sách **đã có** bình luận. Kỳ vọng kiểm được cụ thể: author "Bob Jones", initials "BJ", một đoạn văn kiểu CommentText.
- **Cùng loại:** `cmt-mutations` `TC-UT-0008` (bình luận đã có 2 đoạn, kịch bản chỉ có bình luận mặc định 1 đoạn). `TC-UT-0002`, `TC-UT-0003` (chỉ có author hoặc chỉ có initials, trong khi kịch bản chỉ thử có cả hai hoặc không có cả hai).
- **Mẫu `ly_do`:** "Thêm <giá trị/tổ hợp> chưa có trong Examples của scenario <tên>."

### 4.3 `ca_loi`: thêm ca lỗi

- **Định nghĩa:** ca đưa vào đầu vào **không hợp lệ** hoặc trạng thái sai, và kỳ vọng một **hành vi lỗi** (ném ngoại lệ, trả mã lỗi, từ chối). Examples chưa có ca lỗi đó.
- **Dấu hiệu:** chỉ số ngoài phạm vi, sai kiểu, thiếu tham số bắt buộc; `expected` có các từ như *exception, error, raises, rejects*.
- ✔ *Thuỳ Anh quyết:* giá trị âm mà kịch bản **cho phép** (ví dụ `first_line indent = -18 pt` ở `txt-parfmt-props`) **không** phải `ca_loi`.
- **Không nhầm với:** `lap_examples`. Nếu lỗi đã có trong Examples thì là lặp. Ví dụ: `atomic_transaction_composer` `TC-UT-0002` (`argument_count_mismatch`) đã có ở scenario "Method call argument count validation".
- **Mẫu `ly_do`:** "Thêm đầu vào không hợp lệ <…>, kỳ vọng <lỗi>; Examples không có."

### 4.4 `mau_thuan`: trái với kịch bản

- **Định nghĩa:** kỳ vọng của ca trái với `Then` hoặc Examples, hoặc đầu vào trái với `Given`. Một bản cài đặt đúng theo kịch bản sẽ **trượt** ca này.
- ✔ *Thuỳ Anh quyết:* ca chỉ mâu thuẫn **một phần** thì không tách ca. Gán `mau_thuan` cho cả ca và ghi phần mâu thuẫn trong `ly_do`.
- **Không nhầm với:** `khong_kiem_duoc`. Ca kiểm *thứ khác* (không phải trái ngược) là `khong_kiem_duoc`.
- **Ví dụ thật (đề cử, chờ duyệt):** `Aplus2` · `hdr-header-footer` · `TC-UT-0017`. Kịch bản (dòng 47–50 intake) ghi "I can't detect the image but no exception is raised". Ca UT kỳ vọng "The resulting header contains the supplied image".
- **Mẫu `ly_do`:** "Kỳ vọng <…> trái với `Then` <…> (dòng N)."

### 4.5 `khong_kiem_duoc`: không kiểm được bằng test

- **Định nghĩa:** từ `input`, `expected`, `steps` không viết được một assert cụ thể, trên API công khai của sản phẩm, **về đúng đối tượng kiểm của kịch bản**.
- **Dấu hiệu:**
  - kỳ vọng mơ hồ hoặc tự quy chiếu ("according to the fixture oracle", "returns its fixture");
  - chỉ nói điều *không* assert ("No particular … is asserted") mà không còn gì cụ thể;
  - **kiểm lệch đối tượng**.
- ✔ *Thuỳ Anh quyết:* kịch bản kiểm một thứ, ca UT kiểm thứ khác thì gán `khong_kiem_duoc`, `ly_do` ghi "kiểm lệch đối tượng". Ví dụ: ở `v2indexerclient_paths` kịch bản kiểm đường dẫn URL, còn ca UT kiểm "returned balances correspond to A".
- **Không gán** chỉ vì precondition nhắc tới một "module" của detail design, nếu kỳ vọng vẫn kiểm được qua API thật. Ví dụ: mọi ca của `tbl-cell-access` kiểm chuỗi văn bản qua `row.cells`, nên vẫn kiểm được.
- **Ví dụ:** `Aplus` · `v2indexerclient_paths` · `TC-UT-0016`. Kỳ vọng "returns the supplied fixture satisfying both restrictions according to the fixture oracle". Không có giá trị hay đường dẫn cụ thể nào, và lệch đối tượng kiểm (URL).
- **Mẫu `ly_do`:** "Kiểm lệch đối tượng: kịch bản kiểm <…>, ca kiểm <…>." hoặc "Kỳ vọng không cụ thể: <trích ngắn>."

## 5. Quy tắc ưu tiên

✔ *Thuỳ Anh quyết:* khi một ca hợp nhiều nhãn, chọn nhãn đứng trước:

1. `khong_kiem_duoc`: không kiểm được thì phần "thêm" cũng không giúp gì.
2. `mau_thuan`: sai so với yêu cầu thì có hại, dù có thêm gì.
3. `ca_loi`: thứ kịch bản gốc thường thiếu nhất.
4. `ca_bien`
5. `lap_examples`: chỉ khi không hợp nhãn nào ở trên.

Ca vừa gộp lại Examples vừa thêm một tổ hợp mới thì gán `ca_bien`, và ghi "có phần lặp" trong `ly_do`.

## 6. Ghi vào `ut_codes.csv`

- Cột: `thi_nghiem,feature,test_id,nhan,ly_do,de_xuat_boi,duyet_boi`.
- `ly_do`: một câu, theo mẫu của nhãn; luôn ghi số dòng intake khi có.
- `de_xuat_boi`: `ai` nếu AI đề xuất và Thuỳ Anh giữ nguyên; `nguoi` nếu Thuỳ Anh tự gán hoặc đổi nhãn.
- `duyet_boi`: Thuỳ Anh ghi tên **sau khi** tự đọc ca. AI không điền cột này.
- Mã hoá lại để đo đồng thuận (Hiền): làm tay chỉ với file này, không dùng AI, không xem `ut_codes.csv`.
