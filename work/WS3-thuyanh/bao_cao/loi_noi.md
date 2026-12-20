# Lời nói · slide báo cáo WS3 (02/12)

*Bản cũ, dùng cho báo cáo tiến độ ngày 02/12; không dùng khi bảo vệ. Lời nói bảo vệ ở `../bao_ve/loi_noi.md`.*

Khoảng 2 phút. Slide viết bằng lời thường, thuật ngữ chỉ dùng khi bị hỏi (cuối file). Số trên slide lấy từ `make_data.py`.

## Slide 1 · Công cụ viết thêm ca kiểm tra: có gì mới? (~30 giây)

> Kịch bản gốc giống như một đề bài có sẵn vài ví dụ. Công cụ BA tạo sinh đọc đề đó rồi viết thêm 415 ca kiểm tra, gọi là ca UT.
> Với mỗi ca, nhóm hỏi: ca này có thêm được câu hỏi mới nào so với đề không? AI đề xuất nhãn, em duyệt: 24 ca từng ca, còn lại theo nhóm.
> Có 2 kiểu thêm mới thật sự: thêm tình huống đúng mới, và thêm đầu vào sai mới.
> Còn lại là không thêm gì: chép lại ví dụ có sẵn, không chấm được hoặc hỏi lệch đề, hoặc trả lời ngược với đề.

## Slide 2 · 71% ca UT chỉ chép lại (~45 giây)

> Mỗi chấm trên hình là một ca. Màu xám là chép lại ví dụ có sẵn: 296 ca, tức cứ 10 ca thì 7 ca.
> Màu cam là không chấm được: 107 ca, phần lớn (102 ca) là đề kiểm đường dẫn URL mà ca lại kiểm thứ khác.
> Phần thêm mới thật sự chỉ có 11 chấm xanh, và không có chấm đỏ nào, tức không ca nào thêm đầu vào sai.
> Để chắc là em chấm đúng, hai bạn khác tự chấm lại 51 ca mà không xem bài của em, và kết quả giống em 42/51 ca.

## Slide 3 · Thêm ca UT cho AI viết test: không tốt hơn (~45 giây)

> Nhóm so hai cách: chỉ đưa kịch bản cho AI viết test, gọi là A, và đưa thêm các ca UT này, gọi là A+.
> Tỉ lệ bộ test bắt được hết lỗi cài thử của hai cách bằng nhau, đều 47%.
> Chỉ 4 trên 58 trường hợp được đưa ca có tình huống mới, và cả 4 cũng cho kết quả y như A.
> Lý do: ca UT gần như chép lại đề nên AI không nhận thêm gì. Muốn có ích thì ca UT phải thêm tình huống mới, thêm đầu vào sai, và kiểm đúng thứ đề yêu cầu.

## Nếu bị hỏi (lúc này mới dùng thuật ngữ)

- **5 loại là gì?** Theo codebook: `lap_examples` (chép lại), `khong_kiem_duoc` (không chấm được), `mau_thuan` (ngược đề), `ca_bien` (tình huống đúng mới), `ca_loi` (đầu vào sai mới).
- **"Giống em 42/51 ca" là bao nhiêu kappa?** Cohen's kappa 0,63 (pilot 0,80; A+ mẫu vừa 0,58): mức đồng thuận vừa phải, chưa cao. Người mã hoá lại phần A+ mẫu vừa có góp ý codebook trước đó nên không hoàn toàn độc lập. 7/9 ca lệch là ca có kỳ vọng nói lại Examples nhưng viết vòng vo; em thêm luật vào codebook mục 4.5 và giữ nhãn của mình cho cả 9 ca, có ghi lý do. Kappa giữ số đo trước khi thống nhất.
- **"Bắt được hết lỗi cài thử" là gì?** Chỉ số KillComplete: bộ test giết được mọi mutant. Số 47% tính trên 45 instance A+ mẫu vừa, mỗi nhánh 2 lượt.
- **4 trường hợp có đủ để kết luận không?** Không, nên chỉ mô tả, không kiểm định.
- **AI chấm có thiên lệch không?** AI chỉ đề xuất nhãn, em đặt luật và duyệt: 24 ca từng ca, 391 ca theo nhóm; người chấm lại làm tay, không dùng AI.
