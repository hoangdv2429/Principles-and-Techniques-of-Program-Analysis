# Nhãn ca UT so với kết quả A+ (Việc 5)

Sinh bởi `ut_vs_aplus.py`. Hoàng làm thay Việc 5 của Thuỳ Anh ngày 02/12/2026; AI máy chính viết script. Chỉ mô tả, không kiểm định.
A, A+ mỗi bên 2 lượt, lấy trung bình theo instance. Ca mới = `ca_bien` hoặc `ca_loi`.

- 45 instance, 247 lượt đưa ca UT (một ca có thể đưa cho nhiều instance cùng feature).
- Instance có ít nhất 1 ca mới: 4/45; có ít nhất 1 ca `khong_kiem_duoc`: 7/45; có ca `mau_thuan`: 0/45.
- Ca UT dùng ở đây mà Thuỳ Anh chưa duyệt: 23.

## Theo có hay không ca mới

| Nhóm instance | n | Pass A → A+ | Hiệu Pass (điểm %) | KC A → A+ | Hiệu KC (điểm %) | KC: A+ hơn / kém (số instance) |
|---|---|---|---|---|---|---|
| Có ≥1 ca mới | 4 | 100% → 100% | +0.0 | 50% → 50% | +0.0 | 0/0 |
| Không có ca mới | 41 | 79% → 77% | -2.4 | 46% → 46% | +0.0 | 5/5 |
| Tất cả | 45 | 81% → 79% | -2.2 | 47% → 47% | +0.0 | 5/5 |

## Theo có hay không ca `khong_kiem_duoc`

| Nhóm instance | n | Pass A → A+ | Hiệu Pass (điểm %) | KC A → A+ | Hiệu KC (điểm %) | KC: A+ hơn / kém (số instance) |
|---|---|---|---|---|---|---|
| Có ≥1 ca khong_kiem_duoc | 7 | 86% → 57% | -28.6 | 71% → 43% | -28.6 | 0/4 |
| Không có | 38 | 80% → 83% | +2.6 | 42% → 47% | +5.3 | 5/1 |

## Từng instance có ca mới

| instance | số ca UT | ca mới | khong_kiem_duoc | Pass A → A+ | KC A → A+ |
|---|---|---|---|---|---|
| `python-docx/features/cmt-mutations.feature:17` | 13 | 5 | 0 | 1.0 → 1.0 | 1.0 → 1.0 |
| `python-docx/features/cmt-mutations.feature:33` | 13 | 5 | 0 | 1.0 → 1.0 | 0.0 → 0.0 |
| `python-docx/features/sct-section.feature:30` | 6 | 6 | 0 | 1.0 → 1.0 | 1.0 → 1.0 |
| `python-docx/features/cmt-mutations.feature:50` | 13 | 5 | 0 | 1.0 → 1.0 | 0.0 → 0.0 |

## Từng instance có ca khong_kiem_duoc

| instance | số ca UT | khong_kiem_duoc | Pass A → A+ | KC A → A+ |
|---|---|---|---|---|
| `algorand-sdk/features/unit/v2algodclient_paths.feature:58` | 4 | 4 | 0.0 → 0.0 | 0.0 → 0.0 |
| `algorand-sdk/features/unit/v2algodclient_paths.feature:153` | 2 | 2 | 1.0 → 1.0 | 1.0 → 1.0 |
| `algorand-sdk/features/unit/v2algodclient_paths.feature:50` | 4 | 4 | 1.0 → 0.5 | 1.0 → 0.5 |
| `algorand-sdk/features/unit/v2algodclient_paths.feature:34` | 2 | 2 | 1.0 → 0.5 | 1.0 → 0.5 |
| `algorand-sdk/features/unit/v2algodclient_paths.feature:94` | 2 | 2 | 1.0 → 0.5 | 1.0 → 0.5 |
| `algorand-sdk/features/unit/v2algodclient_paths.feature:83` | 2 | 2 | 1.0 → 0.5 | 1.0 → 0.5 |
| `python-docx/features/hdr-header-footer.feature:85` | 2 | 2 | 1.0 → 1.0 | 0.0 → 0.0 |

Đọc: nhóm có ca mới quá nhỏ (4 instance, 2 feature) và đã đạt 100% ở A, nên không trả lời được câu hỏi. Nhóm có ca `khong_kiem_duoc` (7 instance) là quan sát sau khi xem số, n nhỏ, chỉ nêu như gợi ý: đặc tả UT kiểm sai đối tượng có thể kéo A+ xuống.
