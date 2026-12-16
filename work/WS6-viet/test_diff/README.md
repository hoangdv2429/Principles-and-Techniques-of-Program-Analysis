# BG-09 · So khác biệt test trước và sau sửa

Trần Tuấn Việt (WS6), 16/12/2026. Kế hoạch và quy tắc gán nhãn **viết trước khi gán nhãn**, theo [quyết định #54](https://github.com/hoangdv2429/Principles-and-Techniques-of-Program-Analysis/issues/54#issuecomment-7741342509). AI ChatGPT hỗ trợ script, diff và đề xuất nhãn; Việt tự duyệt từng ca, ghi `duyet_boi`. Hạn tối 17/12.

## Phạm vi và đầu vào

Mô tả hậu nghiệm, không kiểm định, không suy nguyên nhân cải thiện của từng cổng. Chỉ dùng 38 cặp BG-09 đã khóa (loại đúng hai ID đã duyệt); chọn **tất cả** candidate gates có bản đầu khác bản cuối, dự kiến 21/38, đối chiếu đường sửa đã xác nhận bởi `xac_nhan/repair_paths.py` (dự kiến G2-only 6, G4-only 15, cả hai 0). Không thay giao thức, không chọn theo KC, không chạy runner/mutation/model.

Đầu vào: lịch và hai bản prediction trong `xac_nhan/bg09/predictions/`, candidate đầu `candidates/<lô>-initial.jsonl` (riêng python-docx-b01: `initial/python-docx-b01/gates/resolved.predictions.jsonl`), cuối `candidates/<lô>-final-gates.jsonl`. So toàn bộ map path → nội dung trong trường files, kể cả thêm/xóa file; không so metadata hay thứ tự file. Script xuất unified diff từng ID, kèm hash hai map chuẩn hóa để tái lập. Đường sửa và delta KC ngoài mẫu lấy từ script `repair_paths.py` đọc receipt đã khóa; kiểm tập ID sửa và số 21 khớp. Delta là gates cuối trừ control, **không phải** trước/sau sửa của cùng candidate.

## Codebook (đơn vị: một candidate; nhiều nhãn khi phù hợp)

| Mã | Loại | Quy tắc |
|---|---|---|
| API | Nối framework/gọi API | Sửa import, binding, receiver, đường gọi, chữ ký API, cách lấy giá trị hoặc thực thi thao tác; nếu điều kiện kiểm giữ nguyên về nghĩa. Nếu là nhãn duy nhất thì ghi “chỉ API”. Không tự xếp sửa logic assertion vào API. |
| FIXTURE | Fixture/dữ liệu chuẩn bị | Đổi cách tạo đối tượng, trạng thái ban đầu, mock, dữ liệu test hoặc thiết lập tiền điều kiện. Phân biệt giá trị đầu vào với giá trị mong đợi của assertion. |
| ADD_ASSERT | Thêm assertion | Bổ sung điều kiện kiểm thực sự mới (không chỉ đổi cú pháp hoặc chuyển vị trí); ghi điều kiện mới. |
| RISK_ASSERT | Đổi kỳ vọng / bỏ hoặc nới assertion | Đổi giá trị mong đợi, đối tượng/thuộc tính kiểm theo cách làm đổi nghĩa, bỏ điều kiện kiểm, giảm độ chặt, thay bằng kiểm yếu/tự so, bỏ qua bước hoặc nuốt lỗi có thể bỏ qua assertion. Ghi rõ assertion trước/sau, kể cả khi sửa là đúng. |
| OTHER | Khác | Thay đổi không thuộc các loại trên; ghi rõ ví dụ (tổ chức lại, chú thích, logic khác). |

Gán theo nội dung diff và ngữ nghĩa test, không theo số mutant diệt được. Mỗi nhãn cần căn cứ ở một hunk cụ thể. Có thể vừa ADD_ASSERT vừa RISK_ASSERT (thêm và bỏ điều kiện khác nhau), hoặc API/FIXTURE cùng các loại assertion. Không gọi “chỉ API” nếu có nhãn khác. Nếu không phân biệt được ngữ nghĩa, ghi rõ không chắc và yêu cầu Việt đối chiếu thủ công; không suy diễn là oracle yếu đi chỉ từ cú pháp.

Đối với mọi ca RISK_ASSERT, đối chiếu kịch bản/Examples đúng instance, ghi nguồn cụ thể (file, dòng hoặc đoạn/Examples), kỳ vọng trước/sau và đánh giá `phu_hop`, `lech`, hoặc `chua_du_bang_chung`. Không suy rằng test mạnh hơn chỉ vì KC tăng; nếu không có kịch bản gốc trong repo thì ghi chưa đủ, cần Việt mở nguồn đã được phép. Các ca ngoài loại này ghi `khong_ap_dung`.

## Quy trình và bảng đếm

1. Commit README/codebook trước. Sinh diff toàn bộ 38, chọn 21 khác biệt, kiểm đúng tập đường sửa. Không sửa file dữ liệu gốc.
2. AI đề xuất nhãn, căn cứ và đánh giá RISK_ASSERT từng ID; lưu riêng đề xuất, chưa có `duyet_boi`. Việt tự đọc diff và kịch bản, điền nhãn cuối, đánh giá cuối và `duyet_boi` cho từng ca. Không dùng AI thay duyệt; không điền sẵn tên người duyệt.
3. Script đếm theo nhãn, đường G2-only/G4-only và delta (cải thiện/giữ nguyên; nếu có giảm ghi rõ), mẫu số từng nhóm; tổng nhãn có thể lớn hơn 21. Báo riêng "chỉ API", số RISK_ASSERT theo đánh giá kịch bản. Chỉ xuất bảng chính khi 21/21 ca có người duyệt và trường cuối hợp lệ. Không đổi nhãn dựa trên kết quả.
4. Việt bổ sung 2–3 câu vào 6.2 cạnh đoạn đường sửa sau duyệt. Đây là *mô tả hậu nghiệm so diff*, chưa phải triển khai/đánh giá cổng 3 hay bằng chứng nhân quả.

## Trạng thái lúc lập kế hoạch

Kế hoạch đã viết trước khi gán nhãn; tại thời điểm đó chưa sinh diff, chưa có nhãn hay số đếm. Không chạy LLM thực nghiệm, runner, benchmark hoặc mutation. Chỉ sửa trong WS6 và PR riêng, không merge.

## Bản chuẩn bị duyệt ngày 16/12 (lịch sử)

Codebook ở commit `3064ffe` trước commit đề xuất nhãn `42daa51`. Qua GitHub API, AI đọc 16 file prediction (8 lô, hai lượt), đối chiếu map file của từng ID, đúng **21/38** có thay đổi. So với receipt G2/G4 lần đầu: đúng tập ID G2-only 6, G4-only 15; đối chiếu delta KC ngoài mẫu theo `work/WS4-hao/pilot/goi/cap.tsv`: 9 cải thiện, 12 giữ nguyên trong 21 ca. Đây là đối chiếu từ tệp có sẵn, không chạy lại chấm. Đường sửa được script tái kiểm ở máy Việt bằng `repair_paths.py` (script phân tích chỉ đọc dữ liệu, đã gộp #101).

- `review.md`: 21 diff xem trước (sinh bằng đối chiếu trực tiếp dữ liệu qua API, không phải output của script Python), kịch bản/Examples trong `xac_nhan/heldout.jsonl` và căn cứ đề xuất từng ca; người duyệt đọc từng mục.
- `labels.tsv`: cột `proposed_*` là đề xuất AI, cột `final_*` và `duyet_boi` để **trống** trước khi Việt duyệt. Có 7 ca đề xuất RISK_ASSERT cần soi kỹ (không đồng nhất với 7 ca làm yếu oracle). Dự thảo: 3 phù hợp, 3 chưa đủ bằng chứng, 1 lệch yêu cầu; chưa dùng cho báo cáo.
- `analyze_diff.py`: Python 3, thư viện chuẩn, đọc prediction, kiểm cohort và tập đường sửa, xuất diff với hash map và kịch bản; đếm chỉ khi đủ 21 ca đã duyệt. Script mới chưa được chạy end-to-end; Việt chạy trên checkout đủ dữ liệu. Không gọi LLM, runner hay mutation.

Cách chạy từ gốc repo:

```sh
python3 -B work/WS6-viet/test_diff/analyze_diff.py > work/WS6-viet/test_diff/diffs.md
```

Đọc `diffs.md` hoặc bản xem trước `review.md`. Đối với **từng ID**, điền `final_labels` (mã cách nhau bằng dấu chấm phẩy, không thêm khoảng trắng), `final_risk_assessment` (`khong_ap_dung` nếu không có RISK_ASSERT), và `final_risk_basis` nếu có RISK_ASSERT (kịch bản và căn cứ). Ghi `duyet_boi` chỉ sau khi chính Việt thực sự duyệt. Nếu đồng ý với đề xuất, sao chép đúng giá trị tương ứng; nếu không, sửa bằng nhận định của Việt. Cập nhật commit nhãn trước khi chạy đếm.

```sh
python3 -B work/WS6-viet/test_diff/analyze_diff.py --count
```

Chỉ sau khi rc=0 và đủ 21/21 nhãn đã duyệt thì lưu bảng chính, ghi số vào README và mục 6.2. Script xuất bảng theo từng đường sửa, KC delta và giao của hai, số ca "chỉ API", nhóm RISK_ASSERT theo nhận định kịch bản. Nhiều nhãn một ca nên số nhãn không cộng thành cỡ mẫu. Không viết câu kết luận 6.2 dựa trên đề xuất chưa duyệt.

**Trạng thái hiện tại (16/12):** Việt đã duyệt 21/21 nhãn trong cuộc trao đổi với AI (duyệt riêng 7 ca RISK_ASSERT sau khi xem phân tích trước/sau và yêu cầu, xác nhận ca 18 thu hẹp phạm vi kiểm tra; sau đó đồng ý từng nhãn được trình bày cho 14 ca còn lại). AI ghi đúng xác nhận của Việt vào các cột cuối và `duyet_boi`, giữ nguyên các cột đề xuất. Việt đã chạy script đếm trên máy local và commit output `summary.json` tại `6c33eed8`; Kết quả đã được đưa vào nháp 6.2 và arXiv.

## Bảng đối chiếu nhãn đã duyệt — đã tái lập

Các số dưới đây khớp output `analyze_diff.py --count` do Việt chạy và lưu tại `summary.json` (commit `6c33eed8`). Delta KC là gates cuối trừ control.

| Loại | G2-only (6) | G4-only (15) | Tổng (21) | KC cải thiện (9) | KC giữ nguyên (12) |
|---|---:|---:|---:|---:|---:|
| API | 2 | 9 | 11 | 6 | 5 |
| FIXTURE | 1 | 12 | 13 | 5 | 8 |
| ADD_ASSERT | 3 | 9 | 12 | 3 | 9 |
| RISK_ASSERT | 5 | 2 | 7 | 5 | 2 |
| OTHER | 0 | 0 | 0 | 0 | 0 |
| Chỉ API | 1 | 1 | 2 | 1 | 1 |

Trong 7 RISK_ASSERT: 3 phù hợp, 3 chưa đủ bằng chứng, 1 lệch yêu cầu (ca 18, `algorand-sdk/features/unit/v2indexerclient_paths.feature:171`, G2-only, delta KC ngoài mẫu +1). Ca này bỏ thực thi query và việc kiểm đường dẫn request được ghi nhận, chỉ kiểm URL được dựng. Nhận định là phạm vi kiểm tra hẹp hơn so với kịch bản, không phải bằng chứng độc lập rằng mutant cụ thể lọt hay cổng 2 gây ra thay đổi. Nhãn phù hợp ở ca 03 có điều kiện về ID fixture, chưa xác minh độc lập fixture. Các nhãn không đồng nhất với số ca chắc chắn làm yếu oracle; nhiều nhãn một ca.

### Chốt phép đếm trên máy Việt

```sh
python3 -B work/WS6-viet/test_diff/analyze_diff.py --count > work/WS6-viet/test_diff/summary.json
```

Chỉ commit `summary.json` khi lệnh thành công và số khớp; nếu khác thì đọc lỗi và giữ nguyên số thực tế. Sau đó mới bổ sung đoạn 6.2 và tự đọc trước Ready for review.

### Nội dung đưa vào mục 6.2

Phân tích mô tả hậu nghiệm trên 21 candidate thay đổi giữa bản đầu và bản cuối (nhãn do AI đề xuất, Việt duyệt qua trao đổi) ghi nhận 11 ca sửa API, 13 ca sửa fixture, 12 ca thêm assertion và 7 ca thay đổi kỳ vọng hoặc cách kiểm có nguy cơ ảnh hưởng ngữ nghĩa; các nhãn có thể chồng lấn, chỉ 2 ca mang duy nhất nhãn API. Trong 7 ca cần xem xét, 3 được đánh giá phù hợp (một ca còn điều kiện về ID fixture), 3 chưa đủ bằng chứng và 1 lệch yêu cầu: bỏ kiểm request thực thi để chỉ kiểm URL được dựng. Ca lệch vẫn có KC_ngoài cuối cao hơn control; quan sát này minh họa giới hạn của KC trong việc bảo đảm ngữ nghĩa yêu cầu, không chứng minh tác động riêng của cổng 2 hay hiệu lực của cổng 3.

## Chốt bàn giao 16/12

ChatGPT hỗ trợ đồng bộ với `main` sau #107 và #102, giữ nguyên nhãn đã duyệt, summary và kết quả BG-09. Bổ sung lý do giới hạn G2/G4 từ quyết định #54 ngày 15/12 và đối chiếu hai lần sinh của Hoàng (mô tả hậu nghiệm). Chạy từ gốc repo: `python3 -B work/WS6-viet/test_diff/check_followup.py` để đối chiếu danh sách ca sửa, nhãn cuối, các số tổng và delta KC trong summary với bảng dữ liệu #102; kiểm B2/B2max và token từ tệp kết quả đã commit. Đây là kiểm nhất quán dữ liệu đã xuất, không thay phép chạy `analyze_diff.py --count` hoặc `tinh.py --check` đầy đủ, không chạy runner/mutation/model. Chờ Duy/Hoàng rà PR và Việt tự đọc phần diễn giải cuối trước nộp. Chưa bổ sung nhận định CLI ngoại tuyến theo P1 vì chưa có phản hồi.

Kiểm ChatGPT ngày 16/12: chạy `check_followup.py` trên bản sao tạm của đúng ba tệp nguồn lấy qua GitHub API (`labels.tsv`, `summary.json`, `ket_qua.json` của #102) với Python 3, rc=0; khớp 21 nhãn, các nhóm delta 9/12/0, B2/B2max 15/38, gates 24/38, token 11.431.513/9.026.788. Không phải lần chạy đầy đủ trên checkout của Việt hay biên bản rà độc lập của Duy.
