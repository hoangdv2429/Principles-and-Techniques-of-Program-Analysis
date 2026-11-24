# WS3 · Chất lượng đặc tả UT, rà soát 2

Người làm: Đinh Thuỳ Anh · Nhánh: `ws3-thuyanh`

## Sản phẩm

| File | Việc | Ngày | Trạng thái | Phần dùng AI |
|---|---|---|---|---|
| `codebook.md` | 1 | 22–23/11 | Đã sửa theo góp ý anh Hoàng 23/11 (ca_loi, mau_thuan, ca ép lỗi bằng test double); thêm 2 luật mục 4.2, 4.5 (23/11) | AI soạn nháp định nghĩa, ví dụ đề cử, thứ tự ưu tiên đề xuất. Thuỳ Anh tự quyết định nghĩa và quy tắc ưu tiên. |
| `match_examples.py` | 1 | 22/11 | Xong | AI viết. Đối chiếu tự động ca UT của `tbl-cell-access` với bảng Examples. |
| `review_tbl-cell-access.md` | 1 | 22/11 | Xong | Script sinh (`--review`). Bảng đặt từng ca UT cạnh dòng Examples để duyệt. |
| `ut_codes.csv` (24 dòng `tbl-cell-access`) | 1 | 22/11 | Xong, Thuỳ Anh đã duyệt 24/24 (22/11) | Nhãn và lý do do AI đề xuất (`de_xuat_boi=ai`). Thuỳ Anh duyệt bằng cách so mẫu ca UT với dòng Examples trong `review_tbl-cell-access.md`, dựa trên kết quả đối chiếu tự động 24/24 của `match_examples.py`; đồng ý cả 24 nhãn. |
| `ut_codes.csv` (62 dòng `txt-parfmt-props`, `v2indexerclient_paths`) | 2 | 23/11 | Thuỳ Anh đã duyệt 62/62 theo nhóm A, B (24/11) | Nhãn do AI đề xuất (`de_xuat_boi=ai`) bằng `propose_viec2.py`: 24 `lap_examples`, 38 `khong_kiem_duoc` (kiểm lệch đối tượng). Script tự dừng nếu một ca có giá trị kỳ vọng không có trong intake, hoặc có nhắc tới đường dẫn. |
| `propose_viec2.py`, `make_review.py` | 2 | 23/11 | Xong | AI viết. Ghi nhãn đề xuất và sinh bảng duyệt. |
| `ut_codes.csv` (329 dòng Aplus2) | 4 | 23–24/11 | Thuỳ Anh đã duyệt 300/329 theo nhóm C, D (24/11); còn 29 ca | Nhãn do AI đề xuất bằng `propose_viec4.py`: 248 `lap_examples`, 69 `khong_kiem_duoc`, 11 `ca_bien`, 1 `mau_thuan`, 0 `ca_loi`. 18 ca đánh dấu `[ranh giới]` trong `ly_do`. Script tự dừng nếu thiếu ca, nếu ca *_paths nhắc tới đường dẫn, hoặc nếu ca `lap_examples` của python-docx có giá trị kỳ vọng không có trong intake. |
| `propose_viec4.py`, `review_Aplus2.md` | 4 | 23/11 | Chờ Thuỳ Anh duyệt | AI viết script và sinh bảng duyệt (`make_review.py Aplus2 --all`), 18 ca ranh giới xếp lên đầu. |
| `review_txt-parfmt-props.md`, `review_v2indexerclient_paths.md` | 2 | 23/11 | Chờ Thuỳ Anh đánh dấu | Script sinh. Bảng đặt từng ca cạnh nhãn và lý do để duyệt. |
| `sample.py`, `recode_sample.csv`, `recode_sample_Aplus2.csv` | 3 | 23/11 | Xong, chờ gửi Hiền | AI viết. Chọn 10% số ca, phân tầng theo feature, seed 20261118; mỗi feature lấy ceil(10%), ít nhất 1 ca (pilot 10/86, Aplus2 41/329). Loại 17 ca được nêu trong codebook vì Hiền đọc codebook khi mã hoá lại. File chỉ có `thi_nghiem,feature,test_id`, không kèm nhãn. **Đã gửi Hiền thì không chạy lại**, vì mẫu đổi khi codebook đổi. |
| `agreement.py` | 3 | 23/11 | Sẵn sàng, chờ `work/WS2-hien/ut_recode.csv` | AI viết. Tính tỷ lệ trùng, Cohen's kappa, bảng nhầm lẫn và bảng ca lệch, ghi `agreement.md`. Đã chạy thử trên dữ liệu giả, không đưa vào repo. |
| `m2/` (`slides.tex`, `slides.pdf`, `make_data.py`, `loi_noi.md`) | 7 | 23/11 | Xong, số liệu tự lấy từ `ut_codes.csv` | AI soạn slide và lời nói theo mẫu `work/WS5-luu/m2/`. Build: `cd m2 && python3 make_data.py && latexmk -xelatex slides.tex`. |

## Đầu vào

- Việc 2: `results/Aplus/intake/` và `results/Aplus/masterba/` của `txt-parfmt-props`, `v2indexerclient_paths`.
- Việc 4: `results/Aplus2/intake/` và `results/Aplus2/masterba/` của 15 feature.

- `results/Aplus/intake/tbl-cell-access.md`: kịch bản gốc kèm Examples.
- `results/Aplus/masterba/tbl-cell-access/json/test_ut/DOC-TEST_UT-0001.v1.json`: 24 ca UT.

## Cách chạy lại

Chạy từ thư mục gốc repo, chỉ cần Python 3:

```bash
python3 work/WS3-thuyanh/match_examples.py         # in bảng đối chiếu
python3 work/WS3-thuyanh/match_examples.py --csv   # ghi lại 24 dòng tbl-cell-access vào ut_codes.csv
python3 work/WS3-thuyanh/match_examples.py --review   # ghi bảng duyệt review_tbl-cell-access.md
python3 work/WS3-thuyanh/propose_viec2.py             # ghi 62 dòng Việc 2 (dừng nếu đã có dòng được duyệt)
python3 work/WS3-thuyanh/make_review.py Aplus <feature>  # ghi bảng duyệt của feature
python3 work/WS3-thuyanh/propose_viec4.py             # ghi 329 dòng Aplus2 (dừng nếu đã có dòng được duyệt)
python3 work/WS3-thuyanh/make_review.py Aplus2 --all   # ghi review_Aplus2.md
python3 work/WS3-thuyanh/sample.py [Aplus2]           # chọn mẫu cho Hiền (chỉ chạy một lần)
python3 work/WS3-thuyanh/agreement.py                  # khi đã có work/WS2-hien/ut_recode.csv
```

Lưu ý: `--csv` ghi đè các dòng `Aplus,tbl-cell-access`, kể cả cột `duyet_boi`. Sau khi đã duyệt thì không chạy lại với `--csv`.

## Kết quả đối chiếu tự động (`tbl-cell-access`)

- 24 ca UT, 12 dòng Examples. Mỗi ca khớp đúng một dòng Examples: cùng scenario, cùng span-state, cùng (row, col), cùng chuỗi kỳ vọng.
- Mỗi dòng Examples có đúng 2 ca UT. Hai ca này kiểm hai mục khác nhau của detail design (module và processing step) nhưng cùng đầu vào, cùng kỳ vọng.
- Không ca nào thêm đầu vào mới, ca biên hay ca lỗi. Đề xuất: 24/24 `lap_examples`.

## Ghi chú về codebook

- `ca_loi`: chưa tìm thấy ví dụ thật trong 415 ca (86 ca pilot và 329 ca A+ mẫu vừa). Mọi ca kiểm lỗi đều kiểm lỗi đã có sẵn trong kịch bản gốc. Anh Hoàng đã duyệt ngoại lệ so với `TASK.md` (23/11): giữ nhãn, dùng ví dụ minh hoạ ghi rõ là giả định.
- `mau_thuan`: ví dụ thật `doc-settings` TC-UT-0002 (Aplus2), tìm được 23/11 khi soát lại từng ca. Ví dụ cũ `hdr-header-footer` TC-UT-0017 đã bỏ, vì "can't detect the image" là test không dò được ảnh, không phải không có ảnh.
- Ca dùng test double ép lại lỗi đã có trong kịch bản (`atomic_transaction_composer` TC-UT-0007, 0009, 0012, 0019, 0022) gán `lap_examples`, ghi ở mục 4.3 codebook.
- Không gửi `ut_codes.csv` hay bảng duyệt cho Hiền: Hiền mã hoá lại độc lập, chỉ nhận danh sách ca (Việc 3).

## Duyệt theo nhóm (24/11)

Thuỳ Anh duyệt 362 ca theo nhóm, sau khi đọc lý do chung của từng nhóm và đánh giá độ chắc chắn AI đưa ra; điền `duyet_boi` cho:

- A: 24 ca pilot `txt-parfmt-props` (`lap_examples`).
- B: 38 ca pilot `v2indexerclient_paths` (`khong_kiem_duoc`, kiểm lệch URL).
- C: 64 ca Aplus2 `v2algodclient_paths` (`khong_kiem_duoc`, kiểm lệch URL).
- D: 236 ca Aplus2 `lap_examples` không đánh dấu ranh giới.

Còn 29 ca chưa duyệt: 11 `ca_bien` (`cmt-mutations`, `sct-section`), 1 `mau_thuan` (`doc-settings` 0002), 5 `khong_kiem_duoc` (`hdr-header-footer` ảnh, `doc-settings` 0004), 12 `lap_examples` ranh giới (`api-open-document`, `atomic_transaction_composer`, `cmt-mutations` 0007).

## Việc chưa làm được

- Việc 3, phần sau: tính kappa khi Hiền xong `work/WS2-hien/ut_recode.csv` (chạy `agreement.py`).
- Việc 5 (nối nhãn với kết quả A+): làm cùng Hiền sau khi duyệt xong Việc 4.
- Việc 6 (rà soát bảng nguyên nhân): chờ `work/WS2-hien/fail_causes.csv`.
