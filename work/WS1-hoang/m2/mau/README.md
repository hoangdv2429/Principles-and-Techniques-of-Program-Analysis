# Khung slide M2 dùng chung

Người làm: Đỗ Việt Hoàng (AI máy chính soạn, Hoàng duyệt) · Ngày: 24/11/2026

Khung này giúp slide của mọi người cùng một kiểu khi ghép. Không bắt buộc: slide Beamer đã có (WS3, WS5) dùng cùng màu và font nên ghép được luôn.

## Dùng

1. Chép 3 file `preamble.tex`, `slides.tex`, `make_data.py` vào `work/WS<n>-<tên>/m2/` của mình.
2. Trong `slides.tex`, sửa dòng `\nguoitrinhbay` và nội dung 1–2 frame.
3. Trong `make_data.py`, viết phần tính số của mình. Mọi số trên slide là một lệnh `\tenSo` trong `gen/data.tex`.
4. Build: `python3 make_data.py && tectonic slides.tex` (hoặc `latexmk -xelatex slides.tex`, hoặc Overleaf: tải lên cả `gen/data.tex`).
5. Thêm `loi_noi.md` (lời nói 2–3 phút) và commit `slides.tex`, `slides.pdf`, `make_data.py`, `preamble.tex`, `loi_noi.md` lên nhánh của mình. Không commit `gen/`.

Ai không dùng LaTeX: làm 1–2 slide bằng công cụ khác, xuất PDF khổ 16:9, đặt tên `work/WS<n>-<tên>/m2/slides.pdf`. Vẫn cần script ra số (quy tắc 10).

## Trước khi đẩy lên, tự kiểm

- [ ] Không có tên công ty, tên công cụ, đường dẫn repo của công cụ. Gọi là "công ty", "bộ phận", "công cụ BA tạo sinh" (quy tắc 9).
- [ ] Mỗi số trên slide do `make_data.py` sinh ra, không gõ tay; chân slide có dòng `\nguon{...}` (quy tắc 10).
- [ ] p ≥ 0,05 thì viết "không phát hiện được khác biệt với n = …", kèm số đếm. Không viết "không có tác dụng", "A+ không giúp gì", "model không chép lỗi".
- [ ] Tiêu đề mỗi slide là một câu nói kết quả.
- [ ] Tối đa 2 slide, nói 2–3 phút.

## Lệnh có sẵn trong `preamble.tex`

| Lệnh | Dùng cho |
|---|---|
| `\statbox[màu]{số}{chú thích}` | Ô số lớn bên phải slide |
| `\ketluan{...}` | Ô nhấn một câu chốt |
| `\nguon{...}` | Dòng nguồn ở chân slide |
| `\ktc{thấp}{cao}` | Khoảng tin cậy `[thấp; cao]` |

Màu: `forest` (tiêu đề), `slate` (chữ phụ), `mint` (nền ô), `accA` xám cho nhánh chuẩn, `accB` xanh cho nhánh so sánh, `accWarn` cam cho lưu ý, `accBad` đỏ cho lỗi.
