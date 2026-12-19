# Hình 1: từ test chạy đạt đến test bắt được lỗi

- **Người làm:** Hoàng. AI trên máy chính viết script và vẽ nháp; Hoàng duyệt.
- **Ngày:** 17/12/2026
- **Dùng ở:** bài báo (tiếng Anh), trang Tóm tắt của báo cáo và slide (tiếng Việt).

Hình cho thấy hai chỗ hao hụt: test không chạy đạt, và test chạy đạt nhưng sót lỗi. Cổng 2 và cổng 4 đặt đúng hai chỗ đó.

## Đầu vào

- Phần (a): `results/E1/runs/E1-A-*/*/th/instances.jsonl` (lượt 1, nhánh A) và `work/WS2-hien/fail_causes.csv`.
- Phần (b): `work/WS6-viet/xac_nhan/analyze_final.py`, 38 cặp của lượt xác nhận. Cột cuối là KC ngoài mẫu, không tính 10 mutant đã dùng ở cổng 4.

Hai phần dùng hai lượt chạy khác nhau: (a) không có đặc tả UT, (b) cả hai nhánh đều có. Không so trực tiếp cột của (a) với cột của (b).

## Cách chạy lại

```
python3 -I -B work/WS1-hoang/hinh1/hinh1.py           # ghi hinh1.json, hinh1_en.tikz, hinh1_vi.tikz
python3 -I -B work/WS1-hoang/hinh1/hinh1.py --check   # so với bản đã commit
python3 -I -B work/WS1-hoang/hinh1/hinh1.py --pdf     # cần xelatex; .png cần thêm pymupdf
```

Trong LaTeX cần `tikz` với thư viện `arrows.meta`.
