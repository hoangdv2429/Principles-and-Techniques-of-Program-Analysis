# Chương 4. Thiết kế thực nghiệm chung

Người viết: Lê Hoàng Duy · Ngày: 14/12/2026 · Trạng thái: **nháp, Duy đã duyệt 14/12** (AI soạn từ tài liệu trong repo). Đánh số mục và bảng là tạm.

> **Ghi chú khi ghép (xoá khi ghép):** số trong chương này lấy từ script của Duy (`dong_gop_so.py`, `stability.py`, `aplus_vs_noise.py`, `bg09/kiem_chung.py`) hoặc là thông số thiết kế (cỡ mẫu, seed, commit). Số của người khác không chép lại, chỉ trỏ sang file hoặc chương chứa số (quy tắc 10). Mục 4.5 viết theo đúng từng script (sửa 15/12 theo rà soát 14/12, #54).

Chương này mô tả phần thiết kế dùng chung cho RQ1–RQ4: benchmark, mẫu, các nhánh so sánh, agent, chỉ số, phép thống kê và cách đo mức dao động giữa các lượt. Phần riêng của từng thí nghiệm nằm ở chương 5 và 6.

## 4.1. Benchmark và phạm vi

**Req2Test-Bench** (v1.1.0, commit `c0d7138`) là benchmark chính. Mỗi instance là một scenario Gherkin (`<project>/features/<file>.feature:<dòng>`). Agent phải sinh test chạy được cho scenario đó. Benchmark chấm bằng cách chạy test trên code đúng, rồi trên các mutant mà test của lập trình viên diệt được.

Nhóm dùng hai project: **python-docx** (Python, behave) và **algorand-sdk** (Java, Cucumber). Project thứ ba của benchmark (Kapua) bị bỏ vì máy chạy không đủ tài nguyên (`PLAN.md` mục 4). Vì vậy mọi kết luận trên Req2Test-Bench chỉ đúng cho hai project này (xem 7.4).

**DevBench** (repo DevEval, commit `bb593c1f`) là case study bổ sung, dùng 2 repo Java (`idcenter`, `java_heap`). Đầu vào ở đây là PRD dạng văn xuôi, không phải Gherkin. Phần này trình bày ở chương 6 (mục 6.3) và không gộp vào số của Req2Test-Bench (`DECISIONS.md`, 14/12).

## 4.2. Nhánh và thí nghiệm

Mỗi thí nghiệm chỉ đổi một biến so với nhánh đối chứng. Biến được thao tác là thứ agent được thấy hoặc được dặn.

*Bảng 4.1. Các nhánh so sánh trong các thí nghiệm.*

| Nhánh | Agent nhận gì | Dùng ở |
|---|---|---|
| A | view che code (target-hidden) của benchmark, đề bài chuẩn | E1, Aplus2 (đối chứng) |
| B | như A nhưng thấy code: khôi phục file từ `base.tar.zst`, prompt chỉ đổi câu về việc thấy code | E1 |
| B-norun | thấy code nhưng không chạy được test | y-kien-1-2 |
| A+ | như A, thêm đặc tả UT do công cụ BA tạo sinh sinh ra (một fact trong prompt) | Aplus, Aplus2, Aplus2r2 |
| B-buggy (E2, E2o, E2p) | như B nhưng code có một mutant đã cài; E2p thêm chỉ dẫn "kịch bản là chuẩn" | E2, y1-mo-rong |
| control / gates | A+ sinh một lần / A+ qua cổng 2, cổng 4 và tối đa hai phiên sửa | BG-09 |

*Bảng 4.2. Các thí nghiệm, cỡ mẫu và loại bằng chứng (chi tiết ở `EXPERIMENTS.md`).*

| Thí nghiệm | So sánh | Mẫu | Chọn mẫu | Loại bằng chứng của phép chính |
|---|---|---|---|---|
| E1, E1r2 | A so với B, 2 lượt | 180 instance (python-docx 123, algorand-sdk 57), 80 file feature | phân tầng theo feature, seed 20261118 | *theo giao thức* |
| Aplus2, Aplus2r2 | A+ so với A, 2 lượt | 45 instance (algorand-sdk 21, python-docx 24) | `select_batch.py`, seed 20261120 | chọn mẫu *theo giao thức*; phép so *sau khi xem số* |
| y-kien-1-2 | B-norun so với A, B | 45 instance python-docx, 1 lượt | theo giao thức `91d5a36` | *theo giao thức*, sơ bộ |
| y1-mo-rong | E2p so với E2o | 320 cặp instance–mutant, ba đợt | theo giao thức `86d2e2d` | *theo giao thức* |
| BG-09 | gates so với control | 38 cặp (python-docx 20, algorand-sdk 18), 13 file feature; 40 chọn trước, 2 bị loại đối xứng | SHA256 cố định, chỉ instance chưa dùng | *theo giao thức* (`giao_thuc.md`, gộp `2e0602f`) |

E1 là thí nghiệm nền: phần lớn câu trả lời RQ1–RQ3 dựa trên nó. Các thí nghiệm sau đều thêm một biến vào E1. Lượt lặp (E1r2, Aplus2r2) dùng để đo mức dao động (4.6), không phải để tăng cỡ mẫu.

## 4.3. Agent và cấu hình

- **Agent sinh test:** Codex CLI 0.161.0, model gpt-6.1-sol, mức suy luận high, chạy bằng tài khoản ChatGPT Plus, không dùng API trả tiền (`results/E1/README.md`, `results/Aplus2/README.md`). Mọi thí nghiệm dùng cùng model và cấu hình này.
- **Công cụ BA tạo sinh** (chỉ ở A+, BG-09 và DevBench): cùng model, mức suy luận medium. Công cụ chạy qua các bước BRD, SRS, thiết kế cơ bản, thiết kế chi tiết kèm đặc tả kiểm thử. Trong lượt chạy không ai trả lời câu hỏi của công cụ.
- **Hạn mức:** script sinh của E1 tự dừng khi khung 5 giờ của tài khoản dùng từ 90% hoặc khung tuần từ 97%, rồi chờ khung reset (`results/E1/README.md`; các lượt sau dùng cơ chế chờ tương tự, ghi trong `quota_events.tsv`). E1 có một lần dùng lượt reset hạn mức (18/11, `DECISIONS.md`), không đổi model hay cấu hình. Instance bị chặn giữa chừng được sinh lại và ghi vào `quota_events.tsv`; ở A+ lượt 2 có 6/45 instance như vậy (BG-18).
- **Máy và tài khoản:** E1 và E1r2 chạy trên máy chính. Aplus2 và Aplus2r2 chạy trên máy và tài khoản khác. Mutation của E1, A+ (cả hai lượt) và BG-09 chấm trên máy chính. Khác biệt máy và tài khoản giữa A và A+ là một threat (7.4).

## 4.4. Chỉ số

*Bảng 4.3. Định nghĩa các chỉ số chính và phụ theo RQ.*

| Chỉ số | Định nghĩa | RQ |
|---|---|---|
| Pass@1 | test của instance chạy đạt trên code đúng (`passed`), một lần sinh | RQ1, RQ2, RQ4 |
| Khâu hỏng | lượt trượt xếp vào một khâu trên thang: sinh → biên dịch → nối (binding) → thực thi → oracle; nhãn do AI đề xuất, người duyệt | RQ1 |
| KillComplete@1 (KC) | đạt trên code đúng **và** diệt mọi mutant mà test của lập trình viên diệt được (`kill_complete`) | RQ2, RQ3, RQ4 |
| M1 | trên code có mutant đã cài: test đạt trên code đúng và diệt đúng mutant đó | RQ2 |
| Chép lỗi (M2) | assertion khớp hành vi của code lỗi thay vì yêu cầu; nhãn AI đề xuất, người duyệt | RQ2 |
| Báo động giả | test trượt trên code đúng (dùng ở y1-mo-rong); ở BG-09 có hai định nghĩa riêng, theo KC benchmark và theo hợp đồng scenario | RQ2, RQ3 |
| P(KC \| pass), AUC | xác suất KC trong các instance đã đạt; AUC của độ phủ và API F1 khi dự báo KC | RQ3 |
| KC_ngoài | (BG-09) đạt và diệt mọi mutant trong G_i \ S_i, với S_i là 10 mutant cổng 4 đã thấy | RQ3, RQ4 |
| Chi phí | token, số lượt gọi, thời gian sinh và chấm, thời gian chờ hạn mức | RQ4 |

KC chặt hơn Pass nhiều. Nó không đo "test đúng nghiệp vụ"; nó đo test bắt được các lỗi mà bộ test của lập trình viên bắt được. Mutant là lỗi sinh tự động, không phải lỗi thật (7.4).

## 4.5. Thống kê

Mỗi thí nghiệm dùng phép của giao thức và script riêng, ghi dưới đây đúng như script. Chung cho mọi thí nghiệm: **đơn vị phân tích là instance**, ghép cặp giữa hai nhánh trên cùng instance; instance cùng file feature có thể tương quan, nên bootstrap và hoán dấu lấy **file feature làm cụm**.

*Bảng 4.4. Phép kiểm định chính, khoảng tin cậy và phần mô tả theo từng thí nghiệm.*

| Thí nghiệm | Phép chính | Khoảng tin cậy | Phần mô tả hoặc phụ | Script |
|---|---|---|---|---|
| E1 (A so với B, 2 lượt) | McNemar chính xác hai phía **từng lượt, cho cả Pass và KC** (`PLAN.md` mục 5): bốn phép, không hiệu chỉnh đa so sánh | KTC 95% bootstrap cụm feature, **phân tầng theo project**, 10.000 lần, seed 20261118 | Phép gộp hai lượt: *sau khi xem số* | `tools/e1/analyze.py` |
| y1-mo-rong (E2p so với E2o) | Hoán dấu theo cụm feature, hai phía, trên hiệu M1; chính xác nếu tối đa 20 cụm khác 0, nếu không 100.000 lần, seed 20261128 | KTC 95% bootstrap cụm feature, **lấy mẫu trên toàn bộ cụm, không chia project**, 10.000 lần, seed 20261128 | McNemar riêng cho mutant_1 (độ nhạy); trượt trên code đúng và chép lỗi chỉ đếm | `work/WS1-hoang/y1-mo-rong/tinh.py`, `tinh_m2.py` |
| BG-09 (gates so với control) | Hoán dấu theo cụm feature, hai phía, trên hiệu KC_ngoài; chính xác nếu tối đa 20 cụm khác 0, nếu không 100.000 lần, seed 20261207 | KTC 95% bootstrap cụm feature **trong từng project**, 10.000 lần, seed 20261207, thứ hạng 250 và 9750 | Pass, recall, cảnh báo cổng, báo động giả, chi phí: *mô tả* | `work/WS6-viet/xac_nhan/pipeline.py`, `analyze_final.py`; kiểm chứng `work/WS7-duy/bg09/kiem_chung.py` |
| A+ so với mức dao động (45 instance) | Không có phép chính định trước. Đếm instance khác nhau giữa các cặp lượt; McNemar chỉ để đọc chiều; hoán vị trong từng instance 100.000 lần, seed 20261124 | – | Toàn bộ *sau khi xem số* | `work/WS7-duy/aplus_vs_noise.py` |
| RQ3, P(KC \| pass) và AUC | Không kiểm định | – | *mô tả* | `work/WS7-duy/bao_cao/rq3_so.py` |

- **Chỉ số chính.** y1-mo-rong và BG-09 mỗi giao thức có một chỉ số chính (M1, KC_ngoài); chỉ số phụ chỉ mô tả, không thêm p. E1 khác: giao thức E1 kiểm cả Pass và KC ở từng lượt, nên có bốn p; nhóm không hiệu chỉnh đa so sánh và viết kết quả KC từng lượt là "chưa đạt p < 0,05".
- **Cách viết kết quả:** p ≥ 0,05 thì viết "chưa phát hiện khác biệt" kèm KTC, không viết "không có tác dụng" hay "tương đương".
- **Loại bằng chứng:** mọi kết quả ghi một trong ba nhãn của `EXPERIMENTS.md`: *theo giao thức* (giao thức commit trước khi sinh hoặc chấm), *mô tả* (đếm, mã hoá, không kiểm định), *sau khi xem số* (phép hay cách chia chọn sau khi thấy kết quả, chỉ là gợi ý).

## 4.6. Mức dao động giữa các lượt

Model không tất định: cùng đầu vào, cùng cấu hình, hai lần gọi có thể ra test khác nhau. Nhóm đo mức này bằng lượt lặp, rồi dùng nó làm mốc trước khi đọc chênh lệch giữa hai nhánh.

Trên E1 (180 instance, `work/WS7-duy/stability.md`, *mô tả*):

- Pass trùng giữa hai lượt ở 173/180 (96,1%, nhánh A) và 170/180 (94,4%, nhánh B).
- KC trùng ít hơn: 168/180 (93,3%, A) và 161/180 (89,4%, B). algorand-sdk dao động nhiều nhất.
- Chênh lệch A–B theo KC đổi chiều ở 25 instance giữa hai lượt, nhưng không instance nào đảo hẳn từ A hơn sang B hơn. Mọi trường hợp đều là một lượt hoà, lượt kia có bên hơn.

Hệ quả: không đọc chênh lệch giữa hai nhánh ở từng instance từ một lượt. So sánh dựa trên số gộp nhiều instance. Với A+, nhóm so chênh lệch A+–A với chính mức dao động này (`aplus_vs_noise.md`, chương 6).

## 4.7. Ma trận đo hai tầng

Đo ở hai tầng. **Tầng benchmark** dùng dữ liệu công khai, chạy lại được. **Tầng bộ phận** chỉ có đánh giá của người phát triển công cụ trên kết quả benchmark công khai (BG-10). Không có pilot trên module thật, vì tài liệu và mã của bộ phận thuộc NDA (`DECISIONS.md`, 07/12).

*Bảng 4.5. Ma trận đo hai tầng (theo `dong_gop.md`, cập nhật sau BG-09).*

| Chỉ số | Tầng | RQ | Nguồn | Phép phân tích |
|---|---|---|---|---|
| Pass@1, tỷ lệ theo khâu | benchmark | RQ1 | E1, E1r2, A+, DevBench; `fail_causes.csv` | đếm; nhãn AI đề xuất, người duyệt |
| KC@1 | benchmark | RQ2, RQ4 | E1, A+ | McNemar từng lượt; bootstrap cụm (gộp là phụ) |
| M1, chép lỗi, báo động giả | benchmark | RQ2 | y1-mo-rong, E2 | hoán dấu theo cụm (M1); đếm (M2, báo động giả) |
| P(KC \| pass), AUC | benchmark | RQ3 | E1, A+ | mô tả |
| Mutant sống theo vùng | benchmark | RQ3 | cổng 4 (`quan_sat/cong4.md`) | đếm, mô tả |
| Mức dao động | benchmark | RQ2, RQ4 | `stability.md`, `aplus_vs_noise.md` | đếm, kappa, McNemar; mô tả |
| KC_ngoài, cảnh báo cổng | benchmark, dữ liệu chưa dùng | RQ3, RQ4 | BG-09 (`ket_qua.md`) | hoán dấu theo cụm, bootstrap cụm |
| Chi phí | benchmark | RQ4 | `ops.md`, BG-09 `ket_qua.md` | mô tả |
| Đánh giá áp dụng | bộ phận | RQ4 | BG-10 (`work/WS4-hao/pilot/`) | mô tả; 1 người đánh giá, không khái quát |

## 4.8. Tái lập

- Đầu vào, prediction, log và kết quả chấm của mọi lượt nằm trong `results/` và thư mục của từng thành viên. Commit giao thức ghi ở `EXPERIMENTS.md`.
- Mọi số trong báo cáo có script chạy lại được bằng Python 3 trên file có sẵn, không gọi model.
- Sinh lại test thì không ra cùng kết quả, vì model không tất định. Đây là lý do nhóm báo mức dao động (4.6).

## Phần dùng AI

Claude Code (Opus 5.5) soạn nháp chương này trên máy Duy, từ `PLAN.md`, `EXPERIMENTS.md`, `dong_gop.md`, `stability.md`, README các thí nghiệm và giao thức BG-08. Duy cần duyệt từng câu, nhất là 4.3 (cấu hình theo từng thí nghiệm) và Bảng 4.2 (loại bằng chứng).
