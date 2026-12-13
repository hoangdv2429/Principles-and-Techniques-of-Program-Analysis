# Số liệu cho chương 6, phần DevBench

Sinh bởi `so_lieu.py`; không sửa tay. Chạy lại: `python work/WS4-hao/bao_cao/so_lieu.py` từ gốc repo.

## Chọn repo (từ `prd_review.md`)

| Repo | C3(ii) có oracle | Điểm độ rõ |
|---|---|---|
| idcenter | 7/9 (78%) | 2 |
| java_heap | 8/10 (80%) | 2 |
| image-similarity | 1/6 (17%) | 1 |
| redis-cache | 2/7 (29%) | 1 |
| Actor_relationship_game | 5/8 (63%) | 2 |

## Lượt chạy công cụ BA tạo sinh (`results/DevBench/`)

| Repo | Ca UT | Mục thiết kế bị loại khỏi đặc tả UT | Câu hỏi mở ở bước SRS | SRS: exchanges / reasked / escalations | Token | Thời gian 4 giai đoạn |
|---|---|---|---|---|---|---|
| idcenter | 20 | 4 | 8 | 0 / 0 / 0 | 322.168 | 704 giây (11,7 phút) |
| java_heap | 32 | 8 | 8 | 0 / 0 / 0 | 306.144 | 859 giây (14,3 phút) |

## Kết quả từng ca (`rq1_devbench.csv`)

| Phạm vi | Ca UT | Biên dịch* | Chạy | Đạt | Trượt | Không ánh xạ | Chạy/ca | Đạt/ca | Đạt/chạy |
|---|---|---|---|---|---|---|---|---|---|
| idcenter | 20 | 20 | 20 | 18 | 2 | 0 | 100,0% | 90,0% | 90,0% |
| java_heap | 32 | 20 | 20 | 20 | 0 | 12 | 62,5% | 62,5% | 100,0% |
| tong | 52 | 40 | 40 | 38 | 2 | 12 | 76,9% | 73,1% | 95,0% |

\* Quy ước: ca `khong_anh_xa` có phương thức `@Disabled`, tính là không biên dịch, không chạy, không đạt.

| Phạm vi | Ca trượt | Đạt theo mức ánh xạ (du / dien_giai / mot_phan) | Mọi ca theo mức (du / dien_giai / mot_phan / khong_anh_xa) | dac_ta_dung_prd (co / khong_ro / khong) |
|---|---|---|---|---|
| idcenter | TC-UT-0011, TC-UT-0013 | 10 / 2 / 6 | 10 / 2 / 8 / 0 | 18 / 2 / 0 |
| java_heap | - | 6 / 10 / 4 | 6 / 10 / 4 / 12 | 25 / 4 / 3 |
| tong | TC-UT-0011, TC-UT-0013 | 16 / 12 / 10 | 16 / 12 / 12 / 12 | 43 / 6 / 3 |

## Thang kết quả: số ca còn lại sau mỗi khâu

Biên dịch là số thực tế: lượt "sau" của Lưu build được và có thêm đúng số ca UT của repo (kể cả phương thức `@Disabled`). Ca `khong_anh_xa` dừng ở khâu nối. Cột "biên dịch" trong `rq1_devbench.csv` theo quy ước TASK.md nên khác số này.

| Phạm vi | Sinh | Biên dịch | Nối | Thực thi | Đạt oracle | Không đạt | Dừng ở nối / không đạt |
|---|---|---|---|---|---|---|---|
| idcenter | 20 | 20 | 20 | 20 | 18 | 2 | 0/2 |
| java_heap | 32 | 32 | 20 | 20 | 20 | 12 | 12/12 |
| tong | 52 | 52 | 40 | 40 | 38 | 14 | 12/14 |

Mức ánh xạ × `dac_ta_dung_prd` (cả 52 ca):

| Mức ánh xạ | co | khong_ro | khong |
|---|---|---|---|
| du | 16 | 0 | 0 |
| dien_giai | 12 | 0 | 0 |
| mot_phan | 8 | 4 | 0 |
| khong_anh_xa | 7 | 2 | 3 |

## Câu hỏi mở ở bước SRS (nguyên văn, đánh số theo thứ tự trong log)

**idcenter**

1. REQ-0005: What is the required scope of ID uniqueness across generators, threads, system instances, and time?
2. REQ-0006, REQ-0004: What ordering defines the increasing IdWorker sequence when ID generation calls overlap across threads?
3. REQ-0007: What observable correctness criteria must IdWorker operations satisfy to demonstrate thread safety during concurrent ID generation?
4. REQ-0011: How must a SidWorker ID represent its generation timestamp, including its precision, time basis, and interpretation?
5. REQ-0013, REQ-0014: Which Base62 alphabet and character ordering must be used?
6. REQ-0015, REQ-0016, REQ-0019, REQ-0020: Which external command-line parameters and accepted values must be supported, and how do their values select the ID generation capability?
7. REQ-0022, REQ-0024: What are the complete documented IdWorker and SidWorker invocations and initial output-file conditions for the examples requiring 200 and 100 lines respectively?
8. REQ-0017, REQ-0021, REQ-0022: How does the IdWorker count parameter relate to the specified batch size and output lines, given that a count of 100 must produce a file containing 200 lines and each IdWorker output line must contain a generated ID and its timestamp?

**java_heap**

1. REQ-0001, REQ-0007, REQ-0022: Which deletion operation shall be used for Leftist Trees in deletion timing, performance comparisons, and time complexity measurements?
2. REQ-0002: Which performance metrics and decision criteria shall determine whether one data structure outperforms the other?
3. REQ-0012, REQ-0024: Which input sizes shall be used for insertion comparisons and scalability testing?
4. REQ-0013: Which performance measures and comparison conditions shall be used to assess the impact of melding operations?
5. REQ-0021, REQ-0022, REQ-0023: What measurement method and acceptance criteria shall be used to determine the time complexity of insertion, deletion, and melding operations?
6. REQ-0024: Which criteria shall be used to evaluate scalability across input sizes?
7. REQ-0010: What documentation content and review criteria shall demonstrate support for understanding the project and replicating its results?
8. REQ-0027: What documentation standard or review criteria shall establish that the source code is documented clearly?

## Ca trượt hoặc `dac_ta_dung_prd` khác `co`: REQ truy về và câu hỏi mở nhắc tới REQ đó

Truy vết: `verifies` → `refines` → `realizes` → `derives_from`. Một ca thường truy về nhiều REQ, nên cột câu hỏi chỉ cho biết có câu hỏi chạm cùng yêu cầu, không chứng minh câu hỏi nói đúng chỗ ca kiểm; đọc nguyên văn ở trên.

Nếu đánh dấu "cần xác nhận" mọi ca UT truy về ít nhất một REQ có câu hỏi mở ở bước SRS:

| Repo | Ca bị đánh dấu / tổng | Trong đó ca trượt |
|---|---|---|
| idcenter | 20/20 | 2/2 |
| java_heap | 14/32 | 0/0 |

| Repo | Ca | Kết quả | Mức ánh xạ | dac_ta_dung_prd | REQ | Câu hỏi mở số |
|---|---|---|---|---|---|---|
| idcenter | TC-UT-0011 | trượt | mot_phan | khong_ro | REQ-0017 | 8 |
| idcenter | TC-UT-0013 | trượt | mot_phan | khong_ro | REQ-0017 | 8 |
| java_heap | TC-UT-0019 | đạt | mot_phan | khong_ro | REQ-0006, REQ-0007, REQ-0008, REQ-0011 | 1 |
| java_heap | TC-UT-0020 | đạt | mot_phan | khong_ro | REQ-0006, REQ-0007, REQ-0008, REQ-0011 | 1 |
| java_heap | TC-UT-0022 | không chạy | khong_anh_xa | khong | REQ-0006, REQ-0007, REQ-0008 | 1 |
| java_heap | TC-UT-0023 | không chạy | khong_anh_xa | khong | REQ-0006, REQ-0007, REQ-0008 | 1 |
| java_heap | TC-UT-0024 | không chạy | khong_anh_xa | khong | REQ-0006, REQ-0007, REQ-0008 | 1 |
| java_heap | TC-UT-0029 | không chạy | khong_anh_xa | khong_ro | REQ-0001 | 1 |
| java_heap | TC-UT-0030 | không chạy | khong_anh_xa | khong_ro | REQ-0001 | 1 |

## Độ phủ JaCoCo (khớp `work/WS5-luu/junit_hao/do_phu.csv`)

| Repo | Dòng trước → sau | Tăng (điểm) | Nhánh trước → sau | Tăng (điểm) |
|---|---|---|---|---|
| idcenter | 54,2% → 74,0% (71 → 97 / 131) | +19,8 | 48,0% → 64,0% (24 → 32 / 50) | +16,0 |
| java_heap | 45,3% → 72,3% (121 → 193 / 267) | +27,0 | 42,2% → 66,7% (38 → 60 / 90) | +24,5 |

## Đối chiếu với số chính thức của Lưu

- Từng ca: khớp 52/52.
- Độ phủ dòng và nhánh: khớp cả 4 lượt (số dòng, nhánh được phủ và tổng).
- java_heap lượt "sau" theo JUnit: tổng 34 test, đạt 22, bỏ qua 12 (cách ghi theo `DECISIONS.md` 01/12/2026).
