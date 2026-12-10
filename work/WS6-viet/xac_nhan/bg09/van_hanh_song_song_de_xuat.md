# BG-09 · Đề xuất gối đầu sinh và chấm giữa các lô

Người soạn: Trần Tuấn Việt · 10/12/2026 · AI hỗ trợ đối chiếu và viết runner.
**Trạng thái: đề xuất, chưa coi là giao thức sửa đổi đã được Hoàng duyệt.**
Mốc gốc giữ nguyên: protocol merge `2e0602f2355704bf9ff83ddfbaa8d83fdef13a61`.

## Căn cứ và phần cần xác nhận

Việt truyền đạt trong phiên làm việc ngày 10/12: Hoàng phản hồi trong nhóm lúc
11:04: “E xong lô nào bắn a lô đấy” và “A chạy song song”. Đây là thông tin do
người vận hành cung cấp, chưa có permalink hoặc xác nhận tương ứng trên GitHub.
Chỉ dẫn này hỗ trợ tách máy Việt sinh và máy chính chấm; chưa tự nó ghi rõ việc
bỏ ràng buộc đã đóng băng ở mục 3: “Sửa thuộc nhánh gates hoàn thành trước lô kế tiếp”.

Vì vậy, trước khi sinh lô mới trong lúc lô cũ chưa xong gates, nhờ Hoàng xác nhận
phạm vi dưới đây trên PR. Không dùng lời đồng ý của Duy thay phê duyệt của Hoàng.
Gói `operations_order.patch` là patch dự kiến, **chưa áp** vào `giao_thuc.md`.
Giữ file gốc và approval hash cũ để tái kiểm được phần đã chạy.

## Thứ tự đề xuất

1. Giữ nguyên danh sách lô/ID và thứ tự hai nhánh trong từng lô của schedule.json.
   Hoàn tất nhánh đầu, kể cả G2/G4 và các phiên sửa có giới hạn nếu là gates,
   trước khi sinh nhánh thứ hai của cùng lô. Một worker sinh/sửa trên máy Việt.
2. Nếu nhánh đang chờ receipt máy chính, được sinh nhánh đầu của lô kế tiếp đã
   đủ UT/task/preflight, theo thứ tự schedule, thay vì khoá toàn bộ máy Việt.
   Không chạy hai phiên model đồng thời. Không ngắt phiên đang chạy khi receipt đến.
3. Ở mỗi checkpoint rảnh, xử lý công việc hợp lệ có chỉ số lô nhỏ nhất. Receipt
   chỉ mở bước G2/G4 của đúng candidate/ID/hash tương ứng; không trả feedback vào
   prompt sinh đầu hay UT của lô khác. Task sinh đầu đã dựng là bất biến theo hash.
4. Đủ đầu ra lô nào thì khoá hash, commit/push ws6-viet và gửi request lô đó qua Duy.
   Máy chính vẫn chấm theo README PR #33, sau kiểm/merge theo quy trình nhóm.
   Không tự bỏ điều kiện merge hoặc tự chấm trên máy Việt.
5. Cổng 4 chỉ nhận candidate đã qua sandbox, đúng S_i đã khoá. Giữ tối đa một sửa
   G2 và một sửa G4, kiểm lại G2 sau sửa; không thêm model session để cứu kết quả.

Không đổi 40 ID, UT dùng chung mỗi feature, model/effort/Plus/máy, ngân sách,
cutoff, luật cổng, G_i/S_i, KC ngoài mẫu, kiểm định, bootstrap hay cách xử lý missing.
Thay đổi duy nhất về lịch nghiên cứu là cho phép gối đầu **giữa** các lô.

## Sandbox và unattended execution

Theo yêu cầu mới của Việt, không dùng flag bỏ sandbox/approval. Runner sinh cũ
có flag `--dangerously-bypass-approvals-and-sandbox` bên trong bwrap; các phiên
đã chạy giữ nguyên log, không chạy lại. Phần chuẩn bị BA vẫn dùng sandbox read-only
như cũ. Wrapper sinh mới phải giữ bwrap hiện có, dùng workspace-write với policy
không cho escalation và chỉ bổ sung thư mục state/workspaces trong bind của bwrap.
Không đổi runtime pack/harness, không nới mạng hoặc quyền host. Đây là thay đổi
cấu hình thực thi cần ghi rõ khi Hoàng duyệt; không khẳng định đã tương đương
trước khi kiểm ngoại tuyến và nhận quyết định. Không sinh thêm prediction trong
lúc chưa chốt hai điểm lịch và sandbox này.

Runner chuẩn bị BA/task được phép chạy ngay theo bước 1–2 của giao thức cũ:
skip feature/stage đã done, giữ checkpoint, trần 20 call/feature, medium, một worker,
không nhận feedback cổng. Khi chờ duyệt vẫn có thể hoàn tất phần chuẩn bị này.

## Cửa kích hoạt

Nhờ Hoàng comment `APPROVE_BG09_ASYNC <SHA256 của file đề xuất này>` nếu chấp nhận
đúng phạm vi trên; hoặc ghi nội dung cần sửa. Duy merge phần mô tả bằng merge commit.
Approval bổ sung phải nối comment gốc của Hoàng, hash file, commit đã vào main và
cấu hình sandbox đã kiểm. Runner fail closed khi thiếu bằng chứng; không tự ký duyệt,
không suy từ trạng thái PR hoặc từ hai câu trong nhóm thành approval hoàn chỉnh.
