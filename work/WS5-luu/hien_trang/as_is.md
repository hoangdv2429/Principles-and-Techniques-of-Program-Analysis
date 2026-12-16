# BG-07 · Quy trình hiện tại (AS-IS), từ yêu cầu khách hàng tới UT code

Người làm: Ngô Văn Tấn Lưu · 11/12/2026, sửa 13/12/2026 theo trả lời bổ sung của Hoàng · Giao ở issue #41 (Hoàng chuyển từ Hào sang Lưu).

Nguồn, chỉ ba nguồn sau:
- **Biên bản [B]:** `work/WS1-hoang/phong_van/bien_ban_phong_van.md` §4 và §6 (lời người được phỏng vấn, buổi 09/12/2026).
- **Slide [S1]:** `Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx` slide 3, 4 và 32 (mô tả quy trình do nhóm viết ở báo cáo tiến độ lần 1, biên bản §4 dẫn tới). Đây **không phải** lời người được phỏng vấn.
- **Trả lời bổ sung [H]:** Hoàng trả lời 4 câu Lưu hỏi về các điểm chưa rõ của hình này (tin nhắn, 13/12/2026). Câu hỏi và trả lời chép ở mục "Trả lời bổ sung" cuối file. [H] là hiểu biết nội bộ của thành viên nhóm đang làm việc tại bộ phận, cũng là người phỏng vấn; **không phải lời P1**. Biên bản đã có tiền lệ cùng loại (§3: "Hoàng xác nhận đơn vị là ngày công", 09/12). P1 trả lời câu hỏi bổ sung ngày 14/12 (câu 1, 5, 7; biên bản §8). Không câu nào hỏi về 4 điểm [H] của hình này, nên hình giữ nguồn [H]; không có chỗ nào cần sửa (Lưu đối chiếu 14/12).

Chỗ ba nguồn không nói thì ghi "nguồn không nêu", không tự thêm bước.

## Luồng AS-IS

```mermaid
flowchart LR
    RF[RF<br/>yêu cầu khách hàng] --> BRD
    subgraph CC[Công cụ BA tạo sinh]
        BRD[BRD / SRS]
        BD[BD<br/>thiết kế cơ bản]
        DD[DD + đặc tả UT]
    end
    BRD --> R1{Review<br/>BA lead → TL → khách hàng}
    R1 -->|đạt| BD
    BD --> R2{Review<br/>BA lead → TL → khách hàng}
    R2 -->|đạt| DD
    DD --> R3{Review<br/>BA lead → TL → khách hàng}
    R3 -->|đạt| UT[UT code<br/>người làm kết hợp với AI]
    UT --> R4{Review UT code<br/>dev bước DD, tester,<br/>TL, khách hàng}
    R1 -. trả lại .-> BRD
    R2 -. trả lại .-> BD
    R3 -. trả lại .-> DD
    R2 -. tuỳ mức ảnh hưởng .-> BRD
    R3 -. tuỳ mức ảnh hưởng .-> BD
```

Ký hiệu: cùng kiểu với luồng TO-BE của Hào (`work/WS4-hao/khao_sat/to_be.md`), để đặt cạnh nhau trong chương 1.
- Khung "Công cụ BA tạo sinh" là phần công cụ sinh tài liệu. UT code nằm ngoài khung vì công cụ chưa sinh code hay test [S1 slide 3, 32].
- Hình thoi là vòng review. Mỗi tài liệu review xong mới sang bước kế tiếp [H câu 1].
- Mũi tên chấm là tài liệu bị trả lại: về bước vừa làm, hoặc ngược về các bước trước nữa, tuỳ mức ảnh hưởng [H câu 2]. Hình vẽ ví dụ một bước lùi; tài liệu có thể lùi xa hơn.
- Thứ tự BA lead → TL → khách hàng lấy từ slide 4; biên bản §4 chỉ kể ba người.
- UT code qua vòng review riêng: dev của bước DD, tester, TL và khách hàng [H câu 3]. Nguồn không nêu thứ tự của bốn người này, và UT code bị trả lại thì quay về đâu.

Không có bước kiểm riêng đặc tả UT so với điều kiện nghiệm thu: việc này nằm trong các vòng review (biên bản §4). Vì vậy, ngoài vòng review, hình không có hộp kiểm nào giữa đặc tả UT và UT code.

## Bảng các bước

| # | Bước | Ai làm | Công cụ | Đầu ra | Nguồn |
|---|---|---|---|---|---|
| 1 | Yêu cầu khách hàng | Khách hàng | nguồn không nêu | RF (tài liệu yêu cầu của khách hàng) | [S1 slide 4, 32] |
| 2 | Sinh tài liệu yêu cầu | Mỗi bước do một team và một bộ phận phụ trách [S1 slide 4]; người làm kết hợp với AI [B §4] | Công cụ BA tạo sinh | BRD, SRS | [S1 slide 3, 32] |
| 3 | Thiết kế cơ bản | như bước 2 | Công cụ BA tạo sinh | BD | [S1 slide 3, 4, 32] |
| 4 | Thiết kế chi tiết và đặc tả UT | như bước 2 | Công cụ BA tạo sinh | DD, đặc tả UT (mô tả ca kiểm thử, chưa phải code test) | [S1 slide 3, 4, 32] |
| 5 | Review mỗi tài liệu (sau bước 2, 3, 4) | BA lead → TL → khách hàng | nguồn không nêu | Tài liệu đạt thì sang bước kế tiếp; bị trả lại thì về bước vừa làm hoặc các bước trước, tuỳ mức ảnh hưởng | người review: [B §4]; thứ tự người review: [S1 slide 4]; review xong mới sang bước sau: [H câu 1]; trả lại: [H câu 2] |
| 6 | Viết UT code | Người làm kết hợp với AI (viết tay và dùng AI) | Trợ lý lập trình AI, kho mã nguồn | UT code | [B §4; H câu 4]; công cụ BA chưa sinh code hay test: [S1 slide 3, 32] |
| 7 | Review UT code | Dev của bước DD, tester, TL, khách hàng | nguồn không nêu | nguồn không nêu | [H câu 3] |

Biên bản §4 kể công cụ chung cho cả quy trình (hệ thống quản lý công việc, kho mã nguồn, trợ lý lập trình AI) và "người làm kết hợp với AI", không gắn với từng bước. Bảng đặt trợ lý lập trình AI và kho mã nguồn ở bước 6 vì đó là bước duy nhất có code; hệ thống quản lý công việc dùng ở bước nào thì nguồn không nêu.

## Bối cảnh

- Bộ phận đang trong giai đoạn phát triển và chuyển đổi, ưu tiên làm được trước, chưa tính tới đánh giá chất lượng đầu ra (biên bản §6).
- Quy trình đang triển khai, chưa được ứng dụng chính thức; lịch baseline tuỳ theo dự án (slide 4).
- Chỉ có 1 buổi phỏng vấn, nội dung về công cụ chủ yếu từ 1 người; không khái quát cho cả bộ phận (biên bản §1, §7).

## Điểm chưa rõ

Hào đã đối chiếu bản 11/12 ngày 12/12/2026 (`work/WS4-hao/khao_sat/doi_chieu_as_is.md` §3): không có điểm nào cần sửa. Bản 13/12 thêm các ý từ trả lời bổ sung [H]; các điểm còn lại:

- Slide 3 và 32 có bước BRD/SRS, slide 4 chỉ vẽ RF → BD → DD. Hình theo slide 3 và 32.
- Thứ tự review UT code giữa dev bước DD, tester, TL và khách hàng: nguồn không nêu.
- UT code bị trả lại khi review thì quay về đâu: nguồn không nêu, nên hình không vẽ mũi tên quay lại từ vòng review UT code.
- Biên bản §2 câu 3 có vòng lỗi phát hiện ở IT/ST rồi bổ sung ngược vào UT. Phần này nằm sau UT code, ngoài phạm vi hình này. **Hào quyết 12/12/2026:** không vẽ vào hình nào; giữ ở chữ chương 1 mục 1.4 và ghi là giới hạn trong `to_be.md` (`work/WS4-hao/khao_sat/doi_chieu_as_is.md` §2).

## Trả lời bổ sung [H]

Lưu gửi 4 câu hỏi ngày 13/12/2026; Hoàng trả lời cùng ngày. Câu trả lời chép nguyên văn.

| # | Câu hỏi | Trả lời của Hoàng |
|---|---|---|
| 1 | Mỗi tài liệu được review xong rồi mới sang bước kế tiếp, hay review song song với bước sau? | "Review xong mới qua kế tiếp" |
| 2 | Khi tài liệu bị trả lại lúc review thì quay về bước nào? | "Tài liệu review bị trả về tuỳ theo độ ảnh hưởng có thể đi ngược từ step bị trả về quay ngược về step trước đó và trước đó nữa." |
| 3 | UT code có qua vòng review BA lead → TL → khách hàng như các tài liệu không? | "Có, nhưng lúc đó là dev step DD + tester + TL + khách." |
| 4 | Từ đặc tả UT, người làm viết UT code thế nào (dùng trợ lý lập trình AI, viết tay, hay kết hợp)? | "Kết hợp." |
