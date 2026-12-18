# Paper · Bài báo tiếng Anh (bản arXiv-ready, chưa nộp)

- **Người ghép:** Đỗ Việt Hoàng (máy chính dựng). **Ngày:** 19/12/2026.
- **Tệp:**
  - `Manuscript.pdf`: bản nháp biên dịch từ `LaTeX/`, hai cột (IEEEtran, pdflatex).
  - `LaTeX/`: tự đủ để biên dịch, tải cả thư mục lên Overleaf và chọn pdfLaTeX được. Gồm:
    - `main.tex`, `body.tex`, `refs.bib`, `figures/`: sinh bằng script, không sửa tay;
    - `IEEEtran.cls`, `IEEEtran.bst`: bản 1.8b, chép nguyên từ CTAN, giấy phép LPPL.
- **Đầu vào:** phần tiếng Anh của từng thành viên trong `work/WS<n>-<tên>/arxiv/*.md`. Bố cục do `work/WS1-hoang/arxiv/ghep.py` sắp. Danh mục tài liệu lấy từ `work/WS2-hien/refs.bib`. Hình 1 lấy từ `work/WS1-hoang/hinh1/`.
- **Không tự nộp arXiv**, hội nghị hay tạp chí khi giảng viên chưa duyệt nội dung, tác giả, dữ liệu và phương án công bố (quyết định 17/12/2026).

## Bố cục (11 phần theo thông báo của giảng viên)

1. Tên bài, tác giả, nơi công tác
2. Abstract và Keywords
3. Introduction: bối cảnh ở bộ phận, Hình 1, RQ, đóng góp
4. Background and Related Work
5. Proposed Method and System Architecture
6. Experimental Design, gồm quan hệ với nghiên cứu Req2Test-Bench gốc
7. Results and Discussion: RQ1–RQ4, bộ kiểm chứng, Discussion
8. Industrial Evaluation: DevBench, đánh giá của người dùng bộ phận, biên bản xác nhận ký 18/12/2026
9. Threats to Validity
10. Conclusion
11. References

Sau References là Data Availability và Author Contributions (CRediT), AI Usage. Hai mục này không đánh số.

## Chạy lại

Cần pandoc (đã thử 2.5) và TeX Live có pdflatex, bibtex. Chạy từ gốc repo:

```sh
python3 -I -B work/WS1-hoang/arxiv/ghep.py --check    # ghép và kiểm (phần thiếu, quy tắc 9, trích dẫn, số của Hoàng)
python3 -I -B work/WS1-hoang/arxiv/latex.py --pdf     # sinh LaTeX/ và Manuscript.pdf
python3 -I -B work/WS1-hoang/arxiv/latex.py --check   # sinh lại vào thư mục tạm, so với bản đã commit,
                                                       # biên dịch, kiểm không lỗi và không quá 12 trang
```

Mỗi người sửa phần `.md` của mình rồi mở PR như thường. Máy chính chạy lại `latex.py --pdf` sau khi gộp.

## Trạng thái 19/12/2026

| Mục | Tình trạng |
|---|---|
| Biên dịch | Đạt: 0 lỗi LaTeX, 36 trích dẫn đều có trong `refs.bib`, không dòng tràn lề, không tên công ty hay công cụ |
| Độ dài | **13 trang, quá giới hạn 12.** Khi thêm hai phần còn thiếu sẽ thành khoảng 14 trang |
| Phần còn thiếu, hiện thành khung MISSING trong PDF | Mục 5, kiến trúc công cụ và phương pháp (Việt, `work/WS6-viet/arxiv/architecture.md`). Mục 6, quan hệ với bài Req2Test gốc (Thuỳ Anh, `work/WS3-thuyanh/arxiv/original_study.md`) |
| Mã nội bộ còn sót | Phần phương pháp luận của Hiền (đã sửa trên nhánh `ws2-hien`, chưa gộp) và `bg10.md` của Hào |
| Danh mục tài liệu | `latex.py` bỏ 3 trường `note` viết tiếng Việt trong `refs.bib`. Hiền dịch sang tiếng Anh thì không phải bỏ |
| Tên tác giả | Ghi không dấu, vì pdflatex trên máy chính và trên arXiv không có sẵn bộ mã tiếng Việt (T5) |

## Phần dùng AI

Claude Code (Claude Opus 5.5) trên máy chính, ngày 19/12/2026:
- sắp lại bố cục theo 11 phần;
- viết `latex.py`;
- dịch mục 8.5 của chương 8 thành mục "Department Confirmation";
- điền câu về biên bản trong Conclusion.

Nội dung các phần khác do từng thành viên viết, xem mục CRediT và AI Usage trong bài. Hoàng duyệt trước khi gộp.
