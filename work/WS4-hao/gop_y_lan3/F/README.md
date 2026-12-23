# Góp ý lần 3, nhóm F: hình thức phần đầu báo cáo

- **Người làm:** Đoàn Chính Hào (WS4), làm thay cả nhóm theo góp ý lần 3 của thầy. **Ngày:** 23/12/2026.
- **Góp ý:** mục 3, đoạn "Hình thức": bìa thiếu MSSV; Lời cam đoan chưa có ngày và chữ ký; danh mục từ viết tắt mới có 5 mục; cách ghi học hàm của giảng viên.

## Đã sửa

| Việc | Tệp |
|---|---|
| Bìa có MSSV từng người (cột "Họ và tên", "MSSV") | `work/WS5-luu/bao_cao/latex/info.tex` (`\thanhVienNhom`), `phan_dau/bia.tex` |
| Lời cam đoan có ngày ký và bảng ký tên của 7 thành viên (STT, họ tên, MSSV, ô chữ ký để trống) | `info.tex` (`\ngayCamDoan`), `phan_dau/loi_cam_doan.tex` |
| Danh mục từ viết tắt: 5 lên 30 mục | `phan_dau/viet_tat.tex` |
| Bản Word đọc cùng danh sách thành viên, ngày ký và bảng ký tên | `work/WS1-hoang/bao_cao/word/dung_word.py`, `loc_word.lua` (cho qua dấu tab dạng openxml) |

**MSSV** chép từ bìa của bốn bản slide trong repo: `Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx`, `Presentation/Report_2/bao-cao-tien-do-2-1TT-25-11.pptx`, `Presentation/Bao_ve/slide-bao-ve-1TT-26-12.pptx`, `work/WS1-hoang/bao_ve/slide/slide_bao_ve.pptx`. Bốn bản ghi cùng một MSSV cho mỗi người (đọc bằng python-pptx, cùng biểu thức `\d{8}M` mà `ghep_slide.py` dùng).

**Ngày ký** lấy theo lịch nộp bản cuối đã chốt (23/12, `BAN_GIAO.md` mục 9). Hạn của thầy là 23h00 ngày 24/12/2026; nộp ngày khác thì sửa `\ngayCamDoan` trong `info.tex`.

**Học hàm giảng viên:** không thấy thông báo nào trong repo quy định cách ghi (`Reference/thong-bao/` chỉ có hướng dẫn tiểu luận và thông báo lần 2, không nhắc học hàm). Giữ nguyên `PGS.TS. Huỳnh Quyết Thắng`, chờ Hoàng xác nhận theo thông báo của thầy.

## Chạy lại

```bash
python3 -I -B work/WS4-hao/gop_y_lan3/F/dem_viet_tat.py
```

Script đếm từ viết hoa trong `gen/ch*.md`, `gen/pl*.md` và Tóm tắt (bỏ đoạn mã, chú thích, `\cite`, đường dẫn), in số lần của từng mục trong danh mục và các từ đạt quy tắc mà không đưa vào (kèm lý do). Quy tắc: xuất hiện từ 2 lần trở lên hoặc có ở tiêu đề, bảng. Thoát mã 0 khi mọi mục đạt quy tắc và không còn từ nào chưa xét. Nghĩa của từng từ lấy theo chỗ định nghĩa trong chương (ví dụ BRD, SRS, BD, DD, RF, TL ở chương 1; KC ở Bảng 4.3; KTC, FPR, NA ở chương 6).

## Phần dùng AI

Claude Code viết script đếm, đề xuất danh sách viết tắt và nghĩa, sửa khung LaTeX, `dung_word.py`, và dựng thử bản PDF, Word trong thư mục tạm để xem bìa, Lời cam đoan, danh mục viết tắt. Người làm duyệt trước khi commit.
