# Chương 8 · Kết luận (BG-11)

- **Người làm:** Đỗ Việt Hoàng. **Ngày:** 13/12/2026 (nháp).
- **Tệp:** `ch8.md` (chương), `ch8_so.py` (sinh mọi số), `ch8_so.md` (bảng số do script ghi, không sửa tay).
- **Trạng thái:** RQ1–RQ3 và phần A+ của RQ4 xong nháp. Phần BG-09 và BG-10 của RQ4 để trống, điền sau khi `work/WS6-viet/xac_nhan/ket_qua.md` có số chính và biên bản đối chiếu của Duy (lịch ở issue #54).

## Đầu vào (chỉ đọc)

| Số | Nguồn |
|---|---|
| RQ1: 73 lượt trượt, nhãn `outcome`, 72/73 | `results/E1*/runs/*/*/th/instances.jsonl`, `results/Aplus/`, `results/Aplus2/`; `work/WS2-hien/fail_causes.csv` |
| RQ2: E1 Pass, KC, McNemar, KTC gộp | `results/E1/`, `results/E1r2/` (cluster bootstrap theo file feature, phân tầng theo project, 10000 lần, seed 20261118 như `tools/e1/analyze.py`) |
| RQ2: y1-mo-rong, B-norun | chạy lại `work/WS1-hoang/y1-mo-rong/tinh.py`, `tinh_m2.py`, `work/WS1-hoang/y-kien-1-2/tinh_y_kien_2.py` trong bản sao tạm, đọc file kết quả; script kiểm chạy lại ra đúng file đã commit |
| RQ3: P(KC \| pass), AUC coverage J | `results/E1*/runs/*/*/th/instances.jsonl`, test đã đạt, gộp hai nhánh |
| RQ4: A so với A+ | `results/Aplus2/`, `results/Aplus2r2/` và nhánh A của E1 trên cùng 45 instance |

Câu "A+ không khác A nhiều hơn mức dao động" trích từ `work/WS7-duy/aplus_vs_noise.md` (của Duy), không phải số của chương này.

## Chạy lại

```sh
python3 -I -B work/WS1-hoang/bao_cao/ch8_so.py           # in và ghi ch8_so.md (vài giây)
python3 -I -B work/WS1-hoang/bao_cao/ch8_so.py --check   # mọi số trong ch8.md phải có trong bảng số
```

Chỉ cần Python 3 (thư viện chuẩn). Không gọi model, không dựng môi trường chấm, không ghi ra ngoài thư mục này.

## Đối chiếu

Mọi số khớp `work/WS7-duy/dong_gop.md` (BG-04) và `results/E1/RESULTS.md`, `results/E1r2/RESULTS.md` (P(KC | pass) 54,4% và 57,3%; AUC 0,87 và 0,89 ở dòng "Gộp / A+B").

## Phần dùng AI

Claude Code (Claude Opus 5.5) trên máy chính viết `ch8_so.py` và soạn nháp `ch8.md` theo yêu cầu của Hoàng ngày 13/12. Hoàng cần tự đọc và duyệt câu chữ, nhất là câu trả lời RQ4 và mục 8.2, trước khi gộp.
