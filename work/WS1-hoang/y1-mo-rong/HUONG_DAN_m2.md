# Hướng dẫn: sinh đợt m2 phần algorand-sdk trên máy thành viên

Dành cho Việt (máy thứ hai, tên lô `zeki`). Hoàng duyệt chia máy ngày 30/11/2026 (`DECISIONS.md`).

**Việc:** sinh test cho 56 instance algorand-sdk của đợt `m2` (mutant thứ hai), ở hai nhánh E2o và E2p, tổng **112 phiên**. Dùng tài khoản ChatGPT Plus của bạn. Chỉ sinh test; máy chính chấm.

**Vì sao chia được:** `giao_thuc.md` mục 3 cho phép thêm máy nếu máy đó chạy **trọn lô ở cả hai nhánh**. Script chạy đúng 6 lô algorand-sdk của `lo/ORDER`, mỗi lô cả hai nhánh theo thứ tự đã rút. Máy chính chạy phần python-docx.

**Thời gian:** khoảng 112 phiên, tốn khoảng 20% khung tuần, 1–2 khung 5 giờ. Script tự chờ khi khung 5 giờ tới 90% hoặc khung tuần tới 97%. **Không dùng lượt reset.**

## Cần có
Máy đã cài theo `ONBOARDING-Aplus2.md` mục 1–4 (như khi chạy Aplus2). Không cần master-ba, không cần Docker.

## Chạy
```sh
cd ~/work && git checkout main && git pull
bash work/WS1-hoang/y1-mo-rong/thanh_vien_m2.sh --check      # mọi dòng "ok", cuối cùng "SẴN SÀNG"
tmux new -s y1mr 'MEMBER=zeki bash ~/work/work/WS1-hoang/y1-mo-rong/thanh_vien_m2.sh; exec bash'
```
- Theo dõi: `tail -f ~/r2t-work/Y1MR/logs/batch.log`. Dòng `throttle: ... chờ đến <giờ>` là bình thường.
- Tắt máy hoặc bị ngắt: chạy lại đúng lệnh `tmux` trên, lô đã xong được bỏ qua.

## Khi xong
Script gom kết quả vào `work/WS6-viet/y1mr-m2/`:
- prediction từng lô (`gen/`);
- log vận hành (`logs/`);
- `RUNINFO.md`.

Sau đó script commit, push nhánh `y1mr-m2-zeki` và quay repo về `main`. Xong khi terminal in `pushed y1mr-m2-zeki`.
- Nhắn Hoàng dòng `prediction: E2o x/56, E2p y/56` trong `RUNINFO.md` (phải là 56/56).
- Nếu script in `chay.sh dừng giữa chừng`, chạy lại một lần. Vẫn lỗi thì gửi thư mục `~/r2t-work/Y1MR/logs/`.

## Không được làm
- Không commit hay gửi `~/work/codex-home` hoặc `auth.json`. Script tự dừng nếu thấy chuỗi giống token.
- Không đổi phiên bản hay model, không sửa file nào trong `work/WS1-hoang/y1-mo-rong/` hay `tools/`.
- Không mở hay tóm tắt test, workspace hoặc log trong `~/r2t-work/Y1MR/gen/` khi đang chạy. Máy chính chấm và tính số theo giao thức viết trước.
