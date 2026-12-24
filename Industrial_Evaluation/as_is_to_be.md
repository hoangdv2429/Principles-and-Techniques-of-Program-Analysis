# Quy trình hiện tại (AS-IS) và quy trình đề xuất (TO-BE)

Người làm: Đoàn Chính Hào · 19/12/2026 · Tóm từ AS-IS của Lưu và TO-BE của Hào; không tính số mới. 23/12/2026 sửa theo góp ý lần 3 của thầy: nêu cả hai chiều của UTQ-01 trên mẫu gốc (AI soạn). Báo cáo: mục 1.4 (Hình 1.1) và 1.5 (Hình 1.2).

## 1. AS-IS

Hình và bảng các bước: [`as_is.md`](../work/WS5-luu/hien_trang/as_is.md), hình TikZ [`as_is.tikz`](../work/WS5-luu/hien_trang/as_is.tikz) (Lưu).

- Công cụ BA tạo sinh sinh lần lượt BRD/SRS, thiết kế cơ bản (BD), thiết kế chi tiết (DD) kèm đặc tả UT. Đặc tả UT là mô tả ca kiểm thử, chưa phải code test.
- Mỗi tài liệu qua một vòng review BA lead → TL → khách hàng trước khi sang bước kế tiếp; bị trả lại thì về bước vừa làm hoặc các bước trước, tuỳ mức ảnh hưởng [B §4; H câu 1, 2].
- UT code do người viết, kết hợp với AI, rồi qua vòng review riêng: dev của bước DD, tester, TL và khách hàng [H câu 3].
- **Chỗ trống:** không có bước kiểm riêng đặc tả UT so với điều kiện nghiệm thu, và không có tiêu chí để tin một test do AI sinh ngoài chạy đạt và độ phủ [B §2 câu 5, §4].

## 2. TO-BE

Hình 1.2: [`to_be.tikz`](../work/WS4-hao/bao_cao/hinh/to_be.tikz), bản PNG [`to_be.png`](../work/WS4-hao/bao_cao/hinh/to_be.png). Bảng chi tiết từng cổng (ai chạy, công cụ, ngưỡng, kết quả đi đâu, ngoại lệ, nguồn từng ô): [`to_be.md`](../work/WS4-hao/khao_sat/to_be.md).

Giữ nguyên chuỗi tài liệu và hai vòng review; chèn bộ kiểm chứng 4 cổng giữa đặc tả UT và test do agent sinh.

| Cổng | Kiểm gì | Mức | Kết quả đi đâu | Tình trạng tại bộ phận (theo biên bản ký 18/12) |
|---|---|---|---|---|
| 1 | Đặc tả UT: ca nào không kiểm được điều kịch bản đòi (luật UTQ-01) | **gợi ý** cho người review | vòng review tài liệu | **có mã trong công cụ**, ở mức gợi ý; chủ repo công cụ gộp vào nhánh chính ngày 24/12 |
| 2 | Test có nối đúng framework và API | cảnh báo | vòng review UT code | đặc tả và đề xuất vị trí; có kết quả thực nghiệm |
| 3 | Assertion có bị chỉnh theo code | cảnh báo | vòng review UT code | đặc tả và đề xuất vị trí |
| 4 | Test đạt có bắt được lỗi (mutant sống) | cảnh báo | vòng review UT code | đặc tả và đề xuất vị trí; có kết quả thực nghiệm |

- **Ai chạy:** cổng chạy tự động, TL xem kết quả [H câu 3]. Khi cổng báo sai hoặc người dùng không đồng ý, người phụ trách task thảo luận với team, kết luận và chịu trách nhiệm [H câu 2].
- **Ngưỡng:** P1 muốn chặn khi đặc tả có dấu hiệu chưa rõ hoặc có thể sai, và chỉ cảnh báo khi nguồn chuẩn không bị ảnh hưởng [B §8 câu 1]. Nhóm giữ cổng 1 ở mức gợi ý (quyết định 15/12), vì trên mẫu gốc (dùng để chọn luật) luật UTQ-01 bắt 102/107 ca không kiểm được nhưng 51/153 cảnh báo là báo nhầm, và khả năng bắt trên feature khác chưa đo được: lần đo 50 ca ngoài mẫu (17/12) không có ca nào không kiểm được, luật báo 1/50 ca và ca đó là báo nhầm; đo lại 109 ca đặc tả sinh lại của hai feature đã dùng khi chọn luật (20/12) thì luật bắt 108/109 (báo cáo mục 6.1.6).
- **Điều kiện đưa vào quy trình:** khách hàng đồng ý dùng quy trình mới [B §5].
- **Chưa xác nhận:** việc chia kết quả cổng 1 về vòng review tài liệu và cổng 2–4 về vòng review UT code là nhóm đọc [B §5] cùng [H câu 3], chưa được P1 xác nhận riêng.
