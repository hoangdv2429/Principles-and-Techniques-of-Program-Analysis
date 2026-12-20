# BG-19 · Slide bảo vệ, phần của Hào

Người làm: Đoàn Chính Hào · 16/12/2026, sửa 17/12 (bảo vệ dự kiến sáng T7 26/12, #54); sửa 19/12: câu UTQ-01 ngoài mẫu theo Hoàng (#54), biên bản ký 18/12 (slide 4, lời nói, một câu hỏi đáp mới), bỏ mã BG trong slide và lời nói; sửa 20/12: slide 4 rút còn 4 ý ngắn theo soát chéo (#54) · Phần: bối cảnh tại công ty, AS-IS → TO-BE (ch1), case study DevBench (ch6, mục 6.3), theo #54 (13/12); BG-10 (mục 6.4), theo #47 (16/12).

| File | Nội dung |
|---|---|
| `slides.md` | 4 slide dạng markdown (3 slide phần chung, 1 slide BG-10 đặt sau phần BG-09 của Việt); Hoàng ghép vào deck chung. Slide 2 dùng Hình 1.2 (`../bao_cao/hinh/to_be.png`, vẽ lại bằng `../bao_cao/hinh/ve.sh`) |
| `loi_noi.md` | Lời nói khoảng 3 phút, thứ tự ghép đề xuất (xen với phần của Lưu), câu hỏi có thể gặp |

**Đầu vào:** `../bao_cao/ch1.md` (1.1, 1.2, 1.5, 1.6), `../khao_sat/to_be.md`, `../bao_cao/ch6_devbench.md` (6.3), `../bao_cao/ch6_bg10.md` (6.4) và phiếu `work/WS1-hoang/bg10/phieu_p1.md`.

**Nguồn số (quy tắc 10):** số DevBench (52, 40, 38, 12, 43/52, 19,8 và 27,0 điểm) do `../bao_cao/so_lieu.py` sinh ra `../bao_cao/so_lieu.md`; chạy lại 16/12, file không đổi:

```bash
python3 work/WS4-hao/bao_cao/so_lieu.py
```

Số 51/153 (UTQ-01 báo nhầm) lấy từ `work/WS1-hoang/cong1-cong-cu/cong1_ket_qua.md`, chương 6.1.6 (Thuỳ Anh đối chiếu bằng `work/WS3-thuyanh/utq01/do_utq01.py`); 50 ca ngoài mẫu và 1/50 báo nhầm lấy từ mục 6.1.6 (`work/WS3-thuyanh/bao_cao/ch6.md`); slide chỉ dẫn lại, không tính mới. Biên bản ký 18/12: `Confirmation/README.md`.

**Câu chữ:** theo checklist `BAN_GIAO.md` mục 6: DevBench là *mô tả*, case study 2 repo; không gọi là triển khai tại doanh nghiệp; cổng 1 ghi đúng mức gợi ý theo quyết định 15/12. Quy tắc 9: chỉ "công ty", "bộ phận", "công cụ BA tạo sinh".

**Phần BG-10:** điểm L1–L4 và câu M1–M3 chép nguyên từ phiếu P1 (16/12), không tính trung bình; số +63% token chép từ `work/WS6-viet/xac_nhan/ket_qua.md` (mục 4, 5), đặt cạnh kỳ vọng của P1 ở L2 theo #54.

**Phần dùng AI:** Claude Code soạn slide và lời nói từ chương 1, `to_be.md` và chương 6 (mục 6.3, 6.4) của Hào. Hào cần đọc lại và tập nói trước khi gộp.
