# Cổng 1 trong công cụ BA tạo sinh (spec 44, đợt 1)

- Người làm: Đỗ Việt Hoàng (máy chính). Ngày: 09/12/2026.
- Việc: đưa cổng 1 (đặc tả) vào công cụ BA tạo sinh của bộ phận, dưới dạng luật gợi ý UTQ-01 trong báo cáo chất lượng, và đo luật đó trên 415 ca UT đã gán nhãn của WS3. Hoàng duyệt làm hai đợt (đợt 2 ghi kết quả BG-09 sau khi Duy rà, BG-12).
- Đầu vào: `work/WS3-thuyanh/ut_codes.csv`, `results/Aplus*/masterba/*/json/test_ut/`, `results/Aplus*/intake/`; mã luật ở nhánh spec 44 của công cụ (không ghi đường dẫn repo công cụ ở đây, quy tắc 9).
- Luật: ca UT còn hiệu lực mà phần `expected` và `steps` không có từ nội dung nào chung với bất kỳ bước `Then` nào của kịch bản (bỏ giá trị trong ngoặc kép và `<placeholder>`). Chỉ gợi ý cho người review, không chặn.
- Chạy lại (từ gốc repo nhóm, Python của bản checkout công cụ có spec 44):
  `<checkout>/.venv/bin/python -B work/WS1-hoang/cong1-cong-cu/do_cong1.py <checkout>` → ghi `cong1_ket_qua.md`.
- Kết quả: báo 102/107 ca `khong_kiem_duoc`, báo nhầm 51 ca nhãn khác ở 4 feature. **Luật được chọn sau khi xem nhãn**: đây là độ khớp trên dữ liệu chọn luật, không phải đánh giá độc lập. Trình bày như trần lợi ích, giống `quan_sat/cong1.md`.
- Phần dùng AI: Claude Code (máy chính) đề xuất luật, viết mã luật, test và script đo; Hoàng duyệt phạm vi và hai đợt.
