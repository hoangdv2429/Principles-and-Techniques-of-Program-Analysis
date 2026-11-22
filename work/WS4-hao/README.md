# WS4 · Case study DevBench

Người làm: Đoàn Chính Hào · Nhánh: `ws4-hao` · Việc chi tiết: [TASK.md](TASK.md)

## Sản phẩm

| Việc | Sản phẩm | Ngày | Trạng thái |
|---|---|---|---|
| 1 | [`prd_review.md`](prd_review.md): rà soát PRD 5 repo, thang và điểm độ rõ; [`prd_smells.py`](prd_smells.py) và [`prd_smells.csv`](prd_smells.csv): đếm smell (chỉ số C5) | 22/11/2026 | xong, Hào đã duyệt (22/11) |
| 2 | [`chon_repo.md`](chon_repo.md): chọn `idcenter` và `java_heap` | 22/11/2026 | xong, Hào đã duyệt giữ 2 repo (22/11) |
| 3 | [`intake/idcenter.md`](intake/idcenter.md), [`intake/java_heap.md`](intake/java_heap.md): đầu vào cho công cụ BA | 22/11/2026 | xong, chờ mở PR và báo Việt chạy |
| 4 | `junit/<repo>/`, `run.sh`, `rq1_devbench.csv` | | chờ đặc tả UT |
| 5 | `m2/`: slide và lời nói M2 | | chưa làm |

## Đầu vào

- DevEval, commit `bb593c1f`, clone ngoài repo này (`E:\Master\HPC\DevEval`). 5 repo ở `benchmark_data/java/`.
- `work/WS5-luu/build_baseline.csv` (commit `023d542`, đã gộp vào `main` ở `08c1ac3`).

## Cách dựng lại intake

Intake theo đúng khuôn `results/Aplus/intake/*.md`: một dòng `Product:` giới thiệu sản phẩm, một dòng `Requirement:` nêu nguồn, rồi chép nguyên văn toàn bộ `docs/PRD.md`. PRD được bọc trong khối ` ````markdown ` (4 dấu backtick) vì bản thân PRD có khối code 3 dấu backtick. Không sửa chỗ mơ hồ hay mâu thuẫn trong PRD; việc phát hiện chúng là của công cụ BA.

PRD được lấy thẳng từ git để giữ xuống dòng LF, tránh `core.autocrlf` trên Windows đổi sang CRLF:

```bash
git -C ../DevEval show bb593c1f:benchmark_data/java/idcenter/docs/PRD.md
```

Phần PRD trong intake giống hệt bản gốc, chỉ thêm một ký tự xuống dòng ở cuối vì bản gốc không có.

## Phần dùng AI

- Việc 1: AI tóm tắt PRD, tách yêu cầu, tìm chỗ mơ hồ, và **đề xuất thang và điểm độ rõ** theo yêu cầu của Hào. TASK.md quy định phần thang và điểm do Hào tự làm; Hào duyệt lại và chịu trách nhiệm cho điểm cuối.
- Việc 2: AI soạn bản nháp lý do chọn và loại từ bảng của Lưu và `prd_review.md`. Hào duyệt quyết định.
- Việc 3: AI viết dòng `Product:` và script chép PRD. Hào kiểm tra intake trước khi gửi Việt.
- Đính chính 22/11/2026 sau review MR #3, do AI máy chính soạn theo yêu cầu của Hoàng (Hào chưa duyệt phần này):
  - `chon_repo.md`: số phương thức công khai, quyền truy cập của `nextId()`, lưu ý Java 8, nguồn bảng của Lưu;
  - `prd_review.md`: điều kiện của Traverse ở C3(ii), kiểu trả về trong UML của image-similarity, một số dòng trích dẫn;
  - `README.md`: nguồn bảng của Lưu.
  Không đổi thang, số đếm C1–C5, điểm, lựa chọn repo hay intake.
