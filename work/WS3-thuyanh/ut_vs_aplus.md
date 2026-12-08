# Việc 5 · Nhãn ca UT so với kết quả A+

Sinh bởi `ut_vs_aplus.py`. Không sửa tay.

Câu hỏi: instance được đưa nhiều ca biên, ca lỗi thì A+ có hơn A không?

## Cách nối

- Mỗi task A+ có một fact cuối liệt kê các ca UT đưa cho instance đó (`- TC-UT-NNNN:`). Khoá nối với `ut_codes.csv` là thí nghiệm + feature (tên file `.feature`) + `test_id`.
- 58 instance: 13 pilot (A+ 1 lượt) và 45 A+ mẫu vừa (A+ 2 lượt: `Aplus2`, `Aplus2r2`). A có 2 lượt (`E1`, `E1r2`) trên mọi instance.
- Điểm của một nhánh trên một instance là trung bình các lượt của nhánh đó. KC = KillComplete, Pass = test chạy đạt trên code đúng.
- Nhãn: 415 ca trong `ut_codes.csv`, chưa duyệt 0. Có 239 ca được đưa cho ít nhất một instance; số còn lại thuộc scenario không được chọn vào mẫu.
- Chỉ mô tả: đếm và trung bình, không kiểm định.
- Loại bằng chứng: **quan sát mô tả, sau khi xem số**. Phép nối không có giao thức viết trước; cách chia nhóm instance do Thuỳ Anh chốt ngày 02/12 sau khi đã xem bảng. Không dùng làm bằng chứng nhân quả.

## Ca UT được đưa cho instance, theo nhãn

| Nhãn | Số ca được đưa | Số ca đã mã hoá |
|---|---|---|
| `khong_kiem_duoc` | 30 | 107 |
| `mau_thuan` | 0 | 1 |
| `ca_loi` | 0 | 0 |
| `ca_bien` | 11 | 11 |
| `lap_examples` | 198 | 296 |
| **Tổng** | **239** | **415** |

## Tóm tắt số

- 4/58 instance được đưa ít nhất 1 ca biên hoặc ca lỗi: cmt-mutations.feature:17 (A+ mẫu vừa), cmt-mutations.feature:33 (A+ mẫu vừa), cmt-mutations.feature:50 (A+ mẫu vừa), sct-section.feature:30 (A+ mẫu vừa).
- Số instance được đưa ca lỗi: 0; ca mâu thuẫn: 0.
- Ở các instance có ca biên, KC của A+ so với A: hơn 0, bằng 4, kém 0.
- Nhóm nhỏ nên các bảng dưới chỉ để mô tả, không đủ để kết luận về tác động của ca biên.

## A+ mẫu vừa (45 instance, mỗi nhánh 2 lượt)

| Nhóm instance | Số instance | KC A | KC A+ | A+ − A (KC) | Pass A | Pass A+ | A+ − A (Pass) | KC: A+ hơn / bằng / kém |
|---|---|---|---|---|---|---|---|---|
| Có ít nhất 1 ca biên hoặc ca lỗi | 4 | 50% | 50% | +0% | 100% | 100% | +0% | 0 / 4 / 0 |
| Mọi ca đều không kiểm được | 7 | 71% | 43% | -29% | 86% | 57% | -29% | 0 / 3 / 4 |
| Mọi ca đều chỉ lặp Examples | 34 | 41% | 47% | +6% | 78% | 81% | +3% | 5 / 28 / 1 |
| **Tất cả** | 45 | 47% | 47% | +0% | 81% | 79% | -2% | 5 / 35 / 5 |

## Pilot (13 instance, A+ 1 lượt)

| Nhóm instance | Số instance | KC A | KC A+ | A+ − A (KC) | Pass A | Pass A+ | A+ − A (Pass) | KC: A+ hơn / bằng / kém |
|---|---|---|---|---|---|---|---|---|
| Mọi ca đều không kiểm được | 7 | 57% | 43% | -14% | 64% | 57% | -7% | 2 / 2 / 3 |
| Mọi ca đều chỉ lặp Examples | 6 | 0% | 0% | +0% | 50% | 50% | +0% | 0 / 6 / 0 |
| **Tất cả** | 13 | 31% | 23% | -8% | 58% | 54% | -4% | 2 / 8 / 3 |

## Gộp pilot và A+ mẫu vừa

| Nhóm instance | Số instance | KC A | KC A+ | A+ − A (KC) | Pass A | Pass A+ | A+ − A (Pass) | KC: A+ hơn / bằng / kém |
|---|---|---|---|---|---|---|---|---|
| Có ít nhất 1 ca biên hoặc ca lỗi | 4 | 50% | 50% | +0% | 100% | 100% | +0% | 0 / 4 / 0 |
| Mọi ca đều không kiểm được | 14 | 64% | 43% | -21% | 75% | 57% | -18% | 2 / 5 / 7 |
| Mọi ca đều chỉ lặp Examples | 40 | 35% | 40% | +5% | 74% | 76% | +2% | 5 / 34 / 1 |
| **Tất cả** | 58 | 43% | 41% | -2% | 76% | 73% | -3% | 7 / 43 / 8 |

## Từng instance

Cột ca UT: số ca được đưa theo nhãn. Kết quả từng lượt: KC, pass hoặc fail.

| Thí nghiệm | Instance | Nhóm | Ca UT | A lượt 1 / 2 | A+ lượt 1 / 2 |
|---|---|---|---|---|---|
| A+ mẫu vừa | cmt-mutations.feature:17 | `co_ca_moi` | biên 5, lặp 8 | KC / KC | KC / KC |
| A+ mẫu vừa | cmt-mutations.feature:33 | `co_ca_moi` | biên 5, lặp 8 | pass / pass | pass / pass |
| A+ mẫu vừa | cmt-mutations.feature:50 | `co_ca_moi` | biên 5, lặp 8 | pass / pass | pass / pass |
| A+ mẫu vừa | sct-section.feature:30 | `co_ca_moi` | biên 6 | KC / KC | KC / KC |
| Pilot | unit/v2indexerclient_paths.feature:100 | `chi_khong_kiem_duoc` | kkd 4 | fail / fail | fail |
| Pilot | unit/v2indexerclient_paths.feature:18 | `chi_khong_kiem_duoc` | kkd 2 | KC / KC | pass |
| Pilot | unit/v2indexerclient_paths.feature:238 | `chi_khong_kiem_duoc` | kkd 2 | fail / KC | KC |
| Pilot | unit/v2indexerclient_paths.feature:262 | `chi_khong_kiem_duoc` | kkd 2 | KC / fail | fail |
| Pilot | unit/v2indexerclient_paths.feature:276 | `chi_khong_kiem_duoc` | kkd 2 | fail / KC | KC |
| Pilot | unit/v2indexerclient_paths.feature:62 | `chi_khong_kiem_duoc` | kkd 2 | pass / KC | fail |
| Pilot | unit/v2indexerclient_paths.feature:79 | `chi_khong_kiem_duoc` | kkd 2 | KC / KC | KC |
| A+ mẫu vừa | unit/v2algodclient_paths.feature:153 | `chi_khong_kiem_duoc` | kkd 2 | KC / KC | KC / KC |
| A+ mẫu vừa | unit/v2algodclient_paths.feature:34 | `chi_khong_kiem_duoc` | kkd 2 | KC / KC | fail / KC |
| A+ mẫu vừa | unit/v2algodclient_paths.feature:50 | `chi_khong_kiem_duoc` | kkd 4 | KC / KC | KC / fail |
| A+ mẫu vừa | unit/v2algodclient_paths.feature:58 | `chi_khong_kiem_duoc` | kkd 4 | fail / fail | fail / fail |
| A+ mẫu vừa | unit/v2algodclient_paths.feature:83 | `chi_khong_kiem_duoc` | kkd 2 | KC / KC | KC / fail |
| A+ mẫu vừa | unit/v2algodclient_paths.feature:94 | `chi_khong_kiem_duoc` | kkd 2 | KC / KC | KC / fail |
| A+ mẫu vừa | hdr-header-footer.feature:85 | `chi_khong_kiem_duoc` | kkd 2 | pass / pass | pass / pass |
| Pilot | tbl-cell-access.feature:18 | `chi_lap_examples` | lặp 8 | fail / fail | fail |
| Pilot | tbl-cell-access.feature:30 | `chi_lap_examples` | lặp 8 | fail / fail | fail |
| Pilot | tbl-cell-access.feature:6 | `chi_lap_examples` | lặp 8 | fail / fail | fail |
| Pilot | txt-parfmt-props.feature:12 | `chi_lap_examples` | lặp 2 | pass / pass | pass |
| Pilot | txt-parfmt-props.feature:136 | `chi_lap_examples` | lặp 8 | pass / pass | pass |
| Pilot | txt-parfmt-props.feature:23 | `chi_lap_examples` | lặp 2 | pass / pass | pass |
| A+ mẫu vừa | unit/atomic_transaction_composer.feature:131 | `chi_lap_examples` | lặp 3 | pass / pass | pass / pass |
| A+ mẫu vừa | unit/atomic_transaction_composer.feature:170 | `chi_lap_examples` | lặp 4 | KC / KC | KC / KC |
| A+ mẫu vừa | unit/atomic_transaction_composer.feature:175 | `chi_lap_examples` | lặp 4 | KC / KC | KC / fail |
| A+ mẫu vừa | unit/atomic_transaction_composer.feature:40 | `chi_lap_examples` | lặp 3 | pass / pass | pass / KC |
| A+ mẫu vừa | unit/atomic_transaction_composer.feature:7 | `chi_lap_examples` | lặp 15 | pass / fail | KC / pass |
| A+ mẫu vừa | unit/tealsign.feature:15 | `chi_lap_examples` | lặp 4 | KC / KC | KC / KC |
| A+ mẫu vừa | unit/tealsign.feature:26 | `chi_lap_examples` | lặp 4 | KC / KC | KC / KC |
| A+ mẫu vừa | unit/tealsign.feature:37 | `chi_lap_examples` | lặp 4 | KC / KC | KC / KC |
| A+ mẫu vừa | unit/tealsign.feature:4 | `chi_lap_examples` | lặp 4 | KC / KC | KC / KC |
| A+ mẫu vừa | unit/v2algodclient_responses.feature:15 | `chi_lap_examples` | lặp 2 | pass / pass | pass / pass |
| A+ mẫu vừa | unit/v2algodclient_responses.feature:25 | `chi_lap_examples` | lặp 2 | pass / pass | pass / pass |
| A+ mẫu vừa | unit/v2algodclient_responses.feature:35 | `chi_lap_examples` | lặp 2 | pass / pass | pass / pass |
| A+ mẫu vừa | unit/v2algodclient_responses.feature:5 | `chi_lap_examples` | lặp 2 | pass / pass | pass / pass |
| A+ mẫu vừa | unit/v2algodclient_responses.feature:65 | `chi_lap_examples` | lặp 2 | pass / pass | pass / pass |
| A+ mẫu vừa | unit/v2algodclient_responses.feature:85 | `chi_lap_examples` | lặp 6 | pass / pass | pass / pass |
| A+ mẫu vừa | api-open-document.feature:13 | `chi_lap_examples` | lặp 2 | KC / KC | KC / KC |
| A+ mẫu vừa | api-open-document.feature:7 | `chi_lap_examples` | lặp 2 | KC / KC | KC / KC |
| A+ mẫu vừa | blk-add-table.feature:10 | `chi_lap_examples` | lặp 2 | fail / fail | fail / KC |
| A+ mẫu vừa | blk-add-table.feature:6 | `chi_lap_examples` | lặp 2 | KC / KC | KC / KC |
| A+ mẫu vừa | doc-add-table.feature:16 | `chi_lap_examples` | lặp 2 | fail / fail | fail / fail |
| A+ mẫu vừa | doc-add-table.feature:7 | `chi_lap_examples` | lặp 2 | fail / fail | fail / fail |
| A+ mẫu vừa | doc-settings.feature:18 | `chi_lap_examples` | lặp 4 | pass / KC | KC / pass |
| A+ mẫu vừa | doc-settings.feature:28 | `chi_lap_examples` | lặp 8 | pass / pass | KC / pass |
| A+ mẫu vừa | hdr-header-footer.feature:7 | `chi_lap_examples` | lặp 14 | KC / KC | KC / KC |
| A+ mẫu vừa | hdr-header-footer.feature:79 | `chi_lap_examples` | lặp 2 | pass / KC | KC / KC |
| A+ mẫu vừa | run-enum-props.feature:19 | `chi_lap_examples` | lặp 20 | KC / KC | KC / KC |
| A+ mẫu vừa | run-enum-props.feature:7 | `chi_lap_examples` | lặp 8 | KC / KC | KC / KC |
| A+ mẫu vừa | sct-section.feature:104 | `chi_lap_examples` | lặp 5 | KC / KC | KC / KC |
| A+ mẫu vừa | tbl-add-row-or-col.feature:15 | `chi_lap_examples` | lặp 2 | fail / fail | fail / fail |
| A+ mẫu vừa | tbl-add-row-or-col.feature:7 | `chi_lap_examples` | lặp 2 | fail / fail | fail / fail |
| A+ mẫu vừa | tbl-cell-props.feature:29 | `chi_lap_examples` | lặp 8 | pass / pass | pass / pass |
| A+ mẫu vừa | tbl-cell-props.feature:52 | `chi_lap_examples` | lặp 8 | pass / pass | pass / pass |
| A+ mẫu vừa | tbl-merge-cells.feature:18 | `chi_lap_examples` | lặp 6 | fail / fail | fail / fail |
| A+ mẫu vừa | tbl-merge-cells.feature:42 | `chi_lap_examples` | lặp 24 | fail / fail | pass / fail |
