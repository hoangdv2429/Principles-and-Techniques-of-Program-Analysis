# Aplus2: A+ mẫu vừa (E1+)

- **Mẫu:** 15 feature, 45 instance (`inputs/features.tsv`), chọn bằng `tools/aplus/select_batch.py`, seed 20261120.
  - Bỏ 3 feature của pilot.
  - Phân tầng theo project: 11 feature python-docx, 4 feature algorand-sdk.
  - Phân tầng theo kết quả nhánh A ở E1 lượt 1: có fail / pass nhưng chưa đủ KC / đủ KC.
- **Đầu vào:**
  - `intake/`: đầu vào cho master-ba, làm theo đúng mẫu của pilot (4 dòng đầu, rồi file feature).
  - `inputs/A.tasks.jsonl`: task A gốc của E1.
- **Ai chạy:**
  - Trần Tuấn Việt (`zeki`) đã chạy công cụ BA và sinh test ngày 20/11/2026 theo `ONBOARDING-Aplus2.md`, rồi đẩy lên nhánh `aplus2-zeki` (commit `483d313`).
  - Máy chính đã gộp nhánh và chấm mutation để phần chấm đồng nhất với E1, xong 20/11 lúc 21:30 (`runs/`, `logs/eval.log`).
- **So sánh (kế hoạch phân tích, README này không chứa kết quả):** A+ với A (E1 lượt 1 và E1r2) và với B trên cùng 45 instance. Có thể gộp thêm 13 instance của pilot (cùng cấu hình).
- **Lưu ý:** với algorand-sdk, A+ thấy thêm các scenario khác của cùng feature (xem `DECISIONS.md` ngày 19/11).

## Môi trường và cấu hình máy thực nghiệm

Lô sinh đặc tả và sinh test do Trần Tuấn Việt chạy với mã thành viên `zeki`. Thông tin lịch sử ưu tiên từ [RUNINFO.md](RUNINFO.md), không lấy cấu hình phần mềm đang cài làm cấu hình mặc định của ngày chạy.

| Thuộc tính | Ghi nhận tại thời điểm chạy 20/11/2026 |
|---|---|
| Hệ điều hành, kernel | Linux, kernel `6.8.0-138-generic`; RUNINFO không ghi tên bản phân phối hoặc phiên bản Ubuntu |
| Kiến trúc | `x86_64` |
| CPU | `16` luồng khả dụng theo RUNINFO (script ghi bằng `nproc`); chưa lưu model CPU hoặc số nhân vật lý |
| RAM | Không có số liệu RAM lịch sử trong RUNINFO và các log cấu hình đã đối chiếu |
| Codex CLI | `0.161.0` |
| Tài khoản | ChatGPT Plus của Việt, không dùng API trả tiền; `quota.tsv` ghi `plus` ở 45/45 phiên sinh test |
| Số luồng sinh test | `--workers 3` (`tools/aplus/batch_run.sh` ở commit `72eb62a`) |
| Sinh test | `gpt-6.1-sol`, reasoning effort `high`; được xác nhận thêm bởi `*.run_agent.log`, `*.gen_status.json` và `quota.tsv` |
| Công cụ BA tạo sinh | `gpt-6.1-sol`, reasoning effort `medium`; toàn bộ bản ghi `llm_calls.tsv` cùng cấu hình này |
| Benchmark | Req2Test-Bench commit `c0d7138f408bb7935d2c82e0fed82884f519b199` (RUNINFO ghi `c0d7138`) |
| Công cụ BA tạo sinh, mã nguồn | Commit `4d85128cc096cacedc4829af1295bdd840d38504` (RUNINFO ghi `4d85128`) |
| Repo thí nghiệm | Commit `72eb62a518960296d41045dcd744c21b2a19a69c` (RUNINFO ghi `72eb62a`) |

Đối chiếu trực tiếp máy hiện tại ngày **22/11/2026**, lúc 18:29 (+07:00), bằng `lscpu`, `free -h`, `/proc/meminfo`, `/etc/os-release` và `uname -a`:

| Thuộc tính | Máy hiện tại, chỉ dùng làm thông tin đối chiếu |
|---|---|
| CPU | 13th Gen Intel Core i5-13400; một socket, 10 nhân vật lý, 16 luồng logic |
| RAM hệ điều hành nhận diện | `32628152 kB` theo `/proc/meminfo`, khoảng `31.12 GiB` (`free -h` làm tròn thành `31Gi`); không phải phép đo dung lượng thanh RAM lắp đặt |
| Hệ điều hành | Ubuntu 22.04.5 LTS (Jammy Jellyfish) |
| Kernel | `6.8.0-138-generic` |
| Kiến trúc | `x86_64` |

Kernel, kiến trúc và số luồng hiện tại khớp RUNINFO, nhưng các dấu hiệu này **chưa đủ xác nhận cùng máy vật lý** hoặc CPU/RAM không thay đổi từ ngày chạy. Chưa có xác nhận của người vận hành về việc này, nên chưa quy model CPU, số nhân, RAM và phiên bản Ubuntu hiện tại thành cấu hình lịch sử của Aplus2. Không có bản ghi lịch sử đủ để xác minh phiên bản Python, Node.js, zstd hoặc bubblewrap thực tế lúc chạy; hướng dẫn chuẩn yêu cầu Python 3.12 và Node.js từ 18 trở lên, đây là yêu cầu tái lập, không phải bằng chứng đã đo tại ngày chạy.

## Thời gian và log vận hành

Múi giờ của các mốc dưới đây là UTC+07:00, ngày 20/11/2026.

| Mốc | Thời gian | Nguồn |
|---|---|---|
| Bắt đầu lô | 11:03:47 | RUNINFO; dòng đầu `logs/batch.log` |
| Giai đoạn đặc tả cuối hoàn tất | 17:05:11 | Dòng cuối `timings.tsv` |
| Bắt đầu sinh test python-docx | 17:05:11 | `logs/batch.log`; log run_agent của project |
| Bắt đầu sinh test algorand-sdk | 17:11:30 | `logs/batch.log`; log run_agent của project |
| Kết thúc lô | 17:20:50 | RUNINFO |

Thời gian từ bắt đầu đến kết thúc là **6 giờ 17 phút 03 giây**, gồm cả chờ hạn mức, không phải thời gian CPU hoặc tổng thời gian model suy luận. `quota_events.tsv` ghi sự kiện chờ hạn mức tuần lúc **12:54:51**, mức **97%**, với giờ chờ dự kiến đến **17:00**; batch tiếp tục feature tiếp theo lúc **17:00:51**. Không diễn giải khoảng này thành lỗi công cụ.

- `llm_calls.tsv`: **228** lượt gọi công cụ BA tạo sinh, **228 `ok`, 0 trạng thái khác `ok`**. Đây là lỗi theo trường status đã ghi, không kết luận mọi đầu ra đặc tả đều đúng về ngữ nghĩa.
- `timings.tsv`: **60** bản ghi, tương ứng 15 feature × 4 giai đoạn BRD → SRS → basic → detail; **60 `rc=0`, 0 `rc` khác 0**.
- Sinh test: **24/24** prediction python-docx và **21/21** algorand-sdk, tổng **45/45**, khớp RUNINFO và hai file `*.gen_status.json`. Hai project đều ghi một vòng sinh, không thiếu instance, không retry ngoài hạn mức và không chờ reset trong giai đoạn sinh test. Việc chờ ở giai đoạn đặc tả nêu trên được ghi riêng.

## Mẫu và kiểm tra hợp đồng task

Selector dùng kết quả nhánh A của E1 lượt 1: `fail` nếu có instance không pass; `weak` nếu mọi instance pass nhưng có instance chưa KillComplete; `strong` nếu mọi instance đều KillComplete. Trong từng project, chia quota feature theo ba tầng, phần dư ưu tiên fail rồi weak; tầng thiếu được chuyển quota, ưu tiên feature có ít nhất hai instance rồi chọn theo seed. Sau khi chọn feature, lấy các instance của feature đó có trong mẫu E1. Vì vậy không hiểu 45 instance là lấy ngẫu nhiên độc lập trên toàn benchmark.

Phân bố thực tế từ [inputs/features.tsv](inputs/features.tsv):

| Project | Feature fail / weak / strong | Tổng feature | Instance |
|---|---|---:|---:|
| python-docx | 4 / 4 / 3 | 11 | 24 |
| algorand-sdk | 1 / 2 / 1 | 4 | 21 |
| Tổng | 5 / 6 / 4 | 15 | 45 |

Đối chiếu `inputs/A.tasks.jsonl` và `Aplus.tasks.jsonl` theo `instance_id`: **45/45 task chỉ thêm đúng một phần tử cuối vào `environment.facts`**, giữ nguyên mọi trường còn lại và thứ tự facts gốc. Fact chứa đặc tả UT; `Aplus.tasks.jsonl.meta.json` lưu nguồn và lựa chọn ca UT theo scenario. Không nhầm đây là sửa code triển khai hoặc thay yêu cầu gốc.

## Tái lập và kiểm tra tài liệu

Đầu vào đã đóng gói nằm ở `inputs/`, `intake/`; đặc tả đã sinh ở `masterba/`; task A+ ở `Aplus.tasks.jsonl`; prediction ở `predictions/`. Đọc [hướng dẫn Aplus2](../../ONBOARDING-Aplus2.md) để chuẩn bị môi trường và các commit lịch sử ở trên. Lệnh chạy lô gốc ngày 20/11, ở commit `72eb62a`, là `MEMBER=zeki bash ~/work/tools/aplus/batch_run.sh`. **Đây là lệnh lịch sử, không dùng để tái lập trên `main`:** kết quả và các file `.ok` đã commit nên script không chạy lại bước nào. Từ `4552094` script tự dừng; các bản trước đó còn sửa `RUNINFO.md` rồi push.

Muốn tái lập từ đầu thì cần Hoàng giao (`AGENTS.md`, quy tắc 4), vì sẽ tốn hạn mức Plus cho khoảng 228 lượt gọi công cụ BA và 45 lượt sinh test. Dùng một terminal riêng, HOME mới và chặn push:

```sh
# Bước 1: chạy nguyên khối. Các lệnh nối bằng && để lỗi ở đâu thì dừng ở đó.
NEWHOME="$HOME/aplus2-tai-lap" && mkdir "$NEWHOME" && export HOME="$NEWHOME" &&
git clone git@github.com:hoangdv2429/Principles-and-Techniques-of-Program-Analysis.git "$HOME/work" &&
cd "$HOME/work" && git checkout -q 72eb62a &&
git remote set-url --push origin DISABLED &&
git config user.name tai-lap && git config user.email tai-lap@localhost
```

Bước 2, vẫn trong terminal đó: làm `ONBOARDING-Aplus2.md` của commit này, gồm phần còn lại của bước 2 (bỏ lệnh clone repo nhóm) và các bước 3–6. Sau đó chạy:

```sh
cd "$HOME/work" && MEMBER=tai-lap bash tools/aplus/batch_run.sh
```

Script sẽ chạy đủ 15 feature và 45 instance, commit lên nhánh cục bộ `aplus2-tai-lap`, rồi **báo lỗi ở bước push, đúng như dự kiến**. Model không tất định nên kết quả mới không trùng kết quả ngày 20/11. Phần đánh giá mutation do máy chính thực hiện riêng. Lượt hoàn thiện tài liệu này không chạy lại bất kỳ bước nào trong lô.

Các phép đếm và kiểm tra task ở trên có script Python chỉ đọc dữ liệu, cùng bản ghi cấu hình hiện tại và cách chạy lại, trong [bằng chứng WS6](../../work/WS6-viet/aplus2-readme-evidence.md).

Người hoàn thiện: Trần Tuấn Việt, ngày 22/11/2026. AI hỗ trợ đọc log, tính lại số liệu, đo cấu hình hiện tại và soạn tài liệu; thông tin chưa xác minh được ghi rõ. Không thay đổi mã nguồn, dữ liệu thí nghiệm hoặc kết quả đánh giá.

Đính chính 22/11/2026 sau review MR #4, do AI máy chính soạn theo yêu cầu của Hoàng (Việt chưa duyệt phần này): mục "Ai chạy", nhãn của mục "So sánh", hai dòng tài khoản và số luồng, hướng dẫn tái lập. Không đổi số liệu nào của lô.
