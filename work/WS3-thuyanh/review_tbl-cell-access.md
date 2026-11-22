# Bảng duyệt `tbl-cell-access` (24 ca)

Mỗi hàng đặt một ca UT cạnh dòng Examples mà máy ghép được. Chị đọc hai cột giữa: nếu đầu vào và kỳ vọng giống nhau thì nhãn `lap_examples` đúng, đánh `x` vào cột *Đúng?* rồi điền `Thuỳ Anh` vào `duyet_boi` của dòng đó trong `ut_codes.csv`. Nếu thấy khác thì ghi lý do vào cột *Ghi chú*.

| test_id | Ca UT nói gì (input → expected) | Dòng Examples trong intake | Nhãn đề xuất | Đúng? | Ghi chú |
|---|---|---|---|---|---|
| TC-UT-0001 | row · only uniform cells → `1 2 3 4 5 6 7 8 9` | dòng 16: `only uniform cells · 1 2 3 4 5 6 7 8 9` | lap_examples | [ ] | |
| TC-UT-0002 | row · a horizontal span → `1 2 3 4 4 6 7 8 9` | dòng 17: `a horizontal span · 1 2 3 4 4 6 7 8 9` | lap_examples | [ ] | |
| TC-UT-0003 | row · a vertical span → `1 2 3 4 5 6 7 5 9` | dòng 18: `a vertical span · 1 2 3 4 5 6 7 5 9` | lap_examples | [ ] | |
| TC-UT-0004 | row · a combined span → `1 2 3 4 4 6 4 4 9` | dòng 19: `a combined span · 1 2 3 4 4 6 4 4 9` | lap_examples | [ ] | |
| TC-UT-0005 | row · only uniform cells → `1 2 3 4 5 6 7 8 9` | dòng 16: `only uniform cells · 1 2 3 4 5 6 7 8 9` | lap_examples | [ ] | |
| TC-UT-0006 | row · a horizontal span → `1 2 3 4 4 6 7 8 9` | dòng 17: `a horizontal span · 1 2 3 4 4 6 7 8 9` | lap_examples | [ ] | |
| TC-UT-0007 | row · a vertical span → `1 2 3 4 5 6 7 5 9` | dòng 18: `a vertical span · 1 2 3 4 5 6 7 5 9` | lap_examples | [ ] | |
| TC-UT-0008 | row · a combined span → `1 2 3 4 4 6 4 4 9` | dòng 19: `a combined span · 1 2 3 4 4 6 4 4 9` | lap_examples | [ ] | |
| TC-UT-0009 | column · only uniform cells → `1 4 7 2 5 8 3 6 9` | dòng 28: `only uniform cells · 1 4 7 2 5 8 3 6 9` | lap_examples | [ ] | |
| TC-UT-0010 | column · a horizontal span → `1 4 7 2 4 8 3 6 9` | dòng 29: `a horizontal span · 1 4 7 2 4 8 3 6 9` | lap_examples | [ ] | |
| TC-UT-0011 | column · a vertical span → `1 4 7 2 5 5 3 6 9` | dòng 30: `a vertical span · 1 4 7 2 5 5 3 6 9` | lap_examples | [ ] | |
| TC-UT-0012 | column · a combined span → `1 4 4 2 4 4 3 6 9` | dòng 31: `a combined span · 1 4 4 2 4 4 3 6 9` | lap_examples | [ ] | |
| TC-UT-0013 | column · only uniform cells → `1 4 7 2 5 8 3 6 9` | dòng 28: `only uniform cells · 1 4 7 2 5 8 3 6 9` | lap_examples | [ ] | |
| TC-UT-0014 | column · a horizontal span → `1 4 7 2 4 8 3 6 9` | dòng 29: `a horizontal span · 1 4 7 2 4 8 3 6 9` | lap_examples | [ ] | |
| TC-UT-0015 | column · a vertical span → `1 4 7 2 5 5 3 6 9` | dòng 30: `a vertical span · 1 4 7 2 5 5 3 6 9` | lap_examples | [ ] | |
| TC-UT-0016 | column · a combined span → `1 4 4 2 4 4 3 6 9` | dòng 31: `a combined span · 1 4 4 2 4 4 3 6 9` | lap_examples | [ ] | |
| TC-UT-0017 | index · only uniform cells · ô (1,1) → `5` | dòng 40: `only uniform cells · 1 · 1 · 5` | lap_examples | [ ] | |
| TC-UT-0018 | index · a horizontal span · ô (1,1) → `4` | dòng 41: `a horizontal span · 1 · 1 · 4` | lap_examples | [ ] | |
| TC-UT-0019 | index · a vertical span · ô (2,1) → `5` | dòng 42: `a vertical span · 2 · 1 · 5` | lap_examples | [ ] | |
| TC-UT-0020 | index · a combined span · ô (2,1) → `4` | dòng 43: `a combined span · 2 · 1 · 4` | lap_examples | [ ] | |
| TC-UT-0021 | index · only uniform cells · ô (1,1) → `5` | dòng 40: `only uniform cells · 1 · 1 · 5` | lap_examples | [ ] | |
| TC-UT-0022 | index · a horizontal span · ô (1,1) → `4` | dòng 41: `a horizontal span · 1 · 1 · 4` | lap_examples | [ ] | |
| TC-UT-0023 | index · a vertical span · ô (2,1) → `5` | dòng 42: `a vertical span · 2 · 1 · 5` | lap_examples | [ ] | |
| TC-UT-0024 | index · a combined span · ô (2,1) → `4` | dòng 43: `a combined span · 2 · 1 · 4` | lap_examples | [ ] | |

Ghi chú: các ca đi theo cặp (0001 và 0005, 0002 và 0006, …). Hai ca trong một cặp cùng đầu vào, cùng kỳ vọng, chỉ khác mục detail design được kiểm (module và processing step).
