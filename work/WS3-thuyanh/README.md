# WS3 · Chất lượng đặc tả UT, rà soát 2

Người làm: Đinh Thuỳ Anh · Nhánh: `ws3-thuyanh`

## Sản phẩm

| File | Việc | Ngày | Trạng thái | Phần dùng AI |
|---|---|---|---|---|
| `codebook.md` | 1 | 22/11 | v2.1, Thuỳ Anh đã chọn phương án | AI soạn nháp định nghĩa, ví dụ đề cử, thứ tự ưu tiên đề xuất. Thuỳ Anh tự quyết định nghĩa và quy tắc ưu tiên. |
| `match_examples.py` | 1 | 22/11 | Xong | AI viết. Đối chiếu tự động ca UT của `tbl-cell-access` với bảng Examples. |
| `review_tbl-cell-access.md` | 1 | 22/11 | Xong | Script sinh (`--review`). Bảng đặt từng ca UT cạnh dòng Examples để duyệt. |
| `HUONG_DAN.md` | 1 | 22/11 | Xong | AI viết. Giải thích phần WS3 bằng lời dễ hiểu. |
| `ut_codes.csv` (24 dòng `tbl-cell-access`) | 1 | 22/11 | Xong, Thuỳ Anh đã duyệt 24/24 (22/11) | Nhãn và lý do do AI đề xuất (`de_xuat_boi=ai`). Thuỳ Anh duyệt bằng cách so mẫu ca UT với dòng Examples trong `review_tbl-cell-access.md`, dựa trên kết quả đối chiếu tự động 24/24 của `match_examples.py`; đồng ý cả 24 nhãn. |

## Đầu vào

- `results/Aplus/intake/tbl-cell-access.md`: kịch bản gốc kèm Examples.
- `results/Aplus/masterba/tbl-cell-access/json/test_ut/DOC-TEST_UT-0001.v1.json`: 24 ca UT.

## Cách chạy lại

Chạy từ thư mục gốc repo, chỉ cần Python 3:

```bash
python3 work/WS3-thuyanh/match_examples.py         # in bảng đối chiếu
python3 work/WS3-thuyanh/match_examples.py --csv   # ghi lại 24 dòng tbl-cell-access vào ut_codes.csv
python3 work/WS3-thuyanh/match_examples.py --review   # ghi bảng duyệt review_tbl-cell-access.md
```

Lưu ý: `--csv` ghi đè các dòng `Aplus,tbl-cell-access`, kể cả cột `duyet_boi`. Sau khi đã duyệt thì không chạy lại với `--csv`.

## Kết quả đối chiếu tự động (`tbl-cell-access`)

- 24 ca UT, 12 dòng Examples. Mỗi ca khớp đúng một dòng Examples: cùng scenario, cùng span-state, cùng (row, col), cùng chuỗi kỳ vọng.
- Mỗi dòng Examples có đúng 2 ca UT. Hai ca này kiểm hai mục khác nhau của detail design (module và processing step) nhưng cùng đầu vào, cùng kỳ vọng.
- Không ca nào thêm đầu vào mới, ca biên hay ca lỗi. Đề xuất: 24/24 `lap_examples`.
