# BG-19 · Slide bảo vệ phần Thuỳ Anh

Người làm: Đinh Thuỳ Anh · Ngày: 14/12/2026, cập nhật 20/12 · Việc: BG-19 (issue #54) · Trạng thái: xong (#87; sửa #98, #103, #162). Đã ghép vào slide bảo vệ chung `Presentation/Bao_ve/` (slide 20, 21, 39; #130)

Phần trình bày: RQ1 phần A+ (chương 5.1.3) và đặc tả UT của công cụ BA tạo sinh cùng nhánh A+ (chương 6). 3 slide, khoảng 1 phút 30 giây.

| File | Nội dung |
|---|---|
| `slides.pptx` | 3 slide; lời nói nằm trong ghi chú của từng slide |
| `loi_noi.md` | Lời nói theo slide và câu trả lời khi thầy hỏi |
| `make_data.py` | Tính mọi số trên slide từ dữ liệu gốc, ghi `data.json` |
| `make_slides.js` | Dựng `slides.pptx` từ `data.json` và `loi_noi.md` |

## Nguồn số

- Nhãn 415 ca UT: `work/WS3-thuyanh/ut_codes.csv`.
- κ và số ca trùng: `work/WS3-thuyanh/agreement.md` (sinh bởi `agreement.py`, đo trước thống nhất); số ca lệch trước và sau thống nhất: `agreement_thong_nhat.csv` (BG-16).
- Số instance A+ lượt 2 bị chặn hạn mức: `results/Aplus2r2/quota_events.tsv` (BG-18).
- Pass và KillComplete của A và A+ trên 45 instance, số instance đổi kết quả giữa hai lượt: `results/{E1,E1r2}/runs/*-A-*`, `results/{Aplus2,Aplus2r2}/runs/*` (`instances.jsonl`).
- Khâu hỏng của 14 lượt A+ trượt đã phân loại (6 lượt chạy thử, 8 lượt của lượt 1): `work/WS2-hien/fail_causes.csv`. 11 lượt trượt của A+ lượt 2 chưa phân loại: đếm từ `results/Aplus2r2/runs/*` (`instances.jsonl`), `make_data.py` dừng nếu `fail_causes.csv` đã có lượt 2.

Cùng cách đếm với `bao_cao/so_lieu_chuong.py`; số khớp chương 5.1.3 và chương 6.

## Chạy lại

```bash
python work/WS3-thuyanh/bao_ve/make_data.py        # ở gốc repo, ra data.json
cd work/WS3-thuyanh/bao_ve && node make_slides.js  # cần pptxgenjs, react, react-dom, react-icons, sharp
```

## Phần dùng AI

AI (Claude) viết `make_data.py`, `make_slides.js`, dựng slide và soạn nháp lời nói từ chương 5.1.3 và 6; Thuỳ Anh duyệt.

## Đối chiếu checklist `BAN_GIAO.md` mục 6

- κ 0,63 ghi "vừa phải", kèm số ca lệch trước (9) và sau thống nhất (0).
- A so với A+: ghi khác máy, tài khoản, ngày; 6/45 instance bị chặn hạn mức rồi sinh lại; loại bằng chứng *mô tả*.
- Báo cặp Pass kèm KillComplete.
- Gọi "bộ phận", "công cụ BA tạo sinh" (quy tắc 9).
