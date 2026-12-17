# UTQ-01 trên 415 ca UT: đo lại độc lập và đối chiếu

Sinh bởi `do_utq01.py` (Thuỳ Anh). Luật viết lại theo mô tả, không gọi mã công cụ. Luật được chọn sau khi xem nhãn, nên đây là đo trên chính dữ liệu chọn luật.

| | Tự đo: `khong_kiem_duoc` | Tự đo: nhãn khác | Công cụ: `khong_kiem_duoc` | Công cụ: nhãn khác |
|---|---|---|---|---|
| Báo | 102 | 29 | 102 | 51 |
| Không báo | 5 | 279 | 5 | 257 |

- Công cụ: báo 153 ca; bắt 102/107 ca `khong_kiem_duoc` (95.3%); 51 ca nhãn khác, 33.3% số ca bị báo; độ chính xác 102/153 (66.7%).
- Tự đo: báo 102/107 ca `khong_kiem_duoc`; 131 ca bị báo, trong đó 29 ca nhãn khác.
- Tự đo, ca `khong_kiem_duoc` bị báo (bắt được) theo feature: v2algodclient_paths 64, v2indexerclient_paths 38.
- Tự đo, ca nhãn khác bị báo theo feature: hdr-header-footer 12, txt-parfmt-props 9, doc-settings 8.
- Tự đo, ca `khong_kiem_duoc` không bị báo theo feature: hdr-header-footer 4, doc-settings 1.
- Khớp với công cụ: không; ca nhãn khác công cụ báo mà bản này không báo, theo feature: v2algodclient_responses 22; bản này báo mà công cụ không báo: không có.
- Mức instance (45 instance A+ mẫu vừa): 7 instance có mọi ca UT được đưa đều bị báo; 7 instance có mọi ca UT đều nhãn `khong_kiem_duoc`; trùng nhau 6.
  - Bị báo hết nhưng không phải toàn `khong_kiem_duoc`: `python-docx/features/doc-settings.feature:18`.
  - Toàn `khong_kiem_duoc` nhưng không bị báo hết: `python-docx/features/hdr-header-footer.feature:85`.
  - Đây là theo bản tự đo; với bản của công cụ (báo thêm 22 ca ở `v2algodclient_responses`) số instance bị báo hết có thể khác.
