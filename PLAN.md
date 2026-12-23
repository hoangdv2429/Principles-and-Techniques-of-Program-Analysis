# PLAN.md — IT5440 tiểu luận 1TT: chạy thực nghiệm Req2Test-Bench trên WSL

Dành cho phiên Claude Code chạy trong WSL của anh Hoàng Đỗ. Đọc hết file này trước khi làm gì.

## 1. Bối cảnh (ngắn)

- Môn IT5440 "Nguyên lý và kỹ thuật phân tích chương trình" (HUST). Đề tài 1TT, chương 09 (kiểm thử), hướng "đánh giá triển khai thực tế", công ty Z. Nhóm 7 người, mục tiêu điểm A.
- Điểm A cần báo cáo ở mức có thể nộp arXiv và xác nhận của công ty Z.
- Mốc: M1 18–19/11 (xong ≥2/4 nội dung), M2 25–26/11 (≥3/4), hoàn thành và bảo vệ trong tháng 12/2026. Ngày nộp chính xác chưa có, phải hỏi giảng viên.
- Hôm nay là 17/11/2026. Phần máy móc là đường găng của M1.

## 2. Hai benchmark đã chọn

- **Req2Test-Bench** (arXiv 2610.36584, code-philia/Req2Test-Bench, v1.1.0, commit c0d7138): xương sống định lượng. Sinh test từ yêu cầu dạng Gherkin. Chỉ số chính: KillComplete@1 (test chạy đạt VÀ diệt hết mutant mà test của lập trình viên diệt được), kèm Pass@1, mutation recall, API F1, coverage Jaccard. Bản gốc: Pass@1 tốt nhất 82.8% nhưng KillComplete@1 chỉ 33.8%.
- **DevBench/DevEval** (arXiv 2403.08604, open-compass/DevEval, commit bb593c1f): chỉ dùng làm case study nhỏ cho công cụ BA tạo sinh, 5 repo Java (idcenter, java_heap, image-similarity, redis-cache, Actor_relationship_game). Build bằng Gradle, đo bằng JaCoCo (và PIT nếu chạy được).
- JavaBench đã loại. DesBench chưa có.
- Repo đã clone ở `~/work`: Req2Test-Bench, DevEval. Công cụ BA tạo sinh (Python 3.11/uv, pipeline RF→BRD→SRS→BD+IT/ST→DD+UT) cần lấy thêm khi cần.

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
- Nhánh A+: như A cộng đặc tả unit test do công cụ BA tạo sinh sinh ra (thử trước trên 3 feature).
- Nhánh B: view không giấu code, dựng từ `base.tar.zst`.
- Nhánh C: test của lập trình viên, chỉ để tham chiếu, KHÔNG dùng như nhóm đối chứng nhân quả.
- E1: A so với B. E1+: A so với A+. E2: B-buggy (~30 instance). (E3, change request: đã bỏ 07/12/2026.)
- **Bộ RQ chốt 07/12/2026 (Hoàng duyệt, theo `BAN_GIAO.md` BG-01; thay bộ RQ ngày 17/11/2026) (Duy điều phối).** E3 (change request) và RQ4 cũ (lan truyền yêu cầu thay đổi) đã bỏ hẳn.
  - RQ1: Khi agent chuyển yêu cầu thành test chạy được, test hỏng ở khâu nào trên thang sinh → biên dịch → nối → thực thi → oracle, với tỷ lệ bao nhiêu? Chỉ số: tỷ lệ theo khâu, Pass@1. Dữ liệu: E1, A+, DevBench.
  - RQ2: Thấy code (đúng hoặc có lỗi) và chỉ dẫn "kịch bản là chuẩn" thay đổi Pass, KC, tỷ lệ bắt lỗi cài và tỷ lệ chép lỗi ra sao? Chỉ số: Pass, KC, M1, chép lỗi, báo động giả. Dữ liệu: E1 2 lượt, E2, y1-mo-rong.
  - RQ3: Trong các test đã đạt, Pass và độ phủ dự báo KC tới đâu; mutant sống vì test không chạy tới hay chạy tới mà không kiểm? Chỉ số: P(KC | pass), AUC, mutant sống theo vùng. Dữ liệu: E1, A+, cổng 4. Dùng mutant của benchmark, không chèn lỗi tay.
  - RQ4: Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao? Chỉ số: KC của A, A+, A+ sau cổng; token, thời gian; Likert. Dữ liệu: Aplus2, Aplus2r2, BG-09, BG-10.
  - E1+ (A so với A+) trả lời câu công ty cần nhất, nay thuộc RQ4: đặc tả UT của công cụ BA tạo sinh có giúp test bắt lỗi tốt hơn không.
- Phân tích cặp: McNemar và cluster-bootstrap CI.
- Quy mô: ~348 instance, ~1.700 lượt sinh. Ngân sách API: 270–410 USD nếu dùng model rẻ, ~1.180 USD nếu Sonnet 5.5. KHÔNG bắt đầu lượt chạy lớn khi anh chưa duyệt ngân sách và model.
- Thứ tự cắt nếu thiếu thời gian (kế hoạch ban đầu; E3 đã bỏ): E3, mẫu Kapua, E2, số lần lặp 2→1, A+.

## 6. Rủi ro cần kiểm sớm

- WSL2: systemd, cgroup v2, RAM, ổ đĩa (mục 3).
- Dựng được view không giấu (nhánh B) bằng runtime pack hay không.
- Công cụ BA tạo sinh có nhận file feature làm đầu vào (nhánh A+) hay không.
- Cổng model/API key và ngân sách.
- Bộ phận có chấp nhận Gherkin thay cho yêu cầu kiểu RF không; giảng viên có chấp nhận một preprint mới (10/2026) làm benchmark chính không.

## 7. Quy ước và lưu ý bắt buộc

- Công cụ BA tạo sinh KHÔNG sinh code (Phase 10 chỉ là backlog spec).
- NameRTS không dựa trên call graph; đừng mô tả như vậy.
- Giữ tách bạch: đúng đắn RF→BD/DD khác với sự phù hợp DD→code.
- Ký hiệu: P1/P2/P3 là các mức coverage; M0–M4 là mốc thời gian. Đừng dùng lẫn.
- Số liệu của bài báo Req2Test lấy từ preprint; chỉ trích số sau khi đã mở nguồn. Chưa có kết quả nào chạy ra, đừng viết như thể đã có.
- Cài đặt vào `~/work`, trên ổ ext4 của WSL, không dùng `/mnt/c`.
- Chạy job dài trong `tmux`, ghi log ra file, để phiên có đóng thì job vẫn sống.
- Không xóa, không sửa file ngoài `~/work` nếu anh chưa cho phép.

## 8. Cách báo cáo

Sau mỗi bước chính, viết 3–5 dòng: đã làm gì, kết quả, bước tiếp theo, vấn đề cần anh quyết. Lưu log và số liệu thô vào `~/work/results/` để cả nhóm dùng lại cho báo cáo.
