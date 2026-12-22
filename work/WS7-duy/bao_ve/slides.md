# Slide 1 – Bốn câu hỏi trên một thang, bốn đóng góp

Thang kết quả của một test do agent sinh: đặc tả → sinh → biên dịch → nối → thực thi → assertion → **đạt (Pass)** → **bắt được lỗi (KC)**

| RQ | Hỏi gì trên thang | Đóng góp | Loại bằng chứng của số chính |
|---|---|---|---|
| RQ1 | test hỏng ở khâu nào | **C2** nhãn benchmark che khâu thất bại thật: 73/73 lượt trượt mang nhãn `assertion_failure`, 72/73 thật ra hỏng ở khâu gọi API/framework | *mô tả* |
| RQ2 | thấy code, chỉ dẫn "kịch bản là chuẩn" đổi gì | **C1** thấy code và chạy được test làm Pass tăng; chưa tách được hai yếu tố: Pass 158→173 và 159→171 /180 (p < 0,001); KC từng lượt chưa đạt p < 0,05 · **C3** bắt lỗi cài 245→280 /320 (+10,9 điểm), đi kèm trượt trên code đúng 20→25 /320 | *theo giao thức* |
| RQ3 | Pass có đủ để tin test bắt lỗi | Pass ≠ KC (slide 3) | *mô tả* |
| RQ4 | đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng | **C4** A+ so với A: chưa phát hiện khác biệt vượt mức dao động · quy trình G2/G4 kèm sửa: KC_ngoài 15→24 /38 (phần của Việt) | A+: *sau khi xem số*; BG-09: *theo giao thức* |

Nguồn: `work/WS7-duy/bao_cao/ch3_1_3_3.md`; số do `dong_gop_so.py --check` và `bg09/kiem_chung.py` sinh.

# Slide 2 – Thiết kế: mỗi thí nghiệm đổi một điều kiện, mỗi số có nhãn bằng chứng

| Thí nghiệm | So sánh | Mẫu | Phép chính |
|---|---|---|---|
| E1, E1r2 | A (che code) / B (thấy code), 2 lượt | 180 instance, 80 file feature | McNemar chính xác từng lượt, Pass và KC |
| y1-mo-rong | E2o / E2p ("kịch bản là chuẩn") trên code có lỗi cài | 320 cặp | hoán dấu theo cụm feature trên M1 |
| Aplus2, Aplus2r2 | A+ (thêm đặc tả UT) / A, 2 lượt | 45 instance | không định trước: so với mức dao động |
| BG-09 | gates / control, cùng A+ | 38 cặp chưa dùng | hoán dấu theo cụm trên KC_ngoài |

- Agent: Codex CLI, model gpt-6.1-sol; benchmark Req2Test-Bench (python-docx, algorand-sdk); DevBench là case study riêng (chương 6).
- Chỉ số hai tầng: Pass, **KillComplete** (đạt và diệt mọi mutant mà test của lập trình viên diệt được); tầng bộ phận: một người đánh giá (BG-10).
- Cụm = file feature. Ba nhãn: *theo giao thức* · *mô tả* · *sau khi xem số* (`EXPERIMENTS.md`).
- Mức dao động: hai lượt E1 cùng nhánh, KC trùng 168/180 (A) và 161/180 (B) → không đọc chênh lệch từng instance từ một lượt.

Nguồn: `ch4.md` (4.2, 4.5, 4.6); `stability.py --check`.

# Slide 3 – RQ3: Pass chưa đủ; và các giới hạn

**Trong các test đã đạt (E1), chỉ khoảng một nửa đạt KC**

| | lượt 1 | lượt 2 |
|---|---|---|
| A: P(KC \| pass) | 86/158 (54,4%) | 90/159 (56,6%) |
| B: P(KC \| pass) | 94/173 (54,3%) | 99/171 (57,9%) |

- Độ phủ so với test tham chiếu dự báo KC khá tốt (AUC 0,87–0,91 ở E1) nhưng cần test tham chiếu → không làm cổng được.
- Mutant sống chủ yếu vì test **không chạy tới** code: python-docx 3394/3636 (93,3%), algorand-sdk 887 (68%) (*sau khi xem số*) → cổng 4: chấm mutation trên mẫu nhỏ.

**Giới hạn (chương 7)**
- Một model; hai project; đầu vào Gherkin, không phải tài liệu thật (NDA).
- A và A+ khác máy, tài khoản, ngày chạy; 6/45 instance A+ lượt 2 bị chặn hạn mức rồi sinh lại.
- Mutant không phải lỗi thật; KC phụ thuộc test của lập trình viên.
- BG-09: hiệu của cả quy trình, không tách từng cổng; chỉ 7/13 cụm có chênh lệch.

Nguồn: `bao_cao/rq3_so.py` (`rq3_so.md`), `ch5_3.md`, `ch7.md`.
