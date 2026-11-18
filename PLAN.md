# PLAN.md — IT5440 tiểu luận 1TT: chạy thực nghiệm Req2Test-Bench trên WSL

Dành cho phiên Claude Code chạy trong WSL của anh Hoàng Đỗ. Đọc hết file này trước khi làm gì.

## 1. Bối cảnh (ngắn)

- Môn IT5440 "Nguyên lý và kỹ thuật phân tích chương trình" (HUST). Đề tài 1TT, chương 09 (kiểm thử), hướng "đánh giá triển khai thực tế", công ty Z = FPT Software/JES. Nhóm 7 người, mục tiêu điểm A.
- Điểm A cần báo cáo ở mức có thể nộp arXiv và xác nhận của công ty Z.
- Mốc: M1 18–19/11 (xong ≥2/4 nội dung), M2 25–26/11 (≥3/4), hoàn thành và bảo vệ trong tháng 12/2026. Ngày nộp chính xác chưa có, phải hỏi giảng viên.
- Hôm nay là 17/11/2026. Phần máy móc là đường găng của M1.

## 2. Hai benchmark đã chọn

- **Req2Test-Bench** (arXiv 2610.36584, code-philia/Req2Test-Bench, v1.1.0, commit c0d7138): xương sống định lượng. Sinh test từ yêu cầu dạng Gherkin. Chỉ số chính: KillComplete@1 (test chạy đạt VÀ diệt hết mutant mà test của lập trình viên diệt được), kèm Pass@1, mutation recall, API F1, coverage Jaccard. Bản gốc: Pass@1 tốt nhất 82.8% nhưng KillComplete@1 chỉ 33.8%.
- **DevBench/DevEval** (arXiv 2403.08604, open-compass/DevEval, commit bb593c1f): chỉ dùng làm case study nhỏ cho master-ba, 5 repo Java (idcenter, java_heap, image-similarity, redis-cache, Actor_relationship_game). Build bằng Gradle, đo bằng JaCoCo (và PIT nếu chạy được).
- JavaBench đã loại. DesBench chưa có.
- Repo đã clone ở `~/work`: Req2Test-Bench, DevEval. master-ba (Python 3.11/uv, pipeline RF→BRD→SRS→BD+IT/ST→DD+UT) cần clone thêm khi cần.

## 3. Việc đầu tiên: kiểm môi trường (chưa chạy thí nghiệm, chưa tốn API)

1. `ps -p 1 -o comm=` phải ra `systemd`; `systemctl is-system-running`.
2. cgroup v2: `stat -fc %T /sys/fs/cgroup` = `cgroup2fs`; `cat /sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/cgroup.controllers` phải có memory, cpu, io, pids. Nếu thiếu: drop-in `/etc/systemd/system/user@.service.d/delegate.conf` với `Delegate=cpu cpuset io memory pids`, rồi báo anh chạy `wsl --shutdown` (không tự tắt WSL khi đang chạy phiên remote).
3. Tài nguyên: `free -h`, `nproc`, `df -h ~`. Cần RAM WSL ≥16 GB và trống ~50 GB. Máy là i5-11400H (6C/12T), dự kiến 4–6 worker.
4. Đọc `docs/environments.md` trong repo Req2Test-Bench và làm đúng theo đó (rootless Docker, bubblewrap, runtime pack). Cài những gì thiếu, báo cho anh danh sách trước khi dùng sudo cho việc lớn.

Báo cáo kết quả bước này cho anh (đạt/không đạt từng mục) trước khi sang bước 4.

## 4. Thử nghiệm nhỏ (smoke test)

Thứ tự, dừng ở lỗi đầu tiên và báo anh:
1. `req2test fetch --split eval --project python-docx`
2. `req2test validate --project python-docx --sample 20`
3. `req2test runtime preflight ...` (xem `--help` để lấy đúng tham số)
4. Thử 3 task: `run_agent` rồi `evaluate`, xem `req2test report`.
5. Lặp lại cho `algorand-sdk`.

Chỉ dùng python-docx và algorand-sdk. Bỏ Kapua (nặng, máy không đủ). Đo thời gian thật cho mỗi bước để ước lượng lại cả đợt chạy (ước tính mutation ~17–25 giờ trên máy này).

## 5. Thiết kế thí nghiệm (đã thống nhất, không tự đổi)

Biến thao tác duy nhất: nguồn của "oracle" (cách hiểu yêu cầu).

- Nhánh A: view target-hidden của benchmark (chuẩn).
- Nhánh A+: như A cộng đặc tả unit test do master-ba sinh (thử trước trên 3 feature).
- Nhánh B: view không giấu code, dựng từ `base.tar.zst`.
- Nhánh C: test của lập trình viên, chỉ để tham chiếu, KHÔNG dùng như nhóm đối chứng nhân quả.
- E1: A so với B. E1+: A so với A+. E2: B-buggy (~30 instance). E3: change request, chỉ ở DevBench.
- RQ1 và RQ2 giữ nguyên. RQ3 sửa: dùng mutant của benchmark (không tiêm lỗi tay) và xem Pass/coverage có dự đoán được KillComplete không. RQ4 thu nhỏ hoặc cắt.
- Nội dung 4 RQ (bổ sung 17/11/2026):
  - RQ1: Đặc tả UT khi chuyển thành test chạy được thì kiểm đúng điều kiện nghiệm thu tới đâu, sai ở khâu nào. Trên Req2Test: thang kết quả theo từng nhánh (generation, compilation, binding, execution, assertion failure, pass; lấy từ instances.jsonl). Trên DevBench: tỷ lệ ca UT của master-ba chuyển được thành JUnit chạy qua.
  - RQ2: Cấp thêm implementation thì khả năng phát hiện lỗi và tỷ lệ oracle sai đổi ra sao. Trả lời bằng E1 (A so với B) và E2 (B-buggy).
  - RQ3: Trong các test đã chạy qua, Pass và coverage có dự báo được KillComplete không. Dùng mutant của benchmark, không chèn lỗi tay. E1 cũng cấp số liệu cho RQ3.
  - RQ4: Lan truyền yêu cầu thay đổi. Chỉ làm trên DevBench (E3), thu nhỏ hoặc cắt; là thứ cắt đầu tiên khi chậm.
  - E1+ (A so với A+) trả lời câu JES cần nhất: đặc tả UT của master-ba có giúp test bắt lỗi tốt hơn không.
- Phân tích cặp: McNemar và cluster-bootstrap CI.
- Quy mô: ~348 instance, ~1.700 lượt sinh. Ngân sách API: 270–410 USD nếu dùng model rẻ, ~1.180 USD nếu Sonnet 5.5. KHÔNG bắt đầu lượt chạy lớn khi anh chưa duyệt ngân sách và model.
- Thứ tự cắt nếu thiếu thời gian: E3, mẫu Kapua, E2, số lần lặp 2→1, A+.

## 6. Rủi ro cần kiểm sớm

- WSL2: systemd, cgroup v2, RAM, ổ đĩa (mục 3).
- Dựng được view không giấu (nhánh B) bằng runtime pack hay không.
- master-ba có nhận file feature làm đầu vào (nhánh A+) hay không.
- Cổng model/API key và ngân sách.
- JES có chấp nhận Gherkin thay cho yêu cầu kiểu RF không; giảng viên có chấp nhận một preprint mới (10/2026) làm benchmark chính không.

## 7. Quy ước và lưu ý bắt buộc

- master-ba KHÔNG sinh code (Phase 10 chỉ là backlog spec).
- NameRTS không dựa trên call graph; đừng mô tả như vậy.
- Giữ tách bạch: đúng đắn RF→BD/DD khác với sự phù hợp DD→code.
- Ký hiệu: P1/P2/P3 là các mức coverage; M0–M4 là mốc thời gian. Đừng dùng lẫn.
- Số liệu của bài báo Req2Test lấy từ preprint; chỉ trích số sau khi đã mở nguồn. Chưa có kết quả nào chạy ra, đừng viết như thể đã có.
- Cài đặt vào `~/work`, trên ổ ext4 của WSL, không dùng `/mnt/c`.
- Chạy job dài trong `tmux`, ghi log ra file, để phiên có đóng thì job vẫn sống.
- Không xóa, không sửa file ngoài `~/work` nếu anh chưa cho phép.

## 8. Cách báo cáo

Sau mỗi bước chính, viết 3–5 dòng: đã làm gì, kết quả, bước tiếp theo, vấn đề cần anh quyết. Lưu log và số liệu thô vào `~/work/results/` để cả nhóm dùng lại cho báo cáo.
