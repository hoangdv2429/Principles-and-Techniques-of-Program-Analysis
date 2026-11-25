# Dàn ý slide M2 (báo cáo tiến độ lần 2)

Người làm: Đỗ Việt Hoàng (WS1) · Ngày: 25/11/2026 · Trạng thái: AI soạn theo trao đổi với Hoàng, Hoàng đã duyệt mạch.
Deck dựng theo dàn ý này: `bao-cao-tien-do-2-1TT-25-11-v4.pptx` (ngoài repo; v3, v4 sửa theo hai vòng góp ý giả lập giáo sư). Số trên slide lấy từ các file nguồn ghi ở cuối mỗi mục.

## Thông điệp xuyên suốt

Đi tiếp từ lần 1: đọc từng ca thì thấy test của agent chủ yếu hỏng ở chỗ **nối vào code**, không ở oracle;
khi đã chạy đạt, test vẫn bỏ sót lỗi vì **không chạy tới** phần lớn code; đặc tả UT hiện tại chưa nhắm vào hai chỗ này.
Từ đó đóng góp "bằng chứng cho bộ phận" của lần 1 thành **bộ kiểm chứng 4 cổng**.

## Quy ước

- Giữ khung 5 phần của lần 1: Bài toán / Câu hỏi và cách giải quyết / Cơ sở lý thuyết / Tiến độ và kết quả / Đóng góp, sản phẩm và kế hoạch.
- Hình **thang kết quả** của lần 1 nối dài: đặc tả → sinh → biên dịch → nối (binding) → thực thi → assertion → đạt (Pass) → bắt được lỗi (KC).
  "Khâu" trong RQ1 là khâu của thang này, không phải khâu của quy trình tài liệu RF → … → DD.
- Slide kết quả (11–17): dải câu hỏi + thang nhỏ tô đoạn đang nói; tiêu đề là câu trả lời; nhãn "Lần 1: …" khi kết luận đổi.
- Phân tích làm sau khi xem số ghi là **"quan sát chi tiết (làm sau khi xem số, ngoài giao thức)"**, không thay kết quả chính.
- Chỉ gọi "công ty", "bộ phận", "công cụ BA tạo sinh".

## Phần 1 · Bài toán (khoảng 2 phút)

1. Bìa (Hoàng).
2. Nội dung: 5 phần như lần 1 (Hoàng).
3. Bài toán tại bộ phận: giữ slide 3 của lần 1 (Hoàng).
4. Từ lần 1 đến lần 2: lần 1 kết luận gì / thầy góp ý gì / lần 2 làm gì (Hoàng).

## Phần 2 · Câu hỏi và cách giải quyết (khoảng 2,5 phút)

5. Bốn câu hỏi trên thang kết quả: câu chữ và mục Chương 9 giữ như lần 1; RQ1 đoạn sinh → đạt, RQ3 đoạn đạt → bắt lỗi,
   RQ2 và E1+ là đổi một biến; trạng thái từng câu; RQ4 đã cắt (Hoàng).
6. Thiết kế: vẫn chỉ đổi một biến, thêm E2 và lượt lặp; ghi rõ "đặc tả" agent nhận ở từng nhánh (Req2Test: kịch bản Gherkin;
   đặc tả UT thật chỉ ở A+ và DevBench) (Việt).
7. Cách đo thêm ở lần 2, và cách giữ khách quan (gộp 2 slide cũ); 7 suy đoán kiểm lại: 5 khớp, 1 khớp một phần, 1 chưa đủ bằng chứng (Việt).

## Phần 3 · Cơ sở lý thuyết (khoảng 1 phút)

8. Nghiên cứu gần nhất dừng ở Pass hoặc độ giống; Chương 9 nối với phát hiện: §9.2, §9.8, §9.3–9.5 (Hiền).

## Phần 4 · Tiến độ và kết quả (khoảng 9,5 phút)

9. Đã chạy gì, ai chạy (Duy).
10. Kết quả theo câu hỏi, lần 1 → lần 2 (Hoàng).
11. RQ1 · tới đâu: nhánh A chạy đạt 88,1%, KC 48,9%; hỏng ở khâu nối, không ở oracle (58/59). Định nghĩa "lỗi nối";
    50/58 là một bẫy của behave, luật tĩnh 65/66; phân loại sơ bộ, Hiền chính thức 30/11 (Hoàng).
12. RQ3 · Pass không báo trước KC; mutant sống chủ yếu ở code test không chạy tới: thiếu dữ liệu đầu vào hơn là thiếu assertion;
    coverage J cần test tham chiếu (Hoàng).
13. RQ2 · thấy code: đoạn nối tốt lên; trên cặp cùng đạt KC A = B (86/86, 90/91), KC tăng đến hết từ instance chỉ B đạt;
    log: B 218/218 phiên chạy được test thì đạt, "gắn với" (Duy).
14. RQ2 · code có lỗi: 0/30 chép lỗi; 4 test bị chỉnh (quan sát chi tiết); đề bài yêu cầu đạt trên code agent thấy (Hiền).
15. E1+ · chưa khác A vượt mức dao động; ngoại lệ v2algodclient_paths; A+ dao động hơn chủ yếu do chặn hạn mức (Duy).
16. Vì sao · trả lời bộ phận: đặc tả UT hiện tại chưa giúp vì không chạm hai đoạn yếu (Thuỳ Anh; truy vết do Hoàng).
17. RQ1 trên tài liệu kiểu PRD · đang làm ở DevBench (Lưu, Hào).
18. Kết luận đúng tới đâu: giới hạn đo lường, nội tại, ngoại tại, thống kê; điều chắc nhất và điều cần thêm bằng chứng (Hoàng).

## Phần 5 · Đóng góp, sản phẩm và kế hoạch (khoảng 3,5 phút)

19. Đóng góp: từ dự kiến (slide 21 lần 1) đến hiện tại; đóng góp 2 thành sản phẩm (Hoàng).
20. Bộ kiểm chứng đặc tả UT: 4 cổng trên thang kết quả, mỗi cổng ghi kỹ thuật (truy vết, phân tích tĩnh, so khác biệt, phân tích động),
    bằng chứng trên dữ liệu đã có và cách đánh giá sản phẩm tới 10/12 (Hoàng).
    - Cổng 1 · đặc tả: checklist + truy vết đặc tả UT với yêu cầu gốc (giữ đại lượng bước Then kiểm, chi tiết giao diện, dữ liệu mẫu,
      trường cần kiểm; ca biên, ca lỗi đánh dấu "cần xác nhận"). Đề xuất.
    - Cổng 2 · nối: chạy thử test trong sandbox, kiểm tĩnh bẫy đã biết. Làm tới 10/12.
    - Cổng 3 · assertion, khi code có thể sai: hướng dẫn prompt không ép "phải đạt trên code hiện có"; cờ test bị chỉnh. Quan sát chi tiết, cần đo.
    - Cổng 4 · đạt → bắt lỗi: chấm mutation chọn lọc, báo mutant sống theo vùng code. Phần chấm đã có.
    - Đánh số cổng theo thứ tự trên thang, từ trái sang phải.
    - Đo hiệu quả: mỗi lần đổi prompt hay checklist, đo lại A so với A+ (ưu tiên DevBench).
21. Bộ phận dùng thế nào, tốn bao nhiêu (Duy).
22. Bàn giao và phân công làm từng cổng: cổng 1 Thuỳ Anh, Hào; cổng 2 Hoàng, Việt; cổng 3 Hiền; cổng 4 Duy, Lưu; đo hiệu quả Việt (đề xuất, nhóm chốt) (Hoàng).
23. Kế hoạch và 3 điểm xin ý kiến (Hoàng):
    1. Chạy E2 với prompt "kịch bản là oracle, code có thể sai", đo cả bắt lỗi (E2) lẫn báo động giả (E2ctrl), khai báo trước?
    2. Thêm nhánh không cho xem code nhưng cho chạy thử, để tách hai yếu tố ở RQ2?
    3. Đo cải tiến đặc tả trên DevBench hay Req2Test?
    Hướng mở: oracle từ hai tầng (kịch bản tầng RF, đặc tả tầng DD) để chỉ ra tầng tài liệu sai.
24. Cảm ơn.

Phụ lục: đối chiếu M2 (ẩn), 59 lượt trượt, `*_paths`, 4 diff E2, kiểm 7 suy đoán, E1 theo project, dao động, chi phí,
E2 với n = 30, bộ mã 5 nhãn, tài liệu tham khảo, thuật ngữ.

## Phải xong trước khi trình bày

- Slide 13: số đếm log phiên đã có script (`phan-tich-ca/chay_thu.py`, `chay_thu.md`): B 218/218, 16/16; A python-docx 0/246, algorand-sdk 5/114. Nói "gắn với", không nói "do".
- Slide 7, 11: phân loại nguyên nhân lượt trượt là sơ bộ; Hiền phân loại chính thức tới 30/11 (Việc 4), Thuỳ Anh rà soát.
- Slide 14: Hiền đồng ý đưa phần quan sát chi tiết vào phần của mình; log 4 phiên E2 ở máy thứ hai chưa xem.
- Slide 11: "đổi tên biến thì 47/50 đạt" chỉ để trong ghi chú cho tới khi có người chạy lại.
- Slide 16: số có thể đổi khi Thuỳ Anh duyệt xong 29 ca ranh giới.
- Slide 13, 15: Duy nhận trình bày (đổi so với `nguon_so.md`).

## Nguồn số

- E1: `results/E1rep/RESULTS.md`, `results/E1/RESULTS.md`, `results/E1r2/RESULTS.md`.
- Phân tích ca: `work/WS1-hoang/phan-tich-ca/ket_qua.md`, `kiem_suy_doan.md`; log phiên: `chay_thu.md`.
- E2: `work/WS2-hien/e2_results.md`. E1+ và dao động: `work/WS7-duy/aplus_vs_noise.md`, `stability.md`. Chi phí: `work/WS7-duy/ops.md`.
- Đặc tả UT: `work/WS3-thuyanh/ut_codes.csv`. DevBench: `work/WS5-luu/build_baseline.csv`, `work/WS4-hao/`, `results/DevBench/RUNINFO.md`.
