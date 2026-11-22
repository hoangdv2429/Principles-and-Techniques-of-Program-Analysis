# TASK · Trần Tuấn Việt · WS6 máy chạy thứ hai và E2

Thư mục: `work/WS6-viet/` · Nhánh việc viết: `ws6-viet` · Nhánh lô chạy: `<lô>-zeki` (script tự tạo). Đọc `AGENTS.md` trước.

Ngoại lệ của quy tắc 1 và 4 trong `AGENTS.md`: Việt được chạy Codex và công cụ BA theo `HANDOFF.md`, được viết `results/Aplus2/README.md` và `results/DevBench/`.

Ngoại lệ quy tắc 1 (`AGENTS.md`), một lần: ngày 22/11 Hoàng giao AI trên máy chính đính chính `results/Aplus2/README.md` sau review MR #4, không đổi số liệu.

## Việc 1 · README cho A+ mẫu vừa (hạn 21/11)

- Đầu ra: `results/Aplus2/README.md`.
- Nội dung: cách chọn 45 instance và các feature; cấu hình (Codex 0.161.0, gpt-6.1-sol mức high cho sinh test, công cụ BA mức medium); thời gian chạy 20/11 11:03–17:20; 228 lượt gọi công cụ BA, số lượt lỗi; task A+ bằng task A cộng 1 fact ở cả 45 instance.
- Các con số trên lấy lại từ log trong `results/Aplus2/` (`timings.tsv`, `llm_calls.tsv`), không chép từ file này.
- Xong khi: người khác đọc README là chạy lại được lô này.

## Việc 2 · Chạy lô `aplus2r2` (hạn 21/11)

- Theo `HANDOFF.md`, chỉ sinh test (45 lượt). Không dùng lượt reset hạn mức.
- Script tự đẩy nhánh `aplus2r2-zeki`. Mở PR vào `main` cho nhánh đó.

## Việc 3 · Rà soát thiết kế E2 (hạn 22/11, nên làm trước Việc 4)

Làm trước khi chạy lô `e2`: nếu thiết kế cần sửa thì chưa tốn hạn mức.

- Đầu vào: `results/E2/README.md` và các file đóng gói lô E2. Không mở kết quả chấm E2 (`AGENTS.md`, quy tắc 7).
- Kiểm tra:
  1. Ba điều kiện chọn mutant trong README, kiểm lại trên ít nhất 5 instance.
  2. Mở workspace của vài instance, xác nhận lỗi đã cài nằm trong phần code mà agent nhánh B nhìn thấy.
  3. 16/30 mutant là kiểu đổi giá trị trả về thành None. Loại lỗi này dễ nhận ra, nên tỷ lệ chép lỗi đo được có thể thấp hơn thực tế. Nhận xét có cần cân lại phân bố không.
- Đầu ra: `work/WS6-viet/e2-review.md`, ghi rõ chỗ đồng ý, chỗ đề nghị sửa, và bằng chứng (instance, file, dòng).
- Phần Việt tự quyết, không giao cho AI: kết luận đồng ý hay đề nghị sửa.
- Xong khi: Hoàng đã đọc và chốt có sửa thiết kế hay không.

## Việc 4 · Chạy lô `e2` (sau Việc 3)

- Theo `HANDOFF.md`, chỉ sinh test (30 lượt). Script tự đẩy `e2-zeki`. Mở PR vào `main`.

## Việc 5 · Công cụ BA cho DevBench (khi Hào gửi đầu vào)

- Đầu vào: `work/WS4-hao/intake/<repo>.md`.
- Chạy công cụ BA cùng cách và cùng cấu hình như A+ (`tools/aplus/pipeline.sh`, mức medium).
- Đầu ra: `results/DevBench/masterba/<repo>/` và `llm_calls.tsv`, `timings.tsv` của lần chạy. Báo Hào khi xong.

## Việc 6 · Slide M2 (hạn 24/11)

- 1–2 slide và lời nói khoảng 2–3 phút: chạy trên máy thứ hai, thiết kế E2. Đặt ở `work/WS6-viet/m2/`. Gọi công cụ là "công cụ BA tạo sinh".

## Sản phẩm cuối

`work/WS6-viet/README.md` liệt kê các sản phẩm trên, ngày làm, và phần nào dùng AI.
