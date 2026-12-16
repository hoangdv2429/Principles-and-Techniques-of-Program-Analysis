# Quan sát: lượt trượt python-docx do `context.table`

Người làm: Đỗ Việt Hoàng · Ngày: 02/12/2026 · AI máy chính viết script và soạn theo yêu cầu của Hoàng; chờ Hoàng duyệt.

**Loại bằng chứng:** quan sát sau khi xem kết quả, không có trong giao thức nào. Chỉ đếm, không kiểm định. Trong báo cáo ghi là *gợi ý cho bước sau*, không phải kết quả đã kiểm chứng.

## Hiện tượng

Behave dành riêng `context.table` cho data table của bước đang chạy và đặt lại (thường thành `None`) ở mỗi bước. Test do model sinh hay lưu bảng python-docx vào `context.table` ở bước Given/When, nên bước sau gọi `.style`, `.cell`, `.rows`… trên `None` (hoặc so `column.table is context.table` với một đối tượng khác). Đây là lỗi nối do không biết quy ước của framework: test trượt trên code đúng dù oracle đúng kịch bản.

Phát hiện khi gán nhãn M2 của ý kiến 1 mở rộng (`../y1-mo-rong/nhan_m2/`, Hoàng duyệt 02/12): 31/45 lượt trượt trên code đúng thuộc dạng này, 13 lượt là lỗi gọi SDK khi dựng URL ở algorand-sdk, 1 lượt so hai proxy `Paragraph` bằng `==`; không lượt nào chép lỗi.

## Số đếm trên mọi thí nghiệm (`context_table.py`)

| Thí nghiệm | Lượt python-docx | Trượt | Code gán context.table | trong đó vẫn đạt | Trượt do context.table | % số lượt trượt |
|---|---|---|---|---|---|---|
| E1 (A, B; 2 lượt) | 492 | 51 | 50 | 0 | 46 | 90% |
| A+ (pilot, Aplus2, Aplus2r2) | 54 | 15 | 16 | 1 | 14 | 93% |
| E2, E2ctrl | 40 | 0 | 0 | 0 | 0 | - |
| y-kien-1-2 | 85 | 7 | 7 | 0 | 7 | 100% |
| y1-mo-rong (E2o, E2p) | 414 | 32 | 32 | 1 | 31 | 97% |
| **Tổng** | 1085 | 105 | 105 | 2 | 98 | 93% |

Định nghĩa cột: "Code gán context.table" là code test có phép gán `context.table = …`; "Trượt do context.table" là các lượt đó trượt và bước trượt đầu tiên báo lỗi `NoneType` hoặc sai bảng. 2 lượt gán mà vẫn đạt (bước sau không đọc lại `context.table`), nên phép gán không phải lúc nào cũng gây trượt.

## Gợi ý cho bước sau

- Một luật tĩnh kiểm được bằng máy, ví dụ trong quality gate hay checklist chung: *không gán thuộc tính dành riêng của behave* (`context.table`, `context.text`, `context.feature`, `context.scenario`…). Theo bảng trên, luật này nhắm vào khoảng 93% lượt trượt python-docx.
- **Không** dùng mục "cho test chạy đạt trên code có sẵn" trong các thí nghiệm có cài lỗi (E2, y-kien-1-2, y1-mo-rong): code có sẵn chứa mutant, nên bước đó đẩy agent chép lỗi vào assert.
- Muốn biết checklist có hiệu quả thì phải chạy đợt mới có checklist và so với đợt cũ; bảng trên chỉ cho biết trần lợi ích.
- Phần algorand-sdk (giá trị mặc định qua setter, thứ tự tham số, dựng base URL) phụ thuộc cách dùng SDK, checklist chung khó bao được.

## Chạy lại

`python3 -B work/WS1-hoang/quan_sat/context_table.py` từ gốc repo, chỉ cần Python 3.

## Thử sửa tự động (ghi 02/12/2026, trước khi chấm lại)

Phân tích sau khi xem số, ngoài mọi giao thức. Hoàng duyệt chạy 02/12. Mô phỏng một quality gate có sửa tự động, không phải agent tự tránh lỗi.

- **Lượt được sửa:** 105 lượt python-docx (E1 50, y1-mo-rong 32, A+ 16, y-kien-1-2 7) có code gán `context.table = …`, kể cả 2 lượt đã đạt.
- **Phép sửa:** thay mọi `context.table` (đúng từ) bằng `context.r2t_table` trong mọi file của lượt; không sửa gì khác. Nếu test còn đọc data table thật của behave qua `context.table`, phép sửa làm hỏng chỗ đó; lượt đó được tính như kết quả thật.
- **Chấm lại:** `req2test evaluate --metrics all`, như mọi thí nghiệm, trên máy chính, run-id `CT-bNN` (lô không trùng instance). Prediction lấy từ `predictions.norm.jsonl` của lượt gốc.
- **Số sẽ báo (`sua_context_table.py tinh`), chỉ mô tả, không kiểm định:**
  1. RQ1: Pass trước/sau trên 105 lượt, theo nhóm; Pass của cả nhóm thí nghiệm nếu thay 105 lượt này bằng bản sửa.
  2. RQ1: các lượt vẫn trượt sau sửa, bước trượt đầu tiên.
  3. RQ3: KillComplete trước/sau; trong các lượt chuyển từ trượt sang đạt, bao nhiêu lượt KillComplete. Với y1-mo-rong, thêm M1 (bắt lỗi cài) trước/sau theo nhánh.
- **Cách đọc:** con số là trần lợi ích của một luật tĩnh kèm sửa tự động trên dữ liệu đã có; không suy ra agent sẽ đạt như vậy nếu được dặn trong prompt.

### Kết quả (chấm xong 19:00 02/12; chi tiết `sua_context_table.md`)

- 105 lượt sửa: Pass 2 → 100, KillComplete 1 → 64; 98 lượt chuyển trượt → đạt, 63 trong đó diệt hết mutant; 0 lượt đạt → trượt. 5 lượt vẫn trượt (4 ở `doc-add-table:7`, so bảng bằng `==`; 1 sai kỳ vọng ô gộp).
- Pass python-docx cả nhóm: E1 89,6% → 99,2%; A+ 72,2% → 98,1%; y-kien-1-2 91,8% → 100%; y1-mo-rong 92,3% → 99,5%.
- KillComplete python-docx cả nhóm: E1 52,2% → 57,9%; A+ 42,6% → 59,3%; y-kien-1-2 54,1% → 61,2%; y1-mo-rong 56,8% → 61,6%.
- y1-mo-rong, M1 của 32 lượt sửa: E2o 0 → 14 (16 lượt), E2p 1 → 16 (16 lượt).
- Đọc: trần lợi ích của một luật tĩnh kèm sửa tự động; Pass gần như hết trượt do khâu nối, nhưng chỉ 63/98 lượt được cứu diệt hết mutant, nên Pass tăng mạnh hơn KillComplete (RQ3).

Chạy lại: `python3 -B work/WS1-hoang/quan_sat/sua_context_table.py tinh` (đọc `runs/`, chép từ `~/.req2test/runs/CT-*` sau khi chấm).

## Cổng 2 cho algorand-sdk: kiểm tĩnh chỉ phát hiện (ghi 02/12/2026, trước khi chạy)

Phân tích sau khi xem số, ngoài giao thức; Hoàng duyệt chạy 02/12. Code Java khó sửa tự động an toàn (muốn sửa phải biết khi nào bỏ setter), nên cổng chỉ **báo**, không sửa; đo như một bộ phân loại trên mọi lượt algorand-sdk đã chấm (E1, E1r2, A+ ba lượt, E2, E2ctrl, y-kien-1-2, y1-mo-rong).

- **R1 `lap_path`:** URL gốc của client chứa `/v2` (`new AlgodClient("…/v2", …)`, `new IndexerClient(…)`), hoặc code gọi `getRequestUrl(` ở vị trí trước `.execute(` trong cùng file.
- **R2 `mac_dinh_setter`:** bảng Examples của scenario có cột mang giá trị `false` hoặc `0` ở một dòng mà cột `path` của dòng đó không chứa tham số tương ứng (`<cột>=`); và code gọi setter cùng tên (camelCase của cột) mà không có câu `if` nào nhắc tới biến truyền vào setter đó.
- Không viết luật cho lỗi thứ tự tham số (4 lượt) và lỗi khác (4 lượt); các lượt đó tính là không được phát hiện.
- **Số sẽ báo (`cong2_algorand.py`), chỉ mô tả:** trong các lượt trượt, số lượt bị báo (theo luật và tổng); trong các lượt đạt, số lượt bị báo nhầm; tách theo nhóm thí nghiệm. Nhóm lỗi thật của lượt trượt lấy từ thông báo lỗi đầu tiên (giá trị mặc định thừa, path lặp, URL khác, khác).

## Cổng 4: chấm mutation chọn lọc và báo mutant sống theo vùng code (ghi 02/12/2026 23:57, trước khi tính)

Không chấm lại; dùng bản ghi mutation đã có của mọi lượt **đạt trên code đúng** (E1, E1r2, A+ ba lượt, y-kien-1-2, y1-mo-rong; cả hai project; E2/E2ctrl bỏ vì là thí nghiệm có cài lỗi cũ). Mutant sống = bản ghi `outcome = passed`.

- **Cổng mô phỏng:** với mỗi lượt đạt, chỉ chạy k mutant rút ngẫu nhiên trong các mutant đã chạy của instance đó (k = 3, 5, 10, 20; nếu instance có ít hơn k thì chạy hết); cổng **cảnh báo** nếu có mutant sống trong mẫu.
- **Số sẽ báo (`cong4.py`), chỉ mô tả, 200 lần rút, seed 20261203:**
  1. Độ nhạy: trong các lượt đạt mà không KillComplete, tỷ lệ bị cảnh báo (trung bình 200 lần rút). Lượt KillComplete không bao giờ bị cảnh báo (không báo nhầm, theo định nghĩa).
  2. Chi phí: số mutant chạy so với chạy hết (tỷ lệ %).
  3. Báo cáo vùng code: mutant sống gom theo file và theo loại phép biến đổi, theo project (top 10), từ chạy hết.
- Danh mục mutant (file, dòng, loại) lấy từ manifest của benchmark trên máy chính, chép phần dùng tới vào `runs/mutant_catalog.json`.

### Kết quả cổng 4 (`cong4.md`)

- 1429 lượt đạt, 650 lượt không KillComplete. Chạy k mutant ngẫu nhiên mỗi instance: k = 10 bắt 50% lượt không KillComplete với 8% chi phí; k = 20 bắt 66% với 16% chi phí. Không báo nhầm (theo định nghĩa).
- Sửa 15/12/2026 (Duy phát hiện khi chạy `make_tables.sh`, #100): `cong4.py` duyệt `mutation/w*.jsonl` không sắp xếp, nên thứ tự mutant, và vì thế mẫu `rng.sample`, phụ thuộc máy. Trên máy Duy 6 dòng theo nhóm lệch 1–2 điểm %, dòng Tổng không đổi. Đã bọc `sorted(...)`. Chạy lại trên máy chính: `cong4.md` ra y hệt bản đã commit, không đổi số. Claude Code (máy chính) sửa và chạy lại; Hoàng duyệt.
- Mutant sống tập trung ở hạ tầng: python-docx `opc/` (đọc gói .docx) chiếm phần lớn; loại `ReturnValue` nhiều nhất ở cả hai project. Quan sát sau khi xem số: một phần "không KillComplete" có thể do mutant ở code mà kịch bản không nhắm tới, nên KillComplete có thể quá chặt nếu dùng làm cổng.

## Cổng 1 (đặc tả), một dạng: bỏ ca UT `khong_kiem_duoc` (02/12/2026, `cong1.md`)

Quan sát sau khi xem số (`../thay-thuyanh/ut_vs_aplus.md`). Ở 7/45 instance A+ có ca `khong_kiem_duoc`, mọi ca được đưa đều là `khong_kiem_duoc`, nên lọc xong task trùng task A; kết quả sau cổng lấy từ A đã có, không sinh lại (không tốn hạn mức). Trên 7 instance: Pass 57,1% → 85,7%, KC 42,9% → 71,4% (bằng A). Trên 45 instance: Pass A+ 78,9% → 83,3% (A 81,1%), KC 46,7% → 51,1% (A 46,7%). Ước lượng lạc quan vì nhóm được chọn sau khi thấy A+ kém ở đó; 2 nhãn của nhóm (hdr-header-footer) Thuỳ Anh đã duyệt 02/12, không đổi nhãn.

## RQ2 sau cổng 2 (`y1mr_sau_cong2.py`, độ nhạy sau khi xem số)

Thay 32 lượt python-docx y1-mo-rong đã sửa `context.table` bằng kết quả chấm lại, tính lại đúng phép của `tinh.py`: M1 E2o 245 → 259/320, E2p 280 → 295/320; hiệu +10,9 → +11,2 điểm %, KTC 95% [+6,3; +16,4], p = 0,0001. Kết luận RQ2 không đổi khi có cổng 2. Kết quả chính vẫn là `../y1-mo-rong/ket_qua.txt`.
