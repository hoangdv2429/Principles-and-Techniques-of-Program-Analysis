# WS3 · Chất lượng đặc tả UT, rà soát 2

Người làm: Đinh Thuỳ Anh · Nhánh: `ws3-thuyanh`

## Sản phẩm

| File | Việc | Ngày | Trạng thái | Phần dùng AI |
|---|---|---|---|---|
| `codebook.md` | 1 | 22/11–02/12 | Đã sửa theo góp ý anh Hoàng 23/11 (ca_loi, mau_thuan, ca ép lỗi bằng test double); thêm 2 luật mục 4.2, 4.5 (23/11); thêm luật mục 4.5 về kỳ vọng nói lại Examples (02/12, sau khi đo đồng thuận; giữ lại 07/12) | AI soạn nháp định nghĩa, ví dụ đề cử, thứ tự ưu tiên đề xuất. Thuỳ Anh tự quyết định nghĩa và quy tắc ưu tiên. |
| `match_examples.py` | 1 | 22/11 | Xong | AI viết. Đối chiếu tự động ca UT của `tbl-cell-access` với bảng Examples. |
| `review_tbl-cell-access.md` | 1 | 22/11 | Xong | Script sinh (`--review`). Bảng đặt từng ca UT cạnh dòng Examples để duyệt. |
| `ut_codes.csv` (24 dòng `tbl-cell-access`) | 1 | 22/11 | Xong, Thuỳ Anh đã duyệt 24/24 (22/11) | Nhãn và lý do do AI đề xuất (`de_xuat_boi=ai`). Thuỳ Anh duyệt bằng cách so mẫu ca UT với dòng Examples trong `review_tbl-cell-access.md`, dựa trên kết quả đối chiếu tự động 24/24 của `match_examples.py`; đồng ý cả 24 nhãn. |
| `ut_codes.csv` (62 dòng `txt-parfmt-props`, `v2indexerclient_paths`) | 2 | 23/11 | Thuỳ Anh đã duyệt 62/62 theo nhóm A, B (24/11) | Nhãn do AI đề xuất (`de_xuat_boi=ai`) bằng `propose_viec2.py`: 24 `lap_examples`, 38 `khong_kiem_duoc` (kiểm lệch đối tượng). Script tự dừng nếu một ca có giá trị kỳ vọng không có trong intake, hoặc có nhắc tới đường dẫn. |
| `propose_viec2.py`, `make_review.py` | 2 | 23/11 | Xong | AI viết. Ghi nhãn đề xuất và sinh bảng duyệt. |
| `ut_codes.csv` (329 dòng Aplus2) | 4 | 23–24/11 | Thuỳ Anh đã duyệt 329/329: nhóm C, D (24/11), nhóm E–H (25/11) | Nhãn do AI đề xuất bằng `propose_viec4.py`: 248 `lap_examples`, 69 `khong_kiem_duoc`, 11 `ca_bien`, 1 `mau_thuan`, 0 `ca_loi`. 18 ca đánh dấu `[ranh giới]` trong `ly_do`. Script tự dừng nếu thiếu ca, nếu ca *_paths nhắc tới đường dẫn, hoặc nếu ca `lap_examples` của python-docx có giá trị kỳ vọng không có trong intake. |
| `propose_viec4.py`, `review_Aplus2.md` | 4 | 23–25/11 | Xong, đã đánh dấu đủ 329/329 | AI viết script và sinh bảng duyệt (`make_review.py Aplus2 --all`), 18 ca ranh giới xếp lên đầu. |
| `review_tat_ca.md` | 1–4 | 25/11 | Xong | Script sinh (`make_review.py ALL --summary`). Gộp đủ 415 ca với nhãn, lý do và người duyệt; bảng tổng ở đầu file. |
| `review_txt-parfmt-props.md`, `review_v2indexerclient_paths.md` | 2 | 23–24/11 | Xong, đã đánh dấu đủ 62/62 | Script sinh. Bảng đặt từng ca cạnh nhãn và lý do để duyệt. |
| `tach_theo_nhan.py`, `ut_theo_nhan.md`, `ut_theo_nhan.csv` | 1–4 | 25/11 | Xong | AI viết script. Tách 415 ca theo 5 nhãn (khong_kiem_duoc 107, mau_thuan 1, ca_loi 0, ca_bien 11, lap_examples 296), kèm input, expected và lý do; không đổi nhãn. Có nhãn nên không gửi Hiền. |
| `sample.py`, `recode_sample.csv`, `recode_sample_Aplus2.csv` | 3 | 23/11 | Xong. Đã gửi: pilot (10 ca) Hiền mã hoá lại, Aplus2 (41 ca) anh Hoàng mã hoá lại thay Hiền (`DECISIONS.md`, 02/12) | AI viết. Chọn 10% số ca, phân tầng theo feature, seed 20261118; mỗi feature lấy ceil(10%), ít nhất 1 ca (pilot 10/86, Aplus2 41/329). Loại 17 ca được nêu trong codebook vì Hiền đọc codebook khi mã hoá lại. File chỉ có `thi_nghiem,feature,test_id`, không kèm nhãn. **Đã gửi Hiền thì không chạy lại**, vì mẫu đổi khi codebook đổi. |
| `agreement.py`, `agreement.md` | 3, 4 | 23/11, 02/12 | Xong. Pilot 10 ca (Hiền): trùng 9/10, kappa 0,80. Aplus2 41 ca (anh Hoàng mã hoá lại thay Hiền): trùng 33/41, kappa 0,58. Gộp 51 ca: trùng 42/51, kappa 0,63 | AI viết script. Đọc cả `work/WS2-hien/ut_recode.csv` và `work/WS1-hoang/recode_Aplus2/ut_recode_Aplus2.csv`; báo riêng từng phần và gộp, kèm KTC 95% bootstrap theo ca. Tính trên đủ 41 ca vì cả 41 đã được duyệt. |
| `bg16_gui_hien.py`, `bg16_gui_hien.md`, `bg16_y_kien_hien.csv` | BG-16 | 07/12 | Gói gửi Hiền: 9 ca kèm đặc tả UT, hai nhãn, lý do, luật, kịch bản gốc; CSV có ý kiến Hiền điền ngày 08/12 | Script do AI hỗ trợ viết; nội dung lấy nguyên từ dữ liệu |
| `agreement_thong_nhat.csv` | 3, 4, BG-16 | 02/12, 07/12 | Xong 08/12: Thuỳ Anh giữ nhãn cho 9/9 ca lệch, Hiền xét lại và đồng ý 9/9 (cột `hien_dong_y`, `y_kien_hien`). Theo góp ý Hiền, Thuỳ Anh sửa **lý do** (không sửa nhãn) của 2 ca `txt-parfmt-props` TC-UT-0002 và `api-open-document` TC-UT-0001 trong `ut_codes.csv`, vì hai scenario này không có Examples (08/12) | Thuỳ Anh quyết. Ngày 07/12 đã thử gán theo người mã hoá lại rồi quyết định giữ nhãn cũ. |
| `ut_vs_aplus.py`, `ut_vs_aplus.md` | 5 | 02/12 | Xong phần nối và bảng mô tả; chờ Hiền xem | AI viết script. Cách chia nhóm instance do Thuỳ Anh chốt (02/12). Nối nhãn với kết quả A và A+ trên 58 instance (13 pilot, 45 mẫu vừa), nhóm instance theo nhãn của các ca UT được đưa. Chỉ mô tả, không kiểm định. |
| `review_fail_causes.py`, `fail_causes_review.csv`, `review_fail_causes.md` | 6 | 02/12 | Xong, Thuỳ Anh đọc và chốt 02/12: đồng ý 73/73 | AI viết script đối chiếu lại từ dữ liệu gốc (không dùng `fail_causes.py` của Hiền): phạm vi 73/73 lượt trượt, bằng chứng khớp `exec.jsonl` 73/73, nhận dạng kiểu lỗi từ lỗi và code test. Đề xuất đồng ý 73/73, trong đó 6 ca ranh giới có ghi chú. |
| `bao_cao/` (`slides.tex`, `slides.pdf`, `make_data.py`, `loi_noi.md`) | 3–5 | 02/12 | Xong | AI soạn slide và lời nói theo yêu cầu "làm lại cho dễ hiểu". 3 slide cho báo cáo 02/12: câu hỏi và 5 nhãn; kết quả 415 ca và kappa; nối với kết quả A+. Số liệu lấy bằng `make_data.py` (dùng lại hàm của `agreement.py`, `ut_vs_aplus.py`). `m2/` giữ nguyên là slide M2. |
| `kiem_lai.py`, `kiem_lai_ca_quan_trong.md` | 1–4 | 07/12 | Xong: Thuỳ Anh đọc lại 24/24 ca, đồng ý cả 24, không đổi nhãn (07/12) | AI viết script dựng phiếu 24 ca (không ghi đè khi đã có). Kết luận Đúng/Sai do Thuỳ Anh chốt; nhận xét do Thuỳ Anh viết, nhờ một công cụ AI khác chỉnh lại câu chữ. |
| `bao_cao/rq4_viet_lai.md` | 4, 5 | 07/12 | Khung; Thuỳ Anh đang viết | AI dựng khung (ý cần nói và số dùng từ tệp nguồn). Phần bài viết do Thuỳ Anh tự viết, không dùng AI. |
| `doi_chieu_bai_goc.py`, `doi_chieu_bai_goc.md` | BG-17 | 07/12 | Xong | AI viết script. Đọc số theo dự án của Codex/Sol từ Hình 3 bài Req2Test (toạ độ hình vector, kiểm bằng trung bình in trong bài: khớp 73,5% và 31,3%), so với nhánh A của nhóm. Kết quả: trên cùng 2 dự án bài gốc đạt KC 52,9%, nhóm 47,8% và 50,0%; 47,8% cao hơn 31,3% vì 2 dự án nhóm dùng thuộc 3 dự án dễ nhất. Cần `pdfplumber`. |
| `m2/` (`slides.tex`, `slides.pdf`, `make_data.py`, `loi_noi.md`) | 7 | 23–25/11 | Xong, số liệu tự lấy từ `ut_codes.csv`. Đưa lại mã nguồn ngày 02/12 (commit 25/11 trên nhánh đã xoá `m2/`, chỉ còn một bản `slides.pdf` cũ ở ngoài; bản đó đã bỏ) | AI soạn slide và lời nói theo mẫu `work/WS5-luu/m2/`. Build: `cd m2 && python3 make_data.py && latexmk -xelatex slides.tex`. |

## Đầu vào

- Việc 2: `results/Aplus/intake/` và `results/Aplus/masterba/` của `txt-parfmt-props`, `v2indexerclient_paths`.
- Việc 4: `results/Aplus2/intake/` và `results/Aplus2/masterba/` của 15 feature.
- Việc 6: `work/WS2-hien/fail_causes.csv` (có trên `main`), và `instances.jsonl`, `exec.jsonl`, `predictions.norm.jsonl` của `E1`, `E1r2`, `Aplus`, `Aplus2`.
- Việc 5: `results/Aplus/pilot.Aplus.tasks.jsonl`, `results/Aplus2/Aplus.tasks.jsonl` (ca UT đưa cho từng instance) và `instances.jsonl` của `E1`, `E1r2` (nhánh A), `Aplus`, `Aplus2`, `Aplus2r2`.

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
python3 work/WS3-thuyanh/tach_theo_nhan.py           # ghi ut_theo_nhan.md, ut_theo_nhan.csv (tách theo nhãn)
python3 work/WS3-thuyanh/ut_vs_aplus.py              # ghi ut_vs_aplus.md (Việc 5)
python3 work/WS3-thuyanh/review_fail_causes.py       # ghi review_fail_causes.md (Việc 6); --csv ghi lại fail_causes_review.csv, không dùng sau khi đã sửa tay
cd work/WS3-thuyanh/bao_cao && python3 make_data.py && latexmk -xelatex slides.tex   # slide báo cáo 02/12
python3 work/WS3-thuyanh/kiem_lai.py                  # dựng phiếu đọc lại 24 ca (không ghi đè)
python3 work/WS3-thuyanh/doi_chieu_bai_goc.py         # BG-17, cần pdfplumber
python3 work/WS3-thuyanh/sample.py [Aplus2]           # chọn mẫu cho Hiền (chỉ chạy một lần)
python3 work/WS3-thuyanh/agreement.py                  # cần ut_recode.csv (Hiền) và ut_recode_Aplus2.csv (anh Hoàng) trên main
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
- Không gửi `ut_codes.csv` hay bảng duyệt cho Hiền: Hiền mã hoá lại độc lập, chỉ nhận danh sách ca (Việc 3). Mã hoá lại đã xong (02/12), nên khi thống nhất 9 ca lệch (BG-16) mới gửi Hiền nhãn và lý do của Thuỳ Anh, qua `bg16_gui_hien.md`.

## Duyệt theo nhóm (24–25/11)

Thuỳ Anh duyệt 362 ca theo nhóm, sau khi đọc lý do chung của từng nhóm và đánh giá độ chắc chắn AI đưa ra; điền `duyet_boi` cho:

- A: 24 ca pilot `txt-parfmt-props` (`lap_examples`).
- B: 38 ca pilot `v2indexerclient_paths` (`khong_kiem_duoc`, kiểm lệch URL).
- C: 64 ca Aplus2 `v2algodclient_paths` (`khong_kiem_duoc`, kiểm lệch URL).
- D: 236 ca Aplus2 `lap_examples` không đánh dấu ranh giới.

Ghi chú 02/12: bản đã đẩy lên nhánh trước đó là bản 24/11 nên còn 29 ca trống `duyet_boi`; bản này đưa lại `ut_codes.csv` 25/11. Anh Hoàng có làm thay Việc 3, 5, 6 ở `work/WS1-hoang/thay-thuyanh/` (DECISIONS.md, 02/12). Việc 6 hai bản trùng nhãn 73/73. Việc 3 bản của anh loại 6 ca Aplus2 chưa duyệt (35 ca, kappa 0,773); bản này tính đủ 41 ca vì 6 ca đó đã duyệt ngày 25/11, và 5/8 ca lệch Aplus2 nằm trong 6 ca này.

Ngày 25/11 Thuỳ Anh duyệt nốt 29 ca ranh giới theo nhóm: E, 11 ca `ca_bien` (`cmt-mutations`, `sct-section`); F, 1 ca `mau_thuan` (`doc-settings` 0002); G, 5 ca `khong_kiem_duoc` (`hdr-header-footer` ảnh, `doc-settings` 0004); H, 12 ca `lap_examples` (`api-open-document`, `atomic_transaction_composer`, `cmt-mutations` 0007). Tổng đã duyệt 415/415.

## Tiến độ (02/12)

| Việc | Trạng thái |
|---|---|
| 1 · Codebook và 24 ca `tbl-cell-access` | Xong. Codebook đã sửa theo góp ý anh Hoàng (23/11); 24/24 ca đã duyệt |
| 2 · 62 ca pilot còn lại | Xong. Pilot đã duyệt 86/86 |
| 3 · Mẫu và đồng thuận | Xong. Kappa trước thống nhất: pilot 0,80, Aplus2 0,58, gộp 0,63 (`agreement.md`); 9 ca lệch Thuỳ Anh giữ nhãn, chờ người mã hoá lại xác nhận |
| 4 · 329 ca A+ mẫu vừa | Xong. Đã duyệt 329/329 |
| 5 · Nối nhãn với kết quả A+ | Xong phần nối và bảng mô tả (`ut_vs_aplus.md`, 02/12); chờ Hiền xem |
| 6 · Rà soát bảng nguyên nhân của Hiền | Xong (02/12). Đồng ý 73/73 nhãn của Hiền, 6 ca ranh giới có ghi chú |
| 7 · Slide M2 | Xong, ở `m2/` |

## Ai làm gì

**Thuỳ Anh quyết định và làm:**

- **Đặt bộ mã (Việc 1).** Chọn định nghĩa 5 nhãn và thứ tự ưu tiên khi một ca hợp nhiều nhãn. Sửa, rút gọn codebook theo ý mình (bỏ phần thừa, viết lại tên mục, giữ ví dụ giả định cho `ca_loi`).
- **Chọn luật cho các ca ranh giới**, mỗi luật chọn giữa các phương án:
  - kiểm lệch đối tượng là `khong_kiem_duoc`, và chỉ tính lệch khi kết quả của ca không suy ra được điều kịch bản cần (23/11);
  - chỉ là `ca_bien` khi giá trị mới làm chương trình chạy khác; đổi giá trị cùng loại vẫn là lặp (23/11);
  - giá trị âm mà kịch bản cho phép không phải `ca_loi`; mâu thuẫn một phần vẫn gán cả ca;
  - 5 ca ép lại lỗi bằng test double ở `atomic_transaction_composer`: chọn **không** tính `ca_loi` (anh Hoàng giao Thuỳ Anh quyết, 23/11);
  - 9 ca lệch khi đo đồng thuận: chọn **giữ** `lap_examples` cho kỳ vọng nói lại Examples (cách A), không chọn rà lại toàn bộ theo luật chặt hơn (cách B); thêm vào codebook mục 4.5 (02/12). Ngày 07/12 xem lại phương án gán theo người mã hoá lại (30 ca sẽ đổi) và quyết định giữ cách A.
- **Duyệt ví dụ thật** cho `mau_thuan` (`doc-settings` TC-UT-0002) thay cho ví dụ cũ bị anh Hoàng chỉ ra là sai.
- **Xét và chốt nhãn 415/415 ca:** 24 ca `tbl-cell-access` từng ca (22/11); các nhóm A–D (24/11); 29 ca ranh giới nhóm E–H (25/11). Đọc lại riêng 24 ca quan trọng (ca biên, mâu thuẫn, ranh giới) và đồng ý cả 24 (07/12, `kiem_lai_ca_quan_trong.md`).
- **Việc 5:** chốt cách chia nhóm instance (02/12).
- **Việc 6:** đọc bảng đối chiếu theo 7 kiểu lỗi và từng dòng, chốt đồng ý 73/73 nhãn của Hiền và 2 góp ý gửi Hiền (02/12).
- **Trình bày:** yêu cầu và duyệt slide M2, slide báo cáo (làm lại cho dễ hiểu); thuyết trình phần WS3 ở M2.
- Tạo nhánh, commit, mở PR.

**Công cụ hỗ trợ (AI, Claude):** đề xuất nhãn kèm lý do để Thuỳ Anh xét; viết các script tính toán và kiểm tra; soạn nháp văn bản, slide.

## Loại bằng chứng của từng kết quả (07/12, theo góp ý đánh giá)

| Kết quả | Loại bằng chứng | Ghi chú |
|---|---|---|
| 415 ca: 296 lặp Examples, 107 không kiểm được (trong đó 102 kiểm lệch đối tượng), 11 ca biên, 1 mâu thuẫn, 0 ca lỗi | Mô tả, mã hoá theo codebook | Codebook có từ 22/11, thêm luật ranh giới ngày 23/11 trong lúc mã hoá pilot; luật 4.5 thêm ngày 02/12 sau khi đo đồng thuận, không đổi nhãn; AI đề xuất, Thuỳ Anh duyệt 415/415. Lưu ý: 107 là số **không kiểm được**, không phải số kiểm lệch (102). |
| Đồng thuận: trùng 42/51, κ = 0,63 (pilot 0,80; Aplus2 0,58) | Theo thiết kế: mẫu chọn trước (`sample.py`, seed 20261118), mã hoá lại độc lập | Mức **vừa phải**. Người mã hoá lại phần Aplus2 có góp ý codebook nên không hoàn toàn độc lập. κ đo trước khi thống nhất. |
| Thống nhất 9 ca lệch, thêm luật 4.5 (02/12) | Sau khi xem số | Luật thêm sau khi thấy ca lệch; không đổi nhãn nào; không tính lại κ. |
| Việc 5: 4/58 instance có ca biên, A+ bằng A ở cả 4; KC A = A+ = 47% (45 instance) | Quan sát mô tả, sau khi xem số | Không có giao thức viết trước; nhóm nhỏ, không kiểm định, không kết luận nhân quả. |
| Việc 6: đồng ý 73/73 nhãn của Hiền | Kiểm chứng độc lập từ dữ liệu gốc | Script không dùng mã của Hiền; 6 ca ranh giới có ghi chú. |

## Đóng góp (gợi ý cho bảng CRediT)

- **Thuỳ Anh:** Methodology (bộ mã và các luật ranh giới), Validation và Data curation (chốt nhãn 415 ca, 9 ca lệch, 73 dòng Việc 6), Visualization (slide). Chi tiết ở mục "Ai làm gì".
- **Software:** AI hỗ trợ (các script trong thư mục này).
- **Bản làm thay:** ngày 02/12 anh Hoàng làm thay Việc 3, 5, 6 ở `work/WS1-hoang/thay-thuyanh/` vì nhánh lúc đó còn là bản 24/11. Cùng ngày Thuỳ Anh hoàn thành bản riêng (PR #25, gộp 03/12). `DECISIONS.md` (03/12) ghi bản trong `work/WS3-thuyanh/` là bản chính thức.

## Việc trong `BAN_GIAO.md` (07/12)

| Mã | Việc | Trạng thái |
|---|---|---|
| BG-16 | Thống nhất 9 ca lệch, báo κ trước và sau | `agreement.md` có bảng trước/sau; **Xong 08/12.** Trước thống nhất 9 ca lệch, κ 0,632 (số dùng trong báo cáo); Hiền đồng ý 9/9 nhãn của Thuỳ Anh, sau thống nhất 0 ca lệch |
| BG-17 | Đối chiếu KC theo dự án với bài gốc | Xong (`doi_chieu_bai_goc.md`) |
| BG-06 | Đọc một nửa số bài mới | Chờ Hiền chia bài |
| BG-11 | Viết chương 5.1 (cùng Hiền) và chương 6 phần A+, đặc tả UT | Thuỳ Anh viết; khung ở `bao_cao/rq4_viet_lai.md` |
| BG-15 | Tự ghi vai trò CRediT | Gợi ý ở mục "Đóng góp" |
| BG-19 | Slide và lời nói phần mình | Có `bao_cao/`; chỉnh khi có lịch |

## Việc chưa làm được

- Thuỳ Anh tự viết phần RQ4 vào `bao_cao/rq4_viet_lai.md` (khung có sẵn ý và số) và lời thuyết trình; (đã xong 07/12: tự đọc lại 24 ca quan trọng trong `kiem_lai_ca_quan_trong.md`, đồng ý 24/24). Phần RQ4 do Thuỳ Anh tự viết, không dùng AI.
- Việc 3–4: báo Hiền và anh Hoàng luật 4.5 và lý do giữ nhãn 9 ca lệch (`agreement_thong_nhat.csv`), xin hai người xác nhận.
- Việc 5: chờ Hiền xem lại `ut_vs_aplus.md` (việc chung). Chỉ 4/58 instance được đưa ca biên nên bảng chỉ để mô tả.
- Việc 6: chờ Hiền trả lời 2 điểm: ranh giới giữa `goi_sai_api` và `sai_gia_tri_ky_vong` (2 ca thứ tự tham số URL), và có thêm lượt `Aplus2r2` vào phạm vi hay không.
