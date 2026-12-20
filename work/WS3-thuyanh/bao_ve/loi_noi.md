# Lời nói · slide bảo vệ phần Thuỳ Anh (BG-19)

Khoảng 1 phút 30 giây cho 3 slide. Mỗi slide một đoạn; phần trong dấu `>` là lời nói (cũng được chép vào ghi chú của slide). Số lấy từ `make_data.py`.

## Slide 1 · 71,3% ca UT chỉ chép lại ví dụ có sẵn (~35 giây)

> Công cụ BA tạo sinh của bộ phận đọc kịch bản rồi viết thêm 415 ca kiểm thử đơn vị. Với mỗi ca, nhóm hỏi: ca này thêm được gì so với kịch bản? AI đề xuất nhãn, em duyệt: 24 ca từng ca, còn lại theo nhóm.
> Mỗi ô trên hình là một ca. Màu xám là chép lại ví dụ có sẵn: 296 ca, tức 7 trên 10 ca. Màu cam là không kiểm được: 107 ca, phần lớn vì kịch bản kiểm đường dẫn URL mà ca UT lại kiểm nội dung trả về.
> Phần thêm mới thật sự chỉ có 11 ca biên, không có ca lỗi mới nào. Hiền và anh Hoàng chấm lại tay 51 ca, trùng 42 ca, mức đồng thuận vừa phải; 9 ca lệch đã được thống nhất với Hiền.

## Slide 2 · Chưa phát hiện A+ khác A vượt mức dao động (~35 giây)

> Nhóm cho AI viết test theo hai cách: A chỉ có kịch bản, A+ có thêm các ca UT này. Mỗi cách chạy hai lượt.
> Tính trung bình hai lượt, tỉ lệ test bắt hết lỗi cài thử của A và A+ bằng nhau, đều 46,7%; tỉ lệ test chạy đạt cũng gần nhau, 81,1% và 78,9%. Khi chỉ chạy lại cùng một cách, đã có 2 đến 10 instance đổi kết quả, nên chênh lệch giữa A và A+ nằm trong mức dao động này: chưa phát hiện khác biệt vượt mức dao động.
> Đây là so sánh mô tả, vì hai cách chạy khác máy, khác ngày. Còn khi test trượt, cả 14 lượt trượt đã phân loại của A+ (6 lượt chạy thử, 8 lượt của lượt 1) đều hỏng ở khâu nối test vào framework, giống A; 11 lượt trượt của lượt 2 chưa phân loại. Đặc tả UT nói cần kiểm gì, chứ không nói cách gọi framework.

## Slide 3 · Để đặc tả UT có ích, công cụ cần làm thêm ba việc (~20 giây)

> Từ kết quả này, em đề xuất công cụ cần: một, viết ca biên và ca lỗi mới thay vì chép lại ví dụ; hai, kiểm đúng đối tượng mà kịch bản kiểm; ba, cho các ca UT qua bộ kiểm chứng trước khi dùng, là phần Việt trình bày tiếp theo.
> Kết quả này trong phạm vi hai dự án mã nguồn mở, là đánh giá công cụ của bộ phận trên benchmark công khai.

## Nếu thầy hỏi

- **5 nhãn là gì?** Chép lại ví dụ (`lap_examples`), không kiểm được (`khong_kiem_duoc`), ca biên mới (`ca_bien`), ca lỗi mới (`ca_loi`), trái kịch bản (`mau_thuan`). Một ca hợp nhiều nhãn thì chọn theo thứ tự: không kiểm được > trái kịch bản > ca lỗi > ca biên > chép lại.
- **Ai chấm 415 ca?** AI đề xuất nhãn, em đặt bộ nhãn và các luật ranh giới rồi duyệt: 24 ca đầu duyệt từng ca, 391 ca còn lại duyệt theo nhóm sau khi đọc lý do chung của nhóm (chưa đúng quy tắc duyệt từng ca, đã ghi vào Giới hạn). Em đọc lại từng ca 24 ca quan trọng và 9 ca lệch. Để kiểm độ tin cậy, Hiền và anh Hoàng chấm lại tay 51 ca mà không xem nhãn của em.
- **κ = 0,63 là sao?** Đồng thuận vừa phải, đo trước khi bàn các ca lệch. 9 ca lệch, 7 ca cùng một kiểu (kỳ vọng nói lại ví dụ bằng lời vòng vo). Em thêm luật cho kiểu này sau khi đo, nên chỉ báo κ trước thống nhất; Hiền xét lại và đồng ý cả 9 ca.
- **"Bắt hết lỗi cài thử" là gì?** KillComplete: bộ test diệt được mọi mutant của instance đó.
- **Sao không kiểm định thống kê A với A+?** A và A+ chạy khác máy, tài khoản, ngày; 6/45 instance của A+ lượt 2 bị chặn hạn mức rồi sinh lại. Nên chỉ mô tả và đặt cạnh mức dao động giữa hai lượt.
- **Có thể là do ít ca biên quá không?** Có thể. Chỉ 4 instance được đưa ca biên, A+ bằng A ở cả 4, nên dữ liệu chưa đủ để kết luận về ca biên.
