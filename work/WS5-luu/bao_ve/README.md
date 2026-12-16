# BG-19 · Slide bảo vệ, phần của Lưu

Người làm: Ngô Văn Tấn Lưu · 14/12/2026 · Giao ở `BAN_GIAO.md` BG-19 và issue #54 (hạn PR tối 16/12; Hoàng ghép).

## Sản phẩm

| File | Nội dung |
|---|---|
| `slides.pptx` | 3 slide 16:9: (1) hiện trạng có số liệu (Bảng 1.1), (2) hình AS-IS và 3 điểm chính, (3) dữ liệu nền DevBench. Lời nói nằm trong ghi chú của từng slide |
| `loi_noi.md` | Lời nói cho từng slide (khoảng 1 phút 50), câu chuyển ý, câu hỏi có thể gặp |
| `make_slides.py` | Sinh `slides.pptx` và hình AS-IS. Không có số nào gõ tay |
| `gen/as_is.tex`, `gen/as_is.png` | Hình AS-IS, do `make_slides.py` sinh từ `../hien_trang/as_is.tikz` (dùng chung với báo cáo LaTeX) |

## Đầu vào

| Trên slide | Đọc từ |
|---|---|
| Slide 1: bảng, số dòng theo loại (2 có số, 1 ước lượng, 2 không có số hoặc chưa đo) | `../bao_cao/ch1_1.3.md` (Bảng 1.1) |
| Slide 2: hình và 3 điểm, kèm nguồn [B], [S1], [H] | `../hien_trang/as_is.md` (hình vẽ lại bằng TikZ theo luồng Mermaid; chữ chép tay từ mục "Luồng AS-IS", không có số) |
| Slide 3: 5/5 build, 41/41 test đạt, độ phủ dòng 45–73%, 4/5 repo có độ phủ nhánh thấp hơn dòng, biểu đồ | `../build_baseline.csv` |
| Slide 3: khớp 52/52 ca, 2 repo | `../junit_hao/so_sanh_ca_ut.csv` (cột `khop`) |
| Ghi chú (notes) | `loi_noi.md`, phần dưới mỗi tiêu đề `### Slide N` |

## Chạy lại

Cần python-pptx (cài trong venv, vì Python của Homebrew không cho `pip install` thẳng), XeLaTeX có TikZ và font TeX Gyre Heros (TeX Live bản basic là đủ), `pdftoppm` (poppler).

```bash
python3 -m venv ~/.venvs/m3-slides && ~/.venvs/m3-slides/bin/pip install python-pptx
cd work/WS5-luu/bao_ve
~/.venvs/m3-slides/bin/python make_slides.py
```

Sửa lời nói trong `loi_noi.md` thì chạy lại để cập nhật ghi chú. Bảng trên slide là bảng PowerPoint, biểu đồ là biểu đồ PowerPoint có dữ liệu bên trong, nên sửa được trực tiếp khi ghép. Nhưng sửa tay sẽ mất khi chạy lại script.

Đã xem trước bằng LibreOffice (xuất PDF, kiểm tra từng trang): chữ không tràn, tiếng Việt hiển thị đúng. Chưa mở bằng PowerPoint.

## Quy tắc 9 và 10

- Không có tên công ty, tên công cụ hay đường dẫn repo của công cụ: dùng "bộ phận", "công cụ BA tạo sinh". Đã quét `loi_noi.md`, `make_slides.py`, `gen/as_is.tex` và XML trong `slides.pptx` bằng các mẫu của `../bg14/tim_ten.py`: không có kết quả.
- Mọi số trên slide do `make_slides.py` đọc từ file nguồn ở bảng trên.

## Dùng AI

AI (Claude Code) viết `make_slides.py`, vẽ hình TikZ và soạn nháp `loi_noi.md` từ các file nguồn trên; Lưu duyệt nội dung từng slide và lời nói.

## Known gaps / deferred

- Câu chuyển ý cuối giả định slide của Hào (case study DevBench) đứng ngay sau. Hoàng đổi thứ tự thì sửa câu đó.
- Khi P1 trả lời câu hỏi bổ sung (hạn 16/12) mà khác [H], phải sửa `as_is.md`, mục 1.4, rồi sửa hình trong `make_slides.py` (luồng TikZ được viết tay, không đọc từ Mermaid).
