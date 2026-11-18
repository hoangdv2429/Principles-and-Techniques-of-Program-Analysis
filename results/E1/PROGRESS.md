# Tiến độ E1 (A so với B) — cập nhật 18/11/2026 22:50

## Đã xong
- **Mẫu:** 180 instance (python-docx 123, algorand-sdk 57), phân tầng theo feature, seed 20261118.
- **Kiểm tra view B: 180/180 đạt.** gt_tests lỗi trên TH, đạt trên view B và trên mã gốc, mỗi instance có ≥1 scenario chạy thật. Lệnh kiểm tra phải sửa hai lần (xem README.md); các lần lỗi đều do lệnh kiểm tra, không do view B.
- **Model:** cả nhánh A và B đều chạy Codex 0.161.0 + gpt-6.1-sol, reasoning high, ChatGPT Plus, đủ mutant.

## Sinh test: 358/360 lượt
| Nhánh | Đã có | Ghi chú |
|---|---|---|
| A | 180/180 | xong |
| B | 178/180 | 2 instance python-docx c06 bị chặn bởi hạn mức 5 giờ lúc 21:28 (ghi vào `quota_events.tsv`, không tính là lỗi sinh test); tự sinh lại sau 02:06 ngày 19/11 |

Prediction được sao lưu tại `predictions/`.

## Đánh giá có mutation: 5/24 chunk-nhánh
| Chunk | A | B |
|---|---|---|
| algorand-sdk c01 | xong (3:28) | xong (3:11) |
| algorand-sdk c02 | xong (1:30) | xong (1:21) |
| algorand-sdk c03 | xong (2:50) | đang chạy (1.402 cặp test–mutant, bắt đầu 22:27) |
| algorand-sdk c04–c06 | chờ | chờ |
| python-docx c01–c06 | chờ | chờ |

Mỗi chunk algorand-sdk mất 1,3–3,5 giờ. Bảng dưới chỉ gồm các chunk đã xong ở **cả hai** nhánh.

## So sánh A và B theo cặp (cập nhật tự động)

**Tổng trên 20 cặp:** Pass@1 A 19/20 – B 20/20; KillComplete@1 A 10/20 – B 9/20; cặp lệch KC: chỉ B đạt 1, chỉ A đạt 2. _Số sơ bộ, chưa đủ mẫu để kiểm định (McNemar cần toàn bộ E1)._

### algorand-sdk-c01 (n=10)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| abijson.feature:101 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| algodclient_paths.feature:7 | pass / ✓ / 1.0 | pass / ✗ / 0.929 |
| atomic_transaction_composer.feature:131 | pass / ✗ / 0.988 | pass / ✗ / 0.988 |
| offline.feature:59 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| rekey.feature:4 | pass / ✗ / 0.946 | pass / ✗ / 0.951 |
| tealsign.feature:4 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| transactions.feature:58 | pass / ✗ / 0.955 | pass / ✗ / 0.949 |
| v2algodclient_paths.feature:58 | assertion_failure / ✗ / – | pass / ✓ / 1.0 |
| v2indexerclient_paths.feature:18 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| v2indexerclient_responses.feature:86 | pass / ✗ / 0.833 | pass / ✗ / 0.833 |

### algorand-sdk-c02 (n=10)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| atomic_transaction_composer.feature:175 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| feetest.feature:26 | pass / ✗ / 0.929 | pass / ✗ / 0.91 |
| offline.feature:69 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| program_sanity_check.feature:3 | pass / ✗ / 0.962 | pass / ✗ / 0.962 |
| rekey.feature:16 | pass / ✗ / 0.951 | pass / ✗ / 0.941 |
| tealsign.feature:37 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| v2algodclient_paths.feature:153 | pass / ✓ / 1.0 | pass / ✗ / 0.875 |
| v2algodclient_responses.feature:25 | pass / ✗ / 0.929 | pass / ✗ / 0.929 |
| v2indexerclient_paths.feature:79 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| v2indexerclient_responses.feature:35 | pass / ✗ / 0.88 | pass / ✗ / 0.88 |


## Hạn mức ChatGPT Plus
- **21:04 ngày 18/11: dùng 1 lượt "Full reset (Weekly + 5 hr)"** (lượt hết hạn 1/12; còn 2 lượt, hết hạn 2/12 và 13/12). Lượt reset cũng đặt lại mốc khung tuần: **reset tuần tiếp theo là 21:04 ngày 25/11**.
- Sau reset, khoảng 58 lượt python-docx dùng hết khung 5 giờ (11% → 99%) và 15% khung tuần: **khoảng 1,7% khung 5 giờ và 0,26% khung tuần mỗi lượt**, cao hơn ước tính trước (0,5%). Khung 5 giờ, không phải khung tuần, là giới hạn khi sinh liên tục.
- 15:42: lần chạm hạn mức 5 giờ đầu tiên. Cơ chế cách ly chạy đúng: instance bị chặn được ghi vào `quota_events.tsv`, không tính là lỗi sinh test, và được sinh lại. Đã sửa lỗi `rate_limits` rỗng khiến script chờ mặc định 30 phút.

## Dự kiến
- **Sinh test:** 2 lượt cuối chạy lúc 02:06 ngày 19/11.
- **Đánh giá:** còn 7 chunk-nhánh algorand-sdk (khoảng 2,5 giờ mỗi chunk, xong khoảng 16:00 ngày 19/11), sau đó 12 chunk-nhánh python-docx (nhanh).
- **E1 xong khoảng tối 19/11.** Khung tuần hiện tại (đến 25/11) còn khoảng 85%, đủ cho A+, các lượt lặp và một phần E2.

## Việc còn mở
- `quota.tsv` chưa ghép được một số phiên Codex với instance (một phần do dừng chunk c04 giữa chừng). Sẽ đối soát trước khi tính mức tốn trung bình cho báo cáo.
- Sau E1 còn E1+ (A+), các lượt lặp và E2 theo PLAN §5.
