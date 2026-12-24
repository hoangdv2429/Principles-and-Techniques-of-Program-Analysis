# Cài đặt bộ kiểm chứng V1.0

Người viết: Ngô Văn Tấn Lưu · 18/12/2026, sửa 19/12 và 20/12/2026 (Đỗ Việt Hoàng bổ sung phần cứng, hai chế độ vận hành, kết quả thử trên Linux), 23/12/2026 (thêm biên bản dựng Docker) · Cho mã trong `Code/` (Trần Tuấn Việt). Cách dùng, ba kịch bản và cách đọc kết quả: [`USAGE.md`](USAGE.md).

Có hai cách cài: môi trường ảo Python (venv) hoặc Docker. Cả hai không cần mạng sau khi cài xong, không gọi model.

## Yêu cầu

| Thứ cần | Phiên bản | Ghi chú |
|---|---|---|
| Python | 3.10 trở lên | Theo `Code/README.md`; bản cũ hơn chưa thử |
| Git | bất kỳ | Để lấy mã |
| Docker | bất kỳ bản còn hỗ trợ | Chỉ cần cho cách 2 |
| Hệ điều hành | Linux, macOS, hoặc Windows | Đã thử trên Linux và macOS; Windows chưa thử |
| CPU | x86-64 hoặc ARM64 | Không cần nhiều nhân: công cụ chạy lần lượt từng mutant |
| GPU | không cần | |
| RAM | 1 GB trống là dư | Đo trên Linux: mỗi tiến trình Python dùng tối đa khoảng 25 MB với dự án mẫu. Dự án của bạn dùng bao nhiêu thì cộng thêm |
| Ổ đĩa | khoảng 700 MB cho cả repo | Trong đó `Code/` 224 KB, môi trường ảo 17 MB; image Docker 122 MB nếu dùng cách 2 |
| Mạng | chỉ khi tải repo và cài thư viện | |
| Tài khoản AI, khoá API | **không cần** | Xem mục "Hai chế độ vận hành" |

Thời gian đo được trên máy Intel Core i5-11400 (Linux): bộ 58 test khoảng 20 giây, ba kịch bản mẫu khoảng 2 giây.

Thư viện Python được khoá phiên bản trong `Code/requirements.txt` (Behave 1.3.3 và các thư viện đi kèm).

**Windows:** giữ đúng ký tự xuống dòng của tệp mẫu. Tệp `Code/.gitattributes` buộc Git giữ LF, nên lấy mã bằng `git clone` là đủ. Không tải mã dạng zip rồi mở bằng trình soạn thảo đổi sang CRLF: mutant của dự án mẫu khoá theo SHA-256 của từng byte, đổi xuống dòng thì mutant thành `unknown`.

## Tải mã

```sh
git clone https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis.git
cd Principles-and-Techniques-of-Program-Analysis
```

## Cách 1: venv

Chạy từ gốc repo.

macOS, Linux:

```sh
python3 --version                      # phải là 3.10 trở lên
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r Code/requirements.txt
```

Windows (PowerShell):

```powershell
py -3 --version
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r Code\requirements.txt
```

### Kiểm cài đặt

```sh
cd Code
python -B -m unittest test_gates test_behave_adapter    # kỳ vọng: Ran 58 tests ... OK (có thể thêm skipped=1 nếu máy không có Git)
python -B run_demo.py --out /tmp/v1-demo                 # kỳ vọng: 3 kịch bản đều PASS, mã thoát 0
cd ..
```

`--out` phải là thư mục **chưa có**; chạy lại thì đổi tên (ví dụ `/tmp/v1-demo-2`). Trên Windows dùng đường dẫn như `%TEMP%\v1-demo`.

Gỡ cài: thoát venv (`deactivate`) rồi xoá thư mục `.venv`.

## Cách 2: Docker

Build từ gốc repo, với **ngữ cảnh là thư mục `Code/`** (gốc repo khoảng 1,4 GB, không cần gửi vào Docker):

```sh
docker build -t gates-v1 -f Dockerfile Code
```

Chạy ba kịch bản mẫu (lệnh mặc định của image):

```sh
docker run --rm --network none gates-v1                  # kỳ vọng: 3 kịch bản đều PASS
docker run --rm --network none gates-v1 python -B -m unittest test_gates test_behave_adapter   # kỳ vọng: OK (skipped=1)
```

### Chạy trên đầu vào của mình

Chuẩn bị theo mục "Đầu vào mới" của `USAGE.md`: thư mục dự án có `src/` và `mutants.json`, thư mục test có `.feature` và `steps/`. Gắn đầu vào ở chế độ chỉ đọc và một thư mục kết quả trống:

```sh
mkdir -p out
docker run --rm --network none \
  -v "$PWD/my_project:/work/project:ro" \
  -v "$PWD/my_features:/work/tests:ro" \
  -v "$PWD/out:/work/out" \
  --user "$(id -u):$(id -g)" \
  gates-v1 python -B run_review.py --trusted \
    --project /work/project --tests /work/tests \
    --manifest /work/project/mutants.json --out /work/out/review-1
```

Kết quả nằm ở `out/review-1/` (`review.md`, `summary.json`, `logs/`). `--user` để tệp kết quả thuộc người dùng máy (bỏ tham số này trên Windows). Đọc verdict trong `summary.json`; mã thoát 0 của `run_review.py` chỉ cho biết đã tạo báo cáo.

`--network none` và gắn đầu vào chỉ đọc giảm rủi ro khi chạy test, nhưng image này **không phải sandbox**. `USAGE.md` đã ghi: chỉ bật `--trusted` khi đầu vào được phép và đáng tin.

## Hai chế độ vận hành (có AI và không có AI)

Công cụ V1.0 **không gọi model AI**, nên không có khoá API hay biến môi trường nào phải đặt. AI chỉ dùng ở bước trước đó của thí nghiệm, khi agent sinh và sửa test.

| Chế độ | Làm gì | Cần gì |
|---|---|---|
| **Chạy lại từ kết quả đã lưu (replay)** | Tính lại mọi bảng số, chạy lại hai cổng trên 38 kịch bản của lượt xác nhận, đọc lại biên bản chấm đã lưu | Chỉ Python; không cần tài khoản AI, không cần mạng |
| **Chạy trực tiếp công cụ** | Chạy test của bạn trên mã đúng và trên mutant, theo `USAGE.md` | Bộ cài ở trên; không gọi AI |
| **Chạy trực tiếp agent sinh test (live)** | Sinh hoặc sửa test bằng agent, như trong thí nghiệm | Codex CLI và tài khoản ChatGPT có hạn mức |

### Chạy lại từ kết quả đã lưu

```sh
bash work/WS7-duy/bg14/make_tables.sh          # kỳ vọng: 26 bước đạt, 0 bước lỗi
python -B work/WS6-viet/gates_offline/replay.py --out work/WS6-viet/gates_offline/replay_check   # kỳ vọng: G2 2/38, G4 15/38
```

Thư mục `replay_check` phải chưa có. Biên bản của một lượt V1.0 cũng nhập lại được bằng `run_review.py --receipt` (xem `USAGE.md`, mục "Chế độ không chạy code"). Vì vậy hết hạn mức AI không ảnh hưởng tới việc kiểm tra các kết quả đã công bố.

### Cấu hình khi chạy agent sinh test

Phần này chỉ cần khi muốn sinh test mới, không cần cho nghiệm thu công cụ.

| Mục | Giá trị trong thí nghiệm |
|---|---|
| Agent | Codex CLI 0.161.0 |
| Model | `gpt-6.1-sol`; mức suy luận `high` khi sinh và sửa test, `medium` cho công cụ BA tạo sinh |
| Đăng nhập | `codex login` bằng tài khoản ChatGPT Plus; biến môi trường `CODEX_HOME` trỏ tới thư mục lưu đăng nhập. Không commit thư mục này |
| Đề bài đưa cho agent | `results/E1/inputs/*.tasks.jsonl`; phần chữ đổi của chỉ dẫn "kịch bản là chuẩn" ở `work/WS1-hoang/y-kien-1-2/prompt_e2p.diff`; lời nhắc sửa test ở `work/WS6-viet/xac_nhan/HUONG_DAN.md`, mục C |
| Số lần thử | Mỗi kịch bản sinh một lần; nhánh có cổng được sửa tối đa một lần sau mỗi cổng |
| Chi phí đã đo, 38 kịch bản của lượt xác nhận | Sinh một lần: 38 phiên, 5.539.572 token, 33,97 phút. Có cổng: 60 phiên, 9.026.788 token, 60,26 phút; một phiên lỗi không có số token. Không quy ra tiền vì dùng gói thuê bao |

Cài môi trường chấm và các lệnh sinh: [`REPRODUCE.md`](REPRODUCE.md), mức 3.

## Lỗi thường gặp

| Hiện tượng | Nguyên nhân, cách xử lý |
|---|---|
| `output already exists; choose a new report path` | Thư mục `--out` đã có. Chọn tên mới |
| `No matching distribution found for cucumber-expressions==20.2.0`, `'PosixPath' object has no attribute 'is_relative_to'`, hoặc lỗi cú pháp | Python quá cũ (đã gặp với 3.8). Kiểm `python --version` trong venv, cần 3.10 trở lên. Máy có nhiều bản thì tạo venv bằng đúng bản, ví dụ `python3.12 -m venv .venv` |
| `No module named behave` | Chưa kích hoạt venv, hoặc chưa cài `Code/requirements.txt` |
| Mutant của dự án mẫu thành `unknown`, báo lệch hash | Tệp mẫu bị đổi xuống dòng (CRLF). Lấy lại bằng `git checkout -- Code/demo` |
| `no Python or Java test files found`, nhiều test hỏng | Mã `Code/` cũ, trước bản sửa đường dẫn thư mục tạm (18/12). Kéo mã mới nhất |
| Docker: `PermissionError` khi tạo thư mục trong `/work/out` | Thư mục kết quả nằm ở chỗ Docker không chia sẻ với máy ảo (ví dụ `/tmp` khi dùng colima hay Docker Desktop trên macOS). Đặt thư mục kết quả trong thư mục người dùng |
| Docker build chậm hoặc báo gửi hơn 1 GB | Build nhầm ngữ cảnh gốc repo (`docker build .`). Dùng `-f Dockerfile Code` |

## Đã thử

Lưu (Claude Code) thử ngày 19/12/2026 trên macOS 26 (Apple Silicon), với mã `Code/` sau bản sửa đường dẫn thư mục tạm, `TMPDIR` mặc định của macOS:

| Cách | Môi trường | Kết quả |
|---|---|---|
| venv | Python 3.11.14, 3.12.12, 3.14.3, cài `Code/requirements.txt` | 52 test OK; `run_demo.py` 3/3 PASS |
| Docker | colima, image `python:3.12-slim` (Linux arm64) | `run_demo.py` 3/3 PASS; 52 test OK, 1 test bỏ qua (cần Git trong image để thử checkout CRLF) |

Ngày 18/12 (mã trước bản sửa): chạy đầu vào riêng bằng Docker theo lệnh ở trên (dự án mẫu, kịch bản thường), có và không có `--user`: ra `review.md`, `summary.json`, G2 pass, G4 warning.

Hoàng (Claude Code trên máy chính) thử ngày 20/12/2026 trên Linux x86-64 (WSL2), từ bản clone sạch của `main`:

| Cách | Môi trường | Kết quả |
|---|---|---|
| venv | Python 3.10.18 và 3.12.11 | 52 test OK; `run_demo.py` 3/3 PASS; các lệnh chạy kịch bản thường, `--plan`, `--receipt` và kiểm tĩnh trong `USAGE.md` đều chạy xong, lượt nhập lại biên bản ra cùng kết quả |
| Chạy lại từ kết quả đã lưu | Python 3.8 cho bảng số | `make_tables.sh`: 26 bước đạt, 0 bước lỗi |

Hoàng (Claude Code trên máy chính) thử ngày 23/12/2026 trên cùng máy, từ bản clone mới có bản sửa #182. Từ bản này bộ test có 58 ca, các dòng trên ghi số của bản trước:

| Cách | Môi trường | Kết quả |
|---|---|---|
| Docker | `docker build --no-cache --pull`, đúng lệnh cách 2, không chỉnh gì | Dựng xong; `run_demo.py` 3/3 PASS; chạy 58 test: 57 đạt, 1 bỏ qua vì image không có Git; một đầu vào mới (Scenario Outline đứng trước Scenario thường) chạy đúng. Log: [`bien-ban-docker/`](work/WS1-hoang/bien-ban-docker/) |
| venv | Python 3.10 | 58 test OK; `run_demo.py` 3/3 PASS |

Chưa thử: Windows.

## Phần dùng AI

Claude Code soạn `INSTALL.md` và `Dockerfile` từ `Code/README.md`, `USAGE.md`, `Code/requirements.txt`, và chạy các lệnh ở mục "Đã thử". Lưu đọc lại, chạy lại và chịu trách nhiệm bản cuối. Ngày 20/12, Claude Code trên máy chính bổ sung phần cứng, hai chế độ vận hành và lượt thử trên Linux; Hoàng duyệt khi gộp. Bản thử trên máy sạch do Thuỳ Anh làm.
