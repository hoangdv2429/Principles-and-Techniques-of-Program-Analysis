# BG-09 · Hai lần sinh một lần so với bộ cổng (câu hỏi bảo vệ 1, đánh giá lần 2)

- **Người làm:** Đỗ Việt Hoàng (máy chính). **Ngày:** 15/12/2026. Hoàng quyết làm ngày 15/12 để trả lời câu hỏi 1 của thầy ở đánh giá lần 2.
- **Loại bằng chứng:** *sau khi xem số*. Kết quả BG-09 (`work/WS6-viet/xac_nhan/ket_qua.md`) đã công bố trước phân tích này. Chỉ mô tả, **không có p, không thay kết quả theo giao thức** của BG-09.
- **Kế hoạch dưới đây được commit trước khi chấm** lượt sinh đầu của nhánh gates trên full pool, để định nghĩa không đổi theo số.

## Câu hỏi

Câu hỏi của thầy: nhánh gates được tối đa hai phiên sửa và tốn hơn khoảng 63% token. Nếu control sinh hai lần rồi chọn bản đạt, KC_ngoài thay đổi thế nào?

BG-09 có sẵn hai lần sinh một lần, độc lập, cùng task A+ và cùng đặc tả UT cho mỗi instance:

1. **Mẫu 1:** prediction của nhánh control (sinh một lần, không cổng).
2. **Mẫu 2:** lượt sinh đầu của nhánh gates, **trước** mọi phiên sửa của cổng 2 và cổng 4.

Vì vậy dựng được "sinh hai lần rồi chọn" mà không gọi model.

## Dữ liệu

| Phần | Nguồn |
|---|---|
| Control | `bg09/predictions/candidates/<lô>-final-control.jsonl`; outcome full pool đã chấm ở `work/WS1-hoang/bg09-may-chinh/runs/BG09-<lô>-control-final-*` |
| Lượt sinh đầu của gates | `bg09/predictions/candidates/<lô>-initial.jsonl`; lô `python-docx-b01` dùng `bg09/predictions/initial/python-docx-b01/gates/resolved.predictions.jsonl` (bản đã giải quyết lượt retry capacity, như Việt dùng cho cổng 2) |
| Gates cuối | `bg09/predictions/candidates/<lô>-final-gates.jsonl`; outcome full pool ở `runs/BG09-<lô>-gates-final-*` |
| G_i, S_i | `work/WS6-viet/xac_nhan/effective_pools.jsonl`, `mutant_sample.json` (đã khoá trước BG-09) |

Trên 38 cặp, 17 lượt sinh đầu của gates **trùng từng file** với bản gates cuối (không phải sửa), nên dùng luôn outcome full pool đã chấm. 21 lượt sinh đầu khác bản cuối được chấm full pool mới trên máy chính, cùng lệnh `req2test evaluate --metrics all` như BG-09. Không gọi model, không sửa harness, kit hay pool.

## Định nghĩa (viết trước khi chấm)

- **KC_ngoài(c)** của một candidate c: pass trên code đúng **và** diệt mọi mutant thuộc G_i \ S_i. Giống hệt định nghĩa của BG-09.
- **Pass(c):** pass trên code đúng (biết được mà không cần mutant: đó là chạy test thật).

Bốn cách đọc, mỗi cách là một số đếm trên 38 instance:

| Ký hiệu | Cách chọn | Ý nghĩa |
|---|---|---|
| C1 | Mẫu 1 (control) | KC_ngoài của control, đã có: 15/38 |
| C2 | Mẫu 2 (lượt sinh đầu của gates) | Một lần sinh một lần thứ hai |
| B2 | Chọn theo Pass, không dùng mutant: mẫu nào pass thì chọn; cả hai pass hoặc cả hai trượt thì chọn mẫu 1 | "Control sinh hai lần rồi chọn bản đạt", đúng câu thầy hỏi |
| B2max | Lấy KC_ngoài lớn hơn của hai mẫu | Trần của mọi cách chọn trong hai mẫu, kể cả khi biết hết mutant (không làm được nếu không có feedback). Cận trên, chỉ để đối chiếu |
| G | Gates cuối | Đã có: 24/38 |

Báo kèm từng cách: số cặp tốt hơn, kém hơn so với G và so với C1; tách theo project. Token quan sát: hai lần sinh một lần = token control initial + token gates initial (`ket_qua.md` mục 4), so với gates tổng.

**Đọc kết quả** (viết trước):
- Nếu B2max < G: kể cả chọn tốt nhất trong hai lần sinh cũng không bằng bộ cổng; lợi ích không giải thích được bằng số lần sinh.
- Nếu B2 < G ≤ B2max: chọn theo Pass không đủ; muốn bằng gates phải biết mutant, tức chính là feedback của cổng 4.
- Nếu B2 ≥ G: phần lớn lợi ích có thể đến từ số lần thử; ghi đúng như vậy vào threat 7.4.2.

## Kết quả (15/12/2026, sau khi chấm)

Chấm full pool 21 lượt sinh đầu của gates: 8 run `BG09B2-<lô>-gates-initial-full-20261215`, tất cả rc=0, tổng 1.949 giây (`runs/`). `tinh.py` dựng lại đúng số đã công bố trước khi tính (control 15/38, gates 24/38, Pass control 33/38) và dừng nếu một mutant ngoài mẫu thiếu outcome. Không có mutant nào thiếu.

| Cách đọc | KC_ngoài | python-docx (20) | algorand-sdk (18) | Gates tốt hơn / kém hơn |
|---|---:|---:|---:|---:|
| C1: control (mẫu 1) | 15/38 | 7 | 8 | 9 / 0 |
| C2: lượt sinh đầu của gates (mẫu 2) | 13/38 | 6 | 7 | 11 / 0 |
| B2: sinh hai lần, chọn theo Pass | 15/38 | 7 | 8 | 9 / 0 |
| B2max: tốt nhất trong hai mẫu (cận trên) | 15/38 | 7 | 8 | 9 / 0 |
| G: gates cuối | **24/38** | 12 | 12 | – |

Pass: mẫu 1 33/38, mẫu 2 32/38.

Token quan sát: hai lần sinh một lần 11.431.513 (5.539.572 + 5.891.941), gates tổng 9.026.788. Hai lần sinh tốn nhiều token hơn bộ cổng.

**Đọc theo quy tắc viết trước:** B2max < G. Ở mọi instance mà lượt sinh đầu của gates đạt KC_ngoài, control cũng đạt, nên chọn thế nào trong hai mẫu cũng không vượt 15/38. Cả 9 cặp gates tốt hơn control đều là instance mà **không mẫu sinh một lần nào** đạt KC_ngoài. Trên mẫu này, phần tăng của BG-09 không giải thích được bằng việc sinh thêm một lần, kể cả khi chi phí token của hai lần sinh còn cao hơn bộ cổng.

**Không suy ra:** đây là sau khi xem số, một lượt, 38 cặp, không kiểm định. Chỉ so với hai lần sinh, chưa so với ba lần trở lên. Không tách cổng 2 với cổng 4. Cổng 2 và cổng 4 đều trả thông tin về code đúng cho agent, nên phần tăng vẫn là của cả quy trình có feedback, không phải của riêng việc "kiểm".

Câu dùng được ở mục giới hạn và khi bảo vệ (mô tả): "Trong 38 cặp, lấy thêm một lần sinh một lần độc lập (lượt sinh đầu của nhánh gates) và chọn bản tốt nhất, kể cả khi biết hết mutant, KC_ngoài vẫn là 15/38, so với 24/38 của bộ cổng, trong khi hai lần sinh tốn 11,4 triệu token so với 9,0 triệu của bộ cổng. Phân tích sau khi xem số, không kiểm định."

## Chạy lại (từ gốc repo)

```sh
python3 -I -B work/WS1-hoang/bg09-best2/lam_dau_vao.py     # dựng đầu vào 21 instance (inputs/)
bash work/WS1-hoang/bg09-best2/chay.sh                      # chấm full pool trên máy có môi trường chấm (khoảng 33 phút)
python3 -I -B work/WS1-hoang/bg09-best2/tinh.py             # bảng trên, ghi ket_qua.json
python3 -I -B work/WS1-hoang/bg09-best2/tinh.py --check     # kiểm ket_qua.json khớp
```

Không có môi trường chấm thì vẫn chạy được `tinh.py`: outcome đã commit ở `runs/` và `../bg09-may-chinh/runs/`.

## Giới hạn

- Sau khi xem số, một lượt, 38 cặp; không kiểm định.
- Mẫu 2 không hoàn toàn là "control lần hai": đó là lượt sinh đầu của nhánh gates, cùng task A+ và cùng đặc tả UT với control ("cùng task A+, lượt sinh độc lập", `giao_thuc.md` mục 3), chạy ở phiên khác.
- Chỉ trả lời về số lần sinh. Không tách vai trò của cổng 2 với cổng 4 (việc của Việt).

## Phần dùng AI

AI máy chính (Claude Code, Claude Opus 5.5) viết kế hoạch này, script dựng đầu vào và script tính theo yêu cầu của Hoàng ngày 15/12, và chạy chấm trên máy chính. Hoàng duyệt kế hoạch (câu "Q1 ok, do it", 15/12) và duyệt kết quả trước khi dùng.
