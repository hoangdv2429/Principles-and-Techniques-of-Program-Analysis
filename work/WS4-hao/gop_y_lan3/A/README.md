# Góp ý lần 3, mục 5: việc trước buổi bảo vệ (nhóm A)

Người làm: Hào nhờ Claude Code đề xuất và soạn · Ngày: 23/12/2026 · Trạng thái: **Thuỳ Anh đã duyệt 11/11 nhãn** ngày 23/12 ([nhận xét ở PR #181](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/pull/181#issuecomment-7974716222)), đổi một nhãn so với đề xuất; phần V1.0 chờ Việt đọc lại; Docker chờ một lượt build không cần chỉnh trên máy của Lưu hoặc Hoàng.

| Tệp | Nội dung |
|---|---|
| `phan_loai_11_luot.csv` | 11 lượt trượt của A+ lượt 2: bước hỏng, lỗi, nhãn AI **đề xuất** (`nhan_de_xuat`), căn cứ, độ chắc, nhãn **chốt** (`nhan_chot`), người duyệt |
| `trich_11_luot.py` | Trích 11 lượt từ dữ liệu, kiểm csv, in số "nếu đưa vào RQ1" |
| `v1_environment_py.md` | Vì sao V1.0 trả `unknown` khi có `environment.py`, kết quả tái hiện, câu trả lời gợi ý |
| `tai_hien_environment_py.py` | Chạy lại mười ca trong tệp trên |
| `docker_build_log.txt` | Biên bản build và chạy `Dockerfile` ngày 23/12 |

## 1. Mười một lượt trượt của A+ lượt 2

**Đầu vào:** `results/Aplus2r2/runs/*/*/th/{instances,exec,predictions.norm}.jsonl`. Bộ nhãn, luật ưu tiên và quy tắc ranh giới lấy nguyên từ `work/WS2-hien/fail_causes.md` mục 2, 3 (Hiền lập, đã dùng cho 73 lượt của RQ1, trong đó có 14 lượt A+). Không mở E2, E2ctrl.

**Kết quả đã duyệt**

| Dự án | Số lượt | Lỗi | Nhãn chốt |
|---|---:|---|---|
| python-docx | 6 | gọi thuộc tính trên None sau khi gán `context.table` | `goi_sai_api` |
| algorand-sdk | 3 | `getRequestUrl()` trước `execute()`, path bị ghép hai lần | `goi_sai_api` |
| algorand-sdk | 1 | `headerOnly(false)` vẫn thêm tham số | `goi_sai_api` |
| algorand-sdk | 1 | so nguyên văn thông điệp ngoại lệ với nhãn lỗi trong kịch bản | `goi_sai_api` (đề xuất: `sai_gia_tri_ky_vong`) |

- **Cả 6 lượt python-docx cùng kiểu lỗi nối `context.table` của RQ1**, đúng như thầy đọc log. Năm lượt trùng instance với lượt trượt của A+ lượt 1; lượt mới là `tbl-merge-cells.feature:42`. Bộ test gốc của python-docx 1.2.0 cũng né tên này: `features/steps/table.py:152` ghi "context.table is used internally by behave, underscore added".
- **Bốn lượt algorand-sdk** không phải `context.table` nhưng vẫn là khâu nối, thuộc hai nhóm lỗi đã có ở RQ1.
- **Một lượt ở ranh giới: `atomic_transaction_composer.feature:175`.** SDK ném ngoại lệ đúng như kịch bản đòi, nhưng test so thông điệp với chuỗi `zero group size error`, là nhãn lỗi trong kịch bản chứ không phải thông điệp của SDK. AI đề xuất `sai_gia_tri_ky_vong`. Thuỳ Anh chốt `goi_sai_api` theo quy tắc ranh giới 02/12 (`fail_causes.md` mục 2): chuỗi kỳ vọng lấy đúng từ kịch bản, lỗi nằm ở cách so theo quy ước của bộ test, không ở hằng số. Bốn lượt E1 (A và B) và A+ lượt 1 đều đạt ở instance này.

**Ảnh hưởng nếu đưa vào RQ1** (chưa sửa số nào trong báo cáo, bài báo, slide):

| | Hiện nay (73 lượt) | Nếu đưa cả 11 lượt vào |
|---|---|---|
| RQ1, hỏng ở khâu nối | 72/73 = 98,6% [92,6; 99,97] | 83/84 = 98,8% [93,5; 99,97] |
| Riêng A+ (dùng ở 5.1.3, chương 6) | 14/14 | 25/25 |
| Nhóm `context.table` trong RQ1 | 59 | 65 |

- Kết luận chính của RQ1 không đổi: câu "cả 14 lượt đều ở khâu nối" thành "cả 25 lượt".
- Con số 98/105 của python-docx **không đổi**: phép đếm `work/WS1-hoang/quan_sat/context_table.py` đã gồm `Aplus2r2`. Không cộng thêm 6 lượt vào đó.
- Phạm vi 73 lượt là do BG-05 chốt, và `fail_causes.md` mục 1 ghi: thêm `Aplus2r2` thì phải tính lại toàn bộ số và báo Duy, Hoàng trước. Nhãn đã duyệt, nhưng còn cần Hiền (chủ `fail_causes.csv`) và Duy hoặc Hoàng đồng ý mở phạm vi. Nếu chưa kịp, giữ 72/73 và chỉ nói thêm kết quả này khi được hỏi.

**Chạy lại:** `python3 -I -B work/WS4-hao/gop_y_lan3/A/trich_11_luot.py` (Python 3, thư viện chuẩn). Script dừng với lỗi nếu csv lệch dữ liệu. Thêm `--ghi` để ghi lại bốn cột trích; nhãn và cột `duyet_boi` được giữ nguyên.

## 2. V1.0 và `environment.py`

Xem `v1_environment_py.md`. Đầu vào: `Code/`, mã nguồn python-docx 1.2.0 từ PyPI. Tái hiện đúng hiện tượng thầy nêu. Điều mới: chạy đủ bộ python-docx thì bỏ `environment.py` vẫn `unknown`, và tệp `.feature` có Scenario Outline đứng trước Scenario thường cũng `unknown`; cần tránh khi trình diễn với đầu vào mới.

**Chạy lại:** `python3 -I -B work/WS4-hao/gop_y_lan3/A/tai_hien_environment_py.py <thư mục tạm chưa có>` (Python 3.10+, cần mạng).

## 3. Build Dockerfile

Đã build và chạy ở container đám mây của phiên Claude Code ngày 23/12: 3/3 kịch bản PASS, 52 test OK (bỏ qua 1). Biên bản: `docker_build_log.txt`. Lượt này **không đúng nguyên văn `INSTALL.md`**: lệnh build nguyên bản hỏng ở bước `pip install` vì proxy của container dùng chứng chỉ riêng, nên phải thêm chứng chỉ vào image nền; `Dockerfile` không sửa. Vì vậy vẫn nên có một lượt build nguyên văn trên máy của Lưu hoặc Hoàng.

Lệnh cần chạy (theo `INSTALL.md`, cách 2), từ một bản clone mới, ghi biên bản bằng `tee`:

```bash
set -o pipefail
git clone https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis.git sach && cd sach
{
  date -u; git rev-parse HEAD; docker --version; uname -sm
  docker build --no-cache -t gates-v1 -f Dockerfile Code;  echo "build: $?"
  docker run --rm --network none gates-v1;                 echo "demo: $?"
  docker run --rm --network none gates-v1 python -B -m unittest test_gates test_behave_adapter; echo "test: $?"
} 2>&1 | tee ../bien_ban_docker.txt
```

Kỳ vọng: build, demo, test đều trả 0; 3 kịch bản PASS; `Ran 52 tests`, `OK (skipped=1)`.

## Phần dùng AI

Claude Code đọc log và mã test của 11 lượt, đề xuất nhãn, viết hai script, chạy V1.0 và Docker, soạn các tệp trong thư mục này. Chưa nhãn nào có người duyệt. Hào đọc lại trước khi commit; Thuỳ Anh duyệt từng nhãn vào cột `duyet_boi` (quy tắc 8).
