# Slide 1 – RQ2: thấy code giúp test chạy; lợi ích KC nhỏ hơn

- E1 (theo giao thức, 2 lượt, cùng 180 instance): Pass 158→173 và 159→171; KC 86→94 và 90→99. Hai phép kiểm KC riêng chưa đạt p < 0,05.
- B-norun (sơ bộ, 45 instance python-docx; một lượt, 13 ca sinh đợt sau; A/B trung bình hai lượt): Pass A/B-norun/B = 84,4/84,4/94,4%; gợi ý vai trò của khả năng chạy thử test, không tách mọi cơ chế.
- E2 (30 cặp chọn lọc, khác môi trường chạy): tất cả pass; diệt lỗi cài 26/30 so với 30/30, p=0,125; không có ca đủ điều kiện xét nhãn chép lỗi.
- Prompt ưu tiên kịch bản (theo giao thức): M1 245→280/320 (+10,9 điểm %, p=0,0007); trượt trên code đúng 20→25/320, M2 0/320 cả hai nhánh (mô tả; AI đề xuất nhãn, Hoàng duyệt).

# Slide 2 – BG-09: xác nhận G2/G4 ngoài mẫu feedback

- Cùng đặc tả UT: control sinh một lần; gates kiểm/sửa G2 và G4. Mẫu 38 cặp, held-out theo instance; KC_ngoài = pass và diệt hết mutant ngoài mẫu feedback.
- KC_ngoài (theo giao thức) 15→24/38: +23,68 điểm %, KTC 95% [+11,11; +36,84], p=0,015625. Duy kiểm độc lập số chính.
- 9 cặp cải thiện, 0 suy giảm; cả hai project tăng (7→12/20 và 8→12/18). Pass 33→38/38; cảnh báo G4 15→2/38 sau bước sửa trên cùng mẫu (mô tả, không phải kiểm định độc lập).
- Recall ngoài mẫu trung bình trên test pass: 82,35% (n=33) → 97,05% (n=38); mô tả, hai tập test pass khác nhau.
- Đánh đổi: token sinh/sửa quan sát 5,54→9,03 triệu (+63% xấp xỉ), thiếu một session gates; BA dùng chung; FDR nghiệp vụ NA.
- Hiệu ứng toàn quy trình, không tách từng cổng; một model, hai project, chưa chứng minh hiệu quả doanh nghiệp.
