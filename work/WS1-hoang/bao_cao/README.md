# Chương 8 · Kết luận (BG-11)

- **Người làm:** Đỗ Việt Hoàng. **Ngày:** 13/12/2026 (nháp RQ1–RQ3); 16/12/2026 (thêm BG-09, BG-10, mục 8.2–8.4; tối 16/12 thêm mục 8.5, đóng góp đã chuyển cho bộ phận và biên bản ghi nhận); 18/12/2026 (mục 8.5 theo biên bản đã ký); 22/12/2026 (câu UTQ-01 ở mục 8.4, `ch8_so.py` đọc thêm phép đo 109 ca; Claude Code soạn).
- **Tệp:** `ch8.md` (chương), `ch8_so.py` (sinh mọi số), `ch8_so.md` (bảng số do script ghi, không sửa tay).
- **Trạng thái:** đủ bốn RQ, chờ Hoàng duyệt câu chữ. Script đọc `work/WS1-hoang/bg09-best2/` (#102) và `work/WS1-hoang/bg10/phieu_p1.md` (#113), cả hai đã gộp 16/12; thiếu thì script dừng và báo.

## Đầu vào (chỉ đọc)

| Số | Nguồn |
|---|---|
| RQ1: 73 lượt trượt, nhãn `outcome`, 72/73 | `results/E1*/runs/*/*/th/instances.jsonl`, `results/Aplus/`, `results/Aplus2/`; `work/WS2-hien/fail_causes.csv` |
| RQ2: E1 Pass, KC, McNemar, KTC gộp | `results/E1/`, `results/E1r2/` (cluster bootstrap theo file feature, phân tầng theo project, 10000 lần, seed 20261118 như `tools/e1/analyze.py`) |
| RQ2: y1-mo-rong, B-norun | chạy lại `work/WS1-hoang/y1-mo-rong/tinh.py`, `tinh_m2.py`, `work/WS1-hoang/y-kien-1-2/tinh_y_kien_2.py` trong bản sao tạm, đọc file kết quả; script kiểm chạy lại ra đúng file đã commit |
| RQ3: P(KC \| pass), AUC coverage J | `results/E1*/runs/*/*/th/instances.jsonl`, test đã đạt, gộp hai nhánh |
| RQ4: A so với A+ (Pass, KC, coverage J) | `results/Aplus2/`, `results/Aplus2r2/` và nhánh A của E1 trên cùng 45 instance |
| RQ4: BG-09 (KC_ngoài, Pass, p, KTC, cảnh báo cổng) | chạy lại `work/WS6-viet/xac_nhan/analyze_final.py` của Việt (chỉ in JSON, không ghi file) |
| RQ4: token BG-09 | `work/WS6-viet/xac_nhan/model_cost_observed.csv` (cộng theo nhánh) |
| RQ4: hai lần sinh so với bộ cổng | `work/WS1-hoang/bg09-best2/ket_qua.json`, kiểm bằng `tinh.py --check` (#102) |
| RQ4: phiếu BG-10 (L1–L4) | `work/WS1-hoang/bg10/phieu_p1.md` (#113) |
| 8.2: CLI chạy lại ngoại tuyến (số cảnh báo khớp BG-09) | `work/WS6-viet/gates_offline/replay_result/summary.json` (#111) |
| 8.5: CLI do P1 chạy lại | `work/WS6-viet/gates_offline/replay_p1/summary.json` (`d9d6dcc`; nhật ký `work/WS1-hoang/bg10/thu_p1.md`) |

Mục 8.5 tóm nội dung biên bản ghi nhận của bộ phận. **Trưởng bộ phận ký ngày 18/12/2026**, tích mức cao nhất ở mọi ô: đồng ý góp ý và đánh giá lượt xác nhận (ý 4); khả năng áp dụng "đã hoặc đang áp dụng vào quy trình", tính từ 15/12/2026; đồng ý công bố số liệu tổng hợp ẩn danh. Hoàng báo kết quả ký ngày 18/12; máy chính điền đoạn ở `ch8.md` theo bản nháp biên bản Hoàng đã soạn (bản bổ sung 17/12, để ngoài repo vì có tên thật). Bản gốc có tên đơn vị và chữ ký, nộp riêng cho giảng viên, không đưa vào repo. Phần ẩn danh ở `Confirmation/README.md`. Ngày 24/12 chủ repo công cụ gộp phần dùng được của PR (Hoàng xác nhận); mục 8.4 và 8.5 đã sửa theo. Câu "A+ không khác A nhiều hơn mức dao động" trích từ `work/WS7-duy/aplus_vs_noise.md` (của Duy), không phải số của chương này. Ý trả lời mở của phiếu BG-10 (M1–M3) tóm từ `phieu_p1.md`; diễn giải đầy đủ ở mục 6.4 của Hào.

## Chạy lại

```sh
python3 -I -B work/WS1-hoang/bao_cao/ch8_so.py           # in và ghi ch8_so.md (vài giây)
python3 -I -B work/WS1-hoang/bao_cao/ch8_so.py --check   # mọi số trong ch8.md phải có trong bảng số
```

Chỉ cần Python 3 (thư viện chuẩn). Không gọi model, không dựng môi trường chấm, không ghi ra ngoài thư mục này.

## Trang Tóm tắt (`tom_tat.tex`, 17/12/2026)

Một trang đặt ở đầu báo cáo: vấn đề, khoảng trống, ý chính (một câu), hình 1, kết quả, phạm vi. Câu về khoảng trống lấy từ mục 2.6 và bảng 2.3 của Hiền. AI trên máy chính soạn nháp, chờ Hoàng duyệt câu chữ.

Cách ghép vào bản LaTeX (phần của Lưu, đã dựng thử trong bản sao tạm: đúng một trang, số La Mã ii):

1. `ghep.py` chép `work/WS1-hoang/bao_cao/tom_tat.tex` vào `phan_dau/` và `work/WS1-hoang/hinh1/hinh1_vi.tikz` vào `gen/`, như đang làm với `as_is.tikz`.
2. Thêm `\input{phan_dau/tom_tat}` vào `main.tex`, ngay sau `\input{phan_dau/loi_cam_doan}`.

```sh
python3 -I -B work/WS1-hoang/bao_cao/tom_tat_kiem.py   # mọi số trong trang phải có trong ch8_so.md hoặc hinh1.json
```

## Đối chiếu

Mọi số khớp `work/WS7-duy/dong_gop.md` (BG-04) và `results/E1/RESULTS.md`, `results/E1r2/RESULTS.md` (P(KC | pass) 54,4% và 57,3%; AUC 0,87 và 0,89 ở dòng "Gộp / A+B"). Số BG-09 khớp `work/WS6-viet/xac_nhan/ket_qua.md` và mục 7.1 của Duy (p 0,0156, KTC [+11,1; +36,8]). Chạy lại 16/12 trên nhánh đã gộp `main` (`e29af43`, có #102 và #113): `--check` đạt, bảng số phần RQ1–RQ3 và A+ không đổi so với 13/12.

## Phần dùng AI

Claude Code (Claude Opus 5.5) trên máy chính viết `ch8_so.py` và soạn nháp `ch8.md` theo yêu cầu của Hoàng ngày 13/12, và thêm phần BG-09, BG-10, mục 8.2–8.4 ngày 16/12; soạn mục 8.5 từ bản biên bản Hoàng đưa và cho `ch8_so.py` đọc thêm `replay_p1` tối 16/12. Hoàng cần tự đọc và duyệt câu chữ, nhất là câu trả lời RQ4 và mục 8.2, trước khi gộp.
