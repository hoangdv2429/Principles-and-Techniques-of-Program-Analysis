# Bản Word của báo cáo

- **Người làm:** Đỗ Việt Hoàng (WS1). **Ngày:** 20/12/2026.
- **Sản phẩm:** `Report/bao_cao_1TT_M3.docx`. Không sửa tay: sửa chương rồi dựng lại, nếu không hai bản sẽ lệch nhau.
- **Đầu vào:** các chương đã ghép cho bản PDF (`work/WS5-luu/bao_cao/latex/gen/*.md`, `phan_dau/`, `info.tex`), số trích dẫn và danh mục bảng, hình của lần dựng PDF (`main.aux`, `main.bbl`, `main.lot`, `main.lof`).

## Tệp

| Tệp | Việc |
|---|---|
| `dung_word.py` | Dựng tệp Word, điền số trang mục lục, kiểm |
| `loc_word.lua` | Bộ lọc pandoc: đổi trích dẫn thành số như PDF, bỏ link tới tệp trong repo |
| `hinh/` | Sáu hình ở dạng PNG, vẽ từ đúng nguồn của bản PDF bằng `--hinh` |

## Chạy lại

Cần pandoc ≥ 3, Python có `python-docx` và `pymupdf`. Từ gốc repo:

```sh
python3 work/WS5-luu/bao_cao/latex/ghep.py        # dựng PDF trước
python work/WS1-hoang/bao_cao/word/dung_word.py --pdf-cmd "soffice --headless --convert-to pdf --outdir {thu_muc} {docx}"
python work/WS1-hoang/bao_cao/word/dung_word.py --check
```

`--pdf-cmd` dùng LibreOffice Writer để tìm số trang cho mục lục. Bỏ tham số này thì phải cập nhật mục lục trong Word (Ctrl+A, F9).

`--check` báo lỗi khi: thiếu chữ so với chương, số bảng hay số hình khác bản PDF, thiếu tài liệu tham khảo, còn mã LaTeX, hoặc có tên công ty hay công cụ.

**Sửa 23/12/2026 theo góp ý lần 3 của thầy:** bìa có MSSV, lời cam đoan có ngày và bảng chữ ký, đều đọc từ `info.tex` nên trùng bản PDF.

## Giới hạn

- Đã xem bằng LibreOffice, chưa mở bằng Microsoft Word.
- Số trang trong mục lục tính theo LibreOffice; Word có thể ngắt trang hơi khác.

## Phần dùng AI

Claude Code viết script và kiểm bản dựng. Nội dung báo cáo không đổi. Hoàng duyệt khi gộp.
