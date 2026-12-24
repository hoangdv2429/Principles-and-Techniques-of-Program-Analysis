# Cổng 1 trong công cụ BA tạo sinh (spec 45, đợt 1 và 2)

- Người làm: Đỗ Việt Hoàng (máy chính). Ngày: 09/12/2026 (đợt 1), 15/12/2026 (đợt 2).
- Việc: đưa cổng 1 (đặc tả) vào công cụ BA tạo sinh của bộ phận, dưới dạng luật gợi ý UTQ-01 trong báo cáo chất lượng, và đo luật đó trên 415 ca UT đã gán nhãn của WS3. Hoàng duyệt làm hai đợt (đợt 2 ghi kết quả BG-09 sau khi Duy rà, BG-12).
- Đầu vào: `work/WS3-thuyanh/ut_codes.csv`, `results/Aplus*/masterba/*/json/test_ut/`, `results/Aplus*/intake/`; mã luật ở nhánh spec 45 của công cụ (trước 15/12 đánh số 44; không ghi đường dẫn repo công cụ ở đây, quy tắc 9).
- Luật: ca UT còn hiệu lực mà phần `expected` và `steps` không có từ nội dung nào chung với bất kỳ bước `Then` nào của kịch bản (bỏ giá trị trong ngoặc kép và `<placeholder>`). Chỉ gợi ý cho người review, không chặn.
- Chạy lại (từ gốc repo nhóm, Python của bản checkout công cụ có spec 45):
  `<checkout>/.venv/bin/python -B work/WS1-hoang/cong1-cong-cu/do_cong1.py <checkout>` → ghi `cong1_ket_qua.md`.
- Kết quả: báo 102/107 ca `khong_kiem_duoc`, báo nhầm 51 ca nhãn khác ở 4 feature. **Luật được chọn sau khi xem nhãn**: đây là độ khớp trên dữ liệu chọn luật, không phải đánh giá độc lập. Trình bày như trần lợi ích, giống `quan_sat/cong1.md`.
- **Đợt 2 (15/12/2026, Hoàng duyệt kế hoạch 15/12):**
  - Nhánh công cụ được gộp `main` của công cụ (merge commit, không viết lại lịch sử). Spec đổi số 44 → 45 vì `main` của công cụ đã dùng số 44 cho giai đoạn sinh code.
  - Spec 45 mục 5 ghi kết quả lượt xác nhận BG-09 (cổng 2 và 4), số làm tròn từ `work/WS6-viet/xac_nhan/ket_qua.md`. Chạy lại `python3 -B work/WS6-viet/xac_nhan/analyze_final.py` ngày 15/12: các số dùng trong spec khớp. Ghi phần cải thiện trước, rồi giới hạn và chi phí.
  - Mục 6: cổng 1 **giữ mức gợi ý**, không đưa vào vòng viết UT (Hoàng quyết 15/12).
  - Mục 7: đề xuất chỗ của cổng 2–4 trong vòng TDD của spec 44 của công cụ; chỉ là đề xuất, không có mã.
  - Đo lại cổng 1 trên nhánh đã gộp: `cong1_ket_qua.md` không đổi.
  - Kiểm ở nhánh công cụ: ruff, mypy đạt; pytest 1599 đạt, độ phủ 96,77%. Máy chính có git 2.25 không hỗ trợ `git init -b`, nên khi chạy test dùng một shim tạm đổi lệnh đó; không sửa mã công cụ.
  - PR #84 ở repo công cụ: chuyển sang chờ review chiều 17/12. Ngày 24/12/2026 chủ repo gộp phần dùng được vào nhánh chính qua PR #139 của repo công cụ và đóng PR này; spec đổi số vì số cũ đã được dùng, mã và test giữ nguyên. Đây là lời Hoàng xác nhận; máy chính chưa mở repo công cụ để đối chiếu.
- Phần dùng AI: Claude Code (máy chính) đề xuất luật, viết mã luật, test và script đo (đợt 1); gộp `main`, đổi số spec, soạn spec phần 2 và kiểm lại số (đợt 2). Hoàng duyệt phạm vi, kế hoạch và quyết định cổng 1.
