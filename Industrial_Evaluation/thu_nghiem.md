# Thử nghiệm

Người làm: Đoàn Chính Hào · 19/12/2026 · Tóm từ các phần đã duyệt của nhóm; mọi số chép từ nguồn, không tính số mới. 23/12/2026 sửa theo góp ý lần 3 của thầy: ghi mức tăng của lượt xác nhận là của cả gói (AI soạn). Vì thoả thuận bảo mật, **mọi thử nghiệm dưới đây chạy trên benchmark công khai**, không chạy trên dự án hay module thật của bộ phận.

## 1. Case study DevBench: đặc tả UT từ PRD văn xuôi (Hào; báo cáo mục 6.3)

- **Làm gì:** chạy công cụ BA tạo sinh trên PRD của 2 repo Java trong DevBench (`idcenter`, `java_heap`), dịch 52 ca UT thành JUnit (AI dịch, Hào duyệt từng ca), đo trên bản sạch của DevEval trong Docker JDK 14.0.2. Số chính thức do Lưu đo; bản đối chiếu của Hào khớp 52/52 ca.
- **Kết quả (mô tả):** 52 ca sinh và biên dịch được; 40 ca nối được vào code và chạy; 38 ca đạt. 12/14 ca không đạt dừng ở khâu nối (đặc tả đòi thành phần code không có). 2 ca trượt nằm đúng ở mâu thuẫn của PRD mà công cụ đã hỏi ở bước SRS. 43/52 ca bám đúng PRD. Độ phủ dòng tăng +19,8 điểm (idcenter) và +27,0 điểm (java_heap); chưa chấm mutation.
- **Chạy lại số:** `python3 -I -B work/WS4-hao/bao_cao/so_lieu.py` (ra [`so_lieu.md`](../work/WS4-hao/bao_cao/so_lieu.md)). Đường dẫn dữ liệu: [`phu_luc_nguon.md`](../work/WS4-hao/bao_cao/phu_luc_nguon.md).

## 2. Lượt xác nhận cổng 2 và cổng 4 (Việt; báo cáo mục 6.2)

- **Làm gì:** so hai nhánh trên 38 cặp của Req2Test-Bench: sinh một lần (control) và sinh kèm cổng 2, cổng 4, có sửa theo phản hồi (gates). Giao thức và phép kiểm định viết trước khi chạy.
- **Kết quả:** KC_ngoài tăng từ 15/38 lên 24/38. Mức tăng này là của cả gói cổng 2, cổng 4 và bước sửa, không tách được từng phần, và tốn thêm token: tổng token sinh và sửa quan sát của nhánh có cổng cao hơn khoảng 63%.
- **Nguồn và cách chạy lại:** [`ket_qua.md`](../work/WS6-viet/xac_nhan/ket_qua.md); phụ lục nguồn của Việt: [`phu_luc_nguon.md`](../work/WS6-viet/bao_cao/phu_luc_nguon.md).

## 3. Luật gợi ý cổng 1, UTQ-01 (Hoàng viết luật; Thuỳ Anh gán nhãn và đo; báo cáo mục 6.1.6)

- **Làm gì:** luật gợi ý trong báo cáo chất lượng của công cụ, đánh dấu ca UT không kiểm được điều kịch bản đòi. Mã luật nằm trên một nhánh của repo công cụ, commit `eeb6b36` (15/12/2026), trong một PR gửi bộ phận xem xét.
- **Kết quả trên 415 ca đã gán nhãn:** luật báo 153 ca, bắt được 102/107 ca không kiểm được; 51/153 cảnh báo là báo nhầm. Luật được chọn sau khi xem nhãn.
- **Đo ngoài mẫu (17/12/2026):** 50 ca chọn trước bằng seed cố định, nhãn commit trước khi chạy luật. Mẫu không có ca nào không kiểm được, nên chưa biết luật bắt được bao nhiêu trên feature khác; luật báo 1/50 ca và ca đó là báo nhầm.
- **Đo lại trên 109 ca sinh lại (20/12/2026):** đặc tả UT sinh lại trong lượt xác nhận cho đúng hai feature mà luật đã bắt trên 415 ca; lấy hết 109 ca, nhãn commit trước khi chạy luật. Cả 109 ca đều không kiểm được; luật bắt 108/109. Vì mẫu không có ca nào kiểm được, phép đo này không cho biết tỷ lệ báo nhầm, và không nói gì về feature khác. Nguồn: [`paths_109/ket_qua.md`](../work/WS3-thuyanh/utq01/paths_109/ket_qua.md).
- **Nguồn:** [`ch6.md`](../work/WS3-thuyanh/bao_cao/ch6.md) mục 6.1.6; [`cong1-cong-cu/README.md`](../work/WS1-hoang/cong1-cong-cu/README.md) (tình trạng PR ở repo công cụ).

## 4. Người của bộ phận tự chạy lại CLI (16/12/2026; báo cáo mục 6.2, 6.4)

- **Làm gì:** P1 chạy lại CLI v0.3 của bộ kiểm chứng ở chế độ ngoại tuyến trên 38 instance của lượt xác nhận, theo hướng dẫn Hoàng gửi; chỉ nhập lại kết quả có sẵn, không chạy lại kiểm thử hay chấm lại mutation.
- **Kết quả:** cảnh báo cổng 2 là 2/38 và cổng 4 là 15/38, khớp số tham chiếu; không có ca lệch. P1 chạy bằng Python 3.15.3, khác máy chính; máy chính chạy cùng lệnh và ra 6 tệp trùng từng byte, trừ dòng phiên bản Python. Tệp kết quả không ghi commit checkout hay thời gian chạy của P1.
- **Loại bằng chứng:** kiểm tích hợp ngoại tuyến, *mô tả*; không phải bằng chứng hiệu quả.
- **Nguồn:** [`summary.json`](../work/WS6-viet/gates_offline/replay_p1/summary.json); nhật ký gửi và nhận: [`thu_p1.md`](../work/WS1-hoang/bg10/thu_p1.md), mục "Nhật ký".

## 5. Chưa làm

- Nhóm không chạy bộ kiểm chứng trên dự án hay module thật của bộ phận, với adapter của bộ phận.
- Chưa đo thời gian review và số cảnh báo đúng trên một module thật (báo cáo mục 8.4).
- Cổng 3 chưa được đo.
