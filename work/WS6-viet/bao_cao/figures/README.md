# WS6 · Hình minh họa RQ2 và lượt xác nhận

Trần Tuấn Việt · 15/12/2026 · AI ChatGPT hỗ trợ viết script, dựng hình và soạn chú thích. Việt cần tự đọc, xác nhận trước khi nghiệm thu.

Hai hình SVG độc lập, lấy trực tiếp tử số/mẫu số từ Bảng 5.5 và 6.6 trong chương WS6 đã gộp (#101). Không tạo phép đo hay kiểm định mới. Đối chiếu nguồn gốc bằng `../so_lieu.py` và `../../xac_nhan/analyze_final.py`; kiểm tra hình từ bảng đã duyệt bằng Python 3 chuẩn:

```sh
python3 -B work/WS6-viet/bao_cao/figures/make_figures.py
python3 -B work/WS6-viet/bao_cao/figures/make_figures.py --check
```

Đã thử sinh và kiểm lại byte trên bản trích đúng các dòng bảng từ API GitHub trong môi trường ChatGPT; XML hợp lệ. Chưa chạy trên checkout đầy đủ, nhờ Duy/máy chính chạy --check. Không gọi model thí nghiệm, không sửa dữ liệu.

- `rq2-e1.svg`: Hình đề xuất cho mục 5.2, ngay sau Bảng 5.5. Chú thích: **So sánh Pass và KillComplete giữa hai nhánh A/B ở từng lượt E1.** Mỗi lượt có 180 cặp; không gộp hai lượt thành mẫu độc lập. KC từng lượt chưa đạt ngưỡng kiểm định đã định.
- `bg09.svg`: Hình đề xuất cho mục 6.2, ngay sau Bảng 6.6. Chú thích: **Tỷ lệ Pass và KillComplete ngoài mẫu phản hồi ở lượt xác nhận.** Hai nhánh ghép cặp 38 instance; KC ngoài mẫu là chỉ số chính; Pass chỉ mô tả. Hình trình bày tỷ lệ biên, không thể hiện trực tiếp chuyển đổi của từng cặp.

Lưu chọn số hình theo bản ghép (không tự đặt số trùng). SVG có thể đưa vào Word/slide, hoặc chuyển sang PDF bằng Inkscape khi ghép LaTeX. Chưa sửa bộ ghép của WS5.
