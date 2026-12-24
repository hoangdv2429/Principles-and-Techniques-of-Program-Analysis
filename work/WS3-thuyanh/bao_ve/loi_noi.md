# Lời nói · slide bảo vệ phần Thuỳ Anh (BG-19)

Khoảng 2 phút 30 giây cho 4 slide. Mỗi slide một đoạn; phần trong dấu `>` là lời nói (cũng được chép vào ghi chú của slide). Số lấy từ `make_data.py`.

## Slide 1 · Câu 1: đặc tả UT thêm được gì (~40 giây)

> Em là Thuỳ Anh, em trình bày ý a của RQ4: đặc tả UT của công cụ BA tạo sinh có làm test bắt lỗi tốt hơn không. Em trả lời qua hai câu.
> Câu thứ nhất: đặc tả UT thêm được gì so với kịch bản mà agent vốn đã có? Em xếp 415 ca UT của 18 feature theo câu hỏi đó.
> 296 ca, tức 71,3%, chỉ viết lại một dòng Examples đã có. 107 ca, tức 25,8%, không kiểm được; trong đó 102 ca kiểm nội dung trả về, trong khi kịch bản kiểm đường dẫn URL. Chỉ 11 ca, 2,7%, thêm được điều mới, và đều là ca biên; không có ca lỗi nào.
> Nhãn do AI đề xuất, em duyệt; Hiền và anh Hoàng mã hoá lại tay 51 ca, trùng 42 ca, κ = 0,63, mức vừa phải; 9 ca lệch được bàn lại, sau thống nhất không còn ca lệch.

## Slide 2 · Câu 2: A+ so với A (~40 giây)

> Câu thứ hai: đưa đặc tả UT cho agent thì test có bắt lỗi tốt hơn không? Nhánh A chỉ có kịch bản. Nhánh A+ có thêm các ca UT. Mỗi nhánh chạy 2 lượt trên 45 instance.
> Chỉ số là KillComplete: tỷ lệ instance có test bắt hết lỗi cài thử. Trung bình hai lượt, cả hai đều 46,7%. Pass là 81,1% và 78,9%.
> Em không nói hai nhánh bằng nhau: trung bình mỗi cặp lượt, A và A+ khác kết quả KC ở 5,5 instance, còn hai lượt cùng nhánh khác nhau ở 6 instance (A: 2, A+: 10). Khác biệt giữa hai nhánh chưa vượt mức dao động đó, nên em nói: chưa phát hiện khác biệt. Cũng vì chỉ có 45 instance, thuận lợi nhất cũng cần 6 instance lệch cùng chiều, khoảng 13 điểm, thì phép so cặp mới cho p dưới 0,05. Điều này không có nghĩa là đặc tả UT không giúp gì.
> Đây là so sánh mô tả: cách so với mức dao động được chọn sau khi xem số, và A và A+ chạy khác máy, khác ngày.

## Slide 3 · Luật gợi ý UTQ-01 (~40 giây)

> Ở câu 1 có 102 ca kiểm sai đối tượng. Câu hỏi tiếp theo: có tự phát hiện được kiểu ca này không? Nhóm viết luật gợi ý UTQ-01: ca UT nào không có từ nội dung nào chung với bước Then của kịch bản thì bị báo.
> Trên 415 ca đã gán nhãn, luật bắt 102 trên 107 ca không kiểm được; luật báo 153 ca, đúng 102. Vì luật đặt ra sau khi xem nhãn, đây là mức tốt nhất.
> Trên 50 ca mới của 7 feature khác: không có ca kiểm sai nào để bắt, nên chưa đo được; luật báo 1 ca và đó là báo nhầm. Trên 109 ca công cụ sinh lại cho hai feature kiểm URL: luật bắt 108 ca. Cả 109 ca đều không kiểm được, nên lần đo này không cho biết luật báo nhầm bao nhiêu.
> Vậy luật dùng được để gợi ý, nhưng chưa biết có tốt trên feature khác không. Luật đang ở mức gợi ý, trên một nhánh của công cụ.

## Slide 4 · Trả lời và ba việc công cụ cần (~30 giây)

> Trả lời ý a của RQ4: đặc tả UT chủ yếu lặp lại kịch bản, và khi đưa cho agent, chưa phát hiện khác biệt giữa A+ và A vượt mức dao động giữa các lượt.
> Để đặc tả UT có ích, công cụ cần ba việc. Một, viết ca biên và ca lỗi mới, thay vì lặp lại Examples. Hai, kiểm đúng đối tượng mà kịch bản yêu cầu. Ba, kiểm tra ca UT trước khi dùng, ví dụ luật UTQ-01, và bộ kiểm chứng mà Việt trình bày tiếp theo, là ý b của RQ4.
> Kết quả này trong phạm vi hai dự án mã nguồn mở, là đánh giá công cụ của bộ phận trên benchmark công khai.

## Nếu thầy hỏi

- **5 nhãn là gì?** Lặp lại Examples (`lap_examples`), không kiểm được (`khong_kiem_duoc`), ca biên mới (`ca_bien`), ca lỗi mới (`ca_loi`), trái kịch bản (`mau_thuan`). Một ca hợp nhiều nhãn thì chọn theo thứ tự: không kiểm được > trái kịch bản > ca lỗi > ca biên > lặp lại Examples.
- **Ai chấm 415 ca?** AI đề xuất nhãn, em đặt bộ nhãn và các luật ranh giới rồi duyệt: 24 ca đầu duyệt từng ca, 391 ca còn lại duyệt theo nhóm sau khi đọc lý do chung của nhóm (chưa đúng quy tắc duyệt từng ca, đã ghi vào Giới hạn). Em đọc lại từng ca 24 ca quan trọng và 9 ca lệch. Để kiểm độ tin cậy, Hiền và anh Hoàng chấm lại tay 51 ca mà không xem nhãn của em.
- **κ = 0,63 là sao?** Đồng thuận vừa phải, đo trước khi bàn các ca lệch. 9 ca lệch, 7 ca cùng một kiểu (kỳ vọng nói lại ví dụ bằng lời vòng vo). Em thêm luật cho kiểu này sau khi đo, nên chỉ báo κ trước thống nhất; Hiền xét lại và đồng ý cả 9 ca.
- **Luật UTQ-01 báo nhầm nhiều không?** Trên 415 ca, luật báo 153 ca, đúng 102, tức cứ 3 cảnh báo có 1 báo nhầm; đây là mức tốt nhất vì luật đặt ra sau khi xem nhãn. Trên 109 ca sinh lại thì không đo được báo nhầm, vì cả 109 ca đều không kiểm được; đó cũng là hai feature đã dùng để chọn luật. Vì vậy luật chỉ gợi ý, không chặn.
- **Sao không kiểm định thống kê A với A+?** A và A+ chạy khác máy, tài khoản, ngày; 6/45 instance của A+ lượt 2 bị chặn hạn mức rồi sinh lại; cách so với mức dao động cũng chọn sau khi xem số. Nên chỉ mô tả. Với 45 instance, thuận lợi nhất cũng cần 6 instance lệch cùng chiều, khoảng 13 điểm, thì phép so cặp mới cho p dưới 0,05.
- **Có thể là do ít ca biên quá không?** Có thể. Trong 58 instance A+ (45 mẫu vừa và 13 pilot), chỉ 4 instance được đưa ca biên, và A+ bằng A ở cả 4, nên dữ liệu chưa đủ để kết luận về ca biên.
