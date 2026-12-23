# WS3 · Chất lượng đặc tả UT, rà soát 2

Người làm: Đinh Thuỳ Anh · Nhánh: `ws3-thuyanh` · Cập nhật: 20/12/2026

## Sản phẩm

| File | Việc | Ngày | Trạng thái |
|---|---|---|---|
| `codebook.md` | 1 | 22/11–02/12 | Đã sửa theo góp ý anh Hoàng 23/11 (ca_loi, mau_thuan, ca ép lỗi bằng test double); thêm 2 luật mục 4.2, 4.5 (23/11); thêm luật mục 4.5 về kỳ vọng nói lại Examples (02/12, sau khi đo đồng thuận; giữ lại 07/12) |
| `match_examples.py` | 1 | 22/11 | Xong |
| `review_tbl-cell-access.md` | 1 | 22/11 | Xong |
| `ut_codes.csv` (24 dòng `tbl-cell-access`) | 1 | 22/11 | Xong, Thuỳ Anh đã duyệt 24/24 (22/11) |
| `ut_codes.csv` (62 dòng `txt-parfmt-props`, `v2indexerclient_paths`) | 2 | 23/11 | Thuỳ Anh đã duyệt 62/62 theo nhóm A, B (24/11) |
| `propose_viec2.py`, `make_review.py` | 2 | 23/11 | Xong |
| `ut_codes.csv` (329 dòng Aplus2) | 4 | 23–24/11 | Thuỳ Anh đã duyệt 329/329: nhóm C, D (24/11), nhóm E–H (25/11) |
| `propose_viec4.py`, `review_Aplus2.md` | 4 | 23–25/11 | Xong, đã đánh dấu đủ 329/329 |
| `review_tat_ca.md` | 1–4 | 25/11 | Xong |
| `review_txt-parfmt-props.md`, `review_v2indexerclient_paths.md` | 2 | 23–24/11 | Xong, đã đánh dấu đủ 62/62 |
| `tach_theo_nhan.py`, `ut_theo_nhan.md`, `ut_theo_nhan.csv` | 1–4 | 25/11 | Xong |
| `sample.py`, `recode_sample.csv`, `recode_sample_Aplus2.csv` | 3 | 23/11 | Xong. Đã gửi: pilot (10 ca) Hiền mã hoá lại, Aplus2 (41 ca) anh Hoàng mã hoá lại thay Hiền (`DECISIONS.md`, 02/12) |
| `agreement.py`, `agreement.md` | 3, 4 | 23/11, 02/12 | Xong. Pilot 10 ca (Hiền): trùng 9/10, kappa 0,80. Aplus2 41 ca (anh Hoàng mã hoá lại thay Hiền): trùng 33/41, kappa 0,58. Gộp 51 ca: trùng 42/51, kappa 0,63 |
| `bg16_gui_hien.py`, `bg16_gui_hien.md`, `bg16_y_kien_hien.csv` | BG-16 | 07/12 | Gói gửi Hiền: 9 ca kèm đặc tả UT, hai nhãn, lý do, luật, kịch bản gốc; CSV có ý kiến Hiền điền ngày 08/12 |
| `agreement_thong_nhat.csv` | 3, 4, BG-16 | 02/12, 07/12 | Xong 08/12: Thuỳ Anh giữ nhãn cho 9/9 ca lệch, Hiền xét lại và đồng ý 9/9 (cột `hien_dong_y`, `y_kien_hien`). Theo góp ý Hiền, Thuỳ Anh sửa **lý do** (không sửa nhãn) của 2 ca `txt-parfmt-props` TC-UT-0002 và `api-open-document` TC-UT-0001 trong `ut_codes.csv`, vì hai scenario này không có Examples (08/12) |
| `ut_vs_aplus.py`, `ut_vs_aplus.md` | 5 | 02/12 | Xong; số khớp bản làm thay của anh Hoàng (đối chiếu 12/12) |
| `review_fail_causes.py`, `fail_causes_review.csv`, `review_fail_causes.md` | 6 | 02/12 | Xong, Thuỳ Anh đọc và chốt 02/12: đồng ý 73/73 |
| `bao_cao/` (`slides.tex`, `slides.pdf`, `make_data.py`, `loi_noi.md`) | 3–5 | 02/12 | Xong |
| `kiem_lai.py`, `kiem_lai_ca_quan_trong.md` | 1–4 | 07/12 | Xong: Thuỳ Anh đọc lại 24/24 ca, đồng ý cả 24, không đổi nhãn (07/12) |
| `bao_cao/ch5_1.md`, `bao_cao/ch6.md` | BG-11 | 12–20/12 | Xong: mục 5.1.3, 5.1.5 và 6.1 (A+ và đặc tả UT, gồm UTQ-01). Gộp #56; sửa #98, #103, #117, #137, #150, #162; kết quả 109 ca ở #166 (gộp 20/12, cho bản cuối) |
| `bao_cao/so_lieu_chuong.py`, `bao_cao/so_lieu_chuong.md` | BG-11 | 12/12 | Xong |
| `kiem_hinh3.py`, `kiem_hinh3.md` | BG-17 | 13/12 | Xong: đo lại cột Codex/Sol trên ảnh Hình 3 (trang 13), khớp số đọc từ vector, chênh ≤ 0,3 điểm |
| `bao_ve/` (`slides.pptx`, `loi_noi.md`, `make_data.py`, `make_slides.js`) | BG-19 | 14–20/12 | Xong: 4 slide và lời nói khoảng 2 phút 30 giây (#87; sửa #98, #103, #162; làm lại theo RQ4a ở #171). Đã ghép vào slide bảo vệ chung (bản PR #170: slide 19, 20 và phụ lục 38 của `Presentation/Bao_ve/`; bố cục mới chờ ghép lại) |
| `bg15_credit.md` | BG-15 | 12–20/12 | Xong: Duy gom vào phụ lục CRediT (#131); cập nhật 17/12 (50 ca, arXiv) và 20/12 (109 ca, ở #166) |
| `utq01/do_utq01.py`, `utq01/utq01_doi_chieu.md` | P1 (#54) | 15/12 | Viết lại luật UTQ-01 theo mô tả, không gọi mã công cụ; đối chiếu với `work/WS1-hoang/cong1-cong-cu/cong1_ket_qua.md`: bắt 102/107 như công cụ, báo nhầm 29 so với 51 (chênh 22 ca ở `v2algodclient_responses`). Số dùng cho mục UTQ-01 của `bao_cao/ch6.md` |
| `utq01/ngoai_mau/` (`chon_mau.py`, `mau_50.csv`, `ke_hoach.md`, `nhan_50.csv`, `lam_bang_duyet.py`, `bang_duyet.md`, `chay_luat.py`, `ket_qua.md`) | P1 (#54) | 16–17/12 | UTQ-01 ngoài mẫu: 50 ca chọn trước (bước 1, 16/12), nhãn AI đề xuất, Thuỳ Anh duyệt (bước 2, 17/12), rồi mới chạy luật (bước 3). Kết quả: 46 `lap_examples`, 4 `ca_bien`, 0 `khong_kiem_duoc`; luật báo 1/50, là báo nhầm. Cách duyệt ghi ở `ke_hoach.md` |
| `arxiv/` (`rq4_ut_specs.md`, `kiem_so.py`) | BG-13 | 17–20/12 | Phần tiếng Anh RQ4 (đặc tả UT), khoảng 790 từ; `kiem_so.py` kiểm 38/38 số với nguồn. Thêm kết quả 109 ca và rút gọn để bài báo giữ 12 trang (#166, gộp 20/12) |
| `arxiv/` (`original_study.md`, `kiem_so_goc.py`) | #54 (anh Hoàng, 19/12) | 19/12 | Mục "Relation to the Original Req2Test-Bench Study" của bài báo, 295 từ; `kiem_so_goc.py` kiểm 13/13 số |
| `utq01/paths_109/` (`ke_hoach.md`, `danh_sach.py`, `ca_109.csv`, `lam_bang_duyet.py`, `bang_duyet.md`, `bang_gon.md`, `nhan_109.csv`, `duyet_bang_tinh.csv`, `chay_luat.py`, `ket_qua.md`) | #50 (17/12) | 19–20/12 | Đo lại UTQ-01 trên 109 ca sinh lại của hai feature `*_paths`: 109/109 `khong_kiem_duoc`, luật bắt 108/109 (không đo được báo nhầm vì không có ca nhãn khác). Kế hoạch #155; nhãn commit trước khi chạy luật (#166, gộp 20/12) |
| `may_sach/` (`README.md`, `tao_dau_vao.py`, `terminal_log.txt`) | Kế hoạch nộp cuối | 20/12 | Xong (#157): thử bộ kiểm chứng V1.0 trên máy sạch (MacBook Air, Python 3.12.1): 52/52 test, 3/3 kịch bản, đầu vào mới đúng dự kiến |
| `bao_cao/phu_luc_nguon_ws3.md` | #54 (Duy, 18/12) | 18/12 | Nguồn số liệu và lệnh chạy lại của mục 5.1.5 và 6.1, tách khỏi thân chương; đề nghị ghép vào phụ lục dữ liệu và mã nguồn chung |
| `bg06_doc_bai.md` | BG-06 | 12–13/12 | Xong (#56): ghi chú 6 bài, Thuỳ Anh đối chiếu số |
| `doi_chieu_bai_goc.py`, `doi_chieu_bai_goc.md` | BG-17 | 07/12 | Xong |
| `m2/` (`slides.tex`, `slides.pdf`, `make_data.py`, `loi_noi.md`) | 7 | 23–25/11 | Xong, số liệu tự lấy từ `ut_codes.csv`. Đưa lại mã nguồn ngày 02/12 (commit 25/11 trên nhánh đã xoá `m2/`, chỉ còn một bản `slides.pdf` cũ ở ngoài; bản đó đã bỏ) |

## Đầu vào

- Việc 2: `results/Aplus/intake/` và `results/Aplus/masterba/` của `txt-parfmt-props`, `v2indexerclient_paths`.
- Việc 4: `results/Aplus2/intake/` và `results/Aplus2/masterba/` của 15 feature.
- Việc 6: `work/WS2-hien/fail_causes.csv` (có trên `main`), và `instances.jsonl`, `exec.jsonl`, `predictions.norm.jsonl` của `E1`, `E1r2`, `Aplus`, `Aplus2`.
- Việc 5: `results/Aplus/pilot.Aplus.tasks.jsonl`, `results/Aplus2/Aplus.tasks.jsonl` (ca UT đưa cho từng instance) và `instances.jsonl` của `E1`, `E1r2` (nhánh A), `Aplus`, `Aplus2`, `Aplus2r2`.

- UTQ-01 ngoài mẫu và 109 ca: đặc tả UT sinh lại trong `work/WS6-viet/xac_nhan/bg09/specs/export/` (lượt xác nhận bộ kiểm chứng), kịch bản gốc trong `intake/` của từng feature.
- Thử máy sạch: `INSTALL.md`, `USAGE.md` và `Code/` trên `main` (commit `e3160215`).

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
python3 work/WS3-thuyanh/kiem_hinh3.py                # BG-17 kiểm lại trên ảnh, cần pdftoppm, Pillow, numpy
python3 work/WS3-thuyanh/sample.py [Aplus2]           # chọn mẫu cho Hiền (chỉ chạy một lần)
python3 work/WS3-thuyanh/agreement.py                  # cần ut_recode.csv (Hiền) và ut_recode_Aplus2.csv (anh Hoàng) trên main
python3 work/WS3-thuyanh/utq01/do_utq01.py           # mục UTQ-01 chương 6; chỉ chạy trên 415 ca đã có nhãn
python3 work/WS3-thuyanh/bao_cao/so_lieu_chuong.py    # số của chương 5.1 và 6
python3 work/WS3-thuyanh/bao_ve/make_data.py && (cd work/WS3-thuyanh/bao_ve && node make_slides.js)   # slide bảo vệ; cần pptxgenjs, react, react-dom, react-icons, sharp
python3 work/WS3-thuyanh/utq01/ngoai_mau/chay_luat.py # UTQ-01 trên 50 ca ngoài mẫu (sau khi nhãn đã commit)
python3 work/WS3-thuyanh/arxiv/kiem_so.py             # kiểm số bản arXiv RQ4
python3 work/WS3-thuyanh/arxiv/kiem_so_goc.py         # kiểm số mục Relation to the Original Study
python3 work/WS3-thuyanh/utq01/paths_109/danh_sach.py # danh sách 109 ca *_paths (không đọc nhãn, không chạy luật)
python3 work/WS3-thuyanh/utq01/paths_109/lam_bang_duyet.py # bảng duyệt 109 ca
python3 work/WS3-thuyanh/utq01/paths_109/chay_luat.py     # chạy luật trên nhãn đã duyệt → ket_qua.md
# Thử máy sạch: làm theo work/WS3-thuyanh/may_sach/README.md (cần Behave, cài theo INSTALL.md)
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

## Tiến độ việc 1–7 trong `TASK.md` (xong 02/12)

| Việc | Trạng thái |
|---|---|
| 1 · Codebook và 24 ca `tbl-cell-access` | Xong. Codebook đã sửa theo góp ý anh Hoàng (23/11); 24/24 ca đã duyệt |
| 2 · 62 ca pilot còn lại | Xong. Pilot đã duyệt 86/86 (24 ca `tbl-cell-access` từng ca, 62 ca theo nhóm A, B) |
| 3 · Mẫu và đồng thuận | Xong. Kappa trước thống nhất: pilot 0,80, Aplus2 0,58, gộp 0,63 (`agreement.md`); 9 ca lệch đã thống nhất với Hiền (08/12, Hiền đồng ý 9/9) |
| 4 · 329 ca A+ mẫu vừa | Xong. Đã duyệt 329/329 theo nhóm (C, D ngày 24/11; E–H ngày 25/11) |
| 5 · Nối nhãn với kết quả A+ | Xong (`ut_vs_aplus.md`, 02/12). Đối chiếu 12/12 với bản làm thay của anh Hoàng (`work/WS1-hoang/thay-thuyanh/ut_vs_aplus.md`, script riêng): số khớp ở mọi nhóm (4 instance có ca biên KC 50% → 50%; 7 instance chỉ có ca không kiểm được KC 71% → 43%; cả 45 instance KC 47% → 47%, Pass 81% → 79%) |
| 6 · Rà soát bảng nguyên nhân của Hiền | Xong (02/12). Đồng ý 73/73 nhãn của Hiền, 6 ca ranh giới có ghi chú. Hiền đã trả lời 2 điểm (07/12, `work/WS2-hien/fail_causes.md`): ranh giới `goi_sai_api`/`sai_gia_tri_ky_vong` đã ghi; `Aplus2r2` để ngoài phạm vi theo BG-05 |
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
- **UTQ-01 ngoài mẫu:** duyệt nhãn 50 ca (17/12), tự chọn nhãn ca ranh giới 42 (`ca_bien`); duyệt **từng ca** 109 ca `*_paths` trong bảng tính (20/12, 109/109 đồng ý, có hỏi riêng ca ranh giới 36).
- **Thử máy sạch:** tự gõ mọi lệnh trên máy mình theo `INSTALL.md`, gửi log nguyên văn (20/12).
- **Duyệt chữ** chương 5.1, 6, bản arXiv và các lần rút gọn, sửa theo góp ý (#150, #162, #166).
- Tạo nhánh, commit, mở PR.

**Công cụ hỗ trợ (AI, Claude):** đề xuất nhãn kèm lý do để Thuỳ Anh xét; viết các script tính toán và kiểm tra; soạn nháp văn bản, slide.

## Loại bằng chứng của từng kết quả (07/12, theo góp ý đánh giá)

| Kết quả | Loại bằng chứng | Ghi chú |
|---|---|---|
| 415 ca: 296 lặp Examples, 107 không kiểm được (trong đó 102 kiểm lệch đối tượng), 11 ca biên, 1 mâu thuẫn, 0 ca lỗi | Mô tả, mã hoá theo codebook | Codebook có từ 22/11, thêm luật ranh giới ngày 23/11 trong lúc mã hoá pilot; luật 4.5 thêm ngày 02/12 sau khi đo đồng thuận, không đổi nhãn; AI đề xuất, Thuỳ Anh duyệt 415/415 (24 ca từng ca, 391 ca theo nhóm). Lưu ý: 107 là số **không kiểm được**, không phải số kiểm lệch (102). |
| Đồng thuận: trùng 42/51, κ = 0,63 (pilot 0,80; Aplus2 0,58) | Theo thiết kế: mẫu chọn trước (`sample.py`, seed 20261118), mã hoá lại độc lập | Mức **vừa phải**. Người mã hoá lại phần Aplus2 có góp ý codebook nên không hoàn toàn độc lập. κ đo trước khi thống nhất. |
| Thống nhất 9 ca lệch, thêm luật 4.5 (02/12) | Sau khi xem số | Luật thêm sau khi thấy ca lệch; không đổi nhãn nào; không tính lại κ. |
| Việc 5: 4/58 instance có ca biên, A+ bằng A ở cả 4; KC A = A+ = 47% (45 instance) | Quan sát mô tả, sau khi xem số | Không có giao thức viết trước; nhóm nhỏ, không kiểm định, không kết luận nhân quả. |
| Việc 6: đồng ý 73/73 nhãn của Hiền | Kiểm chứng độc lập từ dữ liệu gốc | Script không dùng mã của Hiền; 6 ca ranh giới có ghi chú. Thuỳ Anh có thấy nhãn của Hiền trước, nên chưa phải mã hoá mù. |
| UTQ-01 trên 415 ca: bắt 102/107, độ chính xác 102/153 | Sau khi xem nhãn (trần lợi ích) | Luật chọn sau khi xem nhãn và đo trên chính 415 ca. |
| UTQ-01 ngoài mẫu 50 ca: báo 1/50, là báo nhầm; 0 ca `khong_kiem_duoc` | Theo kế hoạch viết trước, mô tả | Mẫu chọn trước (seed); nhãn commit trước khi chạy luật; không đo được khả năng bắt. |
| UTQ-01 trên 109 ca sinh lại: bắt 108/109; cả 109 ca không kiểm được nên không đo được báo nhầm | Theo kế hoạch anh Hoàng duyệt (#155), mô tả | Lấy hết, không lấy mẫu; nhãn commit trước khi chạy luật; vẫn là hai feature đã dùng khi chọn luật. |

## Đóng góp (gợi ý cho bảng CRediT)

- **Thuỳ Anh:** Methodology (bộ mã và các luật ranh giới), Validation và Data curation (chốt nhãn 415 ca: 24 ca từng ca, 391 ca theo nhóm; 9 ca lệch; 73 dòng Việc 6), Visualization (slide). Chi tiết ở mục "Ai làm gì".
- **Software:** AI hỗ trợ (các script trong thư mục này).
- Bản đầy đủ, đang dùng cho phụ lục: `bg15_credit.md`.
- **Bản làm thay:** ngày 02/12 anh Hoàng làm thay Việc 3, 5, 6 ở `work/WS1-hoang/thay-thuyanh/` vì nhánh lúc đó còn là bản 24/11. Cùng ngày Thuỳ Anh hoàn thành bản riêng (PR #25, gộp 03/12). `DECISIONS.md` (03/12) ghi bản trong `work/WS3-thuyanh/` là bản chính thức.

## Việc trong `BAN_GIAO.md` (07/12)

| Mã | Việc | Trạng thái |
|---|---|---|
| BG-16 | Thống nhất 9 ca lệch, báo κ trước và sau | `agreement.md` có bảng trước/sau; **Xong 08/12.** Trước thống nhất 9 ca lệch, κ 0,632 (số dùng trong báo cáo); Hiền đồng ý 9/9 nhãn của Thuỳ Anh, sau thống nhất 0 ca lệch |
| BG-17 | Đối chiếu KC theo dự án với bài gốc | Xong (`doi_chieu_bai_goc.md`); kiểm lại trên ảnh Hình 3 ngày 13/12 (`kiem_hinh3.md`): khớp |
| BG-06 | Đọc một nửa số bài mới | **Xong.** Hiền chia 6 bài (12/12); ghi chú ở `bg06_doc_bai.md` (#56, 13/12) |
| BG-11 | Viết chương 5.1 (cùng Hiền) và chương 6 phần A+, đặc tả UT | **Xong** (gộp #56; sửa #98, #103, #137, #150, #162; kết quả 109 ca ở #166). `bao_cao/ch5_1.md` (mục 5.1.3, 5.1.5), `bao_cao/ch6.md`; số ở `bao_cao/so_lieu_chuong.md`. Mục 5.1.3 gửi Hiền ghép |
| BG-15 | Tự ghi vai trò CRediT | **Xong.** `bg15_credit.md` (#56, sửa #98); Duy gom vào phụ lục (#131) |
| BG-19 | Slide và lời nói phần mình | **Xong.** `bao_ve/` (#87, 14/12; sửa #98, #103, #162; làm lại 4 slide theo RQ4a ở #171, gộp 20/12). Bảo vệ sáng T7 26/12 |
| P1 (#54, 15/12) | Đoạn UTQ-01 trong chương 6 (cùng anh Hoàng) | **Xong.** Mục 6.1.6 ở `bao_cao/ch6.md` (#103, gộp 15/12). Đo ngoài mẫu 50 ca: `utq01/ngoai_mau/` (#138, 17/12); kết quả ghi vào 6.1.6 (#137) |
| BG-12 vòng 1 (16/12) | Đầu đề bảng cho mục 5.1.5 | **Xong.** Bảng 5.4 (#117, gộp 17/12) |
| #54 (16/12) | Sửa câu `ch6.md` dòng 98: UTQ-01 nằm trên nhánh của công cụ | **Xong** (#137, 17/12) |
| BG-13 (#54) | Bản arXiv tiếng Anh, RQ4 phần đặc tả UT | **Xong** (#137, 17/12): `arxiv/rq4_ut_specs.md`, kiểm 35/35 số. Phần A+ của RQ1 nằm ở `work/WS2-hien/arxiv/rq1.md` (Hiền) |
| #54 (Duy, 18/12) | Bỏ mã nội bộ và đường dẫn tệp khỏi thân `ch5_1.md` (5.1.5), `ch6.md`; rút gọn phần arXiv | **Xong** (#150, gộp 19/12): nguồn chuyển sang `bao_cao/phu_luc_nguon_ws3.md`; arXiv còn khoảng 800 từ (35/35 số khớp) |
| #54 (anh Hoàng, 19/12) | Mục "Relation to the Original Req2Test-Bench Study" cho bài báo | **Xong** (#150, gộp 19/12): `arxiv/original_study.md`, 13/13 số khớp |
| #50 (anh Hoàng, 17/12) | Đo lại UTQ-01 trên 109 ca sinh lại của hai feature `*_paths` | **Xong** 20/12: kế hoạch (#155, gộp 20/12), nhãn (commit riêng, Thuỳ Anh duyệt từng ca), chạy luật (commit sau): bắt 108/109; không đo được báo nhầm vì cả 109 ca không kiểm được. Đã ghi vào 6.1.6, Giới hạn 6.1.8 và RQ4 arXiv (38/38 số khớp). Gộp ở #166 (20/12), vào bản cuối 23/12 |
| #166 (anh Hoàng, 20/12) | Rút RQ4 arXiv 100–120 từ vì bài báo thành 13 trang | **Xong** (#166, gộp 20/12): rút 93 từ, giữ đủ ý giới hạn; dựng thử ra 12 trang, 0 lỗi |
| Kế hoạch nộp cuối (17/12) | Nghiệm thu công cụ trên máy sạch | **Xong** (#157, gộp 20/12): `may_sach/`, 52/52 test, 3/3 kịch bản, đầu vào mới đúng dự kiến; máy chính chạy lại trên Linux ra cùng kết quả |
| #54 soát chéo (anh Hoàng, 20/12) | Slide 2 và 3, `loi_noi.md`: ghi "14/14 lượt trượt **đã phân loại**" (6 chạy thử, 8 lượt 1; 11 lượt trượt của lượt 2 chưa phân loại); slide 3 ghi đủ 404 ca còn lại (296, 107, 1) | **Xong** (#162, gộp 20/12): sửa cả `ch5_1.md` mục 5.1.3 và `ch6.md` dòng 16 cho cùng cách ghi; `make_data.py` đếm 11 lượt chưa phân loại; slide chung đã có bản sửa. Ở bố cục mới (#171), 296, 107, 11 và 1 ca nằm ở slide 1; ý 14/14 lượt trượt đã phân loại không còn trên slide RQ4a (đã ở slide RQ1 của bản chung và mục 5.1.3) |
| #170 (anh Hoàng, 20/12) | Đọc lại slide 20 bản chung (A so với A+); sửa số slide cũ trong README | **Xong ở #171** (gộp 20/12): làm lại 4 slide, mỗi slide ghi câu hỏi RQ4a đang trả lời, theo thứ tự chương 6; dùng số như `ch6.md` (lệch −3 đến +3 instance; chạy lại cùng nhánh đổi 2 và 10); thêm ngưỡng phát hiện 6/45 instance (13,3 điểm, `so_lieu_chuong.py`) vào slide 2 và `ch6.md` 6.1.5; ghi cách so chọn sau khi xem số; README ghi slide 19, 20, phụ lục 38. Bố cục đổi nên `ghep_slide.py` cần sửa (đã báo ở #170) |
| Rà bản cuối (anh Hoàng nhắn nhóm đọc, 23/12) | Mục 6.1.1 và 5.1.3 còn ghi "11 lượt trượt của lượt 2 chưa phân loại", trong khi 23/12 cả 11 lượt đã được phân loại (AI đề xuất, Thuỳ Anh duyệt; `work/WS4-hao/gop_y_lan3/A/phan_loai_11_luot.csv`) | Sửa `bao_cao/ch6.md` dòng 16 và `bao_cao/ch5_1.md` (bản 5.1.3 của Thuỳ Anh): 14 lượt là số khi chốt; 11 lượt phân loại sau, cả 11 là gọi sai API, chưa gộp vào số. `so_lieu_chuong.py` thêm mục 3b đọc tệp của Hào, kiểm 11 dòng khớp 11 instance trượt của `Aplus2r2`. Không đổi số nào. Bản 5.1.3 trong báo cáo lấy từ tệp của Hiền (`work/WS2-hien/bao_cao/ch5_1.md` dòng 62): cần Hiền sửa cùng câu |

## Phần AI làm

- Script và bảng số: AI viết.
- Nhãn 415 ca UT: AI đề xuất; Thuỳ Anh duyệt và chốt (24 ca từng ca, 391 ca theo nhóm).
- Nháp chương 5.1, 6 (cả mục UTQ-01), slide, tóm tắt 6 bài BG-06, CRediT: AI soạn; Thuỳ Anh duyệt.
- Nhãn 50 ca UTQ-01 ngoài mẫu: AI đề xuất; Thuỳ Anh duyệt (17/12), cột `duyet_boi` do AI nhập theo tin nhắn của Thuỳ Anh.
- Bản tiếng Anh RQ4 (`arxiv/`): AI soạn từ chương 6; Thuỳ Anh duyệt.
- Mục Relation to the Original Study (`arxiv/original_study.md`, `kiem_so_goc.py`): AI soạn từ `doi_chieu_bai_goc.md` và viết script kiểm số; Thuỳ Anh duyệt.
- Thử máy sạch (`may_sach/`): AI soạn chuỗi lệnh theo `INSTALL.md`, viết `tao_dau_vao.py` và soạn biên bản từ log; Thuỳ Anh tự gõ lệnh và duyệt biên bản.
- Sửa theo soát chéo (#162) và rút gọn RQ4 (#166): AI đối chiếu số, sửa chữ và script; Thuỳ Anh duyệt.
- Làm lại 4 slide theo RQ4a (#171): AI dựng slide, soạn lời nói theo `ch6.md`, viết phần tính ngưỡng phát hiện trong `so_lieu_chuong.py` và `make_data.py`; Thuỳ Anh duyệt bố cục và câu chữ.
- Đo lại 109 ca (`utq01/paths_109/`): AI soạn kế hoạch, viết các script, đề xuất nhãn cho 109 ca và soạn đoạn kết quả trong 6.1.6 và RQ4. AI chưa đọc nội dung 109 ca khi soạn kế hoạch. Thuỳ Anh duyệt từng ca trong bảng tính (109/109 đồng ý); AI nhập cột `duyet_boi` theo bảng đó (`duyet_bang_tinh.csv`). Thuỳ Anh duyệt phần chữ.
