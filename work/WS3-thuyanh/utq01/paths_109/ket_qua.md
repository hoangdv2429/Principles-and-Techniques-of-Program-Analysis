# UTQ-01 trên 109 ca sinh lại của hai feature `*_paths`: kết quả (bước 3)

Sinh bởi `chay_luat.py`, sau commit nhãn (bước 2). Luật: bản viết lại `utq01/do_utq01.py`, giữ nguyên. Mô tả, không kiểm định.

Phân bố nhãn: `khong_kiem_duoc` 109.

**Gộp hai feature** (109 ca)

| | `khong_kiem_duoc` | nhãn khác |
|---|---|---|
| Luật báo | 108 | 0 |
| Luật không báo | 1 | 0 |

- Bắt được: 108/109 ca `khong_kiem_duoc`.
- Số ca bị báo: 108; báo nhầm: 0; độ chính xác: 108/108.

**v2algodclient_paths** (71 ca)

| | `khong_kiem_duoc` | nhãn khác |
|---|---|---|
| Luật báo | 70 | 0 |
| Luật không báo | 1 | 0 |

- Bắt được: 70/71 ca `khong_kiem_duoc`.
- Số ca bị báo: 70; báo nhầm: 0; độ chính xác: 70/70.

**v2indexerclient_paths** (38 ca)

| | `khong_kiem_duoc` | nhãn khác |
|---|---|---|
| Luật báo | 38 | 0 |
| Luật không báo | 0 | 0 |

- Bắt được: 38/38 ca `khong_kiem_duoc`.
- Số ca bị báo: 38; báo nhầm: 0; độ chính xác: 38/38.

Ca luật không báo: ca 36 (v2algodclient_paths `TC-UT-0036`, nhãn `khong_kiem_duoc`, trùng từ với bước `Then`: `request`).

**Đặt cạnh số cũ (415 ca, chỉ để mô tả):** v2algodclient_paths: 64/64 ca `khong_kiem_duoc`; v2indexerclient_paths: 38/38 ca `khong_kiem_duoc`, luật bắt cả (theo `utq01_doi_chieu.md`).

**Giới hạn:** vẫn là hai feature đã dùng khi chọn luật, ca mới giống ca cũ về câu chữ; một người gán nhãn; bản viết lại của luật, không phải mã của công cụ. Kết quả không nói gì về feature khác.
