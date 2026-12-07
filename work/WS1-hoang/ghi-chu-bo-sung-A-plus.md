# Ghi chú chờ bổ sung: giới hạn của so sánh A+ với A (cho phần Duy và Hiền)

AI máy chính soạn ngày 22/11/2026 theo yêu cầu của Hoàng. **Chờ Hoàng thêm sau khi Duy và Hiền chạy xong.** Không chứa kết quả.

**Đóng 07/12/2026:** không cần thêm. `work/WS2-hien/aplus_review.md` (mục giới hạn) đã ghi "khác máy, tài khoản, ngày" giữa A và A+; `work/WS7-duy/aplus_vs_noise.md` có bảng ghi máy chạy từng lượt. Khi viết báo cáo vẫn giữ câu này (`BAN_GIAO.md` mục 6).

## Khi nào, thêm vào đâu

| Người | Đợi xong | Thêm vào |
|---|---|---|
| Duy (WS7 Việc 3) | `aplus_vs_noise.py`, `aplus_vs_noise.md` | mục kết luận hoặc giới hạn của `work/WS7-duy/aplus_vs_noise.md`, và slide nếu có nêu kết quả A+ |
| Hiền (WS2 Việc 3) | `aplus_recompute.py`, `aplus_review.md` | mục giới hạn của `work/WS2-hien/aplus_review.md`, và slide nếu có nêu kết quả A+ |

Đây là thư mục của người khác (`AGENTS.md`, quy tắc 1): gửi hai bạn tự dán, hoặc ghi ngoại lệ vào TASK rồi mới thêm hộ. Nếu bản của hai bạn đã nêu giới hạn này thì không cần thêm.

## Dữ kiện

| Lượt | Nhánh | Máy và tài khoản ChatGPT | Sinh test |
|---|---|---|---|
| E1 | A, B | máy chính (WSL2, 12 luồng), Hoàng | 18/11–19/11 |
| E1r2 | A, B | máy chính, Hoàng | 19/11–20/11 |
| Pilot A+ (13 instance) | A+ | máy chính, Hoàng | 19/11 |
| Aplus2 (45 instance) | A+ | máy Việt (Linux, 16 luồng), Việt | 20/11 |
| Aplus2r2 (45 instance) | A+ | máy Việt, Việt | 20/11 |

- Giống nhau ở mọi lượt: Codex 0.161.0, gpt-6.1-sol, reasoning high. Mọi lượt đều chấm trên máy chính.
- Nguồn: `results/<lượt>/quota.tsv` (giờ bắt đầu phiên), `results/Aplus2*/RUNINFO.md`, `DECISIONS.md` ngày 19–20/11.
- So A với B trong E1 không dính giới hạn này, vì hai nhánh cùng máy và cùng tài khoản.

## Đoạn cho Duy

> **Giới hạn về môi trường chạy.** Mức dao động nền (A lượt 1 so với A lượt 2) đo trên cùng máy và cùng tài khoản. A+ mẫu vừa được sinh trên máy và tài khoản khác. Mức nền này vì vậy không gồm dao động do khác máy, tài khoản. Nếu A+ khác A nhiều hơn mức nền, không quy toàn bộ phần vượt cho đặc tả UT. Phép so A+ lượt 1 với A+ lượt 2 cùng máy, cùng tài khoản nên cũng không đo được phần dao động này.

## Đoạn cho Hiền

> **Giới hạn về môi trường chạy.** Trên 45 instance mẫu vừa, A+ và A khác nhau ở đặc tả UT, và còn ở máy, tài khoản ChatGPT, thời điểm sinh test. Chênh lệch quan sát được không quy toàn bộ cho đặc tả UT. Không thấy chênh lệch cũng không chứng minh đặc tả UT không có tác dụng. 13 instance pilot được sinh trên máy và tài khoản của A, nên nếu gộp với mẫu vừa thì phải nói rõ là gộp hai môi trường và báo riêng từng phần.

## Đã thêm

- [x] Duy: không cần thêm. `work/WS7-duy/aplus_vs_noise.md` đã nêu giới hạn này (bảng đầu vào ghi máy, tài khoản từng lượt; mục "Đọc kết quả" ý 4; mục "Cỡ mẫu cho phép kết luận đến đâu"). Bản của Duy không nói riêng ý "so A+ lượt 1 với lượt 2 cũng không đo được dao động khác máy", không đáng thêm. Hoàng xác nhận 28/11/2026.
- [ ] Hiền: chưa có `aplus_recompute.py`, `aplus_review.md` (28/11/2026, hạn TASK 23/11).
