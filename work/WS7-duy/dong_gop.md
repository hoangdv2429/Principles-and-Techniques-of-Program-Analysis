# Đóng góp C1–C4 và ma trận đo hai tầng (BG-04)

Người làm: Lê Hoàng Duy · Ngày: 11/12/2026 · Trạng thái: **nháp gửi Hoàng xem câu chữ một lần**; sau khi Hoàng xem thì không đổi. Cập nhật 15/12 theo rà soát 14/12 (#54): C2, C4 thêm số BG-09, không đổi ý chính.

C1–C4 do Hoàng chốt ngày 07/12 (`BAN_GIAO.md` mục 4). Duy không đổi ý chính, chỉ thêm số, nguồn số và loại bằng chứng. Loại bằng chứng lấy từ `EXPERIMENTS.md` (BG-02): *theo giao thức*, *mô tả*, *sau khi xem số*. Khi một đóng góp gộp nhiều phép khác loại, mỗi phép ghi riêng; chữ nào đứng một mình thì lấy loại **yếu hơn**.

Mọi số trong file này nằm trong phần "Bảng số" cuối file, do `dong_gop_so.py` sinh và kiểm bằng `--check`. Phần chữ viết tay theo các số đó; chạy lại mà số đổi thì phải sửa chữ.

## Bốn đóng góp

### C1. Khi agent thấy code và chạy được test, Pass tăng ở cả hai lượt, chủ yếu nhờ nối đúng framework và API; chưa tách được hai yếu tố. Thử sơ bộ: thấy code mà không chạy test thì Pass bằng mức che code

Gắn với RQ1, RQ2. Nguồn: E1, E1r2, E1rep, phân tích ca.

| Số | Giá trị | Loại bằng chứng |
|---|---|---|
| Pass, B so với A, từng lượt (180 instance) | lượt 1: 158 → 173 (chỉ A 0, chỉ B 15); lượt 2: 159 → 171 (chỉ A 0, chỉ B 12); McNemar p < 0,001 cả hai lượt | *theo giao thức* (phép chính McNemar từng lượt, `PLAN.md` mục 5) |
| KC, B so với A, từng lượt | lượt 1: 86 → 94 (5 / 13), p = 0,096; lượt 2: 90 → 99 (5 / 14), p = 0,064; **từng lượt riêng chưa đạt p < 0,05** | *theo giao thức* |
| Pass, gộp 2 lượt | 88,1% → 95,6%, **+7,5 điểm**, KTC 95% [+3,5; +12,3] | *sau khi xem số* (phép gộp là phân tích phụ, không định trước) |
| KC, gộp 2 lượt | 48,9% → 53,6%, **+4,7 điểm**, KTC 95% [+0,6; +9,0] | *sau khi xem số* (như trên) |
| Ô "thấy code nhưng không chạy được test" (B-norun), 45 instance python-docx, 1 lượt, sơ bộ | Pass: A 84,4% · B-norun 84,4% · B 94,4%; B − B-norun **+10,0 điểm** [+3,3; +17,8]. KC: A 46,7% · B-norun 40,0% · B 55,6%; B − B-norun **+15,6 điểm** [+6,7; +25,6]. Khi không chạy được test, Pass về đúng mức A ở từng instance (`work/WS1-hoang/y-kien-1-2/ket_qua.md`; Duy chưa tính lại) | *theo giao thức* (`giao_thuc.md`, commit `91d5a36`, trước khi sinh); chỉ python-docx, 1 lượt, 13/45 instance sinh sau |
| Phân tích ca: phiên có chạy thử test | `work/WS1-hoang/phan-tich-ca/ket_qua.md` chỉ phân loại nguyên nhân trượt, không có số so phiên có và không chạy test (Duy chưa tính lại) | *sau khi xem số* |

Câu "chưa thấy giúp oracle mạnh hơn" chỉ đúng cho phép so B với A (KC tăng ít hơn Pass), không áp sang việc chạy test: trong B-norun, KC tăng 15,6 điểm, lớn hơn mức tăng Pass 10,0 điểm. Câu chữ an toàn: Pass tăng rõ và nhất quán ở cả hai lượt; KC tăng ít hơn, KTC gộp chỉ vừa tránh 0, từng lượt riêng chưa đạt ngưỡng. Không viết "KC tăng có ý nghĩa" (`BAN_GIAO.md` mục 6). Ý "agent phải được cho chạy test" (ghi chú của Hoàng) có số ở ô B-norun: cùng thấy code, nhưng không chạy được test thì Pass bằng A, còn chạy được thì Pass cao hơn 10,0 điểm và KC cao hơn 15,6 điểm. Số này là 1 lượt, chỉ python-docx, sơ bộ; không gộp với số E1.

### C2. Nhãn của benchmark che khâu thất bại thật; một luật tĩnh có trần lợi ích

Gắn với RQ1, RQ3. Nguồn: `fail_causes`, `quan_sat/`.

| Số | Giá trị | Loại bằng chứng |
|---|---|---|
| Nhãn `outcome` của lượt trượt | **73/73 là `assertion_failure`** (E1 hai lượt: 59; A+ pilot và mẫu vừa: 14) | *mô tả* |
| Nguyên nhân thật (BG-05) | **72/73 hỏng ở khâu gọi API hoặc framework**; 1 ca sai giá trị kỳ vọng. Hiền phân loại, Thuỳ Anh rà soát và đồng ý 73/73 | *mô tả* (nhãn AI đề xuất, người duyệt) |
| python-docx: lỗi nối `context.table` | **98/105 = 93%** số lượt trượt (1085 lượt chạy qua mọi thí nghiệm) | *sau khi xem số* (chỉ đếm, không kiểm định) |
| Luật tĩnh kèm sửa tự động `context.table` | 105 lượt: Pass 2 → 100, KC 1 → 64; 98 lượt từ trượt sang đạt, 63 diệt hết mutant (`quan_sat/sua_context_table.md`; Duy chưa tính lại) | *sau khi xem số*, **trần lợi ích**, không phải hiệu quả |
| Cổng 1 (bỏ ca UT `khong_kiem_duoc`) | Pass A+ 57,1% → 85,7% trên 7 instance (`quan_sat/cong1.md`; Duy chưa tính lại) | *sau khi xem số*; 7 instance chọn sau khi thấy A+ kém ở đó, **ước lượng lạc quan** |
| BG-09: quy trình G2/G4 kèm sửa, trên 38 cặp chưa dùng | KC_ngoài control (A+ sinh một lần) 15/38 → gates 24/38, **+23,7 điểm**; 9 cặp tốt hơn, 29 không đổi, 0 kém đi; p hoán dấu theo cụm = 0,015625; KTC 95% [+11,1; +36,8] theo `ket_qua.md` (bản Duy tính lại [+11,1; +36,7], xem Bảng số). Chỉ đo cả gói (cổng 2, cổng 4, sửa), **không tách được phần của luật tĩnh** | *theo giao thức* (giao thức BG-08 `2e0602f`, gộp trước khi sinh); báo động giả và chi phí là *mô tả* (`work/WS6-viet/xac_nhan/ket_qua.md` mục 3, 4) |

Hai phạm vi khác nhau cùng có mặt: 72/73 là phạm vi E1 hai lượt và A+ (không gồm y1-mo-rong); 98/105 là mọi lượt trượt python-docx của mọi thí nghiệm. Khi viết ghi rõ phạm vi bên cạnh số. BG-09 đã có kết quả (14/12): trên dữ liệu chưa dùng, quy trình G2/G4 kèm sửa cải thiện KC_ngoài so với A+ sinh một lần (*theo giao thức*). Số đó thay cho "trần lợi ích" khi nói về cả quy trình; riêng luật tĩnh `context.table` và cổng 1 vẫn chỉ có trần lợi ích trên dữ liệu cũ, vì BG-09 không đo riêng từng cổng. Không viết BG-09 là bằng chứng hiệu quả triển khai tại bộ phận.

### C3. Trên code có lỗi cài, chỉ dẫn "kịch bản là chuẩn" tăng tỷ lệ bắt lỗi mà không tăng chép lỗi

Gắn với RQ2. Nguồn: y1-mo-rong (320 cặp, ba đợt), commit giao thức `86d2e2d`.

| Số | Giá trị | Loại bằng chứng |
|---|---|---|
| M1 (bắt lỗi cài), E2p so với E2o | 245/320 → 280/320 (76,6% → 87,5%), **+10,9 điểm**, KTC 95% [+5,4; +16,6]; p hoán dấu theo cụm = 0,0007 | *theo giao thức* |
| Cái giá 1: trượt trên code đúng | E2o 20/320, E2p 25/320 (dùng như báo động giả, `BAN_GIAO.md` mục 6) | *mô tả* (giao thức xếp M2 vào phần mô tả, không kiểm định) |
| Cái giá 2: chép lỗi (M2) | E2o 0/320, E2p 0/320. Nhãn do AI đề xuất, một người duyệt (Hoàng) | *mô tả* |

Câu chữ an toàn: +10,9 điểm luôn đi kèm báo động giả 25/320 so với 20/320 và ghi rõ nhãn chép lỗi chỉ có một người duyệt. Duy chạy lại `tinh.py` và `tinh_m2.py` của Hoàng trong bản sao tạm; chưa tự viết lại phép tính M1 (cần dựng bản ghi mutation theo từng đợt). Nếu cần "độc lập" thì đó là việc mở thêm.

### C4. Đánh giá đặc tả UT của công cụ BA tạo sinh bằng KillComplete và mức dao động giữa lượt, kèm bộ kiểm chứng 4 cổng

Gắn với RQ4. Nguồn: Aplus, Aplus2, Aplus2r2, 415 ca UT, BG-09.

| Số | Giá trị | Loại bằng chứng |
|---|---|---|
| Chọn mẫu A+ mẫu vừa | 45 instance, seed 20261120, commit `72eb62a` | *theo giao thức* (chỉ phần chọn mẫu) |
| Pass, 45 instance, A / A+ | A: 37 và 36; A+: 37 và 34 (lượt 1 và 2) | *mô tả* |
| KC, 45 instance, A / A+ | A: 20 và 22; A+: 23 và 19 | *mô tả* |
| A+ so với mức dao động | **không phát hiện được** A+ khác A nhiều hơn mức hai lượt cùng nhánh khác nhau, ở cả Pass và KC (`work/WS7-duy/aplus_vs_noise.md`) | *sau khi xem số* (phép so chọn sau khi có số) |
| A+ tự dao động nhiều hơn A | KC: 9 instance chỉ A+ dao động, 1 chỉ A, p = 0,021 đọc riêng; một phần do 6/45 instance bị chặn hạn mức rồi sinh lại, hai lượt A+ khác máy và tài khoản | *sau khi xem số* |
| Mã hoá ca UT | 415 ca UT trong 18 file đặc tả; đồng thuận 51 ca κ = 0,632 ("vừa phải"), lệch 9 ca trước, 0 sau thống nhất (κ 1,000 sau thống nhất cao do cách tính) | *mô tả* |
| Bộ kiểm chứng 4 cổng, dữ liệu cũ | cổng 1, 2, 4 và sửa `context.table` chỉ là trần lợi ích (xem C2); cổng 4 chỉ mô tả | *sau khi xem số* |
| Bộ kiểm chứng, dữ liệu mới (BG-09) | Chỉ số chính KC_ngoài `gates − control` trên **38 cặp** (`v2algodclient_responses` :55 và :95 bị loại, #38): 15/38 → 24/38, **+23,7 điểm**, p = 0,015625, KTC 95% [+11,1; +36,8] (`ket_qua.md`; Duy tính lại khớp, trừ cận trên +36,7 do thứ tự cụm, `bg09/doi_chieu.md`). Cả hai nhánh đều dùng A+, nên đây là so quy trình kiểm/sửa với sinh một lần, không phải so với đặc tả chi tiết hơn | *theo giao thức* (KC_ngoài); Pass, báo động giả, chi phí là *mô tả* |
| Đánh giá của người phát triển công cụ (BG-10) | gói gửi P1 ngày 16/12 (`work/WS4-hao/pilot/goi/`, #85); phiếu P1 đã về 16/12 (`work/WS1-hoang/bg10/phieu_p1.md`, #113): L1–L4 = 5, 5, 4, 5, đủ M1–M3, đồng ý dùng ẩn danh (2 ca: N1, N3). Dùng bản A; chỉ 1 người đánh giá, không khái quát cho cả bộ phận | *mô tả* |

Câu chữ an toàn: không viết "đặc tả UT không giúp gì" hay "làm kém đi". Giữ câu khác máy, tài khoản và ngày chạy giữa A và A+. Ở algorand-sdk, A+ thấy thêm các scenario khác của cùng feature qua đặc tả UT, nên khác biệt ở project này không chỉ do đặc tả UT.

## Ma trận đo hai tầng (cho chương 4)

Tầng benchmark: dữ liệu công khai, chạy được lại. Tầng bộ phận: chỉ có người phát triển công cụ đánh giá trên kết quả benchmark công khai (BG-10); không có pilot trên module thật (NDA).

| Chỉ số | Tầng | Định nghĩa | RQ | Nguồn | Phép phân tích |
|---|---|---|---|---|---|
| Pass@1 và tỷ lệ theo khâu | benchmark | `passed` của instance; lượt trượt xếp vào khâu sinh, biên dịch, nối, thực thi, oracle | RQ1 | E1, E1r2, A+, DevBench; `fail_causes.csv` | Đếm; nhãn nguyên nhân AI đề xuất, người duyệt |
| KillComplete@1 | benchmark | instance đạt và diệt hết mutant mà test chuẩn diệt được (`kill_complete`) | RQ2, RQ4 | `instances.jsonl` của E1, A+ | McNemar từng lượt; cluster bootstrap theo file feature (gộp là phụ) |
| M1, chép lỗi (M2), báo động giả | benchmark | M1: đạt trên code đúng và diệt đúng mutant đã cài; chép lỗi: assert khớp hành vi lỗi; báo động giả: trượt trên code đúng | RQ2 | y1-mo-rong, E2 | Hoán dấu theo cụm (M1); đếm (M2, báo động giả); nhãn AI đề xuất, người duyệt |
| P(KC \| pass) và AUC | benchmark | xác suất KC trong các instance đã đạt; AUC của Pass và độ phủ dự báo KC | RQ3 | E1, A+ | Mô tả; AUC (`work/WS7-duy/bao_cao/rq3_so.py`, chương 5.3) |
| Mutant sống theo vùng | benchmark | mutant không bị diệt, theo file mã nguồn; test không chạy tới hay chạy tới mà không kiểm | RQ3 | cổng 4 (`quan_sat/cong4.md`) | Đếm theo vùng; mô tả |
| Mức dao động giữa lượt | benchmark | số instance mà hai lượt cùng nhánh cho kết quả 0/1 khác nhau | RQ2, RQ4 | `stability.md`, `aplus_vs_noise.md` | Đếm, kappa, McNemar, hoán vị; mô tả |
| Độ nhạy và chi phí cổng | benchmark, **chỉ dữ liệu mới** | độ nhạy: tỷ lệ lượt không KC bị cảnh báo; chi phí: số mutant chạy so với chạy hết | RQ3, RQ4 | BG-09 (k = 10); dữ liệu cũ chỉ để mô tả | Hiệu KC ngoài mẫu `gates − control`, hoán dấu theo cụm, bootstrap |
| Chi phí vận hành | benchmark | token, số lượt gọi, thời gian sinh và chấm, phần trăm hạn mức mỗi 10 instance | RQ4 | `ops.md`, `ops_table.csv`, `timings.tsv`, `quota*.tsv`, `llm_calls.tsv` | Mô tả; hạn mức là số cộng dồn nên lấy chênh lệch |
| Hiệu quả tại bộ phận | bộ phận | Likert 5 mức (độ tin, hữu ích của báo cáo cổng, chi phí chấp nhận được, khả năng đưa vào quy trình) và 3 câu hỏi mở | RQ4 | BG-10 (`work/WS4-hao/pilot/`, `work/WS1-hoang/bg10/phieu_p1.md`) | Mô tả; 1 người đánh giá, không khái quát |

## Phần dùng AI

Claude Code (Claude Sonnet 5.5) đọc `BAN_GIAO.md`, `EXPERIMENTS.md` và README các thí nghiệm, viết `dong_gop_so.py` và soạn nháp file này. Duy cần tự kiểm trước khi gửi Hoàng: (1) cột loại bằng chứng của từng số; (2) các số ghi "Duy chưa tính lại" (phân tích ca, sửa `context.table`, cổng 1, kappa, chi phí): chúng được trích từ file của người làm, không phải số Duy kiểm; (3) câu chữ "an toàn" có đúng với ý Hoàng không. Số C1 và A+ do `dong_gop_so.py` tính từ `instances.jsonl`, rồi mới đối chiếu với `results/E1rep/RESULTS.md`: khớp. Lần đầu cận trên KC ra +9,1 do khác thứ tự dùng chung rng; Duy đổi theo `tools/e1/analyze.py` (một rng cho Pass rồi KC) sau khi đọc script đó, ra +9,0.

## Chạy lại

```sh
python3 -I work/WS7-duy/dong_gop_so.py          # in bảng, cập nhật phần giữa hai mốc dưới đây (khoảng 1 phút)
python3 -I work/WS7-duy/dong_gop_so.py --check  # kiểm tra file này khớp số chạy ra
```

Chỉ cần Python 3 (thư viện chuẩn). Script chạy `quan_sat/context_table.py` và `aplus_vs_noise.py --check` (chỉ đọc) và chạy `tinh.py`, `tinh_m2.py` của y1-mo-rong trong thư mục tạm, không ghi vào thư mục của người khác.

## Bảng số

<!-- BEGIN dong_gop_so.py -->
### Số C1 (E1 hai lượt, 180 instance; 80 file feature)

| Chỉ số | Lượt | A | B | Chỉ A | Chỉ B | McNemar p |
|---|---|---|---|---|---|---|
| Pass | 1 | 158/180 | 173/180 | 0 | 15 | < 0,001 |
| Pass | 2 | 159/180 | 171/180 | 0 | 12 | < 0,001 |
| KC | 1 | 86/180 | 94/180 | 5 | 13 | 0,096 |
| KC | 2 | 90/180 | 99/180 | 5 | 14 | 0,064 |

| Chỉ số | A (TB 2 lượt) | B (TB 2 lượt) | B − A | KTC 95% (cluster bootstrap) |
|---|---|---|---|---|
| Pass | 88,1% | 95,6% | +7,5 điểm | [+3,5; +12,3] |
| KC | 48,9% | 53,6% | +4,7 điểm | [+0,6; +9,0] |

### Số C2

- Lượt trượt trong phạm vi (E1 hai lượt, A+ pilot, A+ mẫu vừa): 73; `outcome` = {'assertion_failure': 73}.
- Nhãn nguyên nhân (`fail_causes.csv`, 73 dòng): {'goi_sai_api': 72, 'sai_gia_tri_ky_vong': 1}; gọi API hoặc framework 72/73.
- python-docx: 98/105 lượt trượt do `context.table` (93%), trên 1085 lượt chạy.

### Số C3 (y1-mo-rong, 320 cặp)

- M1 (bắt lỗi cài): E2o 245/320 (76,6%), E2p 280/320 (87,5%); hiệu +10,9 điểm, KTC 95% [+5,4; +16,6], p hoán dấu theo cụm = 0,001.
- Trượt trên code đúng: E2o 20/320, E2p 25/320; chép lỗi: E2o 0, E2p 0.

### Số C4 (A+ so với A, 45 instance)

| Chỉ số | A lượt 1 | A lượt 2 | A+ lượt 1 | A+ lượt 2 |
|---|---|---|---|---|
| Pass | 37/45 | 36/45 | 37/45 | 34/45 |
| KC | 20/45 | 22/45 | 23/45 | 19/45 |

- Ca UT trong đặc tả (bỏ trùng theo feature và `test_id`): 415, trong 18 file `DOC-TEST_UT-*.json`.
- `aplus_vs_noise.py --check` đạt (các số khác của A+ lấy từ `aplus_vs_noise.md`).

### Số BG-09 (C2, C4; 38 cặp, Duy tính lại bằng `bg09/kiem_chung.py`)

- KC_ngoài: control 15/38, gates 24/38; hiệu +23,7 điểm; tốt hơn / không đổi / kém đi: 9 / 29 / 0.
- Hoán dấu theo cụm feature (chính xác, 7/13 cụm khác 0): p = 0,015625.
- KTC 95% (cluster bootstrap trong project, thứ tự cụm theo `heldout.ids`): [+11,1; +36,7] điểm. `ket_qua.md` ghi [+11,11; +36,84] (thứ tự cụm theo tên feature); chênh cận trên giải thích ở `bg09/doi_chieu.md`.
- Pass: control 33/38, gates 38/38.
<!-- END dong_gop_so.py -->
