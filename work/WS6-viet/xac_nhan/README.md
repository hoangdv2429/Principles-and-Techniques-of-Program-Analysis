# BG-08 · Bộ giao thức xác nhận cổng 2 và cổng 4

- Người phụ trách: Trần Tuấn Việt (git: viettt), WS6.
- Ngày soạn/kiểm tra: 07/12/2026. Nhánh: ws6-viet; nền main 3a499d4.
- Trạng thái: **dự thảo đã chuẩn bị để Hoàng review; chưa duyệt, chưa merge, chưa BG-09**.
- AI hỗ trợ đọc tài liệu/dữ liệu có sẵn, viết giao thức, script và kiểm tra ngoại tuyến. Việt cần tự review nội dung và chịu trách nhiệm sản phẩm. Không gọi model thí nghiệm, sinh test, chấm benchmark hoặc dựng môi trường trong lượt BG-08 này.

Đọc [giao thức](giao_thuc.md), rồi [pipeline và tái lập](HUONG_DAN.md). Mốc đăng ký trước là commit được merge main và Hoàng duyệt trước phiên model đầu tiên; không phải ngày ghi trong README.

## Đầu vào và sản phẩm

| File | Nội dung |
|---|---|
| audit_data.py | Đọc eval/artefact lịch sử, kiểm JSON/ID, loại trùng và chọn mẫu bằng hash |
| data_audit.json | 348 eval ID hai project; 203 ID lịch sử; còn 145; chọn 40 không trùng |
| source_inventory.json | Hash từng tệp dữ liệu đã kiểm; đánh dấu reference toàn tập không phải mẫu thực nghiệm |
| used.ids, remaining.ids, heldout.ids, heldout.jsonl | Tập loại, ứng viên, mẫu cố định và dữ liệu eval của mẫu |
| history.py, history_counts.json | Đếm lại 92 file instances; outcome, Pass, KC, unscored pass từng run |
| export_pools.py, pool_sources.json, effective_pools.jsonl | Xuất effective G_i từ kit có sẵn và hash nguồn, không thực thi test |
| pipeline.py, schedule.json, mutant_sample.json | Lịch lô hai nhánh, rút mutant cố định và phân tích cặp theo cụm feature |
| gates.py | Luật tĩnh đã đóng băng, chỉ báo cảnh báo |
| secondary.py | Độ nhạy, FPR theo benchmark và FDR theo hợp đồng; thiếu nhãn giữ unknown |
| preflight.py, approval.example.json | Kiểm commit đã vào main, hash và bản ghi duyệt; template vẫn pending |

Nguồn gốc dữ liệu nằm trong data_audit.json/source_inventory.json. Cần eval.jsonl và kit 1.1 cục bộ đúng hash để tái lập; không tải lại hoặc dựng môi trường mới. Lệnh ở mục A của HUONG_DAN.md đều chỉ xử lý file; chỉ export_pools dùng zstd giải nén metadata. Không chạy các script phân tích cũ có side effect ghi sang thư mục người khác.

## Kết quả kiểm ngoại tuyến

Đã kiểm: 40 ID duy nhất (20/project), giao lịch sử rỗng; pool đầy đủ cho mẫu; số mutant mỗi ID là min(10, kích thước pool); lịch đủ hai nhánh cho từng ID. Đã thử bằng dữ liệu tổng hợp trong bộ nhớ: luật gán context.table báo nhưng đọc context.table không báo; R1 nhận URL /v2; hai nhánh KC giống nhau cho hiệu/CI bằng 0 và p=1; thiếu một dòng cặp bị từ chối; approval pending bị từ chối. Dữ liệu tổng hợp không được lưu thành kết quả BG-09. Kiểm whitespace bằng git diff --check; không có analysis.json hoặc ket_qua.md mang kết quả mới.

Phạm vi xác minh là tính nhất quán artefact và logic ngoại tuyến. Chưa xác minh thực thi sandbox, sửa test hoặc slice mutation trên máy chính; chưa có số đo chi phí/BG-09. Danh sách mutant và hợp đồng bàn giao slice đã sẵn sàng; Duy cần phối hợp máy chính kiểm khả năng thực thi trước phiên model đầu. CLI evaluate hiện không có cờ k=10; hướng dẫn ghi rõ không thay bằng full mutation rồi báo chi phí giả.

## Những điểm Hoàng cần duyệt trong PR

- Mức held-out theo instance: không còn feature hoàn toàn mới; source/feature có thể đã xuất hiện trong gói cũ.
- Mẫu 40 ID chia 20/20, hai nhánh A+ cùng UT, cổng 2 + cổng 4 kèm tối đa hai phiên sửa; một chỉ số KC và một kiểm định cụm feature.
- Ngân sách tối đa 160 phiên sinh/sửa và trần BA, giới hạn thời gian, không reset; cutoff nêu trong giao thức.
- Hai định nghĩa báo động giả; không coi FPR benchmark bằng 0 theo định nghĩa là bằng chứng đúng nghiệp vụ.
- Vai trò máy chính/Duy cho sandbox và mutation; nguồn/hash kit và sample đã đóng băng phải khớp máy chính.

Chỉ Hoàng duyệt giao thức/hạn mức; Duy kiểm chứng độc lập ở BG-09. Gói này không tự ký duyệt, không sửa bảng trạng thái BAN_GIAO.md, không thực hiện phần việc của thành viên khác.
