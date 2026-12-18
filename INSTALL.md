# Cài đặt bộ kiểm chứng V1.0

Người viết: Ngô Văn Tấn Lưu · 18/12/2026 · Cho mã trong `Code/` (Trần Tuấn Việt). Cách dùng, ba kịch bản và cách đọc kết quả: [`USAGE.md`](USAGE.md).

Có hai cách cài: môi trường ảo Python (venv) hoặc Docker. Cả hai không cần mạng sau khi cài xong, không gọi model.

## Yêu cầu

| Thứ cần | Phiên bản | Ghi chú |
|---|---|---|
| Python | 3.10 trở lên | Theo `Code/README.md`; bản cũ hơn chưa thử |
| Git | bất kỳ | Để lấy mã |
| Docker | bất kỳ bản còn hỗ trợ | Chỉ cần cho cách 2 |

Thư viện Python được khoá phiên bản trong `Code/requirements.txt` (Behave 1.3.3 và các thư viện đi kèm).

**Windows:** giữ đúng ký tự xuống dòng của tệp mẫu. Tệp `Code/.gitattributes` buộc Git giữ LF, nên lấy mã bằng `git clone` là đủ. Không tải mã dạng zip rồi mở bằng trình soạn thảo đổi sang CRLF: mutant của dự án mẫu khoá theo SHA-256 của từng byte, đổi xuống dòng thì mutant thành `unknown`.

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

**macOS: chạy dòng này trước mọi lệnh của công cụ** (mỗi cửa sổ terminal mới, cả khi chạy `run_review.py` theo `USAGE.md`). Thư mục tạm mặc định của macOS (`/var/folders/...`) là đường dẫn qua symlink; lõi v0.3 so đường dẫn đã giải symlink với đường dẫn chưa giải nên không thấy tệp test nào ("no Python or Java test files found"): 42/51 test hỏng và `run_demo.py` dừng ở kịch bản đầu. Đặt thư mục tạm về đường dẫn thật thì chạy đúng:

```sh
export TMPDIR="$(python3 -c 'import os,tempfile; print(os.path.realpath(tempfile.gettempdir()))')"
```

```sh
cd Code
python -B -m unittest test_gates test_behave_adapter    # kỳ vọng: Ran 51 tests ... OK (có thể thêm skipped=1 nếu máy không có Git)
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

## Lỗi thường gặp

| Hiện tượng | Nguyên nhân, cách xử lý |
|---|---|
| `output already exists; choose a new report path` | Thư mục `--out` đã có. Chọn tên mới |
| Lỗi cú pháp khi chạy | Có thể Python quá cũ. Kiểm `python --version` trong venv (cần 3.10 trở lên) |
| `No module named behave` | Chưa kích hoạt venv, hoặc chưa cài `Code/requirements.txt` |
| Mutant của dự án mẫu thành `unknown`, báo lệch hash | Tệp mẫu bị đổi xuống dòng (CRLF). Lấy lại bằng `git checkout -- Code/demo` |
| macOS: `no Python or Java test files found`, nhiều test hỏng | Chưa đặt `TMPDIR` về đường dẫn thật (mục "Kiểm cài đặt"). Image Docker không bị lỗi này |
| Docker: `PermissionError` khi tạo thư mục trong `/work/out` | Thư mục kết quả nằm ở chỗ Docker không chia sẻ với máy ảo (ví dụ `/tmp` khi dùng colima hay Docker Desktop trên macOS). Đặt thư mục kết quả trong thư mục người dùng |
| Docker build chậm hoặc báo gửi hơn 1 GB | Build nhầm ngữ cảnh gốc repo (`docker build .`). Dùng `-f Dockerfile Code` |

## Đã thử

Lưu (Claude Code) thử ngày 18/12/2026 trên macOS 26 (Apple Silicon):

| Cách | Môi trường | Kết quả |
|---|---|---|
| venv | Python 3.12.12, cài `Code/requirements.txt` | Không đặt `TMPDIR`: 51 test, 30 hỏng và 12 lỗi; `run_demo.py` dừng. Đặt `TMPDIR` như trên: 51/51 OK, `run_demo.py` 3/3 PASS |
| Docker | colima, image `python:3.12-slim` (Linux arm64) | `run_demo.py` 3/3 PASS; 51 test OK, 1 test bỏ qua (cần Git trong image để thử checkout CRLF); chạy đầu vào riêng (dự án mẫu, kịch bản thường) theo lệnh ở trên, có và không có `--user`: ra `review.md`, `summary.json`, G2 pass, G4 warning |

Thêm: venv với Python 3.11.14 và 3.14.3 (đặt `TMPDIR`): 51 test OK, `run_demo.py` 3/3 PASS.

Chưa thử: Windows, Linux chạy thẳng (không Docker), Python 3.10.

## Phần dùng AI

Claude Code soạn `INSTALL.md` và `Dockerfile` từ `Code/README.md`, `USAGE.md`, `Code/requirements.txt`, và chạy các lệnh ở mục "Đã thử". Lưu đọc lại, chạy lại và chịu trách nhiệm bản cuối. Bản thử trên máy sạch do Thuỳ Anh làm.
