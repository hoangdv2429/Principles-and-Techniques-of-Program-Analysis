# BG-19 · Slide bảo vệ, phần Nguyễn Thị Thu Hiền

Người làm: Nguyễn Thị Thu Hiền · Ngày: 15/12/2026 · Việc: BG-19 (issue #54; PR hạn tối 16/12; Hoàng ghép).

Phần trình bày: **chương 2** (công trình liên quan và khoảng trống), **chương 3.2** (triết lý và phương pháp luận), **chương 5.1** (kết quả RQ1). Ba slide markdown, khoảng 1 phút 45 giây; lời nói từng slide ở `loi_noi.md` (cũng dùng để đọc khi thuyết trình). Hoàng ghép vào bộ slide chung.

| File | Nội dung |
|---|---|
| `slides.md` | Ba slide: từ khoá/sàng lọc tài liệu và khoảng trống; ba nguyên tắc phương pháp luận; RQ1 72/73 |
| `loi_noi.md` | Lời nói theo slide, câu chuyển ý, bảng câu hỏi có thể gặp |
| `make_data.py` | Đọc dữ liệu gốc, tính mọi số trên slide, ghi `data.json`; kiểm khớp số chính trong chương 5.1 |
| `data.json` | Số đã tính, sinh bởi `make_data.py` |

## Nguồn số

| Trên slide | Đọc từ |
|---|---|
| 1.046 → 527 → 2 → 12 bài | `work/WS2-hien/bg06_tim_kiem.md` (bảng "Kết quả sàng lọc", "Tổng giữ") |
| 72/73 = 98,6%, KTC [92,6; 99,97], 1 oracle; E1 59, A+ 14, A+ 14/14; nhóm 59/6/4/2/1 | `work/WS2-hien/fail_causes.csv`; KTC Clopper-Pearson dùng `ch5_1_so_lieu.cp` |
| 73/73 nhãn `assertion_failure` | `fail_causes.csv` cột `outcome` |
| 51 ca, κ = 0,632 | `work/WS3-thuyanh/agreement.md` (dòng Gộp) |
| 415 ca UT | `work/WS3-thuyanh/ut_codes.csv` |

## Chạy lại

```bash
python work/WS2-hien/bao_ve/make_data.py
python work/WS2-hien/ch5_1_so_lieu.py
```

## Dùng AI

AI (Claude Code) viết `make_data.py`, tính lại số từ file nguồn, soạn `slides.md` và `loi_noi.md` từ chương 2, 3.2, 5.1; Hiền đã đọc và duyệt ngày 15/12/2026. Chưa dựng `.pptx` (máy không có `python-pptx`); bản markdown theo cách của WS6/WS7 để Hoàng ghép.

## Đối chiếu checklist `BAN_GIAO.md` mục 6

- Số RQ1 dùng đúng 72/73, kèm phạm vi (E1 hai lượt + A+), người phân loại và rà soát.
- Nêu cặp lợi và hại ở chương 2/3.2 khi cần; không nói "KC tăng có ý nghĩa".
- A+ so với mức dao động ghi rõ là *sau khi xem số*; BG-09 là *theo giao thức*.
- κ = 0,632 ghi "vừa phải", kèm 51 ca chấm lại, 42 ca trùng.
- Loại bằng chứng: RQ1 là *mô tả*; DevBench là case study riêng ở chương 6, không gộp.
- Quy tắc 9: gọi "bộ phận", "công cụ BA tạo sinh"; không ghi tên công ty/công cụ/đường dẫn repo của công cụ.
- Quy tắc 10: mọi số trên slide đọc từ `data.json` sinh bởi `make_data.py`.
