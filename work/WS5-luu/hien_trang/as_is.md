# BG-07 · Quy trình hiện tại (AS-IS), từ yêu cầu khách hàng tới UT code

Người làm: Ngô Văn Tấn Lưu · 11/12/2026 · Giao ở issue #41 (Hoàng chuyển từ Hào sang Lưu).

Nguồn, chỉ hai nguồn sau:
- **Biên bản:** `work/WS1-hoang/phong_van/bien_ban_phong_van.md` §4 và §6 (lời người được phỏng vấn, buổi 09/12/2026).
- **Slide:** `Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx` slide 3, 4 và 32 (mô tả quy trình do nhóm viết ở báo cáo tiến độ lần 1, biên bản §4 dẫn tới). Đây **không phải** lời người được phỏng vấn.

Chỗ hai nguồn không nói thì ghi "biên bản không nêu", không tự thêm bước.

## Luồng AS-IS

```mermaid
flowchart LR
    subgraph CC[Công cụ BA tạo sinh]
        BRD[BRD / SRS] --> BD[BD<br/>thiết kế cơ bản]
        BD --> DD[DD + đặc tả UT]
    end
    RF[RF<br/>yêu cầu khách hàng] --> BRD
    DD --> UT[UT code<br/>người làm kết hợp với AI]
    subgraph RV[Vòng review mỗi tài liệu]
        R1[BA lead] --> R2[TL] --> R3[Khách hàng]
    end
    BRD -. review .-> RV
    BD -. review .-> RV
    DD -. review .-> RV
```

Ký hiệu: cùng kiểu với luồng TO-BE của Hào (`work/WS4-hao/khao_sat/to_be.md`), để đặt cạnh nhau trong chương 1. Khung "Công cụ BA tạo sinh" là phần công cụ sinh tài liệu; UT code nằm ngoài khung vì công cụ chưa sinh code hay test (slide 3, 32). Mũi tên chấm: mỗi tài liệu qua vòng review (slide 4); thứ tự review so với bước kế tiếp thì nguồn không nêu.

Không có bước kiểm riêng đặc tả UT so với điều kiện nghiệm thu: việc này nằm trong các bước review của BA lead, TL và khách hàng (biên bản §4). Vì vậy hình không có hộp kiểm nào giữa đặc tả UT và UT code.

## Bảng các bước

| # | Bước | Ai làm | Công cụ | Đầu ra | Nguồn |
|---|---|---|---|---|---|
| 1 | Yêu cầu khách hàng | Khách hàng | biên bản không nêu | RF (tài liệu yêu cầu của khách hàng) | slide 4, 32 |
| 2 | Sinh tài liệu yêu cầu | Mỗi bước do một team và một bộ phận phụ trách (slide 4); người làm kết hợp với AI (biên bản §4) | Công cụ BA tạo sinh | BRD, SRS | slide 3, 32 |
| 3 | Thiết kế cơ bản | như bước 2 | Công cụ BA tạo sinh | BD | slide 3, 4, 32 |
| 4 | Thiết kế chi tiết và đặc tả UT | như bước 2 | Công cụ BA tạo sinh | DD, đặc tả UT (mô tả ca kiểm thử, chưa phải code test) | slide 3, 4, 32 |
| 5 | Review mỗi tài liệu | BA lead → TL → khách hàng | biên bản không nêu | biên bản không nêu | người review: biên bản §4; thứ tự BA lead → TL → khách hàng: slide 4 (biên bản §4 kể ba người, không nêu thứ tự) |
| 6 | Viết UT code | Người làm kết hợp với AI | Trợ lý lập trình AI, kho mã nguồn | UT code | biên bản §4; công cụ BA chưa sinh code hay test: slide 3, 32 |

Biên bản §4 kể công cụ chung cho cả quy trình (hệ thống quản lý công việc, kho mã nguồn, trợ lý lập trình AI) và "người làm kết hợp với AI", không gắn với từng bước. Bảng đặt trợ lý lập trình AI và kho mã nguồn ở bước 6 vì đó là bước duy nhất có code; hệ thống quản lý công việc dùng ở bước nào thì biên bản không nêu.

## Bối cảnh

- Bộ phận đang trong giai đoạn phát triển và chuyển đổi, ưu tiên làm được trước, chưa tính tới đánh giá chất lượng đầu ra (biên bản §6).
- Quy trình đang triển khai, chưa được ứng dụng chính thức; lịch baseline tuỳ theo dự án (slide 4).
- Chỉ có 1 buổi phỏng vấn, nội dung về công cụ chủ yếu từ 1 người; không khái quát cho cả bộ phận (biên bản §1, §7).

## Điểm chưa rõ (để Hào đối chiếu với bảng mã hoá và hình TO-BE)

Hào đã đối chiếu ngày 12/12/2026 (`work/WS4-hao/khao_sat/doi_chieu_as_is.md` §3): không có điểm nào cần sửa trong hình. Các điểm "nguồn không nêu" dưới đây giữ nguyên tới khi có trả lời bổ sung từ bộ phận.

- Slide 3 và 32 có bước BRD/SRS, slide 4 chỉ vẽ RF → BD → DD. Hình theo slide 3 và 32.
- Tài liệu được review xong rồi mới sang bước kế tiếp, hay review song song: nguồn không nêu.
- Tài liệu bị trả lại khi review thì quay về đâu: nguồn không nêu, nên hình không vẽ mũi tên quay lại.
- UT code có qua vòng review BA lead → TL → khách hàng không: nguồn không nêu (slide 4 chỉ nói "mỗi tài liệu").
- UT code được viết từ đặc tả UT thế nào: nguồn không nêu.
- Biên bản §2 câu 3 có vòng lỗi phát hiện ở IT/ST rồi bổ sung ngược vào UT. Phần này nằm sau UT code, ngoài phạm vi hình này và ngoài nguồn issue #41 cho phép; Hào quyết có đưa vào hình TO-BE hay chương 1 không. **Hào quyết 12/12/2026:** không vẽ vào hình nào; giữ ở chữ chương 1 mục 1.4 và ghi là giới hạn trong `to_be.md` (`work/WS4-hao/khao_sat/doi_chieu_as_is.md` §2).
