# Tiến độ E1 (A so với B) — cập nhật 18/11/2026 16:10

## Đã xong
- **Mẫu:** 180 instance (python-docx 123, algorand-sdk 57), phân tầng theo feature, seed 20261118.
- **Kiểm tra view B: 180/180 đạt.** gt_tests lỗi trên TH, đạt trên view B và trên mã gốc, mỗi instance có ≥1 scenario chạy thật. Lệnh kiểm tra phải sửa hai lần (xem README.md); các lần lỗi đều do lệnh kiểm tra, không do view B.
- **Model:** cả nhánh A và B đều chạy Codex 0.161.0 + gpt-6.1-sol, reasoning high, ChatGPT Plus, đủ mutant.

## Sinh test: 128/360 lượt
| Nhánh | Đã có | Ghi chú |
|---|---|---|
| A | 71/180 | algorand-sdk xong 57/57; python-docx c01 có 14/21, 7 instance chờ hạn mức |
| B | 57/180 | algorand-sdk xong 57/57 |

**algorand-sdk đã sinh xong cho cả hai nhánh.** Prediction được sao lưu tại `predictions/`.

## Đánh giá có mutation
| Chunk | Trạng thái | Kết quả |
|---|---|---|
| A algorand-sdk c01 | xong (3 giờ 28 phút) | Pass 9/10, KillComplete 5/10, 1 assertion_failure |
| B algorand-sdk c01 | 1.239/1.543 cặp test–mutant, xong khoảng 16:45 | — |

Còn 10 chunk algorand-sdk, mỗi chunk khoảng 3,5 giờ. Số liệu mới có từ một chunk của một nhánh, **chưa so sánh A và B được**.

## Hạn mức ChatGPT Plus
- **15:42: lần đầu chạm hạn mức 5 giờ thật** (chunk python-docx c01 bắt đầu khi khung đã dùng 89%, dưới ngưỡng tự dừng 90%).
  - Cơ chế xử lý chạy đúng: 7 instance bị chặn được ghi vào `quota_events.tsv`, không tính là lỗi sinh test (generation failure), và sẽ được sinh lại.
  - Đã sửa một lỗi: phiên bị chặn trả `rate_limits` rỗng, khiến script chờ mặc định 30 phút thay vì đến giờ reset thật. Giờ script chờ đúng đến 20:04.
- Khung tuần đã dùng 80% (50% lúc bắt đầu E1). Reset lúc 12:33 ngày 21/11.
- Mức tốn mỗi lượt: algorand-sdk khoảng 1,5% khung 5 giờ và 0,25% khung tuần; python-docx khoảng 0,5% và 0,1%. Cao hơn pilot.
- **Mỗi khung 5 giờ chỉ đủ khoảng 60 lượt algorand-sdk hoặc 70–80 lượt python-docx.**

## Dự kiến
- **Sinh test:** còn 232 lượt, toàn python-docx. Khung tuần còn khoảng 17% đến ngưỡng 97%, đủ khoảng 150 lượt python-docx (19–20/11). Phần còn lại chạy sau khi reset lúc 12:33 ngày 21/11.
- **Đánh giá:** algorand-sdk còn khoảng 35 giờ (đến khoảng 20/11); python-docx nhanh, khoảng 20 giây mỗi instance.
- **E1 xong khoảng 21–22/11**, kịp trước 29/11. Sau đó là A+, các lượt lặp và E2, cũng cần hạn mức tuần mới.

## Việc còn mở
- `quota.tsv` chưa ghép được một số phiên Codex với instance (một phần do dừng chunk c04 giữa chừng). Sẽ đối soát trước khi tính mức tốn trung bình cho báo cáo.
- Sau E1 còn E1+ (A+), các lượt lặp và E2 theo PLAN §5.
