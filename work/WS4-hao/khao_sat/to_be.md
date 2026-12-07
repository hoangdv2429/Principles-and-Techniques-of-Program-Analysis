# BG-07 · Quy trình TO-BE với bộ kiểm chứng 4 cổng (khung)

Người làm: Đoàn Chính Hào · Khung dựng 07/12/2026 · AI (Claude Code) soạn khung từ tài liệu trong repo theo yêu cầu của Hào; Hào duyệt.

**Trạng thái: khung.** Các cột "ai chạy", "ngưỡng chặn", "xử lý ngoại lệ", "nghiệm thu" cần biên bản phỏng vấn (P1, P2) mới điền được. Cột "kỹ thuật" và "bằng chứng hiện có" lấy từ tài liệu đã có trong repo; số liệu không chép vào đây, chỉ dẫn nguồn.

Mỗi cổng ghi đúng các mục `BAN_GIAO.md` BG-07 yêu cầu: ai chạy, công cụ, ngưỡng chặn, kết quả đi đâu, xử lý ngoại lệ, cách bộ phận nghiệm thu. Cổng đánh số theo thứ tự trên thang kết quả, từ trái sang phải (`work/WS1-hoang/m2/dan_y_m2.md` mục 20).

## Luồng TO-BE (nháp)

```mermaid
flowchart LR
    YC[Tài liệu yêu cầu] --> BA[Công cụ BA tạo sinh<br/>BRD, SRS, thiết kế, đặc tả UT]
    BA --> C1{Cổng 1<br/>đặc tả}
    C1 -- ca đạt --> AG[Agent sinh test]
    C1 -- "cần xác nhận" --> HOI[Hỏi lại người viết yêu cầu]
    HOI --> BA
    AG --> C2{Cổng 2<br/>nối}
    C2 -- lỗi nối --> AG
    C2 -- chạy được --> C3{Cổng 3<br/>assertion}
    C3 -- test bị chỉnh theo code --> REV[Người review]
    C3 -- đạt --> C4{Cổng 4<br/>đạt → bắt lỗi}
    C4 -- mutant sống --> REV
    C4 -- không cảnh báo --> NT[Nghiệm thu, đưa vào bộ test]
    REV --> NT
```

Các nhánh "hỏi lại", "người review" là giả định của bản nháp; sửa theo biên bản.

## Bảng TO-BE theo cổng

| Mục | Cổng 1 · đặc tả | Cổng 2 · nối | Cổng 3 · assertion | Cổng 4 · đạt → bắt lỗi |
|---|---|---|---|---|
| Kiểm cái gì | Đặc tả UT có kiểm được và bám yêu cầu gốc không | Test sinh ra có gọi đúng framework/API, chạy được không | Assertion có bị chỉnh cho khớp code hiện có (kể cả code sai) không | Test đạt có bắt được lỗi không |
| Kỹ thuật (từ repo) | Checklist và truy vết đặc tả UT với yêu cầu gốc; ca biên, ca lỗi đánh dấu "cần xác nhận" | Chạy thử test trong sandbox; luật tĩnh cho bẫy đã biết | Chỉ dẫn "kịch bản là chuẩn, code có thể sai"; cờ test bị chỉnh | Chấm mutation chọn lọc, báo mutant sống theo vùng code |
| Công cụ | | | | |
| Ai chạy | *cần biên bản* | *cần biên bản* | *cần biên bản* | *cần biên bản* |
| Ngưỡng chặn | *cần biên bản* | *cần biên bản* | *cần biên bản* | *cần biên bản* (đề xuất của nhóm: cảnh báo khi có mutant sống, BAN_GIAO BG-08) |
| Kết quả đi đâu | | | | |
| Xử lý ngoại lệ | *cần biên bản* | *cần biên bản* | *cần biên bản* | *cần biên bản* |
| Nghiệm thu của bộ phận | *cần biên bản* | *cần biên bản* | *cần biên bản* | *cần biên bản* |
| Bằng chứng hiện có | `work/WS1-hoang/quan_sat/cong1.md` (*sau khi xem số*, trần lợi ích); case study DevBench: câu hỏi mở của công cụ không được mang xuống đặc tả UT (`work/WS4-hao/bao_cao/ch6_devbench.md`, *sau khi xem số*) | `quan_sat/cong2_algorand.md`, `quan_sat/sua_context_table.md` (*sau khi xem số*); xác nhận trên dữ liệu mới ở BG-09 | `work/WS1-hoang/y1-mo-rong/` (theo giao thức) | `quan_sat/cong4.md` (cách đo ghi trước, chỉ mô tả); xác nhận ở BG-09 |

Khi chép số vào báo cáo: số của cổng 1, cổng 2 (R2b) và sửa `context.table` ghi là *trần lợi ích sau khi xem số* (BAN_GIAO mục 6); số cổng 4 và cổng 2 trên dữ liệu mới lấy từ kết quả BG-09.

## Việc còn lại

- [ ] Có biên bản → điền các ô *cần biên bản*, sửa luồng cho khớp quy trình bộ phận mô tả.
- [ ] Vẽ hình AS-IS (`as_is.md`) từ biên bản, cùng ký hiệu với luồng TO-BE để đặt cạnh nhau trong chương 1.
- [ ] Đối chiếu chữ dùng cho cổng với `work/WS7-duy/dong_gop.md` (BG-04) khi Duy viết xong, để báo cáo dùng một tên cho mỗi cổng.
