# Các lô sinh test giao cho thành viên

Máy đã cài theo `ONBOARDING-Aplus2.md` thì chạy được mọi lô dưới đây, không cần cài thêm gì. Mỗi lô **chỉ sinh test** bằng tài khoản Plus của bạn; đánh giá mutation chạy trên máy chính. Các quy tắc ở mục "Những điều KHÔNG được làm" của `ONBOARDING-Aplus2.md` vẫn áp dụng: không commit `codex-home`/`auth.json`, không đổi phiên bản hay model, không sửa `tools/` hay kết quả cũ.

## Cách chạy một lô
```sh
cd ~/work && git checkout main && git pull          # lấy lô mới; repo phải ở nhánh main
tmux new -s <lô> 'JOB=<lô> MEMBER=<ten> bash ~/work/tools/aplus/gen_only.sh; exec bash'
```
- Theo dõi: `tail -f ~/work/results/<EXP>/logs/batch.log` (EXP ghi trong bảng dưới).
- Script tự chờ khi khung 5 giờ tới 90% hoặc khung tuần tới 97%. **Không dùng lượt reset** khi chưa hỏi người điều phối.
- Dừng giữa chừng thì chạy lại đúng lệnh trên, phần đã xong được bỏ qua.
- Xong khi `batch.log` có dòng `pushed <nhánh>`; script tự quay repo về `main`. Nhắn người điều phối kèm dòng "prediction: x/y" trong `results/<EXP>/RUNINFO.md`.
- Dừng với `DỪNG: ...`: chạy lại một lần; vẫn lỗi thì gửi thư mục `results/<EXP>/logs/`.

## Danh sách lô
| Lô (`JOB`) | EXP / nhánh git | Nội dung | Số lượt sinh | Tốn khung tuần (ước tính) | Trạng thái |
|---|---|---|---|---|---|
| `aplus2r2` | `Aplus2r2` / `aplus2r2-<ten>` | A+ lượt 2 trên 45 instance của Aplus2 (dùng lại đặc tả UT master-ba lượt 1) | 45 | ~8% | **sẵn sàng** |
| `e2` | `E2` / `e2-<ten>` | E2: đề bài nhánh B nhưng code có cài sẵn một lỗi (mutant của benchmark), 30 instance (`results/E2/README.md`) | 30 | ~6% | **sẵn sàng** |
| `y1mr-m2` | (y1-mo-rong) / `y1mr-m2-<ten>` | Ý kiến 1 mở rộng, đợt m2 phần algorand-sdk: 6 lô × 2 nhánh E2o/E2p. **Không** dùng `gen_only.sh`, chạy theo `work/WS1-hoang/y1-mo-rong/HUONG_DAN_m2.md` | 112 | ~20% | **sẵn sàng** (30/11) |

Chạy lần lượt theo bảng, mỗi lúc một lô.

## Lô công cụ BA cho DevBench (WS6 Việc 5)
Lô này **không** dùng `gen_only.sh`. Nó chạy công cụ BA (gpt-6.1-sol, medium, 4 giai đoạn như A+) trên `work/WS4-hao/intake/idcenter.md`, rồi `java_heap.md`. Chỉ chạy được khi MR intake của Hào đã gộp vào `main`.
```sh
cd ~/work && git checkout main && git pull
MEMBER=<ten> DRY=1 bash tools/aplus/devbench_run.sh     # chỉ kiểm tra, không gọi Codex, không ghi gì
tmux new -s devbench 'MEMBER=<ten> bash ~/work/tools/aplus/devbench_run.sh; exec bash'
```
- Kết quả ở `results/DevBench/` (đặc tả trong `masterba/<repo>/`), không ghi vào `results/Aplus/`.
- Theo dõi: `tail -f ~/work/results/DevBench/logs/batch.log`.
- Dừng giữa chừng thì chạy lại đúng lệnh. Giai đoạn đã xong được bỏ qua, BRD dở dang được cất sang bên rồi làm lại.
- Xong khi **terminal** in `pushed devbench-<ten>`. Script tự quay về `main`. Mở PR cho nhánh đó và báo Hào.
- Không dùng lượt reset hạn mức.
