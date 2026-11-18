# Tiến độ E1 (A so với B) — cập nhật 18/11/2026 15:25

## Đã xong
- **Mẫu:** 180 instance (python-docx 123, algorand-sdk 57), phân tầng theo feature, seed 20261118.
- **Kiểm tra view B: 180/180 đạt.** gt_tests lỗi trên TH, đạt trên view B và trên mã gốc, mỗi instance có ≥1 scenario chạy thật. Lệnh kiểm tra phải sửa hai lần (xem README.md); các lần lỗi đều do lệnh kiểm tra, không do view B.
- **Model:** cả nhánh A và B đều chạy Codex 0.161.0 + gpt-6.1-sol, reasoning high, ChatGPT Plus, đủ mutant.

## Sinh test: 88/360 lượt
| Nhánh | Đã có | Ghi chú |
|---|---|---|
| A | 48/180 | algorand-sdk c01–c04 xong, c05 đang chạy |
| B | 40/180 | algorand-sdk c01–c04 xong |

Đã sinh hết algorand-sdk c01–c04 cho cả hai nhánh. Prediction được sao lưu tại `predictions/`.

## Đánh giá có mutation
| Chunk | Trạng thái | Kết quả |
|---|---|---|
| A algorand-sdk c01 | xong (3 giờ 28 phút) | Pass 9/10, KillComplete 5/10, 1 assertion_failure |
| B algorand-sdk c01 | đang chạy, 885/1543 cặp test–mutant | — |

Số liệu mới có từ một chunk của một nhánh, **chưa so sánh A và B được**.

## Hạn mức ChatGPT Plus
- Khung tuần đã dùng 70% (50% lúc bắt đầu E1). Reset lúc 12:33 ngày 21/11.
- Mỗi lượt algorand-sdk tốn khoảng 1,4% khung 5 giờ và 0,25% khung tuần, nhiều hơn mức của pilot (1,1% và 0,17%).
- Có 1 lần tự dừng chủ động: khung 5 giờ lên 96% lúc 12:38, script chờ đến 15:02 rồi chạy tiếp. Chưa lần nào chạm hạn mức thật.
- Chênh lệch 96% so với ngưỡng 90% là vì script chỉ kiểm tra hạn mức trước mỗi chunk.

## Dự kiến
- **Sinh test:** khung tuần còn đủ khoảng 105 lượt nữa trước ngưỡng 97%. Sau đó script chờ đến 21/11 12:33 rồi làm nốt khoảng 165 lượt. Phần sinh test xong khoảng 21–22/11.
- **Đánh giá:** khoảng 3,5 giờ mỗi chunk algorand-sdk. Còn khoảng 37 giờ cho algorand-sdk; python-docx nhanh hơn nhiều.
- **E1 xong khoảng 22–23/11**, kịp trước 29/11.

## Việc còn mở
- `quota.tsv` chưa ghép được một số phiên Codex với instance (một phần do dừng chunk c04 giữa chừng). Sẽ đối soát trước khi tính mức tốn trung bình cho báo cáo.
- Sau E1 còn E1+ (A+), các lượt lặp và E2 theo PLAN §5.
