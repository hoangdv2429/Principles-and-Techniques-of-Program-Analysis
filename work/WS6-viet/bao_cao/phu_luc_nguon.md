# Dữ liệu và mã nguồn của phần RQ2 và lượt xác nhận

Đường dẫn tính từ gốc repo. Phụ lục này là phần WS6 đề nghị ghép vào phụ lục dữ liệu và mã nguồn chung; không đổi tên các tệp hoặc thư mục thực nghiệm. Dữ liệu, phép tính và nhật ký đã có được giữ nguyên.

## RQ2 — Ảnh hưởng của mã nguồn và chỉ dẫn ưu tiên kịch bản

- Hai lượt E1, kết quả cặp: `results/E1rep/RESULTS.md`; phép tính theo giao thức: `tools/e1/analyze.py`; đối chiếu: `work/WS7-duy/dong_gop.md`.
- E2: `work/WS2-hien/e2_results.md`; nhánh không chạy thử: `work/WS1-hoang/y-kien-1-2/ket_qua.md`; thí nghiệm chỉ dẫn “kịch bản là chuẩn”: `work/WS1-hoang/y1-mo-rong/ket_qua.txt` và `work/WS1-hoang/y1-mo-rong/ket_qua_m2.txt`.
- Tái lập RQ2 từ gốc: `python3 -B work/WS6-viet/bao_cao/so_lieu.py`.

## Lượt xác nhận bộ kiểm chứng G2/G4

- Giao thức, kết quả và ghi chú hậu nghiệm: `work/WS6-viet/xac_nhan/giao_thuc.md`, `work/WS6-viet/xac_nhan/ket_qua.md`; biên bản kiểm độc lập: `work/WS7-duy/bg09/doi_chieu.md`.
- Kết quả theo giao thức: `python3 -B work/WS6-viet/xac_nhan/analyze_final.py`; phân tích mô tả theo đường sửa: `python3 -B work/WS6-viet/xac_nhan/repair_paths.py`.
- Đối chiếu hậu nghiệm cảnh báo trước sửa G4: `work/WS6-viet/xac_nhan/check_pre_g4.py`; chi tiết và phép tái lập phân loại sai khác: `work/WS6-viet/test_diff/summary.json`, `work/WS6-viet/test_diff/analyze_diff.py` (xem hướng dẫn trong README cùng thư mục).
- Đối chiếu hai lượt sinh có sẵn: `work/WS1-hoang/bg09-best2/ket_qua.json` và `work/WS1-hoang/bg09-best2/tinh.py` với `--check`; kiểm lại bảng số bổ sung: `python3 -B work/WS6-viet/test_diff/check_followup.py`.
- Chạy thử ngoại tuyến bởi người phát triển công cụ tại bộ phận: `work/WS6-viet/gates_offline/replay_p1/summary.json`, `work/WS6-viet/gates_offline/replay_p1/instances.tsv`; nhật ký PR [#118](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/118). Đây là nhập kết quả đã lưu, không phải chạy test/chấm lại.

Hình ngay sau Bảng 5.5 và Bảng 6.6 được sinh từ các dòng bảng bằng `python3 -B work/WS6-viet/bao_cao/figures/make_figures.py`; dùng `--check` để kiểm SVG mà không ghi lại. Không gọi model, không chấm lại benchmark.
