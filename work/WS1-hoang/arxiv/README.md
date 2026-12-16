# BG-13 · Ghép bản arXiv (phần của Hoàng)

- **Người làm:** Đỗ Việt Hoàng. **Ngày:** 16/12/2026.
- **Tệp:**
  - `abstract.md`, `conclusion.md`: phần Hoàng viết theo bố cục BG-13 (#54, 13/12). Dịch ý từ chương 8 (`work/WS1-hoang/bao_cao/ch8.md`, cả mục 8.5 ở #119).
  - `ghep.py`: ghép phần tiếng Anh của cả nhóm theo bố cục BG-13 và kiểm.
  - `paper.md`: bản ghép do `ghep.py` sinh, không sửa tay. Phần chưa nộp hiện thành khung "[CHƯA CÓ …]".
- **Đầu vào (chỉ đọc):** `work/WS<n>-<tên>/arxiv/*.md` của Hiền, Việt, Duy (đã trên `main`), Hào, Thuỳ Anh, Lưu (khi nộp; hạn PR tối 17/12); `work/WS2-hien/refs.bib`; `work/WS1-hoang/bao_cao/ch8_so.md`; mẫu tìm tên của `work/WS5-luu/bg14/tim_ten.py`.

## Chạy lại

```sh
python3 -I -B work/WS1-hoang/arxiv/ghep.py            # ghi paper.md, in số từ từng phần
python3 -I -B work/WS1-hoang/arxiv/ghep.py --check    # thêm 6 phép kiểm (mã 1 nếu có lỗi)
python3 -I -B work/WS1-hoang/arxiv/ghep.py --pandoc   # ghi thêm paper_pandoc.md (trích dẫn dạng [@khoá])
```

Python 3.8 trở lên, thư viện chuẩn. Không gọi model, không ghi ra ngoài thư mục này.

Sáu phép kiểm của `--check`:
1. phần còn thiếu;
2. quy tắc 9, dùng chính mẫu tìm của Lưu nên tệp này không chép tên;
3. khoá `\cite` có trong `refs.bib`;
4. quy tắc 10 cho phần của Hoàng: mọi số trong `abstract.md`, `conclusion.md` có trong `ch8_so.md`;
5. chữ tiếng Việt sót (trừ tên người);
6. chỗ chờ điền trong ngoặc vuông.

Dựng PDF trên máy có pandoc và LaTeX (máy chính không có):

```sh
pandoc work/WS1-hoang/arxiv/paper_pandoc.md --citeproc --bibliography work/WS2-hien/refs.bib -o paper.pdf
```

## Trạng thái 16/12

- Đã ghép 12 tệp, 36 trích dẫn đều có trong `refs.bib`, khoảng 7.800 từ. Không vi phạm quy tắc 9. Số của Abstract, Conclusion khớp bảng số chương 8. Abstract 1.665 ký tự (arXiv giới hạn 1.920).
- Còn thiếu bốn phần: bối cảnh ở Introduction, DevBench và BG-10 (Hào; Lưu phụ phần bối cảnh), RQ4 đặc tả UT (Thuỳ Anh), Data Availability (Lưu). Thêm khoảng 1.800 từ thì bài vào khoảng 9.600 từ: đủ 10–12 trang nếu dàn hai cột, dài hơn nếu một cột.
- `ghep.py` ghép mọi tệp `*.md` (trừ README) trong `arxiv/` của người chưa nộp. Với Hào: tệp có tên chứa `context`, `boi_canh`, `intro`, `as_is`, `to_be` vào Introduction; tệp có tên chứa `devbench` rồi các tệp còn lại vào mục 6 "Case Study and Department Assessment" (thứ tự theo Hào, #125; tên mục không ghi "Industrial" vì cả hai phần đều trên benchmark công khai).
- Hoàng chốt 16/12: tên bài và thứ tự tác giả (Hoàng, Duy, Việt, Lưu, Hào, Thuỳ Anh, Hiền), ghi ở đầu `ghep.py`. Còn chờ: câu về biên bản trong `conclusion.md` (điền sau khi ký 18/12). Khi nộp arXiv, ô tác giả trong form nên ghi tên không dấu (ví dụ "Viet Hoang Do"). Cột Hoàng trong bảng CRediT của Duy (`credit_ai.md`) chờ Duy gom từ #120.
- Lúc đọc lại 18/12 cần thống nhất kiểu viết hoa tiêu đề mục (phần của Hiền, Việt viết hoa đầu câu; phần của Duy viết hoa mọi từ).

## Phần dùng AI

Claude Code (máy chính) soạn `abstract.md`, `conclusion.md` từ chương 8 và viết `ghep.py` theo yêu cầu của Hoàng ngày 16/12. Hoàng đọc và duyệt câu chữ trước khi ghép bản cuối.
