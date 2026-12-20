# BG-07 · Đối chiếu hình AS-IS của Lưu với TO-BE và bảng mã hoá

Người làm: Đoàn Chính Hào · 11/12/2026, mục 3 ngày 12/12/2026 · AI (Claude Code) soạn bảng đối chiếu theo yêu cầu của Hào; Hào duyệt.

**Vì sao có file này.** Ngày 11/12, Hoàng chuyển hình AS-IS từ Hào sang Lưu (`DECISIONS.md` 11/12, issue #41). Lưu đã làm xong `work/WS5-luu/hien_trang/as_is.md` (#44). Phần của Hào là đối chiếu hình đó với hình TO-BE ([`to_be.md`](to_be.md)) và bảng mã hoá ([`ma_hoa_chu_de.md`](ma_hoa_chu_de.md)). Issue #41 chỉ đóng khi việc đối chiếu xong (`BAN_GIAO.md` BG-07).

**Nguồn dùng để đối chiếu:** biên bản ẩn danh `work/WS1-hoang/phong_van/bien_ban_phong_van.md` [B], và slide báo cáo tiến độ lần 1, slide 3, 4, 32 [S1]. Đây là cùng hai nguồn Lưu dùng.

## 1. Kiểm hình AS-IS của Lưu với nguồn

Mỗi ý trong hình và bảng của Lưu được dò lại trong biên bản hoặc slide.

| Ý trong AS-IS của Lưu | Nguồn Lưu ghi | Dò lại | Kết quả |
|---|---|---|---|
| Công cụ sinh BRD/SRS → BD → DD + đặc tả UT | slide 3, 32 | [S1] slide 3, 32 | khớp |
| RF là yêu cầu khách hàng, đầu vào của chuỗi | slide 4, 32 | [S1] slide 4, 32 | khớp |
| UT code do người làm kết hợp với AI | biên bản §4 | [B §4] "Ai làm: người làm kết hợp với AI." | khớp; biên bản nói chung cho quy trình, Lưu đã ghi rõ điều này |
| Công cụ BA chưa sinh code hay test | slide 3, 32 | [S1] slide 3, 32 | khớp |
| Review: BA lead → TL → khách hàng, mỗi tài liệu | người review: §4; thứ tự: slide 4 | [B §4] kể ba người, không nêu thứ tự; [S1] slide 4 có thứ tự | khớp; Lưu đã tách nguồn đúng |
| Không có bước kiểm riêng đặc tả UT với điều kiện nghiệm thu | biên bản §4 | [B §4] | khớp |
| Bộ phận ưu tiên làm được trước, chưa đánh giá chất lượng đầu ra | biên bản §6 | [B §6] | khớp |
| Chỉ 1 buổi, nội dung về công cụ chủ yếu từ 1 người | biên bản §1, §7 | [B §1, §7] | khớp |

Không thấy ý nào của Lưu thiếu nguồn hay trái nguồn.

## 2. Đối chiếu với hình và bảng TO-BE

| Điểm | AS-IS (Lưu) | TO-BE (Hào) | Khớp? | Xử lý |
|---|---|---|---|---|
| Chuỗi tài liệu | RF → công cụ (BRD/SRS → BD → DD + đặc tả UT) | RF → công cụ BA (BRD, SRS, BD, DD, đặc tả UT) | khớp | Giữ. TO-BE vẽ công cụ thành một khối vì phần mới nằm sau đặc tả UT |
| Luồng review tài liệu | BA lead → TL → khách hàng [S1 slide 4] | BA → BA lead → TL → review với khách hàng [B §5], cho kết quả cổng 1 | khớp, TO-BE thêm BA ở đầu | Không sửa. Biên bản §5 nói rõ "có bước review của BA"; ghi chú dưới hình TO-BE đã nêu nguồn |
| Bước từ đặc tả UT tới UT code | Người làm kết hợp với AI viết UT code; không có hộp kiểm | Agent sinh test, qua cổng 1–4 | khác, là chỗ TO-BE thay đổi | Đúng chủ ý: TO-BE thêm bước kiểm mà AS-IS không có [B §4] |
| UT code có qua review không | Bản 11/12: nguồn không nêu. **Bản 13/12:** có vòng review riêng: dev bước DD, tester, TL, khách hàng [H câu 3] | Bản 12/12: kết quả mọi cổng đi theo luồng review tài liệu. **Sửa 14/12:** cổng 2–4 (kiểm test, tức UT code) đi theo vòng review UT code; cổng 1 (kiểm đặc tả UT) giữ vòng review tài liệu | bản 12/12 lệch; đã sửa, khớp | Anh Hoàng chỉ ra sau khi gộp #66 (#47). Sửa hình, bảng "Kết quả đi đâu" và bảng "So với AS-IS" của `to_be.md`. Thứ tự bốn người review UT code nguồn không nêu, hai hình đều không vẽ thứ tự |
| Vòng lỗi IT/ST bổ sung ngược vào UT [B §2 câu 3] | Không vẽ, để Hào quyết | Không vẽ; bảng "So với AS-IS" ghi là giới hạn (bộ kiểm chứng kiểm từng test đơn vị, chưa nhắm tới lỗi giữa module) | khớp | **Hào quyết 12/12: không vẽ** vào hình nào. Giữ ở chữ của chương 1 mục 1.4 (đã có) và giới hạn trong `to_be.md`. Lý do: vòng này nằm sau UT code, còn bộ kiểm chứng kiểm từng test đơn vị |
| Tài liệu bị trả lại khi review quay về đâu | Nguồn không nêu, không vẽ | Không vẽ | khớp | Giữ |
| Ký hiệu hình | Mermaid `flowchart LR`, khung con cho công cụ và review | Mermaid `flowchart LR`, khung con cho review | khớp | Lưu đã ghi là cố ý cùng kiểu để đặt cạnh nhau |

Kết luận phần 2 (cập nhật 14/12 theo AS-IS bản 13/12): bản TO-BE 12/12 lệch AS-IS ở vòng review UT code; đã sửa. Hiện không còn chỗ mâu thuẫn giữa hai hình. Chỗ khác nhau duy nhất là bước kiểm mà TO-BE thêm vào, đúng chủ ý.

## 3. Đối chiếu với bảng mã hoá

Các đơn vị biên bản mà hình AS-IS dựa vào (phụ lục của [`ma_hoa_chu_de.md`](ma_hoa_chu_de.md)):

| Ý trong AS-IS của Lưu | Đơn vị biên bản |
|---|---|
| Người làm kết hợp với AI | U18 |
| Công cụ: quản lý công việc, kho mã nguồn, trợ lý lập trình AI | U19 |
| Người review | U20 |
| Không có bước kiểm riêng | U21 |
| Ưu tiên làm được trước | U26 |
| Bước từ yêu cầu tới UT code không ghi trong buổi | U17 |

**Đối chiếu chủ đề (Bảng 3 của `ma_hoa_chu_de.md`) với AS-IS của Lưu** (12/12/2026). Với mỗi chủ đề: đơn vị nào nói về quy trình hiện tại, và ý đó có hiện trên hình, bảng các bước hay phần bối cảnh của Lưu không. Số liệu (công sức, tỷ lệ sửa, số dự án) thuộc bảng hiện trạng của Lưu (`work/WS5-luu/hien_trang/`), không cần vẽ.

| Chủ đề | Đơn vị thuộc AS-IS | Có trong AS-IS của Lưu? | Ghi chú |
|---|---|---|---|
| T1 Viết UT tốn công, chỉ có ước lượng | U18 (ai làm); U03, U04, U13, U14 là số liệu | có: bước 6 "người làm kết hợp với AI" | Công sức nằm ở bảng hiện trạng của Lưu, không vẽ |
| T2 Chất lượng UT được kiểm qua luồng review của người | U20, U21; U05, U15 là số liệu; U23, U24 thuộc TO-BE | có: khung "Vòng review mỗi tài liệu", câu "không có bước kiểm riêng" | Thứ tự BA lead → TL → khách hàng lấy từ slide 4, Lưu đã tách nguồn. U23, U24 đã ở TO-BE |
| T3 Lỗi lọt là ca biên và lệch nghiệp vụ, chưa đo | U06, U07 (vòng IT/ST bổ sung ngược vào UT); U16 là số liệu | không vẽ; Lưu ghi ở "Điểm chưa rõ", để Hào quyết | Hào quyết 12/12: không vẽ (xem §2 dòng "Vòng lỗi IT/ST"); có ở chữ chương 1 mục 1.4 và giới hạn trong `to_be.md` |
| T4 Chưa có tiêu chí tin test do AI sinh | U09, U10 (hiện dựa vào chạy đạt và độ phủ) | không | Ngoài nguồn issue #41 cho Lưu (§4, §6). Đã có ở bảng "So với AS-IS" của `to_be.md`. Không cần Lưu sửa |
| T5 Đưa vào quy trình phụ thuộc khách hàng và ưu tiên hiện tại | U26; U25 và U11 thuộc TO-BE và chi phí | có: phần "Bối cảnh", ý đầu | U25 đã ở bảng TO-BE (nghiệm thu) |
| T6 Công cụ trong quy trình hiện tại | U19, U08; U12 là số liệu | có: bảng các bước, bước 6 và đoạn dưới bảng (U19); mũi tên review từ DD (U08) | Lưu ghi rõ biên bản kể công cụ chung cho quy trình, không gắn từng bước |

Đơn vị không mã hoá U17 ("các bước … không ghi trong buổi này") khớp với cách Lưu lấy các bước từ slide và ghi nguồn là slide.

**Kết luận phần 3:** 4 trong 6 chủ đề có ý về quy trình hiện tại hiện trên hình hoặc bảng của Lưu (T1, T2, T5, T6). T4 nằm ngoài nguồn của Lưu và đã có ở TO-BE. T3: Hào quyết không vẽ vòng IT/ST, nên không đòi Lưu sửa. **Không có điểm nào cần Lưu sửa.**

- [x] Hào duyệt xong mã (phụ lục, Bảng 2, Bảng 3), 12/12.
- [x] Đối chiếu chủ đề với AS-IS, ghi kết quả vào đây (12/12).
- [x] Hào quyết vòng IT/ST (T3): không vẽ, 12/12.
- [x] Báo Hoàng để đóng issue #41 (đã đóng).

## 4. Điểm chưa rõ của Lưu và câu hỏi bổ sung

Lưu ghi 5 điểm chưa rõ ở cuối `as_is.md`. Ba điểm là về AS-IS, và có thể gộp vào danh sách nhờ Hoàng hỏi P1 ([`cau_hoi_bo_sung.md`](cau_hoi_bo_sung.md)) nếu Lưu muốn:
- review tuần tự hay song song;
- tài liệu bị trả lại quay về đâu;
- UT code có qua vòng review không.

Đây là việc của Lưu; Hào chỉ báo để gửi một lần.
