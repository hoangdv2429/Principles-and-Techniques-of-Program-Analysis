# BG-11 · Bản báo cáo ghép bằng LaTeX

Người làm: Ngô Văn Tấn Lưu · 14/12/2026 · Giao ở `BAN_GIAO.md` BG-11 và issue #48.

**Đổi từ Word sang LaTeX:** Hoàng đồng ý ngày 14/12/2026 (tin nhắn với Lưu). Hướng dẫn tiểu luận cho phép LaTeX ("Winword hoặc tương đương trong Latex", mục III.1.2). Khung Word cũ (`../bao_cao.docx`, `../../mau/`) giữ nguyên, không dùng nữa.

## Sản phẩm

| File | Nội dung |
|---|---|
| `main.pdf` | Bản ghép mới nhất |
| `main.tex`, `preamble.tex`, `info.tex`, `phan_dau/` | Khung báo cáo: bìa, lời cam đoan, mục lục, danh mục bảng, hình, từ viết tắt, các chương, phụ lục, tài liệu tham khảo. Cấu trúc file theo template LaTeX Lưu đã dùng ở môn IT5408 |
| `ghep.py` | Ghép markdown của từng người thành `gen/chN.tex`, kiểm, rồi chạy `latexmk` |
| `loc.lua` | Bộ lọc pandoc: cho xuống dòng trong tên file dài, bỏ link tới file trong repo, chia độ rộng cột cho bảng từ 8 cột (nếu không thì bảng CRediT tràn khỏi trang) |
| `gen/` | Do `ghep.py` sinh, không sửa tay: `chN.md` (markdown đã ghép), `chN.tex`, `canh_bao.md` (danh sách chỗ lệch để báo người viết), bản sao `refs.bib` của Hiền, hình AS-IS và hình TO-BE (chép từ `work/WS4-hao/bao_cao/hinh/to_be.tikz` của Hào) |

**Sửa 23/12/2026 theo góp ý lần 3 của thầy:** `info.tex` có thêm MSSV từng thành viên (`\thanhVien{số}{họ tên}{MSSV}`, lấy từ slide) và ngày ký lời cam đoan (`\ngayCamDoan`); bìa, bảng chữ ký và bản Word cùng đọc từ đây. Nộp ngày khác 23/12 thì sửa đúng một dòng này. Danh mục từ viết tắt có 30 mục, chọn bằng `work/WS4-hao/gop_y_lan3/F/dem_viet_tat.py`; chạy lại script này sau khi ghép chương mới. Claude Code soạn theo yêu cầu của Hào.

## Quy cách đã cài (hướng dẫn tiểu luận, mục III.1)

| Quy cách | Ở đâu |
|---|---|
| Times New Roman 13; cách đoạn trên 6 pt; căn hai bên | `preamble.tex` (máy không có Times New Roman thì dùng TeX Gyre Termes, cùng dáng chữ) |
| Dãn dòng 1,5 theo hướng dẫn (Hoàng chốt 15/12, #54); bảng giữ 1.0 | `preamble.tex`, dòng `\setstretch{1.5}` |
| A4; lề trên 3,5 cm, dưới 3 cm, trái 2,5 cm, phải 2,5 cm | `preamble.tex`, gói `geometry` |
| Chương 16 đậm; mục 14 hoa đậm; tiểu mục 14 đậm; tiểu mục con 14 nghiêng; tối đa 4 cấp (4.1.2.3) | `preamble.tex`, gói `titlesec` |
| Số trang ở giữa, phía dưới; phần đầu đánh i, ii, iii; nội dung đánh từ 1 | `preamble.tex` (`fancyhdr`), `main.tex` |
| Bảng, hình đánh số theo chương; đầu đề bảng ở trên, hình ở dưới; căn giữa | `preamble.tex` (`caption`); `ghep.py` đổi dòng `*Bảng X.Y. ...*` thành đầu đề thật |
| Trích dẫn dạng [x,y,z] | `natbib` với `refs.bib` của Hiền |
| Bố cục: bìa, cam đoan, mục lục, danh mục bảng, hình, từ viết tắt, nội dung, phụ lục, tài liệu tham khảo | `main.tex` |

## Chạy lại

Cần pandoc (≥ 3), XeLaTeX, latexmk, bibtex; Google Chrome để in hình SVG của Việt ra PDF (bản PDF đã sinh nằm trong `gen/`, máy không có Chrome thì dùng lại). Kéo `main` mới nhất trước, vì script đọc chương từ thư mục của từng người trong bản đang checkout.

```bash
python3 work/WS5-luu/bao_cao/latex/ghep.py            # ghép, kiểm, ra main.pdf
python3 work/WS5-luu/bao_cao/latex/ghep.py --no-pdf   # chỉ ghép và kiểm
```

Thứ tự chương và file nguồn nằm ở danh sách `CHUONG` đầu `ghep.py`; phụ lục ở danh sách `PHU_LUC` (Phụ lục A: CRediT và khai báo AI, từ `work/WS7-duy/bao_cao/phu_luc_credit_ai.md`; Phụ lục B: dữ liệu và mã nguồn, ghép các tệp `phu_luc_nguon*.md` của từng người trong danh sách `NGUON`, chỉ tệp đã có trên `main`). Trang Tóm tắt chép từ `work/WS1-hoang/bao_cao/tom_tat.tex` (Hình 1: `work/WS1-hoang/hinh1/hinh1_vi.tikz`) vào `phan_dau/`, đặt sau Lời cam đoan. Pandoc đọc markdown với `lists_without_preceding_blankline`, để danh sách viết ngay dưới một dòng chữ (không có dòng trống) vẫn thành danh sách. Thư mục `latex/` tự đủ, nên có thể nén cả thư mục, tải lên Overleaf và chọn XeLaTeX.

## Cho người viết chương

- Viết markdown như cũ trong thư mục của mình. Không đánh số đề mục, bảng, hình bằng tay cũng được: LaTeX tự đánh. Nếu đã đánh thì `ghep.py` bỏ số ở đề mục, còn số bảng, hình khác số tự động thì ghi vào `gen/canh_bao.md`.
- Đầu đề bảng: một dòng `*Bảng X.Y. Tên bảng*` ngay trên bảng. Bảng không có đầu đề sẽ bị báo.
- Trích dẫn: `\cite{khoa}` với khoá trong `work/WS2-hien/refs.bib`.
- Script tự bỏ: tiêu đề cấp 1 của file, dòng "Người viết ...", khối ghi chú "xoá khi ghép", dòng ghi chú bắt đầu bằng "*Nháp:", và các mục "Phần dùng AI", "Nguồn số". Phần dùng AI đi vào Phụ lục A (CRediT và khai báo AI, BG-15).

## Dùng AI

AI (Claude Code) viết `ghep.py`, `loc.lua` và khung LaTeX theo template IT5408 và hướng dẫn tiểu luận. Lưu kiểm bản PDF.

## Known gaps / deferred


- Hình 1.1 (AS-IS) vẽ một hàng ngang nên bị thu nhỏ cho vừa khổ dọc; chữ trong hình nhỏ hơn cỡ 13 mà hướng dẫn yêu cầu. Cần vẽ lại thành hai hàng nếu giảng viên soi.
- Danh mục tài liệu dùng `vn-guide.bst` của Hiền từ ngày 20/12/2026 (bản sao của `work/WS2-hien/vn-guide.bst`).
- Chưa có phép kiểm quy cách trên PDF như `kiem_quy_cach.py` của bản Word; `ghep.py` mới kiểm cấu trúc đề mục, đầu đề bảng, số bảng, tên cấm, trích dẫn và dòng tràn lề.
