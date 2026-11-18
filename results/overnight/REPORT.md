# Báo cáo chạy đêm 18/11 — PILOT, không dùng cho kết quả chính

_Bản tự sinh lúc 2026-11-18 02:54 bởi tools/overnight/report.py._

## Trạng thái các bước

- 2026-11-18T00:43:10+07:00 2a-gen-A-pydocx: rc=0 (0:04:14)
- 2026-11-18T00:46:40+07:00 2b-gen-A-algo: rc=0 (0:03:30)
- 2026-11-18T00:46:52+07:00 3a-checkB: rc=0 (0:00:12)
- 2026-11-18T00:48:09+07:00 3b-gen-B-pydocx: rc=0 (0:01:17)
- 2026-11-18T00:54:51+07:00 2c-eval-A-pydocx: rc=0 (0:06:42)
- 2026-11-18T00:56:20+07:00 3c-eval-B-pydocx: rc=0 (0:01:29)
- 2026-11-18T02:54:11+07:00 2d-eval-A-algo: rc=0 (1:57:51)

## Nhánh A (view TH chuẩn) — Codex 0.161.0 + gpt-6.1-sol, reasoning high, ChatGPT Plus

| Project | n | Pass@1 | KillComplete@1 | Mutation recall* | Coverage J* | API F1* | Thang kết quả |
|---|---|---|---|---|---|---|---|
| python-docx | 20 | 85.0 | 40.0 | 93.4 | 87.3 | 85.3 | gen 0 / comp 0 / bind 0 / exec 0 / assert 3 / pass 17 |
| algorand-sdk | 5 | 100.0 | 40.0 | 94.9 | 95.9 | 75.3 | gen 0 / comp 0 / bind 0 / exec 0 / assert 0 / pass 5 |

*trung bình trên các instance đạt (Pass). Mẫu nhỏ, chỉ để kiểm tra hệ thống.

## Nhánh B (view không che) — python-docx, 5 instance

Kiểm tra gt_tests trên view B: ĐẠT (TH exit / B exit / mã gốc exit theo instance: doc-styles.feature:7 1/0/0; sty-latent-add-del.feature:14 1/0/0; doc-access-sections.feature:7 1/0/0; tbl-cell-text.feature:6 1/0/0; tbl-item-access.feature:16 1/0/0)

| Instance | A: outcome / KC / recall | B: outcome / KC / recall |
|---|---|---|
| doc-access-sections.feature:7 | pass / True / 1.0 | pass / True / 1.0 |
| doc-styles.feature:7 | pass / True / 1.0 | pass / True / 1.0 |
| sty-latent-add-del.feature:14 | pass / False / 0.991 | pass / False / 0.991 |
| tbl-cell-text.feature:6 | pass / False / 0.986 | pass / False / 0.986 |
| tbl-item-access.feature:16 | assertion_failure / False / None | assertion_failure / False / None |

Tổng 5 instance: A Pass 80.0 KC 40.0 | B Pass 80.0 KC 40.0. **n=5: chỉ kiểm tra hệ thống, không suy luận.**

## Thời gian thực

| Bước | Thời gian | rc |
|---|---|---|
| 2a-gen-A-pydocx | 0:04:14 | rc=0 |
| 2b-gen-A-algo | 0:03:30 | rc=0 |
| 3a-checkB | 0:00:12 | rc=0 |
| 3b-gen-B-pydocx | 0:01:17 | rc=0 |
| 2c-eval-A-pydocx | 0:06:42 | rc=0 |
| 3c-eval-B-pydocx | 0:01:29 | rc=0 |
| 2d-eval-A-algo | 1:57:51 | rc=0 |

## Hạn mức ChatGPT Plus

- Phiên Codex sinh test: 30; model/effort thật: {('gpt-6.1-sol', 'high'): 30}
- Token mỗi lượt: trung vị 98,606, max 502,969; lượt gọi LLM ước tính: trung vị 5.0, max 13 (giao thức leaderboard: ≤200)
- Khung 5 giờ: % đã dùng quan sát từ 3.0 đến 34.0; khung tuần: từ 45.0 đến 49.0 (xem quota.tsv để tính theo từng lượt)
- Sự kiện chạm hạn mức: 0 (quota_events.tsv)

## Ước lượng và việc cần anh quyết

**Kết luận:** mọi bước xong, không chạm hạn mức, không phải chờ reset, model khóa đúng `gpt-6.1-sol`/high cả 30 lượt. Bản ~500 lượt **kịp trước 29/11**. Phần chậm nhất là chạy mutation cho algorand-sdk, không phải hạn mức.

**Hạn mức mỗi lượt sinh test** (Plus báo % làm tròn số nguyên, nên chỉ là ước lượng):
- Khung 5 giờ: 0% lúc 00:35, lên 34% sau 30 lượt, tức ~1,1%/lượt (python-docx ~1,0, algorand ~1,4). Một khung 5 giờ đủ cho **~85 lượt** (~70 nếu toàn algorand).
- Khung tuần: 44%, lên 49% sau 30 lượt, tức ~0,17%/lượt (khoảng 0,13–0,2). Một tuần đủ cho **~600 lượt** (500–770).
- Token mỗi lượt: trung vị 99 nghìn, algorand tối đa 503 nghìn. Lượt gọi LLM tối đa 13, rất xa trần 200 của leaderboard.

**Bản tối thiểu ~500 lượt** (E1 180×A,B = 360; A+ 60; lặp 60; E2 20):
- *Sinh test:* cần ~85% một tuần, tức ~6 khung 5 giờ, khoảng 1,5–2 ngày. Tuần này còn ~51% (~300 lượt) đến 21/11 12:33; ~200 lượt còn lại chạy sau mốc reset đó.
- *Đánh giá có mutation* là phần chậm nhất:
  - python-docx ~20 giây/instance (4 worker).
  - **algorand ~24 phút/instance** (3 worker; 5 instance chạy hết 1:58).
  - Nếu E1 chia theo tỉ lệ project (~123 python-docx + ~57 algorand mỗi nhánh), riêng E1 mất ~46 giờ máy cho algorand. Cộng A+, lặp và E2 thì tổng **~70 giờ, tức ~3 ngày**.
  - Phần này chạy song song được với phần sinh test.
- *Tổng cộng:* ~4–5 ngày nếu máy chạy liên tục. Bắt đầu 19–20/11 thì xong khoảng 24–25/11, còn 4–5 ngày dư trước 29/11.

**Lưu ý:**
- A và B ra kết quả giống nhau trên 5 instance. Prediction của B khác A, và prompt B có câu "nothing is hidden".
- `quota.tsv` có 1 dòng lặp (phiên cuối của python-docx bị ghi lại ở đầu lượt algorand, cột `instance_id` trống). Dòng này không ảnh hưởng số trên.

**Việc cần anh quyết** (hiện không còn bước nào cần sudo):
1. ~~Plus hay Qwen?~~ **Đã quyết 18/11: dùng ChatGPT Plus cho kết quả chính** (Codex 0.161.0 + gpt-6.1-sol, high), miễn hạn mức tuần còn đủ. Khác giao thức: không có relay chặn lượt 201 (thực tế ≤13).
2. **Có thu hẹp mutation cho algorand không?** Ví dụ lấy mẫu mutant, hoặc giảm số instance algorand trong E1. Không thu hẹp thì phải chấp nhận ~3 ngày máy.
3. **Đừng dùng ChatGPT Plus cá nhân nặng trong tuần chạy**, vì nó chia chung hạn mức tuần (44% đã dùng trước đêm nay).
4. **Máy:** tắt sleep, tạm dừng Windows Update, và để một terminal WSL mở suốt ~5 ngày.
