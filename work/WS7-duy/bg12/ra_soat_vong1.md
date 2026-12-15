# BG-12 · Biên bản rà soát cách viết số liệu (Vòng 1 — 15/12/2026)

Người rà soát: Lê Hoàng Duy (WS7) · Ngày: 15/12/2026 · Mốc dữ liệu: `main` (`75c41a3`) kèm đối chiếu nhánh của các PR đang mở (`#104`, `#105`, `#106`, `#107`, `#108`, `#61`).

## 1. Phạm vi và tiêu chí

Rà toàn văn các chương 1–7 (chương 8 đang ở PR `#61`, chờ BG-10 và bản chốt) theo đủ 12 mục checklist ở `BAN_GIAO.md` mục 6, quy tắc 9 (ẩn danh đối tác/công cụ), quy tắc 10 (mọi số có script chạy lại được) và yêu cầu đầu đề bảng cho `ghep.py`.

## 2. Kết quả tổng hợp theo 12 mục checklist (`BAN_GIAO.md` mục 6)

| # | Mục checklist | Trạng thái vòng 1 | Ghi chú / việc cần xử lý |
|---|---|---|---|
| 1 | RQ2: không viết "KC tăng có ý nghĩa"; ghi gộp +4,7 điểm là phụ, từng lượt chưa đạt p < 0,05 | **Đạt** | `ch3_1_3_3.md`, `ch3.md` (3.2.1), `ch5_2.md`, `ch7.md` đều viết đúng. |
| 2 | RQ1: một con số 72/73 kèm phạm vi và người duyệt (BG-05); không còn 58/59 | **Đạt (sau `#104`)** | Không còn 58/59 ở bất kỳ chương nào. Trên `main`, `ch5_1.md:84` còn câu diễn giải rộng ("phép kiểm chưa được thực hiện") và dẫn `6.D.3`; đã sửa ở PR `#104`. |
| 3 | Cổng 1, cổng 2 (R2b), `context.table`: ghi *trần lợi ích sau khi xem số*; cổng 1 là ước lượng lạc quan | **Đạt** | `ch3.md` (3.2.4), `ch6.md` (6.1.6 UTQ-01), `ch7.md` (7.4.2) đều ghi rõ. |
| 4 | +10,9 điểm M1 (y1-mo-rong) kèm báo động giả 25/320 vs 20/320 và nhãn chép lỗi 1 người duyệt | **Đạt** | `ch3_1_3_3.md`, `ch5_2.md` đều ghi đủ cặp lợi–hại và nguồn nhãn. |
| 5 | BG-17: giải thích KC 47,8% vs 31,3% bài gốc do chỉ 2 dự án | **Thiếu khi ghép PDF** | Nội dung đã viết tốt ở `work/WS3-thuyanh/bao_cao/ch5_1.md` (mục 5.1.5), nhưng **chưa được ghép** vào `work/WS2-hien/bao_cao/ch5_1.md` hay `ghep.py`! Cần Lưu bổ sung phần `5.1.5` của Thuỳ Anh vào `CHUONG` trong `ghep.py` (ngay sau `ch5_1.md` của Hiền). |
| 6 | A vs A+: khác máy, tài khoản, ngày chạy; 6/45 instance bị chặn hạn mức A+ lượt 2 (BG-18) | **Đạt** | Đầy đủ ở `ch4.md`, `ch5_1.md` (5.1.3), `ch6.md` (6.1.2, 6.1.8), `ch7.md` (7.4.2). |
| 7 | Đồng thuận mã hoá: κ = 0,63 là "vừa phải", kèm số ca lệch trước/sau thống nhất (BG-16) | **Đạt** | Đầy đủ ở `ch3.md` (3.2.5), `ch6.md` (6.1.4), `ch7.md` (7.4.1). Đã sửa chỗ trỏ tạm `6.x.4` thành `6.1.4` ở `ch7.md` (WS7). |
| 8 | Mỗi kết quả ghi loại bằng chứng (*theo giao thức*, *mô tả*, *sau khi xem số*) | **Gần đạt** | Hầu hết các chương đã ghi rõ. Gợi ý nhỏ cho `ch5_2.md` (Việt): nêu rõ trực tiếp nhãn `*theo giao thức*` cho E1 từng lượt và M1 của y1-mo-rong (hiện đã ghi hậu nghiệm/mô tả nhưng chưa in đậm/nghiêng nhãn *theo giao thức* ngay trong 5.2, dù đã có ở Bảng 4.2). |
| 9 | Luôn báo cặp lợi và hại (bắt lỗi kèm báo động giả; Pass kèm KC) | **Đạt** | Đầy đủ ở ch3, ch5, ch6, ch7. |
| 10 | Không đổi phép phân tích chính sau khi thấy số; phép mới ghi là phân tích phụ | **Đạt** | Đã đồng bộ 4.5 (Duy) và 5.2 (Việt, `#101`). |
| 11 | Quy tắc 10: mọi số có script chạy lại được | **Đạt (sau `#104`, `#106`)** | `make_tables.sh` đạt 25/26 trên `main`; lỗi `scipy` của `ch5_1_so_lieu.py` đã sửa ở `#104`; thứ tự glob không tất định ở `cong4.py` đã sửa ở `#106`. |
| 12 | Quy tắc 9: không tên công ty, công cụ, đường dẫn repo công cụ | **Đạt** | Quét tự động toàn bộ 15 tệp chương báo cáo: 0 vi phạm. |

## 3. Các điểm cụ thể cần xử lý theo từng người trước vòng cuối (12:00 18/12)

### Hiền (`work/WS2-hien/`, PR `#104`)
- **Cần sửa trước khi gộp `#104`:** ở `bao_cao/ch3.md` dòng 33 và `bao_cao/ch2.md` dòng 71 (Bảng 2.1), sửa ngày gửi gói BG-10 từ `"17/12"` thành **`15/12`** (đúng nhận xét máy chính chiều 15/12).
- Các mục khác ở `#104` (`ch5_1.md` bỏ `6.D.3` và sửa câu diễn giải 72/73, bỏ `scipy` ở `ch5_1_so_lieu.py`, thêm đầu đề bảng) đã sạch.

### Hào (`work/WS4-hao/`, PR `#105`)
- **Cần sửa trước khi gộp `#105`:**
  1. Trong `khao_sat/to_be.md`: ô ngưỡng chặn cổng 1 tách rõ 2 ý theo nguồn (ý P1 ở `[B §8 câu 1]` và quyết định giữ mức gợi ý ngày 15/12 của nhóm ở `#96`/mục 6.1.6), như máy chính đã nêu chiều 15/12.
  2. Trong `bao_cao/hinh/to_be.tikz`: tách dòng chú thích cuối thành 2 dòng theo góp ý của Lưu để hình không bị thu nhỏ chữ trong PDF.
- Các mục P0 khác ở `#105` (bỏ `[Kiểm khi chốt …]`, vai trò kép nguồn `[H]`, đổi `6.D` → `6.3`, khung `ch6_bg10.md`) đã sạch.

### Lưu (`work/WS5-luu/bao_cao/latex/ghep.py`)
- **Ba điểm cần thêm khi ghép PDF mới:**
  1. **Ghép mục 5.1.5 (BG-17)** từ `work/WS3-thuyanh/bao_cao/ch5_1.md` vào cuối mục 5.1 trong `CHUONG` của `ghep.py` (để báo cáo có phần giải thích 47,8% vs 31,3%, đáp ứng checklist mục 5 của BG-12).
  2. **Ghép Phụ lục A (CRediT & khai báo AI)** từ `work/WS7-duy/bao_cao/phu_luc_credit_ai.md` vào `gen/phu_luc.tex` (đáp ứng lời cam đoan ở đầu báo cáo và yêu cầu P0 của đánh giá lần 2).
  3. Hoàn thiện P0 dãn dòng 1,5 và ánh xạ Hình 1.2 (`to_be.tikz`) sau khi `#105` gộp.

### Thuỳ Anh (`work/WS3-thuyanh/`)
- Đã hoàn thành P0/P1 ở `#98` và `#103` (`ch6.md` 6.1.1–6.1.8, 5 đầu đề bảng, UTQ-01 102/153, sửa dòng duyệt nhãn 24 từng ca / 391 theo nhóm).
- Kiểm lại một dòng nhỏ ở `work/WS3-thuyanh/bao_cao/ch5_1.md` mục 5.1.5: thêm đầu đề bảng (`*Bảng 5.x. Đối chiếu Pass và KillComplete...*`) cho bảng đối chiếu 47,8% vs 31,3% để khi Lưu ghép vào `ghep.py` không bị cảnh báo thiếu đầu đề bảng.

### Việt (`work/WS6-viet/`)
- `ch5_2.md` và `ch6_bg09.md` (sau `#101`) đã đạt yêu cầu P0/P1 (đồng bộ 4.5, bỏ dòng nháp, dịch thuật ngữ, thêm phân tích đường sửa và kênh lộ sandbox cổng 2).
- Gợi ý nhỏ (không chặn): ghi rõ chữ `*theo giao thức*` cho E1 từng lượt và M1 ở `ch5_2.md` để đồng nhất định dạng với các chương khác.

### Duy (`work/WS7-duy/`)
- Đã sửa trong đợt này (15/12): thêm 2 threat 7.4.2 và vai trò kép 7.4.3 ở `ch7.md`; sửa `6.x.4` → `6.1.4` ở `ch7.md` và `6.D` → `6.3` ở `ch4.md`; bổ sung đầu đề cho đủ 5 bảng thiếu (và bảng mới ở 4.5) tại `ch3_1_3_3.md`, `ch4.md`, `ch5_3.md`; tạo `bao_cao/phu_luc_credit_ai.md`.

### Hoàng (`work/WS1-hoang/`)
- Chương 8 (`#61`) và phần CRediT/khai báo AI của Hoàng: sẽ rà ở **BG-12 vòng cuối** sau khi `#61` cập nhật số BG-09/BG-10 và gộp lên `main` (trước 12:00 18/12).

## 4. Kế hoạch BG-12 vòng cuối

Sau khi `#104`, `#105`, `#106`, PR mới của WS7, `ch8.md`, và kết quả/câu dự phòng BG-10 (mốc 12:00 18/12) lên `main`, Duy sẽ rà lại toàn bộ `gen/canh_bao.md` của `ghep.py` và chạy lại `make_tables.sh` để xác nhận đủ điều kiện gửi Lưu xuất PDF bản cuối.
