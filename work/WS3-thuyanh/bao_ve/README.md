# BG-19 · Slide bảo vệ phần Thuỳ Anh

Người làm: Đinh Thuỳ Anh · Ngày: 14/12/2026, cập nhật 20/12 · Việc: BG-19 (issue #54) · Trạng thái: xong (#87; sửa #98, #103, #162). Đã ghép vào slide bảo vệ chung `Presentation/Bao_ve/` (bản PR #170: slide 19, 20 và phụ lục 38; bố cục 4 slide mới ở PR #171 chờ ghép lại)

Phần trình bày: RQ4a, riêng đặc tả UT của công cụ BA tạo sinh có giúp test bắt lỗi tốt hơn không (chương 6), theo thứ tự của chương: slide 1 câu 1 (đặc tả UT thêm được gì, 6.1.3), slide 2 câu 2 (A+ so với A, 6.1.5), slide 3 luật UTQ-01 (6.1.6), slide 4 trả lời và ba việc công cụ cần (6.1.7). 4 slide, khoảng 2 phút 30 giây. Làm lại ngày 20/12: mỗi slide ghi câu hỏi đang trả lời; slide chung cần ghép lại theo bố cục mới.

| File | Nội dung |
|---|---|
| `slides.pptx` | 4 slide; lời nói nằm trong ghi chú của từng slide |
| `loi_noi.md` | Lời nói theo slide và câu trả lời khi thầy hỏi |
| `make_data.py` | Tính mọi số trên slide từ dữ liệu gốc, ghi `data.json` |
| `make_slides.js` | Dựng `slides.pptx` từ `data.json` và `loi_noi.md` |

## Nguồn số

- Nhãn 415 ca UT: `work/WS3-thuyanh/ut_codes.csv`.
- κ và số ca trùng: `work/WS3-thuyanh/agreement.md` (sinh bởi `agreement.py`, đo trước thống nhất); số ca lệch trước và sau thống nhất: `agreement_thong_nhat.csv` (BG-16).
- Ngưỡng phát hiện 6/45 instance (13,3 điểm), slide 2: tính trong `make_data.py` và `../bao_cao/so_lieu_chuong.py` (McNemar chính xác hai phía, 6/0 cho p = 0,031), khớp `work/WS7-duy/aplus_vs_noise.md`.
- Luật UTQ-01 (slide 3, 4; số ở slide 3): `utq01/utq01_doi_chieu.md` (415 ca, công cụ và bản viết lại), `utq01/ngoai_mau/ket_qua.md` (50 ca), `utq01/paths_109/ket_qua.md` (109 ca).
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
