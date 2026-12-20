# BG-13 · Ghép bản arXiv (phần của Hoàng)

- **Người làm:** Đỗ Việt Hoàng. **Ngày:** 16/12/2026; 19/12/2026 (bố cục 11 phần, `latex.py`, `confirmation.md`).
- **Tệp:**
  - `abstract.md`, `conclusion.md`: phần Hoàng viết theo bố cục BG-13 (#54, 13/12). Dịch ý từ chương 8 (`work/WS1-hoang/bao_cao/ch8.md`, cả mục 8.5 ở #119).
  - `figure1.md`: một câu kết quả chính và Hình 1 (`work/WS1-hoang/hinh1/`), đặt trong Introduction, trước phần RQ của Duy.
  - `ghep.py`: ghép phần tiếng Anh của cả nhóm theo bố cục BG-13 và kiểm.
  - `confirmation.md`: mục "Department Confirmation" (biên bản ký 18/12/2026).
  - `latex.py`: sinh `Paper/LaTeX/` và `Paper/Manuscript.pdf` từ bản ghép.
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
4. quy tắc 10 cho phần của Hoàng: mọi số trong `abstract.md`, `figure1.md`, `conclusion.md` có trong `ch8_so.md`; Abstract không quá 1.920 ký tự;
5. chữ tiếng Việt sót (trừ tên người);
6. chỗ chờ điền trong ngoặc vuông.

Dựng PDF trên máy có pandoc 2.11 trở lên và LaTeX (máy chính có xelatex nhưng pandoc 2.5, chưa có `--citeproc`):

```sh
pandoc work/WS1-hoang/arxiv/paper_pandoc.md --citeproc --bibliography work/WS2-hien/refs.bib -o paper.pdf
```

## Trạng thái 20/12

- Đủ các phần; bài còn **12 trang**. `credit_short.md` là đoạn ngắn trong bài, bản đầy đủ của Duy được chép sang `Paper/Supplementary/` (`PHU_LUC` trong `ghep.py`).
- `ghep.py --check` và `latex.py --check` đều đạt.

## Trạng thái 19/12

- **Bố cục đổi theo 11 phần của thông báo TT (17/12).** Thêm hai mục: "Proposed Method and System Architecture" (Việt) và quan hệ với bài Req2Test gốc trong "Experimental Design" (Thuỳ Anh). Gộp "Results" với "Discussion" của Duy. Đổi "Case Study and Department Assessment" thành "Industrial Evaluation", vì đã có biên bản ký.
- **Phần của Hoàng:** thêm `confirmation.md`, mục "Department Confirmation" dịch từ mục 8.5 chương 8 theo biên bản ký 18/12. `conclusion.md` đã điền câu về biên bản và sửa câu UTQ-01 (đã đo 50 ca ngoài mẫu, chưa biết khả năng bắt). Phép kiểm số áp dụng cả cho `confirmation.md`.
- **LaTeX:** `latex.py` sinh `Paper/LaTeX/` (IEEEtran hai cột, pdflatex) và `Paper/Manuscript.pdf`. Hiện 13 trang, quá giới hạn 12; xem `Paper/README.md`.
- `ghep.py --check` báo lỗi cho tới khi Việt và Thuỳ Anh nộp hai phần mới.

## Trạng thái 17/12

- Abstract viết lại theo thứ tự vấn đề, khoảng trống, cách làm, kết quả; thêm Keywords. Ý về khoảng trống lấy từ mục Background của Hiền.
- Tên bài bỏ "for Reliable LLM-Generated Tests": kết quả chưa đủ để nói "reliable". Phần còn lại giữ như Hoàng chốt 16/12. Chờ Hoàng xác nhận. **19/12: Hoàng chọn tên mới** "Toward More Reliable Agent-Generated Tests from Requirements: Failure Analysis and Verification Gates"; Abstract thêm một câu định nghĩa "reliable" là bắt được lỗi mà test của nhà phát triển bắt, không chỉ chạy đạt.
- Đã có phần của Hào. Còn thiếu RQ4 đặc tả UT (Thuỳ Anh, #137 đang chờ gộp) và Data Availability (Lưu).
- **Độ dài:** dựng thử một cột, chữ 10 pt, lề 2,2 cm thì được 14 trang khi còn thiếu hai phần trên. Yêu cầu là 10–12 trang, nên phải cắt hoặc dàn hai cột.
- `paper.md` còn mã nội bộ (BG-09, tên thư mục) trong phần của các thành viên; đề xuất thay bằng tên dễ hiểu ở #54.

## Trạng thái 16/12

- Đã ghép 12 tệp, 36 trích dẫn đều có trong `refs.bib`, khoảng 7.800 từ. Không vi phạm quy tắc 9. Số của Abstract, Conclusion khớp bảng số chương 8. Abstract 1.665 ký tự (arXiv giới hạn 1.920).
- Còn thiếu bốn phần: bối cảnh ở Introduction, DevBench và BG-10 (Hào; Lưu phụ phần bối cảnh), RQ4 đặc tả UT (Thuỳ Anh), Data Availability (Lưu). Thêm khoảng 1.800 từ thì bài vào khoảng 9.600 từ: đủ 10–12 trang nếu dàn hai cột, dài hơn nếu một cột.
- `ghep.py` ghép mọi tệp `*.md` (trừ README) trong `arxiv/` của người chưa nộp. Với Hào: tệp có tên chứa `context`, `boi_canh`, `intro`, `as_is`, `to_be` vào Introduction; tệp có tên chứa `devbench` rồi các tệp còn lại vào mục 6 "Case Study and Department Assessment" (thứ tự theo Hào, #125; tên mục không ghi "Industrial" vì cả hai phần đều trên benchmark công khai).
- Hoàng chốt 16/12: tên bài và thứ tự tác giả (Hoàng, Duy, Việt, Lưu, Hào, Thuỳ Anh, Hiền), ghi ở đầu `ghep.py`. Còn chờ: câu về biên bản trong `conclusion.md` (điền sau khi ký 18/12). Khi nộp arXiv, ô tác giả trong form nên ghi tên không dấu (ví dụ "Viet Hoang Do"). Cột Hoàng trong bảng CRediT của Duy (`credit_ai.md`) chờ Duy gom từ #120.
- Lúc đọc lại 18/12 cần thống nhất kiểu viết hoa tiêu đề mục (phần của Hiền, Việt viết hoa đầu câu; phần của Duy viết hoa mọi từ).

## Phần dùng AI

Claude Code (máy chính) soạn `abstract.md`, `conclusion.md` từ chương 8 và viết `ghep.py` theo yêu cầu của Hoàng ngày 16/12. Hoàng đọc và duyệt câu chữ trước khi ghép bản cuối.
