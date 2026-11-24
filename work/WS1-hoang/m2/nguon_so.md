# Nguồn số cho slide M2, theo từng người

Người làm: Đỗ Việt Hoàng (AI máy chính soạn, Hoàng duyệt) · Ngày: 24/11/2026 · Dựa trên `main` tại `b325489`

File này **chỉ trỏ tới chỗ số đã có trên `main`** để mỗi người làm slide nhanh hơn. Nó không phải nội dung slide: chọn số nào, nói gì là việc của người trình bày. Số đưa lên slide vẫn phải do `make_data.py` trong `m2/` của mình sinh ra (quy tắc 10). Có thể gọi lại script phân tích của chính mình, như các dòng "Chạy lại" bên dưới.

Chủ đề từng người lấy từ Việc "Slide M2" trong `TASK.md` của người đó. Khung slide chung: [`mau/`](mau/README.md).

## Thứ tự trình bày (đề xuất, Hoàng chốt)

| # | Người | Phần | Slide trên `main` |
|---|---|---|---|
| 1 | Hoàng | Mở đầu, thiết kế, kết quả E1 | `work/WS1-hoang/m2/mo_dau.pdf` |
| 2 | Hiền | Related work | chưa có |
| 3 | Duy | Chi phí vận hành, mức dao động, A+ so với dao động (E1+) | chưa có |
| 4 | Thuỳ Anh | Đặc tả UT: bộ mã hoá, kết quả mã hoá | có, đang sửa |
| 5 | Việt | Chạy trên máy thứ hai, thiết kế E2 | chưa có |
| 6 | Hiền | Kết quả E2 | chưa có |
| 7 | Lưu | Dữ liệu nền DevBench | có |
| 8 | Hào | Case study DevBench | chưa có |
| 9 | Hoàng | Kết luận, giới hạn, việc tiếp | `work/WS1-hoang/m2/ket_luan.pdf` |

Kết quả E1 (B so với A) không có trong phần của ai nên Hoàng nói ở mục 1. Duy không cần nhắc lại số B − A, chỉ nói độ ổn định.

## Hiền (WS2): related work, kết quả E2

TASK Việc 6: "related work, và giao thức E2 hoặc nguyên nhân lượt trượt (phần nào có trước)".

- **Related work:** `work/WS2-hien/related_work.md` (nhóm 0–9), `refs.bib` (22 mục). Không có số đo; slide nêu nhóm bài và chỗ đề tài khác các bài đó.
- **E2:** `work/WS2-hien/e2_results.md`.
  - Mục 2: chỉ số chính (b) chép lỗi, hai lượt và KTC.
  - Mục 3: (a) trượt trên code đúng; diệt lỗi đã cài, 2 × 2 và p McNemar.
  - Mục 4: KillComplete (chỉ mô tả) và mốc phụ.
  - Phạm vi (mục 1): 30 instance, chia theo project, loại mutant.
  - Chạy lại: lệnh bước 7 ở đầu `e2_results.md`, `--out` ra file tạm.
- **Cách diễn đạt:** theo "Ngưỡng diễn đạt" ở đầu `e2_results.md`. Không viết "model không chép lỗi". Nói rõ 0/30 là do không có ca trượt (cuối mục 2).

## Duy (WS7): chi phí vận hành, mức dao động

TASK Việc 4: "chi phí vận hành và mức dao động giữa các lượt".

- **Chi phí:** `work/WS7-duy/ops.md`. Chạy lại: `python work/WS7-duy/ops.py --check`.
  - Bảng 1: thời gian sinh và chấm, gồm cả thời gian chờ hạn mức.
  - Bảng 2: token và lượt gọi model mỗi instance.
  - Bảng 3: hạn mức ChatGPT Plus tiêu thụ, có dòng gộp theo thí nghiệm.
  - Bảng 4: công cụ BA tạo sinh, theo feature.
- **Dao động E1:** `work/WS7-duy/stability.md`, Bảng 1 (tỷ lệ trùng, κ) và Bảng 2 (chênh A–B đổi chiều giữa hai lượt). Chạy lại: `stability.py --check`.
- **A+ so với dao động (E1+):** `work/WS7-duy/aplus_vs_noise.md`. Chạy lại: `aplus_vs_noise.py --check`.
  - Bảng 1 và 3: số đạt và mức khác nhau giữa các lượt.
  - Bảng 5 và 7: A+ dao động nhiều hơn, mất khi bỏ instance bị chặn hạn mức.
  - Mục "Cỡ mẫu cho phép kết luận đến đâu".
- **Cách diễn đạt:** theo dòng "Kết luận" của `aplus_vs_noise.md`. Không được viết "A+ không giúp gì" hay "A+ làm kém đi". Nhãn tài khoản (`main`, tên máy hai) không đưa lên slide; gọi là "máy chính", "máy thứ hai".

## Việt (WS6): máy thứ hai, thiết kế E2

TASK Việc 6: "chạy trên máy thứ hai, thiết kế E2".

- **Máy thứ hai:** `results/Aplus2/README.md`.
  - Mục "Môi trường và cấu hình máy thực nghiệm".
  - Mục "Thời gian và log vận hành", có số lượt gọi công cụ BA và số lượt lỗi.
  - Mục "Mẫu và kiểm tra hợp đồng task".
  - Bằng chứng và cách kiểm số: `work/WS6-viet/aplus2-readme-evidence.md`.
- Các lô khác trên máy thứ hai: `results/Aplus2r2/`, `results/E2/` (chỉ phần sinh test), `results/DevBench/RUNINFO.md`. Hạn mức và thời gian của từng lô có ở `ops.md` của Duy, Bảng 1 và 3 (dòng Aplus2, Aplus2r2, E2).
- **Thiết kế E2:** `results/E2/README.md` (ba điều kiện chọn mutant, loại mutant theo project). Rà soát của Việt: `work/WS6-viet/e2-review.md`, gồm phát hiện chính và sáu instance có bằng chứng. Chạy lại: `python3 work/WS6-viet/check_e2_inputs.py`.
- **Lưu ý:** kết quả E2 do Hiền nói ngay sau, nên Việt dừng ở thiết kế và cách làm mù.

## Hào (WS4): case study DevBench

TASK Việc 5: "repo đã chọn, đầu vào cho công cụ BA, kế hoạch đo".

- **Chọn repo:**
  - `work/WS4-hao/prd_review.md`, mục "Bảng tổng hợp": điểm độ rõ 5 repo. Số smell: `prd_smells.csv`, chạy lại bằng `prd_smells.py`.
  - `work/WS4-hao/chon_repo.md`: lý do chọn, lý do loại, rủi ro.
- **Đầu vào cho công cụ BA:** `work/WS4-hao/intake/*.md`.
- **Đầu ra của công cụ BA, đã có trên `main`:** `results/DevBench/masterba/<repo>/json/test_ut/DOC-TEST_UT-0001.v1.json`. Số ca UT là độ dài `content.items`, `make_data.py` của Hào đếm. Thông tin lượt chạy: `results/DevBench/RUNINFO.md`.
- **Kế hoạch đo:** TASK Việc 4. Mỗi ca UT thành một phương thức JUnit; cột của `rq1_devbench.csv`; độ phủ JaCoCo trước và sau. Độ phủ gốc lấy từ bảng của Lưu (`work/WS5-luu/build_baseline.csv`); Lưu nói ngay trước.
- **Lưu ý:** trong slide gọi đầu ra là "đặc tả UT do công cụ BA tạo sinh viết". Không ghi tên công cụ hay đường dẫn `masterba/`.

## Thuỳ Anh (WS3), Lưu (WS5)

Đã có slide trên `main`. Thuỳ Anh còn sửa câu "A+ 7/13 pass, bằng nhánh A" và cập nhật số sau khi duyệt 29 ca ranh giới.
