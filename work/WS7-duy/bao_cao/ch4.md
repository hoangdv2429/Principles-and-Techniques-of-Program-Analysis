# Chương 4. Thiết kế thực nghiệm chung

Người viết: Lê Hoàng Duy · Ngày: 14/12/2026 · Trạng thái: **nháp, Duy đã duyệt 14/12** (AI soạn từ tài liệu trong repo); 23/12/2026 sửa mục 4.7 theo góp ý lần 3 của thầy: gọi phần bộ phận là ý kiến ban đầu (AI soạn, chờ Duy đọc lại). Đánh số mục và bảng là tạm.

> **Ghi chú khi ghép (xoá khi ghép):** số trong chương này lấy từ script của Duy (`dong_gop_so.py`, `stability.py`, `aplus_vs_noise.py`, `bg09/kiem_chung.py`) hoặc là thông số thiết kế (cỡ mẫu, seed, commit). Số của người khác không chép lại, chỉ trỏ sang file hoặc chương chứa số (quy tắc 10). Mục 4.5 viết theo đúng từng script (sửa 15/12 theo rà soát 14/12, #54).

Chương này mô tả phần thiết kế dùng chung cho RQ1–RQ4: benchmark, mẫu, các nhánh so sánh, agent, chỉ số, phép thống kê và cách đo mức dao động giữa các lượt. Phần riêng của từng thí nghiệm nằm ở chương 5 và 6.

## 4.1. Benchmark và phạm vi

**Req2Test-Bench** (v1.1.0, commit `c0d7138`) là benchmark chính. Mỗi instance là một scenario Gherkin (`<project>/features/<file>.feature:<dòng>`). Agent phải sinh test chạy được cho scenario đó. Benchmark chấm bằng cách chạy test trên code đúng, rồi trên các mutant mà test của lập trình viên diệt được.

Nhóm dùng hai project: **python-docx** (Python, behave) và **algorand-sdk** (Java, Cucumber). Project thứ ba của benchmark (Kapua) bị bỏ vì máy chạy không đủ tài nguyên. Vì vậy mọi kết luận trên Req2Test-Bench chỉ đúng cho hai project này (xem mục 7.4).

**DevBench** (repo DevEval, commit `bb593c1f`) là case study bổ sung, dùng 2 repo Java (`idcenter`, `java_heap`). Đầu vào ở đây là PRD dạng văn xuôi, không phải Gherkin. Phần này trình bày ở chương 6 (mục 6.3) và không gộp vào số của Req2Test-Bench.

## 4.2. Nhánh và thí nghiệm

Mỗi thí nghiệm đổi một **điều kiện** so với nhánh đối chứng. Một điều kiện có thể gồm nhiều yếu tố: ở E1 là thấy code và chạy được test; ở lượt xác nhận là hai cổng, phản hồi và bước sửa.

*Bảng 4.1. Các nhánh so sánh trong các thí nghiệm.*

| Nhánh | Agent nhận gì | Dùng ở |
|---|---|---|
| A | view che code (target-hidden) của benchmark, đề bài chuẩn | E1, hai lượt A+ trên 45 instance (đối chứng) |
| B | như A nhưng thấy code: khôi phục mã nguồn gốc, prompt chỉ đổi câu về việc thấy code | E1 |
| Nhánh thấy code nhưng không được chạy test | thấy code nhưng không chạy được test | thí nghiệm tách hiệu ứng chạy test |
| A+ | như A, thêm đặc tả UT do công cụ BA tạo sinh sinh ra (một fact trong prompt) | thử nghiệm sơ bộ A+ và hai lượt A+ trên 45 instance |
| B-buggy (E2, E2o, E2p) | như B nhưng code có một mutant đã cài; E2p thêm chỉ dẫn "kịch bản là chuẩn" | E2, thí nghiệm chỉ dẫn "kịch bản là chuẩn" |
| control / gates | A+ sinh một lần / A+ qua cổng 2, cổng 4 và tối đa hai phiên sửa | lượt xác nhận |

*Bảng 4.2. Các thí nghiệm, cỡ mẫu và loại bằng chứng.*

| Thí nghiệm | So sánh | Mẫu | Chọn mẫu | Loại bằng chứng của phép chính |
|---|---|---|---|---|
| E1 (hai lượt) | A so với B, 2 lượt | 180 instance (python-docx 123, algorand-sdk 57), 80 file feature | phân tầng theo feature, seed 20261118 | *theo giao thức* |
| Hai lượt A+ trên 45 instance | A+ so với A, 2 lượt | 45 instance (algorand-sdk 21, python-docx 24) | chọn mẫu phân tầng theo feature, seed 20261120 | chọn mẫu *theo giao thức*; phép so *sau khi xem số* |
| Thí nghiệm nhánh không chạy test | nhánh thấy code nhưng không được chạy test so với A, B | 45 instance python-docx, 1 lượt | theo giao thức khoá trước khi chạy | *theo giao thức*, sơ bộ |
| Thí nghiệm chỉ dẫn "kịch bản là chuẩn" | E2p so với E2o | 320 cặp instance–mutant, ba đợt | theo giao thức khoá trước khi chạy | *theo giao thức* |
| Lượt xác nhận | gates so với control | 38 cặp (python-docx 20, algorand-sdk 18), 13 file feature; 40 chọn trước, 2 bị loại đối xứng | hàm băm SHA-256 cố định, chỉ instance chưa dùng | *theo giao thức* (giao thức khoá trước khi chạy) |

E1 là thí nghiệm nền: phần lớn câu trả lời RQ1–RQ3 dựa trên nó. Các thí nghiệm sau đều thêm một điều kiện vào E1. Lượt lặp (lượt 2 của E1 và lượt 2 của A+ trên 45 instance) dùng để đo mức dao động (mục 4.6), không phải để tăng cỡ mẫu.

## 4.3. Agent và cấu hình

- **Agent sinh test:** Codex CLI 0.161.0, model gpt-6.1-sol, mức suy luận high, chạy bằng tài khoản ChatGPT Plus, không dùng API trả tiền. Mọi thí nghiệm dùng cùng model và cấu hình này.
- **Công cụ BA tạo sinh** (chỉ ở A+, lượt xác nhận và DevBench): cùng model, mức suy luận medium. Công cụ chạy qua các bước BRD, SRS, thiết kế cơ bản, thiết kế chi tiết kèm đặc tả kiểm thử. Trong lượt chạy không ai trả lời câu hỏi của công cụ.
- **Hạn mức:** script sinh của E1 tự dừng khi khung 5 giờ của tài khoản dùng từ 90% hoặc khung tuần từ 97%, rồi chờ khung reset; các lượt sau dùng cơ chế chờ tương tự và ghi nhật ký hạn mức. E1 có một lần dùng lượt reset hạn mức (18/11), không đổi model hay cấu hình. Instance bị chặn giữa chừng được sinh lại và ghi nhật ký; ở A+ lượt 2 có 6/45 instance như vậy.
- **Máy và tài khoản:** cả hai lượt E1 chạy trên máy chính. Hai lượt A+ trên 45 instance chạy trên máy và tài khoản khác. Mutation của E1, A+ (cả hai lượt) và lượt xác nhận chấm trên máy chính. Khác biệt máy và tài khoản giữa A và A+ là một mối đe doạ tính hợp lệ (mục 7.4).

## 4.4. Chỉ số

*Bảng 4.3. Định nghĩa các chỉ số chính và phụ theo RQ.*

| Chỉ số | Định nghĩa | RQ |
|---|---|---|
| Pass@1 | test của instance chạy đạt trên code đúng (`passed`), một lần sinh | RQ1, RQ2, RQ4 |
| Khâu hỏng | lượt trượt xếp vào một khâu trên thang: sinh → biên dịch → nối (binding) → thực thi → oracle; nhãn do AI đề xuất, người duyệt | RQ1 |
| KillComplete@1 (KC) | đạt trên code đúng **và** diệt mọi mutant mà test của lập trình viên diệt được (`kill_complete`) | RQ2, RQ3, RQ4 |
| M1 | trên code có mutant đã cài: test đạt trên code đúng và diệt đúng mutant đó | RQ2 |
| Chép lỗi (M2) | assertion khớp hành vi của code lỗi thay vì yêu cầu; nhãn AI đề xuất, người duyệt | RQ2 |
| Báo động giả | test trượt trên code đúng (dùng ở thí nghiệm chỉ dẫn "kịch bản là chuẩn"); ở lượt xác nhận có hai định nghĩa riêng, theo KC benchmark và theo hợp đồng scenario | RQ2, RQ3 |
| P(KC \| pass), AUC | xác suất KC trong các instance đã đạt; AUC của độ phủ và API F1 khi dự báo KC | RQ3 |
| KC_ngoài | (lượt xác nhận) đạt và diệt mọi mutant trong G_i \ S_i, với S_i là 10 mutant cổng 4 đã thấy | RQ3, RQ4 |
| Chi phí | token, số lượt gọi, thời gian sinh và chấm, thời gian chờ hạn mức | RQ4 |

KC chặt hơn Pass nhiều. Nó không đo "test đúng nghiệp vụ"; nó đo test bắt được các lỗi mà bộ test của lập trình viên bắt được. Mutant là lỗi sinh tự động, không phải lỗi thật (mục 7.4).

## 4.5. Thống kê

Mỗi thí nghiệm dùng phép của giao thức và script riêng (đường dẫn script nằm ở phụ lục nguồn dữ liệu). Chung cho mọi thí nghiệm: **đơn vị phân tích là instance**, ghép cặp giữa hai nhánh trên cùng instance; instance cùng file feature có thể tương quan, nên bootstrap và hoán dấu lấy **file feature làm cụm**.

*Bảng 4.4. Phép kiểm định chính, khoảng tin cậy và phần mô tả theo từng thí nghiệm.*

| Thí nghiệm | Phép chính | Khoảng tin cậy | Phần mô tả hoặc phụ |
|---|---|---|---|
| E1 (A so với B, 2 lượt) | McNemar chính xác hai phía **từng lượt, cho cả Pass và KC**: bốn phép, không hiệu chỉnh đa so sánh | KTC 95% bootstrap cụm feature, **phân tầng theo project**, 10.000 lần, seed 20261118 | Phép gộp hai lượt: *sau khi xem số* |
| Thí nghiệm chỉ dẫn "kịch bản là chuẩn" (E2p so với E2o) | Hoán dấu theo cụm feature, hai phía, trên hiệu M1; chính xác nếu tối đa 20 cụm khác 0, nếu không 100.000 lần, seed 20261128 | KTC 95% bootstrap cụm feature, **lấy mẫu trên toàn bộ cụm, không chia project**, 10.000 lần, seed 20261128 | McNemar riêng cho mutant đầu tiên (độ nhạy); trượt trên code đúng và chép lỗi chỉ đếm |
| Lượt xác nhận (gates so với control) | Hoán dấu theo cụm feature, hai phía, trên hiệu KC_ngoài; chính xác nếu tối đa 20 cụm khác 0, nếu không 100.000 lần, seed 20261207 | KTC 95% bootstrap cụm feature **trong từng project**, 10.000 lần, seed 20261207, thứ hạng 250 và 9750 | Pass, recall, cảnh báo cổng, báo động giả, chi phí: *mô tả* |
| A+ so với mức dao động (45 instance) | Không có phép chính định trước. Đếm instance khác nhau giữa các cặp lượt; McNemar chỉ để đọc chiều; hoán vị trong từng instance 100.000 lần, seed 20261124 | – | Toàn bộ *sau khi xem số* |
| RQ3, P(KC \| pass) và AUC | Không kiểm định | – | *mô tả* |

- **Chỉ số chính.** Thí nghiệm chỉ dẫn "kịch bản là chuẩn" và lượt xác nhận mỗi giao thức có một chỉ số chính (M1, KC_ngoài); chỉ số phụ chỉ mô tả, không thêm p. E1 khác: giao thức E1 kiểm cả Pass và KC ở từng lượt, nên có bốn p; nhóm không hiệu chỉnh đa so sánh và viết kết quả KC từng lượt là "chưa đạt p < 0,05".
- **Cách viết kết quả:** p ≥ 0,05 thì viết "chưa phát hiện khác biệt" kèm KTC, không viết "không có tác dụng" hay "tương đương".
- **Loại bằng chứng:** mọi kết quả ghi một trong ba nhãn bằng chứng: *theo giao thức* (giao thức khoá trước khi sinh hoặc chấm), *mô tả* (đếm, mã hoá, không kiểm định), *sau khi xem số* (phép hay cách chia chọn sau khi thấy kết quả, chỉ là gợi ý).

## 4.6. Mức dao động giữa các lượt

Model không tất định: cùng đầu vào, cùng cấu hình, hai lần gọi có thể ra test khác nhau. Nhóm đo mức này bằng lượt lặp, rồi dùng nó làm mốc trước khi đọc chênh lệch giữa hai nhánh.

Trên E1 (180 instance, *mô tả*):

- Pass trùng giữa hai lượt ở 173/180 (96,1%, nhánh A) và 170/180 (94,4%, nhánh B).
- KC trùng ít hơn: 168/180 (93,3%, A) và 161/180 (89,4%, B). algorand-sdk dao động nhiều nhất.
- Chênh lệch A–B theo KC đổi chiều ở 25 instance giữa hai lượt, nhưng không instance nào đảo hẳn từ A hơn sang B hơn. Mọi trường hợp đều là một lượt hoà, lượt kia có bên hơn.

Hệ quả: không đọc chênh lệch giữa hai nhánh ở từng instance từ một lượt. So sánh dựa trên số gộp nhiều instance. Với A+, nhóm so chênh lệch A+–A với chính mức dao động này (chương 6).

## 4.7. Ma trận đo hai tầng

Đo ở hai tầng. **Tầng benchmark** dùng dữ liệu công khai, chạy lại được. **Tầng bộ phận** chỉ có ý kiến ban đầu của một người phát triển công cụ, cũng là người chấm phiếu duy nhất, trên kết quả benchmark công khai. Nhóm không làm thí nghiệm trên dự án của công ty, vì tài liệu và mã thuộc thoả thuận bảo mật (NDA).

*Bảng 4.5. Ma trận đo hai tầng.*

| Chỉ số | Tầng | RQ | Nguồn | Phép phân tích |
|---|---|---|---|---|
| Pass@1, tỷ lệ theo khâu | benchmark | RQ1 | E1 hai lượt, A+, DevBench; bảng phân loại 73 ca trượt | đếm; nhãn AI đề xuất, người duyệt |
| KC@1 | benchmark | RQ2, RQ4 | E1, A+ | McNemar từng lượt; bootstrap cụm (gộp là phụ) |
| M1, chép lỗi, báo động giả | benchmark | RQ2 | thí nghiệm chỉ dẫn "kịch bản là chuẩn", E2 | hoán dấu theo cụm (M1); đếm (M2, báo động giả) |
| P(KC \| pass), AUC | benchmark | RQ3 | E1, A+ | mô tả |
| Mutant sống theo vùng | benchmark | RQ3 | phân tích mutant sống và cổng 4 trên dữ liệu cũ | đếm, mô tả |
| Mức dao động | benchmark | RQ2, RQ4 | hai lượt E1, hai lượt A+ trên 45 instance | đếm, kappa, McNemar; mô tả |
| KC_ngoài, cảnh báo cổng | benchmark, dữ liệu chưa dùng | RQ3, RQ4 | lượt xác nhận (38 cặp chưa dùng) | hoán dấu theo cụm, bootstrap cụm |
| Chi phí | benchmark | RQ4 | nhật ký vận hành các lượt chạy và lượt xác nhận | mô tả |
| Đánh giá áp dụng | bộ phận | RQ4 | ý kiến ban đầu (phiếu P1) | mô tả; 1 người chấm, cũng là người phát triển công cụ; không khái quát |

## 4.8. Tái lập

- Toàn bộ đầu vào, mã kiểm thử sinh ra, nhật ký vận hành, kết quả chấm và mã nguồn phân tích được lưu trong gói tái lập của nhóm; đường dẫn chi tiết từng tệp, commit giao thức và script tái lập nằm ở phụ lục nguồn dữ liệu.
- Mọi số liệu thực nghiệm trong báo cáo có script chạy lại được bằng Python 3 trên dữ liệu đã lưu, không gọi lại mô hình.
- Sinh lại test thì không ra cùng kết quả, vì model không tất định. Đây là lý do nhóm báo mức dao động (mục 4.6).

## Phần dùng AI

Claude Code (Opus 5.5) soạn nháp chương này trên máy Duy từ tài liệu thí nghiệm của nhóm; trợ lý AI hỗ trợ thay mã nội bộ và tách đường dẫn tệp/script sang `phu_luc_nguon_ws7.md` ngày 17/12. Duy duyệt từng câu và chịu trách nhiệm bản cuối.
