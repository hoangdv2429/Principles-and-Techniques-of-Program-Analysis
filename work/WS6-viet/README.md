# Sản phẩm WS6 — Trần Tuấn Việt

## README Aplus2 — 22/11/2026

- Người hoàn thiện: Trần Tuấn Việt. Sản phẩm: [README Aplus2](../../results/Aplus2/README.md), theo ngoại lệ Việc 1 trong TASK.md.
- Bổ sung môi trường lịch sử và cấu hình máy hiện tại tách riêng, thời gian lô, số lượt gọi/lỗi, phân bố mẫu và kiểm tra A+ chỉ thêm một fact.
- Đầu vào, cách chạy lại phép kiểm số liệu, script nhúng và bản ghi đo máy: [aplus2-readme-evidence.md](aplus2-readme-evidence.md).
- AI hỗ trợ đọc log, tính số liệu, đo cấu hình hiện tại và soạn tài liệu. Không chạy lại benchmark, không sửa dữ liệu/kết quả. Chưa xác nhận cấu hình CPU/RAM hiện tại chính là cấu hình lúc chạy.

## Rà soát thiết kế E2 — 21/11/2026

- Người phụ trách: Trần Tuấn Việt (`viettt`); Việt đã chọn giữ mẫu E2 cho mục tiêu thăm dò ngày 21/11/2026, chờ Hoàng chốt thiết kế.
- Báo cáo: [e2-review.md](e2-review.md).
- Script đọc/tính độc lập: [check_e2_inputs.py](check_e2_inputs.py).
- Bằng chứng theo 30 instance: [e2-input-evidence.json](e2-input-evidence.json).
- Đầu vào: `results/E2/README.md`, `results/E2/inputs/`, task và kết quả E1/E1r2 nhánh B; kit 1.1 và source views tại `/home/recollector/.req2test/{kits,views}/`. Sau phép tính riêng mới đối chiếu `tools/e2/select.py` và `tools/overnight/viewb.py`.
- Chạy lại từ gốc repo: `python3 work/WS6-viet/check_e2_inputs.py`. Cần Python 3 và zstd có sẵn; script chỉ in JSON ra stdout. So nội dung JSON với file bằng chứng; không cần chạy benchmark, tạo môi trường hay sinh test. Đường dẫn kit/views hiện cố định cho máy này; máy khác cần cùng dữ liệu và điều chỉnh DATA trong bản script thuộc thư mục WS6 của mình.
- AI hỗ trợ: viết phép đọc/tính, tra bằng chứng file/dòng, so source, soạn báo cáo và đề xuất; ghi lại lựa chọn giữ mẫu theo xác nhận của Việt. Xác nhận lựa chọn không thay thế việc Việt tự kiểm tra toàn bộ bằng chứng.
- Không mở kết quả chấm E2, prediction hay log sinh/chấm E2; không chạy E2; không sửa thiết kế hoặc dữ liệu đầu vào. Workspace lịch sử không còn source nên báo cáo chỉ xác minh tĩnh đường chèn và byte gói nguồn.

Danh mục được ghi theo mốc thực hiện; trạng thái mới nhất ở phần cập nhật ngày 16/12 bên dưới.

## BG-08 · Giao thức xác nhận cổng 2 và cổng 4 — 07/12/2026

- Bộ sản phẩm, nguồn dữ liệu, cách chạy lại và khai báo AI: [xac_nhan/README.md](xac_nhan/README.md).
- [Giao thức đã gộp #29](xac_nhan/giao_thuc.md), [pipeline và tái lập](xac_nhan/HUONG_DAN.md).
- Đã kiểm dữ liệu cũ, chọn 40 instance chưa dùng theo ID và khóa mẫu mutant từ metadata kit. Chỉ kiểm ngoại tuyến, chưa sinh test hay tiêu hạn mức model thí nghiệm. Tại mốc 07/12 chưa thực hiện BG-09; sau đó giao thức đã được duyệt và gộp (#29).

## BG-09 và nháp bàn giao 14/12/2026

Kết quả và tái lập: [ket_qua.md](xac_nhan/ket_qua.md), [analyze_final.py](xac_nhan/analyze_final.py). Việt chạy lại với export local; Duy kiểm độc lập. Nháp [BG-11](bao_cao/README.md), [BG-15](bg15_credit.md), [BG-19](bao_ve/README.md), [BG-13](arxiv/README.md) do ChatGPT hỗ trợ soạn từ nguồn repo, chờ Việt duyệt và BG-12. Không chạy thêm benchmark. Tại mốc 14/12, BG-10 chờ gói Hào; xem trạng thái cập nhật dưới đây.

## Cập nhật bàn giao — 16/12/2026

- BG-09: Hoàng duyệt cuối, Duy kiểm chứng số chính; [kết quả](xac_nhan/ket_qua.md), [script](xac_nhan/analyze_final.py), [đường sửa G2/G4](xac_nhan/repair_paths.py). Không thay giao thức hoặc kết quả chính.
- BG-11/BG-13: [mục 5.2](bao_cao/ch5_2.md), [mục 6.2](bao_cao/ch6_bg09.md), [hai hình và hướng dẫn tái lập](bao_cao/figures/README.md) (#107), [arXiv RQ2](arxiv/rq2.md), [verification gates](arxiv/verification_gates.md). Hình kiểm bằng `python3 -B work/WS6-viet/bao_cao/figures/make_figures.py --check`; ghép bản cuối do nhóm phụ trách.
- [CLI review v0.3](gates/README.md) (#108) và [replay ngoại tuyến](gates_offline/README.md) (#111) đã gộp; Python hỗ trợ từ 3.10 theo yêu cầu nghiệm thu. P1 đã chạy replay, [artefact](gates_offline/replay_p1/summary.json) ở main; cập nhật mục 6.2 và README replay ở #122 (chờ review). Lượt replay chỉ đọc test và receipt, không chấm lại test hay chứng minh hiệu quả tại bộ phận.
- [Diff 21 candidate](test_diff/README.md) và [kiểm số bổ sung](test_diff/check_followup.py) (#114) đã gộp; phân loại AI đề xuất, Việt duyệt. Đối chiếu best-of-two #102 do Hoàng. Chạy `python3 -B work/WS6-viet/test_diff/analyze_diff.py --count` và `python3 -B work/WS6-viet/test_diff/check_followup.py` từ gốc repo, không gọi model.
- Đối chiếu FPR benchmark trước G4 (hậu nghiệm, chờ rà): [script chỉ đọc](xac_nhan/check_pre_g4.py), [ghi chú và giới hạn](xac_nhan/ket_qua.md). Đầu vào receipt/đánh giá BG-09 và #102 trên main, effective pool/mẫu khóa; chạy `python3 -B work/WS6-viet/xac_nhan/check_pre_g4.py` từ gốc repo. Giữ nguyên bảng BG-09 ban đầu, không thêm kiểm định hay chấm mutation.
- BG-15: [bảng CRediT và khai báo AI cập nhật](bg15_credit.md), gửi Duy tổng hợp. BG-19: [slide và lời nói](bao_ve/README.md). Phiếu BG-10 P1 đã có (#113); nhóm phụ trách BG-10 tổng hợp, Việt không thu phiếu hay duyệt nhãn hợp đồng.
- BG-14: replay hiện yêu cầu commit CLI lịch sử cùng hash đã khóa; bản repo công bố một commit không có commit gốc chưa được xác nhận có thể chạy. Đề nghị Hoàng/Duy/Lưu chốt cách đóng gói và kiểm thử trên chính bản công bố; không bỏ kiểm hash hay sửa CLI v0.3.

AI ChatGPT hỗ trợ rà tài liệu, chuẩn bị script kiểm FPR và đối chiếu trên bản sao Git blob, soạn cập nhật; Việt chịu trách nhiệm kiểm tra nội dung trước khi gộp. Không chạy model, benchmark hoặc test sinh trong lượt rà này. Không thay dữ liệu gốc hay phần việc của người khác.
