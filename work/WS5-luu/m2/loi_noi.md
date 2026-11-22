# Lời nói M2 · Dữ liệu nền DevBench (WS5, Ngô Văn Tấn Lưu)

Báo cáo M2 ngày 25/11/2026. Hai slide, khoảng 2 phút 30. Phần này nằm ngay trước phần case study DevBench của Hào.

Mỗi slide có phần lời nói để đọc thành tiếng và một câu chuyển ý. Không cần thuộc từng chữ, chỉ cần giữ ý chính và các con số. Các con số lấy từ `work/WS5-luu/build_baseline.csv`.

### Slide 1 · Dữ liệu nền DevBench · 1 phút 15

Em là Lưu, em phụ trách dữ liệu nền cho case study DevBench. Trước khi thêm test sinh từ đặc tả, nhóm cần biết hai điều: các repo có build được không, và test gốc của lập trình viên đang phủ code tới đâu.

Em lấy 5 repo Java của DevEval, đúng commit nhóm đã chốt. Môi trường là Docker với JDK 14, giống Docker của DevEval, kèm Redis cho repo redis-cache. Độ phủ đo bằng JaCoCo qua một Gradle init script, nên không phải sửa file build nào của repo.

Kết quả: cả 5 repo đều build được, 41 trên 41 unit test gốc đạt. Độ phủ dòng từ 45 đến 73 phần trăm: thấp nhất là java_heap, cao nhất là redis-cache. Em chạy lại toàn bộ hai lượt, số test và độ phủ khớp nhau, chỉ thời gian lệch một đến hai giây.

*Chuyển ý:* Bảng này là mốc cho phần đo tiếp theo.

### Slide 2 · Mốc để so khi thêm test từ đặc tả UT · 1 phút 15

Biểu đồ đặt độ phủ dòng và độ phủ nhánh cạnh nhau. Ở 4 trên 5 repo, độ phủ nhánh thấp hơn độ phủ dòng. Nghĩa là test gốc chạy qua nhiều dòng nhưng chưa đi hết các nhánh điều kiện. Đúng như mục 9.3 và 9.4 của Chương 9: độ phủ chỉ cho biết code được chạy qua, chưa cho biết lỗi có bị phát hiện hay không.

Bảng này dùng vào hai việc. Thứ nhất, bạn Hào dùng nó để chọn repo cho case study. Thứ hai, đây là mốc cho RQ1 trên DevBench: khi đặc tả UT của công cụ BA tạo sinh được chuyển thành JUnit, nhóm chạy lại đúng script này để xem test biên dịch được, chạy được, đạt bao nhiêu, và độ phủ tăng thêm bao nhiêu so với mốc.

Có hai lưu ý. java_heap tải Gradle từ một mirror hay bị timeout, nên script đổi sang trang chính thức, cùng phiên bản. Còn Actor_relationship_game gọi API TMDB thật, nên kết quả phụ thuộc mạng lúc chạy.

*Chuyển ý:* Em xin chuyển lời cho bạn Hào trình bày case study DevBench.

## Câu hỏi có thể gặp

| Câu hỏi | Trả lời gợi ý |
| --- | --- |
| Sao dùng JDK 14? | Docker của DevEval dùng JDK 14. Các repo dùng JaCoCo 0.8.7, chỉ chạy được tới JDK 16. Máy nhóm có JDK mới hơn nên em chạy JDK 14 trong Docker. |
| Có chạy acceptance test không? | Chưa. Bảng chỉ tính unit test, vì phần so sánh của nhóm là unit test sinh từ đặc tả UT. |
| Thời gian có ý nghĩa gì? | Chỉ để tham khảo: đó là thời gian chạy test và tạo báo cáo, tính cả khởi động Gradle. |
| Sao không dùng mutation testing ở đây? | Kế hoạch có PIT nếu chạy được. Bảng này mới là mốc độ phủ, phần bắt lỗi đo ở bước sau. |
| Làm lại thế nào? | Chạy `work/WS5-luu/build.sh`, cách chạy ghi trong README của WS5. |
