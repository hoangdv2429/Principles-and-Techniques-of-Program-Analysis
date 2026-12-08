# RQ4, phần đặc tả UT · Thuỳ Anh tự viết

Khung để Thuỳ Anh tự viết bằng lời của mình. Mỗi mục ghi **ý cần nói** và **số dùng** (lấy từ tệp nguồn, không cần tính lại). Phần "Bài viết" để trống: Thuỳ Anh viết, không dùng AI.

Mẹo: mỗi mục 3–5 câu, câu ngắn. Viết như đang giải thích cho một bạn cùng lớp chưa đọc repo.

---

## 1. Câu hỏi

**Ý cần nói:** phần này hỏi gì, vì sao bộ phận quan tâm (công cụ BA tạo sinh có viết đặc tả UT; câu hỏi là đặc tả đó thêm được gì so với kịch bản gốc, và có giúp agent viết test tốt hơn không).

**Bài viết:**



## 2. Cách làm

**Ý cần nói:** dữ liệu là gì; 5 nhãn là gì và vì sao xếp theo thứ tự đó; ai đề xuất, ai quyết; kiểm độ tin cậy thế nào.

**Số dùng:** 415 ca (86 pilot, 329 A+ mẫu vừa); 5 nhãn (`codebook.md`); mẫu kiểm lại 51 ca, chọn bằng `sample.py`, seed 20261118.

**Bài viết:**



## 3. Kết quả: đặc tả UT thêm được gì

**Ý cần nói:** phần lớn chỉ lặp; một phần không kiểm được và vì sao; phần thêm mới rất ít. Nêu 1 ví dụ cụ thể mà chị nhớ rõ (ví dụ ca mâu thuẫn `doc-settings` TC-UT-0002).

**Số dùng** (`ut_theo_nhan.md`): 296/415 lặp Examples (71%); 107 không kiểm được, trong đó 102 kiểm lệch đối tượng ở 2 feature `*_paths`; 11 ca biên (5 `cmt-mutations`, 6 `sct-section`); 1 mâu thuẫn; 0 ca lỗi.

**Bài viết:**



## 4. Kết quả: nhãn tin được tới đâu

**Ý cần nói:** hai người tự gán lại; trùng bao nhiêu; mức nào; ca lệch chủ yếu loại gì; chị đã xử lý ra sao (chọn giữ nhãn theo luật 4.5, vì sao); giới hạn về tính độc lập.

**Số dùng** (`agreement.md`, `agreement_thong_nhat.csv`): trùng 42/51, κ = 0,63 (vừa phải); pilot 0,80, A+ mẫu vừa 0,58; 7/9 ca lệch cùng hướng (lặp / không kiểm được); 9/9 ca giữ nhãn của chị, có lý do, chờ người mã hoá lại xác nhận; κ đo trước khi thống nhất.

**Bài viết:**



## 5. Kết quả: có giúp A+ không

**Ý cần nói:** nối nhãn với kết quả chạy thấy gì; vì sao chỉ mô tả.

**Số dùng** (`ut_vs_aplus.md`): 4/58 instance được đưa ca biên, cả 4 A+ bằng A; KillComplete trung bình A và A+ đều 47% trên 45 instance mẫu vừa (mỗi nhánh 2 lượt); quan sát sau khi xem số, không kiểm định.

**Bài viết:**



## 6. Trả lời câu hỏi

**Ý cần nói:** 2–3 câu trả lời thẳng câu hỏi ở mục 1, và công cụ cần làm gì để đặc tả UT có ích.

**Bài viết:**



## 7. Giới hạn

**Ý cần nói:** nhãn do AI đề xuất, một người duyệt; κ vừa phải; luật 4.5 thêm sau khi thấy ca lệch; chỉ 2 dự án và kịch bản Gherkin, khác tài liệu RF của bộ phận; A và A+ chạy khác máy, tài khoản, ngày.

**Bài viết:**


