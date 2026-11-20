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

Chạy lần lượt theo bảng, mỗi lúc một lô.
