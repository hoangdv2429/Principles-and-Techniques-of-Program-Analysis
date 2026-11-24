# Bảng vận hành v1 (WS7, việc 1)

Người làm: Lê Hoàng Duy · Ngày: 21/11/2026 · Script: `work/WS7-duy/ops.py`

Chạy lại từ thư mục gốc repo:

```sh
python work/WS7-duy/ops.py          # in bảng, ghi ops_table.csv + ops_masterba.csv, cập nhật phần bảng dưới đây
python work/WS7-duy/ops.py --check  # kiểm tra các bảng dưới đây đúng là số script chạy ra
```

Phần giữa hai mốc `BEGIN ops.py` / `END ops.py` do script sinh ra, không sửa tay. Thí nghiệm nào có `quota.tsv` thì được đưa vào bảng (E1, E1r2, Aplus, Aplus2, Aplus2r2; sau này thêm E2). Thời gian chấm của E2 cố ý không đọc, vì log chấm E2 đang khoá (`AGENTS.md`, quy tắc 7).

## Đầu vào và cách hiểu từng cột log

### `timings.tsv` (không có dòng tiêu đề)

- E1, E1r2: `thời điểm xong` · `bước` · `thời lượng H:MM:SS` · `rc=`.
  - Bước `gen-<nhánh>-<project>-cNN`: sinh test cho một lô (chunk) instance.
  - Bước `eval-…`: chấm mutation lô đó.
  - Bước `checkB-…`: kiểm tra dựng view B, không tính vào bảng.
  - Giờ bắt đầu = thời điểm xong − thời lượng.
- Aplus, Aplus2: `thời điểm xong` · `feature` · `bước công cụ BA (brd/srs/basic/detail)` · `giây` · `rc=`.
  - Chỉ có các bước của công cụ BA, không có bước sinh test hay chấm.
  - Aplus thiếu dòng `brd` của `tbl-cell-access` và có một dòng `detail` ghi trùng. Script giữ dòng sau cùng cho mỗi cặp (feature, bước) và ghi rõ bước bị thiếu.

### `quota.tsv` (mỗi dòng là một **phiên Codex**, không phải một instance)

- `time`: lúc `gen.py` ghi dòng, ngay sau mỗi vòng sinh. Mọi phiên của một vòng có cùng giá trị này.
- `label`: lô sinh. `instance_id`: instance của phiên. Ô này rỗng khi không khớp được thư mục làm việc của phiên với instance nào.
- `total_tokens`: tổng token Codex báo cho cả phiên (`total_token_usage.total_tokens`, gồm cả token vào đã cache). `None` nghĩa là phiên bị chặn hạn mức.
- `calls_est`: số sự kiện `token_count` trong phiên, xấp xỉ số lượt gọi model.
- `primary_5h_used_pct`, `secondary_week_used_pct`: phần trăm hạn mức khung 5 giờ và khung tuần **đã dùng, cộng dồn từ đầu khung**, đọc ở sự kiện `rate_limits` cuối của phiên. Đây không phải mức phiên đó tiêu tốn.
- `primary_resets_at`, `secondary_resets_at`: thời điểm khung hết hạn (epoch). Cùng giá trị nghĩa là cùng khung. Giá trị có thể lệch 1 giây nên script làm tròn theo phút.
- `limit_reached_type`: luôn là `None` trong dữ liệu hiện có. Phiên bị chặn được nhận ra qua `total_tokens = None`.
- `session_file`: tên file phiên. Phần `rollout-YYYY-MM-DDTHH-MM-SS` là giờ UTC lúc phiên bắt đầu.

**Bẫy trong `quota.tsv`.** `gen.py` ghi mọi phiên trong `CODEX_HOME` có mtime sau lúc bắt đầu vòng sinh. Vì vậy:

1. Một phiên có thể xuất hiện ở nhiều dòng và nhiều label: 964 dòng nhưng chỉ có 883 phiên.
2. Có phiên không thuộc instance nào (`instance_id` rỗng). Ở E1r2 có 44 phiên như vậy, phần lớn chỉ 0–1 lượt gọi, khoảng 14 nghìn token mỗi phiên. Thời điểm của chúng trùng với lúc công cụ BA của A+ pilot chạy song song trên cùng tài khoản (19/11, 13:33–13:58).

Script khử trùng theo (tài khoản, `session_file`): giữ dòng ghi sau cùng, cùng `instance_id` nếu có. Phiên không gắn instance không tính vào token/instance (Bảng 2), nhưng vẫn tính vào hạn mức (Bảng 3), vì đó là mức dùng thật.

### `quota_events.tsv`

- `kind` có dạng `throttle primary X% -> wait_until T`: script tự dừng trước khi chạy tiếp, chờ khung 5 giờ (hoặc khung tuần) reset.
- `kind` = `quota` (một dòng cho mỗi instance bị chặn), theo sau là dòng `wait_until T`: bị chặn giữa chừng, chờ rồi sinh lại.
- Script lấy mọi khoảng [`time`, `T`] của một label, hợp các khoảng lại, rồi cắt trong khoảng [bắt đầu, xong] của bước sinh. Phần đó là **thời gian chờ hạn mức**, và **thời gian sinh thực** = tổng − chờ.
- Các dòng `manual_full_reset` và `pause_week` là sự kiện điều hành, không phải thời gian chờ.

### `llm_calls.tsv` (chỉ ở A+)

- Mỗi dòng là một lượt gọi của công cụ BA tạo sinh: `label` = `<feature>/<bước>`, `tool` (submit_brd, submit_qa_report, …), `secs`, `in_tokens`, `out_tokens`, `status` (`ok` hay lỗi).

### Nguồn phụ

- `*.gen_status.json`: số instance của lô (`n`) và số đã sinh được (`predicted`).
- `Aplus2*/logs/batch.log`: giờ bắt đầu sinh test của từng project. Giờ xong lấy theo `time` lớn nhất trong `quota.tsv` của label đó.
- `Aplus2/logs/eval.log`: thời gian chấm từng project (`eval-<project> <n>s`).
- Aplus pilot không ghi giờ bắt đầu sinh, nên lấy từ phiên Codex sớm nhất của label (ước lượng). Pilot cũng không ghi thời gian chấm. Aplus2r2 chưa có thời gian chấm vì đang chấm.

## Quy ước tính hạn mức (phần trăm là số cộng dồn)

Với mỗi tài khoản (máy chính chạy E1, E1r2, Aplus; thành viên `zeki` chạy Aplus2, Aplus2r2) và mỗi khung (theo `resets_at`):

1. Xếp các phiên theo (`time`, giờ bắt đầu phiên).
2. Giữ giá trị phần trăm lớn nhất đã thấy trong khung. Phiên nào làm giá trị này tăng thì phần tăng được tính cho label của phiên đó. Lấy giá trị lớn nhất thay vì hiệu hai dòng liền nhau, vì các phiên chạy song song nên phần trăm không tăng đều theo thứ tự ghi.
3. Mốc của phiên đầu tiên trong khung là 0 nếu khung bắt đầu (`resets_at` − 5 giờ hoặc 7 ngày) không sớm hơn phiên đó quá 10 phút, tức chính lô này mở khung. Nếu không, mốc là giá trị của chính phiên đó, vì khung đã bị dùng từ trước, ngoài log.
4. Cộng phần tăng theo nhóm (thí nghiệm, project, nhánh), chia cho số instance rồi nhân 10.

Kiểm chéo bằng tay trên khung tuần:

- E1: khung cũ từ 50% lên khoảng 95%, sau lần reset tay 18/11 21:04 tăng thêm từ 0 lên 16%, tổng khoảng 61 điểm.
- E1r2: từ 16% lên 86%, tức 70 điểm = 65 (E1r2) + 5 (A+ pilot chạy cùng lúc, cùng tài khoản).
- Aplus2: từ 1% lên 9%. Aplus2r2: từ 9% lên 17%.

Giới hạn:

- Phần trăm là số nguyên, nên mỗi phiên lệch ±1 điểm. Chỉ nên đọc số theo nhóm, không đọc theo từng instance.
- Mức dùng ngoài log (lượt gọi công cụ BA, dùng tay) rơi vào phiên ghi kế tiếp trong cùng khung. Vì vậy E1r2 và Aplus pilot (chạy song song 19/11) chia nhau không thật chính xác.
- Công cụ BA không ghi phần trăm hạn mức (`llm_calls.tsv` không có cột này), nên Bảng 4 không có hạn mức. Ở Aplus2, công cụ BA chạy 11:03–12:54 và làm khung tuần của `zeki` chạm 97%. Phần trăm lúc bắt đầu không có trong log nên không tính được Δ.
- Thời gian sinh thực vẫn gồm thời gian chờ ngoài `quota_events.tsv`, ví dụ lần chạy lại một vòng sau khi bị chặn.

## Bảng

<!-- BEGIN ops.py -->
### Bảng 1. Thời gian sinh test và chấm mutation
| Thí nghiệm | Project | Nhánh | Instance (dự đoán/task) | Sinh: tổng | Sinh: chờ hạn mức | Sinh: thực | Sinh thực /10 inst | Chấm | Chấm /10 inst |
|---|---|---|---|---|---|---|---|---|---|
| E1 | algorand-sdk | A | 57/57 | 0:29:04 | 0:00:00 | 0:29:04 | 0:05:06 | 12:08:00 | 2:07:43 |
| E1 | algorand-sdk | B | 57/57 | 3:02:08 | 2:23:59 | 0:38:09 | 0:06:42 | 11:48:26 | 2:04:17 |
| E1 | python-docx | A | 123/123 | 4:18:58 | 4:00:12 | 0:18:46 | 0:01:32 | 0:35:41 | 0:02:54 |
| E1 | python-docx | B | 123/123 | 5:03:58 | 4:37:54 | 0:26:04 | 0:02:07 | 0:40:05 | 0:03:16 |
| E1r2 | algorand-sdk | A | 57/57 | 5:14:07 | 4:38:08 | 0:35:59 | 0:06:19 | 10:22:55 | 1:49:17 |
| E1r2 | algorand-sdk | B | 57/57 | 5:05:03 | 4:29:50 | 0:35:13 | 0:06:11 | 11:51:29 | 2:04:49 |
| E1r2 | python-docx | A | 123/123 | 5:03:24 | 4:38:07 | 0:25:17 | 0:02:03 | 0:35:53 | 0:02:55 |
| E1r2 | python-docx | B | 123/123 | 5:01:39 | 4:35:56 | 0:25:43 | 0:02:05 | 0:39:28 | 0:03:13 |
| Aplus | algorand-sdk | A+ | 7/7 | 0:05:02 | 0:00:00 | 0:05:02 | 0:07:11 | – | – |
| Aplus | python-docx | A+ | 6/6 | 0:01:32 | 0:00:00 | 0:01:32 | 0:02:33 | – | – |
| Aplus2 | algorand-sdk | A+ | 21/21 | 0:09:19 | 0:00:00 | 0:09:19 | 0:04:26 | 4:00:04 | 1:54:19 |
| Aplus2 | python-docx | A+ | 24/24 | 0:06:19 | 0:00:00 | 0:06:19 | 0:02:38 | 0:07:28 | 0:03:07 |
| Aplus2r2 | algorand-sdk | A+ | 21/21 | 3:03:53 | 2:53:02 | 0:10:51 | 0:05:10 | 3:34:56 | 1:42:21 |
| Aplus2r2 | python-docx | A+ | 24/24 | 0:06:03 | 0:00:00 | 0:06:03 | 0:02:31 | 0:07:09 | 0:02:59 |
| E2 | algorand-sdk | E2 | 10/10 | 0:05:10 | 0:00:00 | 0:05:10 | 0:05:10 | – | – |
| E2 | python-docx | E2 | 20/20 | 0:05:11 | 0:00:00 | 0:05:11 | 0:02:36 | – | – |

Nguồn thời gian sinh: Aplus: ước lượng: phiên Codex đầu tiên → quota.tsv; Aplus2: batch.log + quota.tsv; Aplus2r2: batch.log + quota.tsv; E1: timings.tsv; E1r2: timings.tsv; E2: batch.log + quota.tsv.

### Bảng 2. Token và lượt gọi model mỗi instance (sinh test)
| Thí nghiệm | Project | Nhánh | Instance có số token | Token TB | Token trung vị | Lượt gọi TB | Phiên bị chặn hạn mức |
|---|---|---|---|---|---|---|---|
| E1 | algorand-sdk | A | 48/57 | 302.231 | 237.828 | 10.44 | 0 |
| E1 | algorand-sdk | B | 55/57 | 332.696 | 315.784 | 11.53 | 0 |
| E1 | python-docx | A | 123/123 | 102.730 | 100.639 | 5.1 | 6 |
| E1 | python-docx | B | 122/123 | 106.181 | 101.606 | 5.29 | 0 |
| E1r2 | algorand-sdk | A | 57/57 | 306.085 | 255.910 | 10.58 | 1 |
| E1r2 | algorand-sdk | B | 57/57 | 315.577 | 294.756 | 10.96 | 0 |
| E1r2 | python-docx | A | 123/123 | 102.397 | 100.124 | 5.15 | 4 |
| E1r2 | python-docx | B | 121/123 | 106.935 | 100.876 | 5.3 | 0 |
| Aplus | algorand-sdk | A+ | 7/7 | 301.703 | 271.800 | 10.86 | 0 |
| Aplus | python-docx | A+ | 6/6 | 109.712 | 102.728 | 5.17 | 0 |
| Aplus2 | algorand-sdk | A+ | 21/21 | 247.754 | 191.837 | 8.62 | 0 |
| Aplus2 | python-docx | A+ | 24/24 | 106.938 | 100.398 | 5.25 | 0 |
| Aplus2r2 | algorand-sdk | A+ | 21/21 | 234.104 | 175.862 | 8.62 | 4 |
| Aplus2r2 | python-docx | A+ | 24/24 | 107.819 | 103.069 | 5.12 | 0 |
| E2 | algorand-sdk | E2 | 10/10 | 251.378 | 212.598 | 9.1 | 0 |
| E2 | python-docx | E2 | 20/20 | 116.949 | 104.188 | 5.6 | 0 |

Phiên Codex không gắn được instance (không tính vào Bảng 2, vẫn tính vào Bảng 3): Aplus2: 1 phiên, 15.394 token; E1: 3 phiên, 801.897 token; E1r2: 44 phiên, 993.186 token.

### Bảng 3. Hạn mức ChatGPT Plus tiêu thụ (điểm phần trăm)
| Thí nghiệm | Tài khoản | Project | Nhánh | Instance | Δ khung 5 giờ | Δ khung tuần | Khung 5 giờ /10 inst | Khung tuần /10 inst |
|---|---|---|---|---|---|---|---|---|
| E1 | main | algorand-sdk | A | 57 | 75.0 | 11.0 | 13.2 | 1.9 |
| E1 | main | algorand-sdk | B | 57 | 110.0 | 17.0 | 19.3 | 3.0 |
| E1 | main | python-docx | A | 123 | 106.0 | 15.0 | 8.6 | 1.2 |
| E1 | main | python-docx | B | 123 | 103.0 | 18.0 | 8.4 | 1.5 |
| E1r2 | main | algorand-sdk | A | 57 | 99.0 | 16.0 | 17.4 | 2.8 |
| E1r2 | main | algorand-sdk | B | 57 | 109.0 | 16.0 | 19.1 | 2.8 |
| E1r2 | main | python-docx | A | 123 | 107.0 | 17.0 | 8.7 | 1.4 |
| E1r2 | main | python-docx | B | 123 | 108.0 | 16.0 | 8.8 | 1.3 |
| Aplus | main | algorand-sdk | A+ | 7 | 11.0 | 2.0 | 15.7 | 2.9 |
| Aplus | main | python-docx | A+ | 6 | 9.0 | 3.0 | 15.0 | 5.0 |
| Aplus2 | zeki | algorand-sdk | A+ | 21 | 30.0 | 5.0 | 14.3 | 2.4 |
| Aplus2 | zeki | python-docx | A+ | 24 | 27.0 | 4.0 | 11.2 | 1.7 |
| Aplus2r2 | zeki | algorand-sdk | A+ | 21 | 30.0 | 5.0 | 14.3 | 2.4 |
| Aplus2r2 | zeki | python-docx | A+ | 24 | 22.0 | 3.0 | 9.2 | 1.2 |
| E2 | zeki | algorand-sdk | E2 | 10 | 14.0 | 2.0 | 14.0 | 2.0 |
| E2 | zeki | python-docx | E2 | 20 | 20.0 | 3.0 | 10.0 | 1.5 |

Gộp theo thí nghiệm:

| Thí nghiệm | Tài khoản | Instance | Δ khung 5 giờ | Δ khung tuần | 5 giờ /10 inst | Tuần /10 inst |
|---|---|---|---|---|---|---|
| E1 | main | 360 | 394.0 | 61.0 | 10.9 | 1.7 |
| E1r2 | main | 360 | 423.0 | 65.0 | 11.8 | 1.8 |
| Aplus | main | 13 | 20.0 | 5.0 | 15.4 | 3.8 |
| Aplus2 | zeki | 45 | 57.0 | 9.0 | 12.7 | 2.0 |
| Aplus2r2 | zeki | 45 | 52.0 | 8.0 | 11.6 | 1.8 |
| E2 | zeki | 30 | 34.0 | 5.0 | 11.3 | 1.7 |

### Bảng 4. Công cụ BA tạo sinh, theo feature
| Thí nghiệm | Feature | Lượt gọi | Lượt lỗi | Thời gian 4 bước | Tổng giây trong lượt gọi | Token vào | Token ra |
|---|---|---|---|---|---|---|---|
| Aplus | tbl-cell-access | 14 | 0 | 0:04:26 (thiếu brd) | 0:05:45 | 197.930 | 13.017 |
| Aplus | txt-parfmt-props | 17 | 0 | 0:19:33 | 0:19:01 | 315.107 | 51.648 |
| Aplus | v2indexerclient_paths | 18 | 0 | 0:22:29 | 0:22:01 | 372.838 | 60.452 |
| Aplus2 | api-open-document | 16 | 0 | 0:02:37 | 0:02:30 | 200.357 | 3.811 |
| Aplus2 | atomic_transaction_composer | 14 | 0 | 0:12:23 | 0:12:15 | 278.984 | 33.004 |
| Aplus2 | blk-add-table | 16 | 0 | 0:03:31 | 0:03:25 | 202.123 | 5.682 |
| Aplus2 | cmt-mutations | 14 | 0 | 0:07:09 | 0:07:02 | 195.873 | 14.519 |
| Aplus2 | doc-add-table | 14 | 0 | 0:03:05 | 0:02:57 | 177.770 | 4.658 |
| Aplus2 | doc-settings | 18 | 0 | 0:06:34 | 0:06:30 | 239.759 | 14.726 |
| Aplus2 | hdr-header-footer | 17 | 0 | 0:09:46 | 0:09:39 | 248.421 | 20.414 |
| Aplus2 | run-enum-props | 12 | 0 | 0:04:36 | 0:04:29 | 157.162 | 7.845 |
| Aplus2 | sct-section | 14 | 0 | 0:10:45 | 0:10:37 | 222.625 | 27.215 |
| Aplus2 | tbl-add-row-or-col | 14 | 0 | 0:04:23 | 0:04:18 | 179.881 | 6.182 |
| Aplus2 | tbl-cell-props | 19 | 0 | 0:10:20 | 0:10:13 | 273.528 | 22.219 |
| Aplus2 | tbl-merge-cells | 12 | 0 | 0:06:44 | 0:06:39 | 175.486 | 14.954 |
| Aplus2 | tealsign | 12 | 0 | 0:04:17 | 0:04:13 | 167.222 | 8.362 |
| Aplus2 | v2algodclient_paths | 14 | 0 | 0:13:34 | 0:13:25 | 256.690 | 36.998 |
| Aplus2 | v2algodclient_responses | 22 | 0 | 0:15:04 | 0:14:55 | 351.451 | 38.948 |

Tóm tắt mỗi feature:

| Thí nghiệm | Feature | Tổng lượt gọi | Lượt gọi/feature | Lượt lỗi | Giây trong lượt gọi/feature | Token vào TB/feature | Token ra TB/feature |
|---|---|---|---|---|---|---|---|
| Aplus | 3 | 49 | 14–18 (TB 16.3) | 0 | 0:05:45–0:22:01 | 295.291 | 41.705 |
| Aplus2 | 15 | 228 | 12–22 (TB 15.2) | 0 | 0:02:30–0:14:55 | 221.822 | 17.302 |
<!-- END ops.py -->

## Đọc nhanh

Phần này viết tay theo số ở trên. Chạy lại script mà số đổi thì phải sửa lại.

- **Thời gian chấm áp đảo thời gian sinh.** Ở algorand-sdk (giữ toàn bộ mutant), chấm mất khoảng 1:49–2:08 mỗi 10 instance, trong khi sinh chỉ mất khoảng 4–7 phút. Ở python-docx, chấm khoảng 3 phút và sinh khoảng 2 phút mỗi 10 instance.
- **Phần lớn thời gian của một lượt sinh là chờ hạn mức.** Ở E1r2, mỗi nhóm (project, nhánh) chờ khoảng 4,5 giờ, còn thời gian sinh thực chỉ 25–36 phút.
- **Token mỗi instance:** python-docx khoảng 100–110 nghìn (khoảng 5 lượt gọi). algorand-sdk khoảng 230–330 nghìn (khoảng 8,6–11,5 lượt gọi). Hai lượt E1 rất gần nhau.
- **Hạn mức:** mỗi 10 instance tốn khoảng 11–13 điểm khung 5 giờ (gộp theo thí nghiệm; pilot 13 instance là 15,4) (python-docx khoảng 9, algorand-sdk khoảng 13–19) và khoảng 1,7–2 điểm khung tuần. Tức một khung 5 giờ chạy được khoảng 85–90 instance, một tuần khoảng 550–600 instance. Con số này khớp với ước tính trong `DECISIONS.md` (khoảng 85 lượt mỗi khung 5 giờ, khoảng 600 lượt mỗi tuần).
- **Công cụ BA:** 12–22 lượt gọi mỗi feature, không lượt nào lỗi (49 + 228 lượt). Mỗi feature mất khoảng 2,5–22 phút.
