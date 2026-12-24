# Sinh test từ yêu cầu bằng LLM agent: đặc tả UT và code giúp gì?

Tiểu luận môn **IT5440 — Nguyên lý và kỹ thuật phân tích chương trình** (ĐHBK Hà Nội, kỳ 2026.1) · **Nhóm M3, đề tài 1TT** · Hướng đánh giá công cụ BA tạo sinh đang được một bộ phận phát triển phần mềm tại công ty xây dựng, trên benchmark công khai kèm ý kiến ban đầu của một người dùng ở bộ phận.

---

## 1. Tóm tắt đề tài

Đề tài khảo sát chuỗi **Yêu cầu → Đặc tả UT (công cụ BA tạo sinh) → Agent LLM sinh test → Bộ kiểm chứng 4 cổng**, nhằm trả lời câu hỏi thực tế: test do agent sinh có **bắt được lỗi** không (không chỉ chạy đạt) và cần cơ chế kiểm chứng nào để tin test đó.

- **Benchmark chính:** Req2Test-Bench v1.1.0 (`python-docx`, `algorand-sdk`; chỉ số chính: `Pass@1` và `KillComplete@1` — test đạt trên code đúng và diệt hết mutant mà test gốc diệt được).
- **Case study bổ sung:** DevBench / DevEval (`idcenter`, `java_heap` — yêu cầu dạng PRD văn xuôi, đo JUnit + JaCoCo).
- **Cấu hình thực nghiệm đóng băng:** `Codex CLI 0.161.0`, model `gpt-6.1-sol` (`high` cho sinh/sửa test, `medium` cho công cụ BA tạo sinh), tài khoản ChatGPT Plus.
- **Phạm vi dữ liệu:** tài liệu yêu cầu thật (RF, DD) và mã nguồn bộ phận thuộc thoả thuận bảo mật (NDA); toàn bộ thực nghiệm chạy trên kho mã nguồn mở, kết hợp phỏng vấn hiện trạng, ý kiến ban đầu về gói kết quả (phiếu do một người chấm) và chạy thử công cụ ngoại tuyến bởi người phát triển công cụ ở bộ phận (P1).

## 2. Bốn câu hỏi nghiên cứu (RQ1–RQ4) và kết quả chính

| RQ | Câu hỏi nghiên cứu | Kết quả chính (kèm loại bằng chứng) |
|---|---|---|
| **RQ1** | Khi agent chuyển yêu cầu thành test chạy được, test hỏng ở khâu nào trên thang sinh → biên dịch → nối → thực thi → oracle, với tỷ lệ bao nhiêu? | **72/73 lượt trượt** (98,6%, KTC 95% [92,6; 99,97]; *mô tả*) hỏng ở khâu **nối API/framework** dù nhãn benchmark ghi 100% `assertion_failure`; chỉ 1/73 ở oracle. Trên DevBench (52 ca UT, *mô tả*): 12/14 ca không đạt cũng dừng ở khâu nối. |
| **RQ2** | Thấy code (đúng hoặc có lỗi) và chỉ dẫn "kịch bản là chuẩn" thay đổi Pass, KC, tỷ lệ bắt lỗi cài và tỷ lệ chép lỗi ra sao? | E1 (180 cặp × 2 lượt, *theo giao thức*): thấy code và chạy được test tăng Pass rõ (`158→173`, `159→171`, $p<0,001$); KC từng lượt chưa đạt $p<0,05$ ($p=0,096$ và $0,064$; gộp 2 lượt +4,7 điểm [+0,6; +9,0], *sau khi xem số*). Nhánh thấy code nhưng không được chạy test (45 ca `python-docx`, 1 lượt sơ bộ): không chạy test thì Pass về mức che code (84,4%), gợi ý việc chạy test giải thích một phần mức tăng; chưa tách được hai yếu tố. Trên code có lỗi (thí nghiệm chỉ dẫn "kịch bản là chuẩn", 320 cặp, *theo giao thức*): chỉ dẫn tăng M1 từ `245/320 → 280/320` (+10,9 điểm, $p=0,0007$), đổi lại trượt trên code đúng tăng `20→25/320`, chép lỗi `0/320` (*mô tả*, 1 người duyệt). |
| **RQ3** | Trong các test đã đạt, Pass và độ phủ dự báo KC tới đâu; mutant sống vì test không chạy tới hay chạy tới mà không kiểm? | Chỉ **54–58%** test đạt ở E1 diệt hết mutant (*mô tả*); AUC của `coverage_j` đạt `0,87–0,91` nhưng cần test tham chiếu. Mutant sống chủ yếu do **test không chạy tới**: `93,3%` (`python-docx`) và `67,8%` (`algorand-sdk`, *sau khi xem số*). |
| **RQ4** | Đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có làm test bắt lỗi tốt hơn không, chi phí bao nhiêu, và người phát triển công cụ ở bộ phận đánh giá khả năng áp dụng ra sao? | Mã hoá 415 ca UT (*mô tả*, $\kappa=0,63$): `71,3%` lặp Examples, `25,8%` không kiểm được. A+ so với A (45 ca × 2 lượt, *sau khi xem số*): chưa phát hiện khác biệt vượt mức dao động (KC TB cùng 46,7%). Qua cổng 2 + cổng 4 kèm sửa (lượt xác nhận trên 38 cặp chưa dùng, *theo giao thức*): `KC_ngoài` tăng `15/38 → 24/38` (+23,7 điểm, $p=0,0156$, mức nhỏ nhất phép hoán dấu cho được với 7 cụm có chênh, KTC [+11,1; +36,8]); mức tăng là của cả gói, đổi lại tăng ~63% token quan sát. Ý kiến ban đầu của bộ phận (1 người chấm, cũng là người phát triển công cụ, *mô tả*): Likert `5, 5, 4, 5`, tự chạy lại CLI ngoại tuyến khớp `2/38` (G2), `15/38` (G4). Trưởng bộ phận ký biên bản ghi nhận ngày 18/12/2026 ở mức "đã hoặc đang áp dụng vào quy trình" (tính từ 15/12/2026) trong phạm vi **cổng 1 ở mức gợi ý** (cổng 2–4 là đặc tả và đề xuất; chủ kho công cụ gộp phần của cổng 1 vào nhánh chính ngày 24/12 — xem [`Confirmation/README.md`](Confirmation/README.md) và [`Industrial_Evaluation/`](Industrial_Evaluation/)). |

Bảng đối chiếu đầy đủ từng kết luận, dữ liệu gốc, script và giới hạn xem tại [`Experiments/BANG_DOI_CHIEU_KET_LUAN.md`](Experiments/BANG_DOI_CHIEU_KET_LUAN.md).

## 3. Công cụ: kiến trúc, phương pháp và chức năng

**Verification gates V1.0** ([`Code/`](Code/)) kiểm một bộ test Python viết bằng Behave: test có chạy đúng trên mã gốc không, và có bắt được lỗi cài vào mã không. Công cụ không gọi AI, không tự sửa test.

**Bộ kiểm chứng bốn cổng** (phần phương pháp của đề tài):

| Cổng | Kiểm gì | Tình trạng |
|---|---|---|
| Cổng 1 | Đặc tả UT có kiểm được không | Người đọc kiểm; luật gợi ý UTQ-01 đã viết và đo ([`cong1-cong-cu/`](work/WS1-hoang/cong1-cong-cu/)) |
| Cổng 2 | Test có nối đúng API, framework và chạy đạt trên mã đúng | **Có trong V1.0**, chạy tự động |
| Cổng 3 | Giá trị mong đợi có theo kịch bản, hay chép theo mã | Người đọc kiểm; chỉ có đặc tả |
| Cổng 4 | Test có bắt được lỗi cài (mutant) chọn trước | **Có trong V1.0**, chạy tự động |

**Luồng xử lý** (sơ đồ: [`Code/architecture.svg`](Code/architecture.svg)):

```text
mã nguồn + test + danh sách mutant
  → chụp bản sao và khoá bằng SHA-256
  → cổng 2: kiểm tĩnh, nhận diện kịch bản, chạy trên mã đúng
  → cổng 4: chạy lại cùng kịch bản trên từng bản mã có mutant
  → review.md cho người đọc, summary.json cho máy, nhật ký từng lượt
```

| Thành phần | Việc |
|---|---|
| `gates.py` | Lõi: kiểm tĩnh, chọn mẫu mutant theo seed, tổng hợp kết quả |
| `behave_adapter.py`, `behave_worker.py` | Chạy Behave trên bản sao riêng và ghi nguồn của từng lỗi |
| `run_review.py` | Lệnh chính: chạy trực tiếp (`--trusted`), lập kế hoạch (`--plan`), nhập lại biên bản (`--receipt`) |
| `run_demo.py`, `demo/` | Ba kịch bản mẫu: thường, biên, không kết luận được |

Khi dữ liệu thiếu hoặc lượt chạy lỗi, công cụ trả "chưa kết luận được" (`inconclusive`), không coi là đạt. Danh sách chức năng đã xong, thử nghiệm và dự kiến: [`Code/README.md`](Code/README.md). Cài đặt: [`INSTALL.md`](INSTALL.md). Cách dùng: [`USAGE.md`](USAGE.md).

## 4. Tái lập nhanh (không gọi LLM)

Yêu cầu: **Python 3** (thư viện chuẩn; **Python ≥ 3.10** cho CLI kiểm chứng). Chi tiết 3 mức tái lập nằm ở [`REPRODUCE.md`](REPRODUCE.md).

```bash
# 1. Tái lập và kiểm chứng toàn bộ 26 bảng số báo cáo (~1–2 phút, 0 tệp đổi)
bash work/WS7-duy/bg14/make_tables.sh

# 2. Kiểm chứng toàn bộ số trong Chương 8
python3 -I -B work/WS1-hoang/bao_cao/ch8_so.py --check

# 3. Chạy lại CLI v0.3 ngoại tuyến trên 38 instance của lượt xác nhận (~4 giây; ra G2 2/38, G4 15/38)
# (Xoá thư mục replay_check trước khi chạy lại vì script chỉ ghi vào thư mục mới dưới gates_offline/)
python3 -B work/WS6-viet/gates_offline/replay.py --out work/WS6-viet/gates_offline/replay_check
```

## 5. Trạng thái, giới hạn và hướng phát triển

**Trạng thái (24/12/2026)**

| Phần | Tình trạng |
|---|---|
| Thí nghiệm cho RQ1–RQ4 | Xong; mọi bảng số chạy lại được không cần AI |
| Báo cáo tiểu luận, bài báo 12 trang, slide bảo vệ | Có bản đầy đủ, đã sửa theo góp ý lần 3 của giảng viên. Chưa nộp bài báo ở đâu |
| Công cụ V1.0 | Chạy được với Python và Behave: 58 test, 3 kịch bản mẫu. Chưa chạy thật với Java/Cucumber |
| Ứng dụng tại bộ phận | Biên bản ký 18/12/2026. Cổng 1 có mã trong công cụ BA, ở mức gợi ý; chủ kho công cụ gộp vào nhánh chính ngày 24/12. Cổng 2–4 mới là đặc tả và đề xuất |

**Giới hạn chính**

- Một model và hai dự án mã nguồn mở. Mutant là lỗi cài tự động, chưa phải lỗi thật.
- Chưa có số đo trên dự án của công ty, vì dữ liệu thuộc thoả thuận bảo mật. Phiếu đánh giá chỉ có một người chấm, cũng là người phát triển công cụ, nên chỉ là ý kiến ban đầu.
- Kết quả 15 → 24/38 là của cả gói cổng 2, cổng 4, phản hồi và sửa, tốn thêm khoảng 63% token; chưa tách được phần của từng cổng.
- 11 lượt trượt của lượt A+ thứ hai được phân loại sau (23/12), cả 11 cũng hỏng ở khâu gọi API; chúng nằm ngoài phạm vi đã chốt nên không tính vào 72/73 của RQ1.
- V1.0 không phải môi trường cách ly: chỉ chạy với mã và test đáng tin.

**Hướng phát triển:** lặp lại với model và dự án khác; tách phần đóng góp của từng cổng với cùng ngân sách token; dùng lại bộ test đã lưu để giảm token; thử trên một module của công ty khi có thoả thuận dữ liệu. Chi tiết: báo cáo mục 8.4 và [`Research/research_blueprint.md`](Research/research_blueprint.md).

## 6. Cấu trúc kho mã

Các dữ liệu gốc trong `results/`, `tools/` và `work/` được giữ nguyên vị trí để bảo toàn tính tái lập; các thư mục và tệp ở gốc làm mục lục và sản phẩm nộp cuối:

| Tệp / Thư mục | Nội dung |
|---|---|
| [`REPRODUCE.md`](REPRODUCE.md) | Hướng dẫn tái lập 3 mức (bảng số offline, công cụ CLI/V1.0, đầu-cuối) |
| [`EXPERIMENTS.md`](EXPERIMENTS.md) | Sổ đăng ký 30 thí nghiệm và phân tích (commit giao thức, đường dẫn, loại bằng chứng) |
| [`Experiments/`](Experiments/) | Mục lục thực nghiệm và [`BANG_DOI_CHIEU_KET_LUAN.md`](Experiments/BANG_DOI_CHIEU_KET_LUAN.md) |
| [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) | Bảng đóng góp CRediT đủ 7/7 thành viên và minh chứng commit |
| [`AI_USAGE.md`](AI_USAGE.md) | Khai báo sử dụng mô hình thực nghiệm và trợ lý AI của cả nhóm |
| [`REVIEW_RESPONSE.md`](REVIEW_RESPONSE.md) | Bảng giải trình đối chiếu các nhận xét đánh giá của giảng viên |
| [`DECISIONS.md`](DECISIONS.md) | Nhật ký các quyết định phương pháp và điều phối theo ngày |
| [`Code/`](Code/) & [`USAGE.md`](USAGE.md) | Công cụ kiểm chứng V1.0 (lõi CLI v0.3 + adapter Behave + dự án mẫu + 58 test) và hướng dẫn sử dụng |
| [`INSTALL.md`](INSTALL.md) & [`Dockerfile`](Dockerfile) | Hướng dẫn cài đặt và Dockerfile chạy công cụ kiểm chứng V1.0 trong môi trường sạch |
| [`Industrial_Evaluation/`](Industrial_Evaluation/) | Hồ sơ triển khai tại bộ phận (khảo sát, AS-IS/TO-BE, thử nghiệm, đánh giá, nhật ký, bảng tự xếp 4 mức và `kiem_so.py`) |
| [`Confirmation/`](Confirmation/) | Bản ẩn danh biên bản ghi nhận của bộ phận đã ký ngày 18/12/2026 (bản gốc nộp riêng cho giảng viên) |
| [`Report/`](Report/) | Báo cáo tiểu luận: [PDF](Report/bao_cao_1TT_M3.pdf) và [Word](Report/bao_cao_1TT_M3.docx) |
| [`Paper/`](Paper/) | Bài báo tiếng Anh (LaTeX 10–12 trang; chưa nộp arXiv trước khi giảng viên duyệt) |
| [`Presentation/`](Presentation/) | Slide các đợt báo cáo tiến độ và bảo vệ |
| [`Reference/`](Reference/) | Tài liệu tham khảo (`references.bib` 47 mục; báo cáo trích 46, bài báo trích 42), tổng quan và thông báo môn học |
| [`Research/`](Research/) | Đề xuất nghiên cứu tiếp ([Research Blueprint](Research/research_blueprint.md)) và bảng đăng ký tiếp tục |
| [`results/`](results/) | Dữ liệu thô của các lượt chạy (E1, E1r2, E1rep, A+, E2, DevBench) |
| [`tools/`](tools/) | Script vận hành sinh test và chấm mutation |
| [`work/`](work/) | Không gian làm việc theo thành viên (`WS1-hoang` đến `WS7-duy`), bản ghép báo cáo PDF tại [`work/WS5-luu/bao_cao/latex/main.pdf`](work/WS5-luu/bao_cao/latex/main.pdf) |

## 7. Nhóm thực hiện và quy trình đảm bảo toàn vẹn

| Thành viên | Mã phần | Vai trò chính |
|---|---|---|
| Đỗ Việt Hoàng | WS1 | Trưởng nhóm, máy chính (chấm mutation), thiết kế thí nghiệm, phỏng vấn & liên hệ bộ phận, Chương 8, ghép bài báo & slide |
| Nguyễn Thị Thu Hiền | WS2 | Tổng quan tài liệu & `refs.bib`, giao thức E2, triết lý (3.2), phân loại 73 ca trượt RQ1 (5.1) |
| Đinh Thuỳ Anh | WS3 | Bộ mã hoá & nhãn 415 ca UT, rà soát độc lập 73 ca trượt, đồng thuận κ, đối chiếu bài gốc, UTQ-01, Chương 6.1 |
| Đoàn Chính Hào | WS4 | Case study DevBench (52 JUnit, 6.3), mã hoá biên bản & TO-BE (Chương 1), gói đánh giá của bộ phận (6.4) |
| Ngô Văn Tấn Lưu | WS5 | Dữ liệu nền DevBench (Docker/JaCoCo), hiện trạng & Hình AS-IS (1.3–1.4), ghép LaTeX PDF, tổng hợp phiếu đánh giá của bộ phận |
| Trần Tuấn Việt | WS6 | Máy chạy thứ hai, giao thức & lượt xác nhận, Chương 5.2 & 6.2, CLI v0.3/V1.0 & phân tích đường sửa/diff |
| Lê Hoàng Duy | WS7 | Vận hành & độ ổn định, A+ so dao động, gói E2 mù, Chương 3.1/3.3, 4, 5.3, 7, `make_tables.sh`, rà soát chéo toàn nhóm, điều phối từ 08/12 |

- **Quy trình Git:** mỗi thành viên commit bằng tài khoản cá nhân trên nhánh riêng và gộp vào `main` bằng merge commit. Xem phân công chi tiết tại [`PHAN_CONG.md`](PHAN_CONG.md) và quy tắc làm việc tại [`AGENTS.md`](AGENTS.md).
- **Ẩn danh đối tác:** mọi báo cáo, bài báo và tài liệu nộp gọi đối tác là *"công ty"* / *"bộ phận"* và công cụ là *"công cụ BA tạo sinh"*; không công bố tên thật người ký hay mã nguồn/tài liệu NDA của bộ phận.
