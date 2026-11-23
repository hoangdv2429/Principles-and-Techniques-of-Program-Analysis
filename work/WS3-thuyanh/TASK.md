# TASK · Đinh Thuỳ Anh · WS3 chất lượng đặc tả UT, rà soát 2

Thư mục: `work/WS3-thuyanh/` · Nhánh: `ws3-thuyanh`. Đọc `AGENTS.md` trước. Thuỳ Anh không dựng nhánh chạy, không chạy máy.

Câu hỏi của phần này: đặc tả UT do công cụ BA tạo sinh thêm được gì so với kịch bản gốc?

## Dữ liệu

- Đặc tả UT pilot: `results/Aplus/masterba/<feature>/json/test_ut/DOC-TEST_UT-*.json`, 86 ca (`tbl-cell-access` 24, `txt-parfmt-props` 24, `v2indexerclient_paths` 38). Mỗi ca trong `content.items` có `test_id`, `input`, `expected`, `steps`, `verifies`.
- Kịch bản gốc để đối chiếu: `results/Aplus/intake/<feature>.md` (feature file kèm bảng Examples).
- Ca UT nào được đưa cho instance nào: các `TC-UT-NNNN` trong fact cuối của mỗi dòng `results/Aplus/pilot.Aplus.tasks.jsonl`. A+ mẫu vừa có file tương ứng trong `results/Aplus2/` (xem README của Việt).

## Việc 1 · Bộ mã hoá và feature đầu tiên (hạn 22/11)

- Đầu ra 1: `work/WS3-thuyanh/codebook.md`. Gồm 5 nhãn:
  - `lap_examples`: chỉ diễn đạt lại một dòng Examples đã có;
  - `ca_bien`: thêm ca biên;
  - `ca_loi`: thêm ca lỗi hoặc đầu vào không hợp lệ;
  - `mau_thuan`: mâu thuẫn với yêu cầu;
  - `khong_kiem_duoc`: không kiểm được bằng test.

  Mỗi nhãn có định nghĩa, một ví dụ thật (`feature`, `test_id`), và quy tắc ưu tiên khi một ca hợp nhiều nhãn.
  - Ngoại lệ (Hoàng duyệt 23/11, `work/WS1-hoang/quyet-dinh-2026-11-23.md` mục 1): nhãn không tìm được ví dụ thật trong 415 ca (hiện là `ca_loi`, và `mau_thuan` nếu không có ví dụ khác) thì ghi "chưa tìm thấy ví dụ thật trong 415 ca" kèm một ví dụ ghi rõ là giả định. Không bỏ nhãn, không ép ví dụ.
- Đầu ra 2: mã hoá 24 ca của `tbl-cell-access` vào `work/WS3-thuyanh/ut_codes.csv`, các cột:
  `thi_nghiem,feature,test_id,nhan,ly_do,de_xuat_boi,duyet_boi`
  - `thi_nghiem`: `Aplus` hoặc `Aplus2`.
  - `de_xuat_boi`: `ai` hoặc `nguoi`.
  - `duyet_boi`: tên Thuỳ Anh, bắt buộc ở mọi dòng.
- Phần Thuỳ Anh tự quyết, không giao cho AI: định nghĩa nhãn và quy tắc ưu tiên; duyệt từng nhãn AI đề xuất.

## Việc 2 · Mã hoá hết pilot (hạn 24/11)

- Mã hoá 62 ca còn lại của pilot vào cùng `ut_codes.csv`.

## Việc 3 · Mẫu để Hiền mã hoá lại

- Viết `work/WS3-thuyanh/sample.py`: chọn ngẫu nhiên 10% số ca, phân tầng theo feature, seed 20261118.
- Ghi `work/WS3-thuyanh/recode_sample.csv` chỉ gồm `thi_nghiem,feature,test_id`, không kèm nhãn. Báo Hiền.
- Khi Hiền xong (`work/WS2-hien/ut_recode.csv`): tính Cohen's kappa và tỷ lệ trùng, ghi vào `work/WS3-thuyanh/agreement.md`, kèm bảng các ca lệch.

## Việc 4 · Mã hoá A+ mẫu vừa (hạn 28/11)

- Toàn bộ ca UT của A+ mẫu vừa, cùng file `ut_codes.csv`. Lặp lại Việc 3 cho phần này.

## Việc 5 · Nối mã hoá với kết quả A+ (cùng Hiền, sau Việc 4)

- Câu hỏi: feature hoặc instance được đưa nhiều ca biên, ca lỗi thì A+ có hơn A không?
- Nối `ut_codes.csv` với kết quả từng instance. Khoá nối là `feature` cộng `test_id`, qua danh sách ca được đưa cho mỗi instance.
- Đầu ra: `work/WS3-thuyanh/ut_vs_aplus.md` và script tạo ra nó.

## Việc 6 · Rà soát bảng nguyên nhân của Hiền (hạn 30/11)

- Đọc `work/WS2-hien/fail_causes.csv` và đối chiếu bằng chứng.
- Đầu ra: `work/WS3-thuyanh/fail_causes_review.csv`, các cột `thi_nghiem,luot,nhanh,instance_id,dong_y,nhan_de_xuat,ly_do`.

## Việc 7 · Slide M2 (hạn 24/11)

- 1–2 slide và lời nói khoảng 2–3 phút: bộ mã hoá và kết quả mã hoá pilot. Đặt ở `work/WS3-thuyanh/m2/`. Gọi công cụ là "công cụ BA tạo sinh".

## Sản phẩm cuối

`work/WS3-thuyanh/README.md` liệt kê các sản phẩm trên, ngày làm, và phần nào dùng AI.
