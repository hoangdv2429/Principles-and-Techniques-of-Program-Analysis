# Kiểm kỹ thuật V1.0 — 17/12/2026

ChatGPT thực thi trên môi trường thử riêng Python 3.12.16, venv với Behave 1.3.3 và dependency khóa trong requirements.txt. Việt/nhóm cần xác nhận trước khi nghiệm thu. Không phải test trên máy Việt hoặc máy doanh nghiệp.

- `python -B -m unittest -v test_gates test_behave_adapter`: **31/31 PASS** (15 test gốc v0.3, 16 test adapter). Log `test_run.txt`.
- `python -B run_demo.py --out <new-dir>`: **3/3 PASS**; tất cả dùng Behave thật, không mock kết quả. Chạy baseline và từng mutant bằng bản sao nguồn mới; mỗi ca kiểm hash đầu vào trước/sau.
- Normal: G2 pass, G4 warning; discount-small killed, threshold-strict survived.
- Boundary: G2 pass, G4 no_warning; discount-small killed, threshold-strict killed.
- Unknown: G2 pass, G4 inconclusive; runtime-error unknown, discount-small killed, threshold-strict survived.
- Kiểm âm: baseline assertion fail chặn mutation; thiếu binding, không có scenario, timeout và hooks không hỗ trợ đều unknown; sai hash hoặc compile error của mutant là unknown; từ chối patch nhập nhằng, đường dẫn thoát src/, ghi đè output hoặc chạy thiếu cờ trusted. Test assertion có bước sau bị bỏ qua chỉ tính killed nếu assertion xác nhận và các scenario khác hợp lệ.
- Test dự án Python clamp mới, khác fixture discount: baseline pass, mutant bị kiểm thử phát hiện. Đây là kiểm kỹ thuật của người phát triển/AI, **không thay thế kiểm độc lập trên máy sạch**.
- CLI gốc v0.3 giữ nguyên Git blob SHA-1 `1a9446cbea001299d5bf37f96eec2fdb3b71dd1a`. Sơ đồ SVG sinh bằng Graphviz từ architecture.dot.

G1/G3 manual, Java adapter chưa có, mẫu địa phương không phải benchmark, không tự sinh mutant hay chạy model. Cần môi trường cô lập cho input không tin cậy; adapter không cung cấp sandbox. Không chấm lại BG-09, không đổi số liệu.
