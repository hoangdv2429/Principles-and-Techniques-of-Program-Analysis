# BG-07 · Mã hoá chủ đề từ biên bản phỏng vấn

Người làm: Đoàn Chính Hào · Khung dựng 07/12/2026; bảng mã định trước 09/12/2026; Bảng 1 điền 11/12/2026 · AI (Claude Code) dựng khung, đề xuất mã định trước và đối chiếu vị trí cho Bảng 1 theo `BAN_GIAO.md` BG-07; Hào duyệt. Từ 12/12/2026 AI đề xuất mã cho từng đơn vị ở phụ lục; Hào gán mã bằng tay, tham khảo đề xuất đó.

**Trạng thái: phụ lục, Bảng 2, Bảng 3 đã duyệt (12/12); còn đối chiếu với hình AS-IS.** Biên bản ẩn danh: `work/WS1-hoang/phong_van/bien_ban_phong_van.md` (gọi tắt [B]). Hoàng phỏng vấn **một buổi chung** ngày 09/12/2026 với 2 người: P1 là người phát triển chính công cụ, trả lời phần lớn; P2 tập trung kiểm thử giao diện và đề nghị nhóm làm việc với P1 về công cụ [B §1]. Câu trả lời ghi chung cho buổi, không tách theo người. Biên bản là ghi chép của Hoàng, **không có câu trích nguyên văn** [B §6]. P1 đồng ý cho dùng nội dung ẩn danh. Không phỏng vấn thêm (BAN_GIAO BG-07).

## Quy tắc

- Chỉ dùng biên bản ẩn danh của Hoàng. Không ghi tên công ty, tên người, tên dự án, tên công cụ (quy tắc 9). Người được phỏng vấn gọi là P1, P2.
- Đơn vị mã hoá là một ý trong biên bản, ghi vị trí dạng [B §mục câu/dòng]. Biên bản đã được tách sẵn thành 27 đơn vị U01–U27 ở phụ lục cuối file (chép nguyên chữ, script kiểm từng đoạn có trong biên bản); Hào được gộp hoặc tách lại nếu thấy cần, ghi lý do. Trích đúng chữ của biên bản; vì biên bản là ghi chép diễn đạt lại, báo cáo không gọi đó là lời nguyên văn của người được phỏng vấn.
- Câu biên bản không trả lời thì ghi "không có", không suy đoán.
- **Cách gán mã (đổi ngày 12/12/2026):** theo quy tắc 8 của `AGENTS.md`, AI đề xuất mã cho từng đơn vị kèm lý do, Hào duyệt và sửa tay từng mã ở cột "Hào duyệt" (giữ, sửa, hoặc bỏ). Trước đó phần này ghi là Hào làm tay (`DECISIONS.md` 11/12). Hào báo đã trao đổi việc đổi cách làm với Hoàng và nhóm ngày 12/12; **cần ghi vào `DECISIONS.md`** (Hoàng hoặc Duy). Báo cáo ghi rõ: mã do AI đề xuất, một người duyệt.
- Báo cáo ghi rõ: 1 buổi, 2 người, nội dung về công cụ chủ yếu từ 1 người (P1); dữ liệu là ghi chép của người phỏng vấn, không phải bản ghi nguyên văn; mã do AI đề xuất và một người duyệt, không có số đồng thuận; không khái quát cho cả bộ phận.

## Cách mã hoá

Theo các bước phân tích chủ đề của Braun và Clarke (2006): đọc làm quen → gán mã ban đầu → gom mã thành chủ đề → rà lại chủ đề với biên bản → đặt tên và định nghĩa chủ đề → viết. Mã gán theo câu hoặc đoạn; một đoạn có thể mang nhiều mã. (Cần thêm mục `braun2006thematic` vào `refs.bib`: báo Hiền, BG-06.)

## Bảng 1. Biên bản trả lời được câu hỏi nào (câu hỏi giảng viên gợi ý, BAN_GIAO BG-07)

AI đối chiếu vị trí, Hào duyệt cột "Biên bản trả lời?". Biên bản ghi chung cho buổi nên không có cột theo từng người.

| #   | Câu hỏi                                                         | Biên bản trả lời? | Vị trí                                                                         | Ghi chú                                                                                               | Duyệt     |
| --- | --------------------------------------------------------------- | ----------------- | ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------- | --------- |
| Q1  | Đặc tả UT do ai viết, mất bao lâu cho một màn hình hoặc module? | `co`              | [B §2 câu 1]; [B §3] dòng thời gian viết đặc tả UT và UT code; [B §4] "Ai làm" | Thời gian trả lời theo đơn vị tuần cho mỗi màn hình và ngày công cho mỗi UT; không có số đo           | Hào 12/12 |
| Q2  | Tỷ lệ ca UT bị reviewer sửa hoặc trả lại?                       | `co`              | [B §2 câu 2]; [B §3] dòng tỷ lệ sửa                                            | Là ước lượng, không có số đo                                                                          | Hào 12/12 |
| Q3  | Lỗi nào thường lọt qua UT, bị phát hiện ở IT/ST?                | `co`              | [B §2 câu 3]                                                                   | Số lỗi lọt trong 3 tháng: chưa đo [B §3]                                                              | Hào 12/12 |
| Q4  | Đặc tả UT do công cụ sinh đang được dùng thế nào?               | `co`              | [B §2 câu 4]                                                                   | Công cụ dùng ở 1 dự án nội bộ [B §3]                                                                  | Hào 12/12 |
| Q5  | Cần bằng chứng gì để tin test do agent sinh?                    | `co`              | [B §2 câu 5]                                                                   | Trả lời là bộ phận chưa làm phần này; hiện dựa vào chạy đạt và độ phủ                                 | Hào 12/12 |
| Q6  | Chi phí chờ và token bao nhiêu là chấp nhận được?               | `mot_phan`        | [B §2 câu 6]                                                                   | Trả lời là chưa ước tính, nêu lý do; không có ngưỡng. Có thể nhờ Hoàng hỏi lại cùng lúc gửi gói BG-10 | Hào 12/12 |

Giá trị cột "Biên bản trả lời?": `co` (có câu trả lời cho câu hỏi), `mot_phan` (có trả lời nhưng không cho thông tin câu hỏi cần), `khong`. Biên bản tự ghi "Câu 1–6 đều có trả lời" [B §7]; Q6 xếp `mot_phan` vì câu hỏi cần một mức chấp nhận được mà câu trả lời chưa có.

## Bảng 2. Bảng mã

**Mã định trước (diễn dịch).** AI soạn ngày 09/12/2026 từ 6 câu hỏi ở Bảng 1, 4 cổng của bộ kiểm chứng (`to_be.md`) và RQ4, khi chưa đọc biên bản. AI đề xuất, Hào duyệt từng mã (cột "Duyệt"). **Giới hạn về thời điểm:** bảng được commit ngày 10/12/2026 lúc 22:26 (`4bec7ac`), sau khi biên bản đã gộp vào `main` (10/12/2026 lúc 08:35, PR #34), nên lịch sử git không chứng minh độc lập được rằng mã có trước dữ liệu. Báo cáo ghi đúng như vậy. Hào đã đọc biên bản trước khi commit `4bec7ac`; bảng mã có thể chịu ảnh hưởng của biên bản, báo cáo ghi rõ giới hạn này.

**Mã quy nạp.** Ý trong biên bản không khớp mã nào ở dưới thì Hào đặt mã mới, tên bắt đầu bằng `M_`, ghi ngày thêm. Không sửa định nghĩa mã định trước sau khi đọc biên bản; nếu cần thì thêm mã mới và ghi lý do. Mã định trước không có đoạn nào trong biên bản thì để trống cột đoạn biên bản, không xoá.

| Mã                               | Định nghĩa (một câu)                                                                                          | Câu hỏi, cổng    | Duyệt     | Đơn vị (U..)       | Ai nói (P1, P2, chung) |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------- | ---------------- | --------- | ------------------ | ---------------------- |
| **A. Hiện trạng**                |                                                                                                               |                  |           |                    |                        |
| `A1_nguoi_viet_ut`               | Ai viết đặc tả UT và UT hiện nay: người, công cụ, hay người sửa đầu ra của công cụ                            | Q1               | Hào 12/12 | U03, U18           | chung                  |
| `A2_cong_suc_ut`                 | Thời gian hoặc công sức viết đặc tả UT hay UT cho một màn hình hoặc module, có số hay chỉ ước lượng           | Q1               | Hào 12/12 | U03, U04, U13, U14 | chung                  |
| `A3_review_sua`                  | Ca UT bị reviewer sửa hoặc bỏ: tần suất, loại sửa, lý do                                                      | Q2               | Hào 12/12 | U05, U15           | chung                  |
| `A4_loi_lot`                     | Loại lỗi lọt qua UT và bị phát hiện ở bước sau                                                                | Q3               | Hào 12/12 | U06, U07, U16      | chung                  |
| **B. Cách dùng công cụ**         |                                                                                                               |                  |           |                    |                        |
| `B1_dung_dac_ta`                 | Đặc tả UT do công cụ sinh được đưa vào bước nào của quy trình, ai dùng                                        | Q4               | Hào 12/12 | U08, U12           | chung                  |
| `B2_sua_dau_ra`                  | Người dùng sửa, bổ sung hay bỏ đầu ra của công cụ trước khi dùng                                              | Q4; cổng 1       | Hào 12/12 |                    |                        |
| `B3_cho_chua_ro`                 | Cách bộ phận xử lý chỗ yêu cầu mơ hồ hoặc câu hỏi mở của công cụ: ai trả lời, khi nào                         | Q4; cổng 1       | Hào 12/12 |                    |                        |
| **C. Niềm tin vào test**         |                                                                                                               |                  |           |                    |                        |
| `C1_bang_chung_tin`              | Bằng chứng người được phỏng vấn cần để tin một test do agent sinh (chạy đạt, độ phủ, bắt lỗi, người đọc lại…) | Q5; cổng 3, 4    | Hào 12/12 | U09, U10, U22      | chung                  |
| `C2_chan_hay_bao`                | Cổng kiểm tra nên chặn hay chỉ cảnh báo, và ai được bỏ qua cảnh báo                                           | Q5; cả 4 cổng    | Hào 12/12 |                    |                        |
| `C3_vai_tro_review`              | Vai trò người review khi test do agent sinh: đọc hết, đọc ca bị cảnh báo, hay không đọc                       | Q5; cổng 3, 4    | Hào 12/12 | U24                | chung                  |
| `C4_nghi_ngai`                   | Lo ngại cụ thể về test do agent sinh (test chỉnh theo code sai, test đạt mà không kiểm gì…)                   | Q5; cổng 3, 4    | Hào 12/12 |                    |                        |
| **D. Chi phí**                   |                                                                                                               |                  |           |                    |                        |
| `D1_chi_phi_chap_nhan`           | Mức thời gian chờ và token được coi là chấp nhận được, có ngưỡng hay không                                    | Q6               | Hào 12/12 | U11                | chung                  |
| `D2_so_voi_lam_tay`              | So sánh chi phí của công cụ và agent với làm tay                                                              | Q6; RQ4          | Hào 12/12 |                    |                        |
| **E. Áp dụng**                   |                                                                                                               |                  |           |                    |                        |
| `E1_rao_can`                     | Điều cản trở đưa công cụ và test do agent sinh vào quy trình (bảo mật, định dạng tài liệu, công cụ hiện có…)  | RQ4              | Hào 12/12 | U25, U26           | chung                  |
| `E2_dau_vao_that`                | Khác biệt giữa tài liệu yêu cầu thật của bộ phận và đầu vào thí nghiệm (kịch bản Gherkin, PRD)                | chương 1 mục 1.6 | Hào 12/12 |                    |                        |
| **Mã quy nạp** (thêm khi mã hoá) |                                                                                                               |                  |           |                    |                        |
| `M_cong_cu_hien_co` | Công cụ bộ phận đang dùng trong quy trình viết và quản lý UT | AS-IS | Hào 12/12 | U19 | chung |
| `M_luong_review` | Ai review đặc tả UT hay kết quả, theo thứ tự nào, kiểm điều kiện nghiệm thu ở đâu | AS-IS; TO-BE | Hào 12/12 | U20, U21, U24 | chung |
| `M_ai_chay_cong` | Người chạy các cổng kiểm tra trong quy trình đề xuất | TO-BE, cả 4 cổng | Hào 12/12 | U23 | chung |

## Bảng 3. Chủ đề

Hào duyệt 12/12/2026. Mỗi mã thuộc đúng một chủ đề; "Số đoạn" đếm đơn vị khác nhau. Không đơn vị nào: `B2`, `B3`, `C2`, `C4`, `D2`, `E2`. Không mã hoá: U01, U02, U17, U27.

| Chủ đề                                                        | Định nghĩa                                                                                                                                                                                                    | Gồm các mã                                                               | Số đoạn                          | Dùng cho (AS-IS, TO-BE cổng nào, RQ4, chương 1)          |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ | -------------------------------- | -------------------------------------------------------- |
| T1 Viết UT tốn công, chỉ có ước lượng                         | Viết đặc tả UT và UT code tính bằng ngày công đến tuần cho mỗi màn hình, có khi cả tháng; người làm kết hợp với AI; không có số đo                                                                            | `A1_nguoi_viet_ut`, `A2_cong_suc_ut`                                     | 5 (U03, U04, U13, U14, U18)      | Chương 1 (1.3, 1.4); AS-IS                               |
| T2 Chất lượng UT được kiểm qua luồng review của người         | Đặc tả UT được viết để người đọc review; kiểm điều kiện nghiệm thu nằm trong các bước review (BA lead, TL, khách hàng), không có bước riêng; tỷ lệ sửa là ước lượng; TL chạy cổng và kết quả đi theo luồng cũ | `A3_review_sua`, `M_luong_review`, `C3_vai_tro_review`, `M_ai_chay_cong` | 6 (U05, U15, U20, U21, U23, U24) | AS-IS; TO-BE cả 4 cổng (ai chạy, kết quả đi đâu), cổng 1 |
| T3 Lỗi lọt là ca biên và lệch nghiệp vụ, chưa đo              | Lỗi lọt qua UT là edge case, ca kiểu fuzzy và lệch hiểu nghiệp vụ giữa các module, phát hiện ở IT, ST; số lỗi lọt chưa đo                                                                                     | `A4_loi_lot`                                                             | 3 (U06, U07, U16)                | Chương 1 (1.3, 1.4); TO-BE cổng 4                        |
| T4 Chưa có tiêu chí tin test do AI sinh                       | Bộ phận chưa làm phần này, chỉ dựa vào chạy đạt và độ phủ; 4 cổng được xem là hữu ích                                                                                                                         | `C1_bang_chung_tin`                                                      | 3 (U09, U10, U22)                | RQ4; TO-BE cổng 3, 4                                     |
| T5 Đưa vào quy trình phụ thuộc khách hàng và ưu tiên hiện tại | Khách hàng phải đồng ý quy trình mới; bộ phận ưu tiên làm được trước, chưa tính chất lượng đầu ra; chi phí token chưa ước tính                                                                                | `E1_rao_can`, `D1_chi_phi_chap_nhan`                                     | 3 (U11, U25, U26)                | RQ4; TO-BE nghiệm thu                                    |
| T6 Công cụ trong quy trình hiện tại                           | Công cụ BA tạo sinh dùng ở 1 dự án nội bộ; đặc tả UT là tài liệu cho review; công cụ đang dùng gồm quản lý công việc, kho mã nguồn, trợ lý lập trình AI                                                       | `B1_dung_dac_ta`, `M_cong_cu_hien_co`                                    | 3 (U08, U12, U19)                | AS-IS; chương 1 (1.4)                                    |

## Việc còn lại

- [x] Hào duyệt Bảng 1 và từng mã định trước (cột "Duyệt"), 12/12.
- [x] (12/12) Hào duyệt và sửa tay từng mã AI đề xuất ở phụ lục (cột "Hào duyệt": `ok`, hoặc ghi mã khác, hoặc `bỏ`) và 3 mã `M_` ở Bảng 2. Sau đó AI điền cột "Đơn vị", "Ai nói" của Bảng 2 và soạn nháp Bảng 3, Hào duyệt.
- [ ] Hoàng hoặc Duy ghi việc đổi cách gán mã vào `DECISIONS.md`.
- [x] (12/12) Đối chiếu Bảng 3 với hình AS-IS của Lưu (`work/WS5-luu/hien_trang/as_is.md`) và TO-BE (`to_be.md`); ghi kết quả ở mục 3 của `doi_chieu_as_is.md` (điều kiện đóng issue #41).
- [ ] Số liệu hiện trạng là việc của Lưu (`work/WS5-luu/hien_trang/`); ở đây chỉ trích dẫn, không đếm lại.

## Phụ lục. Đơn vị mã hoá (biên bản tách theo ý)

AI (Claude Code) tách biên bản thành từng ý ngày 11/12/2026 và chép nguyên chữ; mỗi đoạn được script kiểm là có đúng trong biên bản. **Từ 12/12/2026 AI đề xuất mã cho từng đơn vị (cột "Mã", lý do ở cột "Lý do (AI)"); Hào duyệt và sửa từng dòng ở cột "Hào duyệt".** `—` là đề xuất không mã hoá đơn vị đó. Mã định trước chưa được đề xuất cho đơn vị nào: `B2`, `B3`, `C2`, `C4`, `D2`, `E2`. Một đơn vị có thể mang nhiều mã; đơn vị không khớp mã nào thì đặt mã `M_`. Biên bản ghi chung cho buổi, nên trừ U01, U02 (vai trò P1, P2), cột "Ai nói" ở Bảng 2 là "chung".

| Đơn vị | Vị trí [B] | Đoạn biên bản (chép nguyên)                                                                                                                             | Mã                                    | Lý do (AI)                                                                                                          | Hào duyệt |
| ------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | --------- |
| U01 | §1 P1 | Người phát triển chính công cụ BA tạo sinh, phụ trách bộ phận phát triển AI từ đầu | — | Giới thiệu người tham gia, không phải câu trả lời | ok |
| U02 | §1 P2 | đề nghị nhóm làm việc với P1 về công cụ vì P1 là người phát triển | — | Nói về buổi phỏng vấn (ai trả lời về công cụ); dùng ở phần giới hạn, không phải nội dung | ok |
| U03 | §2 câu 1 | Tuỳ độ dài và quy mô dự án: chia thành các nhóm phát triển, theo các giai đoạn của quy trình công cụ. | `A1_nguoi_viet_ut`, `A2_cong_suc_ut` | Nói ai làm (chia nhóm theo giai đoạn) và công sức tuỳ quy mô | ok |
| U04 | §2 câu 1 | Mỗi màn hình tính theo tuần; màn hình quan trọng hoặc cần sửa cách xử lý dữ liệu có thể tới cả tháng nếu phát sinh lỗi hay thay đổi mô tả. | `A2_cong_suc_ut` | Thời gian cho mỗi màn hình: tuần, có khi cả tháng | ok |
| U05 | §2 câu 2 | Phụ thuộc dự án và chất lượng nhân sự; thường dưới 10% sau khi review với khách hàng (ước lượng). | `A3_review_sua` | Tỷ lệ ca bị sửa sau review | ok |
| U06 | §2 câu 3 | Edge case bị bỏ sót, hoặc các trường hợp kiểu fuzzy test bị bỏ sót ở UT, thường phát hiện ở IT và ST, rồi bổ sung ngược lại vào UT. | `A4_loi_lot` | Loại lỗi lọt (edge case, fuzzy) và bước phát hiện (IT, ST) | ok |
| U07 | §2 câu 3 | Lỗi không chỉ nằm trong một module mà là lệch cách hiểu nghiệp vụ giữa các module. | `A4_loi_lot` | Loại lỗi lọt: lệch hiểu nghiệp vụ giữa các module | ok |
| U08 | §2 câu 4 | Trong quy trình hiện tại, đặc tả UT được kỳ vọng là tài liệu để người đọc review: nêu UT dùng để làm gì, mô tả luồng nghiệp vụ và các hành vi cần kiểm. | `B1_dung_dac_ta` | Đặc tả UT dùng làm tài liệu cho người review | ok |
| U09 | §2 câu 5 | Bộ phận chưa làm phần này. | `C1_bang_chung_tin` | Chưa có tiêu chí để tin test do agent sinh | ok |
| U10 | §2 câu 5 | Hiện chỉ dựa vào chạy đạt (pass) và độ phủ (coverage), chưa đánh giá thế nào là một bộ UT chất lượng. | `C1_bang_chung_tin` | Bằng chứng hiện dùng: chạy đạt và độ phủ | ok |
| U11 | §2 câu 6 | Chưa ước tính, vì công ty đang triển khai dần hạ tầng token nội bộ. | `D1_chi_phi_chap_nhan` | Chưa có ngưỡng chi phí, nêu lý do | ok |
| U12 | §3 dòng 1 | Dự án nội bộ của bộ phận, phục vụ chính việc phát triển công cụ | `B1_dung_dac_ta` | Công cụ đang dùng ở đâu (1 dự án nội bộ); khớp vế "ai dùng" của B1, độ chắc thấp | ok |
| U13 | §3 dòng 2 | 3–8 ngày công cho mỗi UT | `A2_cong_suc_ut` | Công sức viết đặc tả UT, có số | ok |
| U14 | §3 dòng 3 | Tính bằng tuần | `A2_cong_suc_ut` | Công sức viết UT code, chỉ ước lượng | ok |
| U15 | §3 dòng 4 | Khoảng 10% (ước lượng) | `A3_review_sua` | Tỷ lệ ca UT bị sửa khi review | ok |
| U16 | §3 dòng 5 | Chưa đo | `A4_loi_lot` | Lỗi lọt: chưa đo | ok |
| U17 | §4 ý 1 | Các bước từ yêu cầu khách hàng tới UT code: không ghi trong buổi này | — | Biên bản ghi là không có nội dung | ok |
| U18 | §4 ý 2 | Ai làm: người làm kết hợp với AI. | `A1_nguoi_viet_ut` | Ai làm: người kết hợp với AI | ok |
| U19 | §4 ý 3 | Công cụ: hệ thống quản lý công việc, kho mã nguồn, trợ lý lập trình AI. | `M_cong_cu_hien_co` | Công cụ đang dùng trong quy trình; không mã định trước nào nói về việc này (E1 chỉ nói công cụ hiện có như rào cản) | ok |
| U20 | §4 ý 4 | Review: BA lead, trưởng nhóm (TL) và khách hàng. | `M_luong_review` | Ai review và theo thứ tự nào; A3 nói về tỷ lệ sửa, không nói người review | ok |
| U21 | §4 ý 5 | Kiểm đặc tả UT có đúng điều kiện nghiệm thu không: được xem trong mỗi bước review của những người trên; không có bước kiểm riêng. | `M_luong_review` | Kiểm điều kiện nghiệm thu nằm trong các bước review, không có bước riêng | ok |
| U22 | §5 ý 1 | Cả 4 cổng đều hữu ích để đánh giá chất lượng bộ UT đã sinh. | `C1_bang_chung_tin` | 4 cổng được xem là hữu ích để đánh giá bộ UT | ok |
| U23 | §5 ý 2 | Người chạy: TL. | `M_ai_chay_cong` | Ai chạy cổng; C2 nói chặn hay cảnh báo, không nói người chạy | ok |
| U24 | §5 ý 2 | Có bước review của BA; kết quả đi ngược theo luồng cũ: BA → BA lead → TL → review với khách hàng. | `C3_vai_tro_review`, `M_luong_review` | Vai trò BA review với kết quả cổng; kết quả đi theo luồng review cũ | ok |
| U25 | §5 ý 3 | Điều kiện đưa vào quy trình: khách hàng phải đồng ý dùng quy trình sản xuất mới. | `E1_rao_can` | Điều kiện đưa vào quy trình: khách hàng phải đồng ý | ok |
| U26 | §6 ý 1 | Bộ phận đang trong giai đoạn phát triển và chuyển đổi, nên ưu tiên là làm được trước, chưa tính tới đánh giá chất lượng đầu ra. | `E1_rao_can` | Ưu tiên làm được trước, chưa tính chất lượng đầu ra: cản trở đưa cổng vào dùng | ok |
| U27 | §6 ý 1 | Theo người được phỏng vấn, báo cáo của nhóm có giá trị tham khảo cao cho bộ phận. | — | Nhận xét về báo cáo của nhóm, không về quy trình hay công cụ | ok |
