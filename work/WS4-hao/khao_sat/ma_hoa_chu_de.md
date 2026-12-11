# BG-07 · Mã hoá chủ đề từ biên bản phỏng vấn

Người làm: Đoàn Chính Hào · Khung dựng 07/12/2026; bảng mã định trước 09/12/2026; Bảng 1 điền 11/12/2026 · AI (Claude Code) dựng khung, đề xuất mã định trước và đối chiếu vị trí cho Bảng 1 theo `BAN_GIAO.md` BG-07; Hào duyệt và tự gán mã (Bảng 2, 3).

**Trạng thái: đã có biên bản, chờ Hào gán mã.** Biên bản ẩn danh: `work/WS1-hoang/phong_van/bien_ban_phong_van.md` (gọi tắt [B]). Hoàng phỏng vấn **một buổi chung** ngày 09/12/2026 với 2 người: P1 là người phát triển chính công cụ, trả lời phần lớn; P2 tập trung kiểm thử giao diện và đề nghị nhóm làm việc với P1 về công cụ [B §1]. Câu trả lời ghi chung cho buổi, không tách theo người. Biên bản là ghi chép của Hoàng, **không có câu trích nguyên văn** [B §6]. P1 đồng ý cho dùng nội dung ẩn danh. Không phỏng vấn thêm (BAN_GIAO BG-07).

## Quy tắc

- Chỉ dùng biên bản ẩn danh của Hoàng. Không ghi tên công ty, tên người, tên dự án, tên công cụ (quy tắc 9). Người được phỏng vấn gọi là P1, P2.
- Đơn vị mã hoá là một ý trong biên bản, ghi vị trí dạng [B §mục câu/dòng]. Biên bản đã được tách sẵn thành 27 đơn vị U01–U27 ở phụ lục cuối file (chép nguyên chữ, script kiểm từng đoạn có trong biên bản); Hào được gộp hoặc tách lại nếu thấy cần, ghi lý do. Trích đúng chữ của biên bản; vì biên bản là ghi chép diễn đạt lại, báo cáo không gọi đó là lời nguyên văn của người được phỏng vấn.
- Câu biên bản không trả lời thì ghi "không có", không suy đoán.
- **Mã hoá do Hào làm tay** (giống quy tắc 8 với phần mã hoá: AI không gán mã thay). AI chỉ được dựng bảng và kiểm định dạng.
- Báo cáo ghi rõ: 1 buổi, 2 người, nội dung về công cụ chủ yếu từ 1 người (P1); dữ liệu là ghi chép của người phỏng vấn, không phải bản ghi nguyên văn; một người mã hoá, không có số đồng thuận; không khái quát cho cả bộ phận.

## Cách mã hoá

Theo các bước phân tích chủ đề của Braun và Clarke (2006): đọc làm quen → gán mã ban đầu → gom mã thành chủ đề → rà lại chủ đề với biên bản → đặt tên và định nghĩa chủ đề → viết. Mã gán theo câu hoặc đoạn; một đoạn có thể mang nhiều mã. (Cần thêm mục `braun2006thematic` vào `refs.bib`: báo Hiền, BG-06.)

## Bảng 1. Biên bản trả lời được câu hỏi nào (câu hỏi giảng viên gợi ý, BAN_GIAO BG-07)

AI đối chiếu vị trí, Hào duyệt cột "Biên bản trả lời?". Biên bản ghi chung cho buổi nên không có cột theo từng người.

| # | Câu hỏi | Biên bản trả lời? | Vị trí | Ghi chú | Duyệt |
|---|---|---|---|---|---|
| Q1 | Ai viết đặc tả UT, mất bao lâu cho một màn hình hoặc module | `co` | [B §2 câu 1]; [B §3] dòng thời gian viết đặc tả UT và UT code; [B §4] "Ai làm" | Thời gian trả lời theo đơn vị tuần cho mỗi màn hình và ngày công cho mỗi UT; không có số đo | |
| Q2 | Tỷ lệ ca UT bị reviewer sửa | `co` | [B §2 câu 2]; [B §3] dòng tỷ lệ sửa | Là ước lượng, không có số đo | |
| Q3 | Lỗi nào thường lọt qua UT | `co` | [B §2 câu 3] | Số lỗi lọt trong 3 tháng: chưa đo [B §3] | |
| Q4 | Đặc tả UT do công cụ sinh đang được dùng thế nào | `co` | [B §2 câu 4] | Công cụ dùng ở 1 dự án nội bộ [B §3] | |
| Q5 | Cần bằng chứng gì để tin test do agent sinh | `co` | [B §2 câu 5] | Trả lời là bộ phận chưa làm phần này; hiện dựa vào chạy đạt và độ phủ | |
| Q6 | Chi phí chờ và token bao nhiêu là chấp nhận được | `mot_phan` | [B §2 câu 6] | Trả lời là chưa ước tính, nêu lý do; không có ngưỡng. Có thể nhờ Hoàng hỏi lại cùng lúc gửi gói BG-10 | |

Giá trị cột "Biên bản trả lời?": `co` (có câu trả lời cho câu hỏi), `mot_phan` (có trả lời nhưng không cho thông tin câu hỏi cần), `khong`. Biên bản tự ghi "Câu 1–6 đều có trả lời" [B §7]; Q6 xếp `mot_phan` vì câu hỏi cần một mức chấp nhận được mà câu trả lời chưa có.

## Bảng 2. Bảng mã

**Mã định trước (diễn dịch).** AI soạn ngày 09/12/2026 từ 6 câu hỏi ở Bảng 1, 4 cổng của bộ kiểm chứng (`to_be.md`) và RQ4, khi chưa đọc biên bản. AI đề xuất, Hào duyệt từng mã (cột "Duyệt"). **Giới hạn về thời điểm:** bảng được commit ngày 10/12/2026 lúc 22:26 (`4bec7ac`), sau khi biên bản đã gộp vào `main` (10/12/2026 lúc 08:35, PR #34), nên lịch sử git không chứng minh độc lập được rằng mã có trước dữ liệu. Báo cáo ghi đúng như vậy. *[Hào điền: khi commit `4bec7ac` Hào đã đọc biên bản chưa?]*

**Mã quy nạp.** Ý trong biên bản không khớp mã nào ở dưới thì Hào đặt mã mới, tên bắt đầu bằng `M_`, ghi ngày thêm. Không sửa định nghĩa mã định trước sau khi đọc biên bản; nếu cần thì thêm mã mới và ghi lý do. Mã định trước không có đoạn nào trong biên bản thì để trống cột đoạn biên bản, không xoá.

| Mã | Định nghĩa (một câu) | Câu hỏi, cổng | Duyệt | Đơn vị (U..) | Ai nói (P1, P2, chung) |
|---|---|---|---|---|---|
| **A. Hiện trạng** | | | | | |
| `A1_nguoi_viet_ut` | Ai viết đặc tả UT và UT hiện nay: người, công cụ, hay người sửa đầu ra của công cụ | Q1 | | | |
| `A2_cong_suc_ut` | Thời gian hoặc công sức viết đặc tả UT hay UT cho một màn hình hoặc module, có số hay chỉ ước lượng | Q1 | | | |
| `A3_review_sua` | Ca UT bị reviewer sửa hoặc bỏ: tần suất, loại sửa, lý do | Q2 | | | |
| `A4_loi_lot` | Loại lỗi lọt qua UT và bị phát hiện ở bước sau | Q3 | | | |
| **B. Cách dùng công cụ** | | | | | |
| `B1_dung_dac_ta` | Đặc tả UT do công cụ sinh được đưa vào bước nào của quy trình, ai dùng | Q4 | | | |
| `B2_sua_dau_ra` | Người dùng sửa, bổ sung hay bỏ đầu ra của công cụ trước khi dùng | Q4; cổng 1 | | | |
| `B3_cho_chua_ro` | Cách bộ phận xử lý chỗ yêu cầu mơ hồ hoặc câu hỏi mở của công cụ: ai trả lời, khi nào | Q4; cổng 1 | | | |
| **C. Niềm tin vào test** | | | | | |
| `C1_bang_chung_tin` | Bằng chứng người được phỏng vấn cần để tin một test do agent sinh (chạy đạt, độ phủ, bắt lỗi, người đọc lại…) | Q5; cổng 3, 4 | | | |
| `C2_chan_hay_bao` | Cổng kiểm tra nên chặn hay chỉ cảnh báo, và ai được bỏ qua cảnh báo | Q5; cả 4 cổng | | | |
| `C3_vai_tro_review` | Vai trò người review khi test do agent sinh: đọc hết, đọc ca bị cảnh báo, hay không đọc | Q5; cổng 3, 4 | | | |
| `C4_nghi_ngai` | Lo ngại cụ thể về test do agent sinh (test chỉnh theo code sai, test đạt mà không kiểm gì…) | Q5; cổng 3, 4 | | | |
| **D. Chi phí** | | | | | |
| `D1_chi_phi_chap_nhan` | Mức thời gian chờ và token được coi là chấp nhận được, có ngưỡng hay không | Q6 | | | |
| `D2_so_voi_lam_tay` | So sánh chi phí của công cụ và agent với làm tay | Q6; RQ4 | | | |
| **E. Áp dụng** | | | | | |
| `E1_rao_can` | Điều cản trở đưa công cụ và test do agent sinh vào quy trình (bảo mật, định dạng tài liệu, công cụ hiện có…) | RQ4 | | | |
| `E2_dau_vao_that` | Khác biệt giữa tài liệu yêu cầu thật của bộ phận và đầu vào thí nghiệm (kịch bản Gherkin, PRD) | chương 1 mục 1.6 | | | |
| **Mã quy nạp** (thêm khi mã hoá) | | | | | |
| | | | | | |

## Bảng 3. Chủ đề

| Chủ đề | Định nghĩa | Gồm các mã | Số đoạn | Dùng cho (AS-IS, TO-BE cổng nào, RQ4, chương 1) |
|---|---|---|---|---|
| | | | | |

## Việc còn lại

- [ ] Hào duyệt Bảng 1 và từng mã định trước (cột "Duyệt").
- [ ] Hào đọc biên bản, **tự gán mã tay**: điền cột "Mã" của phụ lục (U01–U27), rồi ghi các đơn vị vào cột "Đơn vị" của Bảng 2 (thêm mã `M_` nếu cần), gom thành chủ đề ở Bảng 3. AI không gán mã.
- [ ] Đối chiếu Bảng 3 với hình AS-IS của Lưu (`work/WS5-luu/hien_trang/as_is.md`) và TO-BE (`to_be.md`); ghi kết quả ở mục 3 của `doi_chieu_as_is.md` (điều kiện đóng issue #41).
- [ ] Số liệu hiện trạng là việc của Lưu (`work/WS5-luu/hien_trang/`); ở đây chỉ trích dẫn, không đếm lại.

## Phụ lục. Đơn vị mã hoá (biên bản tách theo ý)

AI (Claude Code) tách biên bản thành từng ý ngày 11/12/2026 và chép nguyên chữ; mỗi đoạn được script kiểm là có đúng trong biên bản. **AI không gán mã: cột "Mã" để trống cho Hào.** Một đơn vị có thể mang nhiều mã; đơn vị không khớp mã nào thì đặt mã `M_`. Biên bản ghi chung cho buổi, nên trừ U01, U02 (vai trò P1, P2), cột "Ai nói" ở Bảng 2 là "chung".

| Đơn vị | Vị trí [B] | Đoạn biên bản (chép nguyên) | Mã (Hào gán) |
|---|---|---|---|
| U01 | §1 P1 | Người phát triển chính công cụ BA tạo sinh, phụ trách bộ phận phát triển AI từ đầu | |
| U02 | §1 P2 | đề nghị nhóm làm việc với P1 về công cụ vì P1 là người phát triển | |
| U03 | §2 câu 1 | Tuỳ độ dài và quy mô dự án: chia thành các nhóm phát triển, theo các giai đoạn của quy trình công cụ. | |
| U04 | §2 câu 1 | Mỗi màn hình tính theo tuần; màn hình quan trọng hoặc cần sửa cách xử lý dữ liệu có thể tới cả tháng nếu phát sinh lỗi hay thay đổi mô tả. | |
| U05 | §2 câu 2 | Phụ thuộc dự án và chất lượng nhân sự; thường dưới 10% sau khi review với khách hàng (ước lượng). | |
| U06 | §2 câu 3 | Edge case bị bỏ sót, hoặc các trường hợp kiểu fuzzy test bị bỏ sót ở UT, thường phát hiện ở IT và ST, rồi bổ sung ngược lại vào UT. | |
| U07 | §2 câu 3 | Lỗi không chỉ nằm trong một module mà là lệch cách hiểu nghiệp vụ giữa các module. | |
| U08 | §2 câu 4 | Trong quy trình hiện tại, đặc tả UT được kỳ vọng là tài liệu để người đọc review: nêu UT dùng để làm gì, mô tả luồng nghiệp vụ và các hành vi cần kiểm. | |
| U09 | §2 câu 5 | Bộ phận chưa làm phần này. | |
| U10 | §2 câu 5 | Hiện chỉ dựa vào chạy đạt (pass) và độ phủ (coverage), chưa đánh giá thế nào là một bộ UT chất lượng. | |
| U11 | §2 câu 6 | Chưa ước tính, vì công ty đang triển khai dần hạ tầng token nội bộ. | |
| U12 | §3 dòng 1 | Dự án nội bộ của bộ phận, phục vụ chính việc phát triển công cụ | |
| U13 | §3 dòng 2 | 3–8 ngày công cho mỗi UT | |
| U14 | §3 dòng 3 | Tính bằng tuần | |
| U15 | §3 dòng 4 | Khoảng 10% (ước lượng) | |
| U16 | §3 dòng 5 | Chưa đo | |
| U17 | §4 ý 1 | Các bước từ yêu cầu khách hàng tới UT code: không ghi trong buổi này | |
| U18 | §4 ý 2 | Ai làm: người làm kết hợp với AI. | |
| U19 | §4 ý 3 | Công cụ: hệ thống quản lý công việc, kho mã nguồn, trợ lý lập trình AI. | |
| U20 | §4 ý 4 | Review: BA lead, trưởng nhóm (TL) và khách hàng. | |
| U21 | §4 ý 5 | Kiểm đặc tả UT có đúng điều kiện nghiệm thu không: được xem trong mỗi bước review của những người trên; không có bước kiểm riêng. | |
| U22 | §5 ý 1 | Cả 4 cổng đều hữu ích để đánh giá chất lượng bộ UT đã sinh. | |
| U23 | §5 ý 2 | Người chạy: TL. | |
| U24 | §5 ý 2 | Có bước review của BA; kết quả đi ngược theo luồng cũ: BA → BA lead → TL → review với khách hàng. | |
| U25 | §5 ý 3 | Điều kiện đưa vào quy trình: khách hàng phải đồng ý dùng quy trình sản xuất mới. | |
| U26 | §6 ý 1 | Bộ phận đang trong giai đoạn phát triển và chuyển đổi, nên ưu tiên là làm được trước, chưa tính tới đánh giá chất lượng đầu ra. | |
| U27 | §6 ý 1 | Theo người được phỏng vấn, báo cáo của nhóm có giá trị tham khảo cao cho bộ phận. | |
