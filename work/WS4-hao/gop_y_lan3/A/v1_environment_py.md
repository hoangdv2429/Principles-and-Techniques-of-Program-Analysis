# V1.0 trên dự án Behave có `environment.py`

Người làm: Hào nhờ Claude Code tìm nguyên nhân, viết script và soạn · Ngày: 23/12/2026 · Theo góp ý lần 3 của thầy, mục 5. Không sửa mã trong `Code/`. Trạng thái: chờ Việt (chủ `Code/`) đọc lại.

## 1. Hiện tượng

Thầy thử với python-docx 1.2.0: giữ nguyên thì cổng 2 trả `unknown`, cổng 4 bị chặn; bỏ `environment.py` thì chạy được. Nhóm tái hiện được cả hai chiều (ca 2, 3 và 4 ở mục 3), và thấy thêm hai chỗ chặn khác khi chạy đủ bộ feature của python-docx (ca 5, 6).

## 2. Nguyên nhân trong mã

Công cụ chặn có chủ ý và đã ghi trong tài liệu (`USAGE.md:37`, `Code/README.md:41`), có test riêng cho hành vi này (`Code/test_behave_adapter.py:186`, `test_hooks_are_unknown`).

| Bước | Mã | Việc xảy ra |
|---|---|---|
| Chặn | `Code/behave_adapter.py:314-315` | Cây test có tệp tên `environment.py` ở bất kỳ cấp nào thì ném `ValueError("environment hooks are not supported")`, trước khi gọi Behave |
| Đổi thành unknown | `Code/behave_adapter.py:372-374` | `record_case` bắt mọi ngoại lệ, trả mã 2 và ghi lý do vào `logs/baseline/verdict.json` |
| Cổng 2 | `Code/run_review.py:99-102` | Mã khác 0 và 10 thành baseline `unknown`; baseline không `pass` thì không chạy mutant nào |
| Cổng 4 | `Code/gates.py:101` | `g2 != 'pass'` thì cổng 4 là `blocked_by_baseline` |

Vì vậy đây là "chưa kiểm được", không phải "test sai". Mã thoát vẫn là 0, và `review.md` chỉ ghi `unknown`; lý do cụ thể nằm ở `logs/baseline/verdict.json`.

Gỡ hai dòng chặn thôi thì chưa đủ. Behave không gọi hook khi dry-run (`behave/runner.py:730`, bản 1.3.3) nên lượt dò bước và lượt chạy thật không cùng điều kiện; hook lại thường ghi tệp. `environment.py` của python-docx tạo thư mục `features/_scratch`, nên phép so hash trước và sau (`Code/behave_adapter.py:345-349`) trả `unknown` (ca 8).

## 3. Kết quả tái hiện

Lệnh: `python3 -I -B work/WS4-hao/gop_y_lan3/A/tai_hien_environment_py.py <thư mục tạm chưa có>`. Mỗi ca là một lượt `python -B Code/run_review.py --trusted --project … --tests … --manifest … --out …` theo `USAGE.md`. Môi trường: Linux x86-64, Python 3.13.18, Behave 1.3.3, python-docx 1.2.0 từ PyPI (script kiểm SHA-256). Không dùng môi trường chấm Req2Test. Đầu ra ngày 23/12/2026:

| Ca | Cổng 2 (baseline) | Cổng 4 | Mutant | Lý do trong `logs/baseline/verdict.json` | Mã thoát |
|---|---|---|---|---|---|
| 1. Mẫu `boundary`, nguyên bản | pass | no_warning | discount-small=killed, threshold-strict=killed | all discovered steps passed | 0 |
| 2. Mẫu `boundary` + `environment.py` rỗng | unknown | blocked_by_baseline | - | ValueError: environment hooks are not supported | 0 |
| 3. python-docx, đủ `features/`, giữ `environment.py` | unknown | blocked_by_baseline | - | ValueError: environment hooks are not supported | 0 |
| 4. python-docx, chỉ `tbl-add-row-or-col.feature`, bỏ `environment.py` | pass | inconclusive | bo-gan-width=unknown, tr-None=unknown | all discovered steps passed | 0 |
| 5. python-docx, đủ `features/`, bỏ `environment.py` | unknown | blocked_by_baseline | - | ValueError: incomplete discovery | 0 |
| 6. Như 5, bỏ thêm 9 feature bị Behave ghi `failed` khi dry-run | unknown | blocked_by_baseline | - | execution changed source/test copy | 0 |
| 7. Như 2, bản sao công cụ đã gỡ phép chặn | pass | no_warning | discount-small=killed, threshold-strict=killed | all discovered steps passed | 0 |
| 8. Như 4 nhưng giữ `environment.py`, bản sao đã gỡ phép chặn | unknown | blocked_by_baseline | - | execution changed source/test copy | 0 |
| 9. Một `.feature`: Scenario Outline rồi Scenario thường (không có `environment.py`) | unknown | blocked_by_baseline | - | ValueError: incomplete discovery | 0 |
| 10. Như 9, đảo thứ tự: Scenario thường rồi Scenario Outline | pass | no_warning | cong-1=killed | all discovered steps passed | 0 |

Đối chứng: chạy Behave thẳng trên python-docx nguyên bản (không qua V1.0) thì 67 feature, 650 scenario, 1856 bước đều đạt. Bộ test của dự án không hỏng; công cụ chưa kiểm được nó.

Đọc các ca đáng chú ý:

- **Ca 4:** bỏ `environment.py` và chỉ lấy một feature thì cổng 2 đạt. Cổng 4 vẫn `inconclusive`, vì cả hai mutant làm test dừng ở `AttributeError` chứ không phải `AssertionError`; V1.0 chỉ tính `AssertionError` phát sinh trong cây test là đã diệt (`Code/behave_adapter.py:239-240`, `292-297`). Đây đúng là chỗ thầy gợi ý thêm tuỳ chọn. Hai mutant do Claude Code chọn để minh hoạ, không phải mẫu đại diện.
- **Ca 5, 9, 10:** lỗi chưa ghi trong tài liệu. Khi dry-run, Behave 1.3.3 ghi trạng thái `failed` cho feature có Scenario Outline đứng trước Scenario thường, dù chưa chạy bước nào; adapter chỉ nhận `untested` hoặc `passed` (`Code/behave_adapter.py:235`) nên trả `unknown`. Với python-docx là 9/67 feature.
- **Ca 6:** một số bước của python-docx lưu tệp vào `features/_scratch`, nên phép so hash báo cây test đã đổi.

Chưa rõ thầy bỏ `environment.py` rồi chạy đủ bộ feature hay một phần; ở máy này chạy đủ bộ vẫn là `unknown` vì hai lý do trên.

## 4. Câu trả lời gợi ý cho buổi bảo vệ

> V1.0 chưa hỗ trợ `environment.py`: thấy tệp này là adapter dừng trước khi gọi Behave, nên cổng 2 trả "chưa kết luận được" và cổng 4 không chạy mutant nào. Dừng như vậy an toàn hơn bỏ qua hook, vì chạy thiếu hook thì kết quả đạt hay trượt đều không đáng tin. Nhóm đã chạy lại với python-docx 1.2.0 và ra đúng như thầy thấy; bỏ `environment.py` và lấy một feature thì cổng 2 đạt. Chạy đủ bộ thì còn vướng hai chỗ nữa: thứ tự Scenario Outline trong tệp và việc test ghi tệp tạm vào cây test. Vì vậy V1.0 hiện hợp với bộ test Behave nhỏ, không có hook; số 15/38 lên 24/38 đến từ hệ thống script thí nghiệm, không phải từ V1.0.

**Khi trình diễn với đầu vào mới:** không để `environment.py`; trong một tệp `.feature` đặt Scenario thường trước Scenario Outline, hoặc tách ra hai tệp; bước test không ghi tệp vào thư mục test; chọn mutant làm sai giá trị trả về, tránh mutant gây ngoại lệ.

## 5. Hướng sửa sau học phần

1. **Hỗ trợ `environment.py`:** chạy hook ở lượt thực thi; cho khai báo thư mục tạm được phép ghi (hoặc chỉ so hash các tệp có sẵn từ đầu); lỗi trong hook là `unknown` kèm tên hook. Chỉ gỡ dòng 314-315 thì ca 8 vẫn hỏng.
2. **Tuỳ chọn tính lỗi ngoại lệ là đã diệt mutant:** mặc định vẫn như hiện nay. Khi bật, bước đạt trên mã đúng mà ném ngoại lệ trên mutant thì tính là đã diệt, báo riêng số diệt bằng assertion và số diệt bằng ngoại lệ. Lỗi nạp mã, lỗi cú pháp và quá giờ vẫn là `unknown`.
3. **Nhận feature có Outline trước Scenario thường:** ở lượt dò bước, dựa vào trạng thái từng scenario và việc mọi bước đã được gắn, không dựa vào trạng thái gộp của feature.
4. **In lý do `unknown` ra `review.md`,** để người dùng không phải mở `logs/`.
