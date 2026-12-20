# BG-15 · Bảng đóng góp CRediT của Đinh Thuỳ Anh

Người làm: Đinh Thuỳ Anh · Ngày: 12/12/2026 · Việc: BG-15 (hạn gửi Duy 16/12, lịch #54) · Trạng thái: đã gửi Duy (#100, #131); cập nhật 17/12 thêm UTQ-01 ngoài mẫu và phần arXiv RQ4; 20/12 thêm 109 ca `*_paths` sinh lại.

Ghi theo BAN_GIAO BG-15: ghi đúng thực tế, kể cả việc được làm thay; người chỉ duyệt nhãn không đứng tên ở vai trò "phân tích".

## Vai trò

| CRediT | Việc đã làm | Sản phẩm / bằng chứng |
|---|---|---|
| Methodology | Đặt bộ mã 5 nhãn cho ca UT và thứ tự ưu tiên; chọn các luật ranh giới (kiểm lệch đối tượng, ca biên phải làm chương trình chạy khác, ca ép lỗi bằng test double không tính `ca_loi`, kỳ vọng nói lại Examples vẫn kiểm được) | `codebook.md` (22/11–02/12) |
| Data curation | Duyệt và chốt nhãn 415/415 ca UT (24 ca duyệt từng ca, 391 ca duyệt theo nhóm); đọc lại từng ca 24 ca quan trọng và 9 ca lệch; giữ `ut_codes.csv` cùng lý do từng ca. Duyệt nhãn 50 ca UTQ-01 ngoài mẫu do AI đề xuất (17/12; cách duyệt ghi ở `utq01/ngoai_mau/ke_hoach.md`). Duyệt từng ca 109 ca sinh lại của hai feature `*_paths` (20/12, trong bảng tính; ghi ở `utq01/paths_109/ke_hoach.md`) | `ut_codes.csv`, `review_*.md`, `ut_theo_nhan.md` |
| Validation | Rà soát độc lập 73 lượt trượt của Hiền (đồng ý 73/73, 6 ca ranh giới có ghi chú); đọc lại 24 ca quan trọng (đồng ý 24/24); thống nhất 9 ca lệch với Hiền (BG-16); đối chiếu KillComplete với bài Req2Test gốc theo dự án (BG-17) | `review_fail_causes.md`, `fail_causes_review.csv`, `kiem_lai_ca_quan_trong.md`, `agreement_thong_nhat.csv`, `doi_chieu_bai_goc.md` |
| Writing – original draft | Chương 5.1 mục 5.1.3 và 5.1.5; chương 6 phần A+ và đặc tả UT (cả mục 6.1.6 UTQ-01); phần arXiv RQ4 đặc tả UT | `bao_cao/ch5_1.md`, `bao_cao/ch6.md` (#56, #103, #137), `arxiv/rq4_ut_specs.md` (#137) |
| Writing – review & editing | Sửa lý do 2 ca BG-16 theo góp ý của Hiền (08/12); sửa chương theo rà soát BG-12 (đầu đề Bảng 5.4, #117) và góp ý của anh Hoàng (câu dòng 98, #137) | `ut_codes.csv`, `agreement_thong_nhat.csv` |

## Việc được làm thay hoặc trễ

- 02/12: nhánh `ws3-thuyanh` lúc đó còn bản 24/11 (đẩy nhầm), nên anh Hoàng làm thay Việc 3, 5, 6 ở `work/WS1-hoang/thay-thuyanh/` để kịp báo cáo tối 02/12 (`DECISIONS.md` 02/12). Cùng ngày Thuỳ Anh hoàn thành bản riêng (PR #25, gộp 03/12); `DECISIONS.md` 03/12 ghi bản chính thức là `work/WS3-thuyanh/`. Việc 5 và Việc 6 của hai bản cho cùng kết quả; Việc 3 bản làm thay bỏ 6 ca lúc đó chưa duyệt.
- Mã hoá lại để đo đồng thuận: Hiền làm 10 ca pilot, anh Hoàng làm 41 ca mẫu vừa thay Hiền (`DECISIONS.md` 02/12). Thuỳ Anh không mã hoá lại.

## Phần AI làm

- Claude (qua Claude Code và claude.ai) đề xuất nhãn ban đầu cho 415 ca UT, 50 ca UTQ-01 ngoài mẫu và 109 ca `*_paths` sinh lại, viết mọi script tính toán và kiểm tra, dựng bảng duyệt, slide, nháp chương 5.1 và 6, bản tiếng Anh arXiv RQ4, câu tóm tắt 6 bài BG-06, nháp bảng CRediT này.
- Thuỳ Anh quyết định bộ mã, các luật ranh giới, nhãn cuối của 415 ca, 50 ca ngoài mẫu (chọn nhãn ca ranh giới 42) và 109 ca `*_paths` (duyệt từng ca, gồm ca ranh giới 36), kết luận rà soát 73/73 và 24/24, cách xử lý 9 ca lệch.
- AI không chạy model, không sinh test, không chấm mutation, không mã hoá lại phần đo đồng thuận.
