# Tiến độ E1 (A so với B) — cập nhật 19/11/2026 11:30

## Đã xong
- **Mẫu:** 180 instance (python-docx 123, algorand-sdk 57), phân tầng theo feature, seed 20261118.
- **Kiểm tra view B: 180/180 đạt.** gt_tests lỗi trên TH, đạt trên view B và trên mã gốc, mỗi instance có ≥1 scenario chạy thật. Lệnh kiểm tra phải sửa hai lần (xem README.md); các lần lỗi đều do lệnh kiểm tra, không do view B.
- **Model:** cả nhánh A và B đều chạy Codex 0.161.0 + gpt-6.1-sol, reasoning high, ChatGPT Plus, đủ mutant.

## E1 đã chạy xong (19/11 11:19)
- Sinh test 360/360, đánh giá có mutation 24/24 chunk-nhánh, không có bước nào lỗi.
- **Kết quả và kiểm định: xem `RESULTS.md`** (McNemar, cluster-bootstrap CI theo file feature, RQ1, RQ3). Số thô: `analysis.json`. Script: `tools/e1/analyze.py`.
- Thời gian đánh giá: algorand-sdk 0:23–3:28 mỗi chunk, python-docx 5–7 phút mỗi chunk.

## So sánh A và B theo cặp (cập nhật tự động)

**Tổng trên 180 cặp:** Pass@1 A 158/180 – B 173/180; KillComplete@1 A 86/180 – B 94/180; cặp lệch KC: chỉ B đạt 13, chỉ A đạt 5. _Số sơ bộ, chưa đủ mẫu để kiểm định (McNemar cần toàn bộ E1)._

### algorand-sdk-c01 (n=10)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| abijson.feature:101 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| algodclient_paths.feature:7 | pass / ✓ / 1.0 | pass / ✗ / 0.929 |
| atomic_transaction_composer.feature:131 | pass / ✗ / 0.988 | pass / ✗ / 0.988 |
| offline.feature:59 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| rekey.feature:4 | pass / ✗ / 0.946 | pass / ✗ / 0.951 |
| tealsign.feature:4 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| transactions.feature:58 | pass / ✗ / 0.955 | pass / ✗ / 0.949 |
| v2algodclient_paths.feature:58 | assertion_failure / ✗ / – | pass / ✓ / 1.0 |
| v2indexerclient_paths.feature:18 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| v2indexerclient_responses.feature:86 | pass / ✗ / 0.833 | pass / ✗ / 0.833 |

### algorand-sdk-c02 (n=10)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| atomic_transaction_composer.feature:175 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| feetest.feature:26 | pass / ✗ / 0.929 | pass / ✗ / 0.91 |
| offline.feature:69 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| program_sanity_check.feature:3 | pass / ✗ / 0.962 | pass / ✗ / 0.962 |
| rekey.feature:16 | pass / ✗ / 0.951 | pass / ✗ / 0.941 |
| tealsign.feature:37 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| v2algodclient_paths.feature:153 | pass / ✓ / 1.0 | pass / ✗ / 0.875 |
| v2algodclient_responses.feature:25 | pass / ✗ / 0.929 | pass / ✗ / 0.929 |
| v2indexerclient_paths.feature:79 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| v2indexerclient_responses.feature:35 | pass / ✗ / 0.88 | pass / ✗ / 0.88 |

### algorand-sdk-c03 (n=10)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| abijson.feature:5 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| atomic_transaction_composer.feature:40 | pass / ✗ / 0.978 | pass / ✓ / 1.0 |
| feetest.feature:7 | pass / ✗ / 0.952 | pass / ✗ / 0.964 |
| offline.feature:4 | pass / ✗ / 0.991 | pass / ✗ / 0.991 |
| tealsign.feature:15 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| transactions.feature:7 | pass / ✗ / 0.985 | pass / ✗ / 0.985 |
| v2algodclient_paths.feature:50 | pass / ✓ / 1.0 | pass / ✗ / 0.895 |
| v2algodclient_responses.feature:35 | pass / ✗ / 0.42 | pass / ✗ / 0.42 |
| v2indexerclient_paths.feature:100 | assertion_failure / ✗ / – | pass / ✓ / 1.0 |
| v2indexerclient_responses.feature:25 | pass / ✗ / 0.933 | pass / ✗ / 0.933 |

### algorand-sdk-c04 (n=10)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| abijson.feature:74 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| abijson.feature:86 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| atomic_transaction_composer.feature:170 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| offline.feature:47 | pass / ✗ / 0.996 | pass / ✗ / 0.96 |
| tealsign.feature:26 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| transactions.feature:45 | pass / ✗ / 0.981 | pass / ✗ / 0.977 |
| v2algodclient_paths.feature:34 | pass / ✓ / 1.0 | pass / ✗ / 0.875 |
| v2algodclient_responses.feature:85 | pass / ✗ / 0.92 | pass / ✗ / 0.92 |
| v2indexerclient_paths.feature:262 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| v2indexerclient_responses.feature:106 | pass / ✗ / 0.841 | pass / ✗ / 0.886 |

### algorand-sdk-c05 (n=10)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| abijson.feature:115 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| atomic_transaction_composer.feature:7 | pass / ✗ / 0.991 | pass / ✗ / 0.991 |
| offline.feature:19 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| offline.feature:28 | pass / ✗ / 0.995 | pass / ✗ / 0.995 |
| v2algodclient_paths.feature:94 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| v2algodclient_responses.feature:15 | pass / ✗ / 0.378 | pass / ✗ / 0.378 |
| v2algodclient_responses.feature:5 | pass / ✗ / 0.384 | pass / ✗ / 0.384 |
| v2indexerclient_paths.feature:238 | assertion_failure / ✗ / – | pass / ✓ / 1.0 |
| v2indexerclient_responses.feature:5 | pass / ✗ / 0.95 | pass / ✗ / 0.95 |
| v2indexerclient_responses.feature:96 | pass / ✗ / 0.909 | pass / ✗ / 0.909 |

### algorand-sdk-c06 (n=7)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| abijson.feature:44 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| offline.feature:10 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| v2algodclient_paths.feature:83 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| v2algodclient_responses.feature:65 | pass / ✗ / 0.913 | pass / ✗ / 0.913 |
| v2indexerclient_paths.feature:276 | assertion_failure / ✗ / – | pass / ✓ / 1.0 |
| v2indexerclient_paths.feature:62 | pass / ✗ / 0.867 | pass / ✓ / 1.0 |
| v2indexerclient_responses.feature:55 | pass / ✗ / 0.913 | pass / ✗ / 0.913 |

### python-docx-c01 (n=21)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| blk-add-table.feature:10 | assertion_failure / ✗ / – | assertion_failure / ✗ / – |
| doc-access-sections.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-add-paragraph.feature:13 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-comments.feature:33 | pass / ✗ / 0.929 | pass / ✗ / 0.929 |
| doc-coreprops.feature:19 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-styles.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| img-characterize-image.feature:6 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| par-add-run.feature:13 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| par-insert-paragraph.feature:7 | pass / ✗ / 0.99 | pass / ✗ / 0.99 |
| par-set-text.feature:7 | pass / ✗ / 0.983 | pass / ✗ / 0.983 |
| par-style-prop.feature:19 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| run-add-picture.feature:7 | pass / ✗ / 0.866 | pass / ✗ / 0.992 |
| run-clear-run.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| shp-inline-shape-access.feature:14 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| sty-access-font.feature:7 | pass / ✗ / 0.955 | pass / ✗ / 0.955 |
| sty-delete-style.feature:7 | pass / ✗ / 0.983 | pass / ✗ / 0.991 |
| sty-latent-add-del.feature:14 | pass / ✗ / 0.991 | pass / ✗ / 0.991 |
| tbl-cell-access.feature:30 | assertion_failure / ✗ / – | pass / ✓ / 1.0 |
| tbl-cell-text.feature:6 | pass / ✗ / 0.986 | pass / ✗ / 0.986 |
| tbl-item-access.feature:16 | assertion_failure / ✗ / – | pass / ✗ / 0.981 |
| txt-parfmt-props.feature:12 | pass / ✗ / 0.088 | pass / ✗ / 0.867 |

### python-docx-c02 (n=21)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| cmt-mutations.feature:17 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-access-collections.feature:27 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-add-comment.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-add-picture.feature:27 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| hdr-header-footer.feature:85 | pass / ✗ / 0.996 | pass / ✗ / 0.996 |
| run-access-font.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| run-access-inner-content.feature:7 | pass / ✗ / 0.93 | pass / ✗ / 0.93 |
| run-char-style.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| run-enum-props.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| sct-section.feature:104 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| shp-inline-shape-size.feature:6 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| sty-style-props.feature:62 | pass / ✗ / 0.202 | pass / ✗ / 0.202 |
| tab-tabstop-props.feature:29 | pass / ✗ / 0.963 | pass / ✗ / 0.963 |
| tbl-cell-add-table.feature:7 | assertion_failure / ✗ / – | pass / ✗ / 0.988 |
| tbl-cell-props.feature:52 | pass / ✗ / 0.993 | pass / ✗ / 0.993 |
| tbl-col-props.feature:17 | pass / ✗ / 0.982 | pass / ✓ / 1.0 |
| tbl-merge-cells.feature:42 | assertion_failure / ✗ / – | pass / ✗ / 0.985 |
| tbl-row-props.feature:53 | pass / ✗ / 0.981 | pass / ✗ / 0.981 |
| tbl-style.feature:18 | assertion_failure / ✗ / – | assertion_failure / ✗ / – |
| txt-add-break.feature:6 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| txt-font-color.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |

### python-docx-c03 (n=21)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| api-open-document.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| blk-add-paragraph.feature:6 | pass / ✗ / 0.994 | pass / ✗ / 0.989 |
| blk-iter-inner-content.feature:17 | pass / ✗ / 0.991 | pass / ✓ / 1.0 |
| doc-add-page-break.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-add-section.feature:16 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-add-table.feature:7 | assertion_failure / ✗ / – | assertion_failure / ✗ / – |
| doc-settings.feature:18 | pass / ✗ / 0.098 | pass / ✗ / 0.098 |
| hlk-props.feature:43 | pass / ✗ / 0.928 | pass / ✗ / 0.928 |
| num-access-numbering-part.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| par-access-inner-content.feature:7 | pass / ✓ / 1.0 | pass / ✗ / 0.939 |
| par-access-parfmt.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| par-clear-paragraph.feature:7 | pass / ✗ / 0.986 | pass / ✗ / 0.986 |
| pbk-split-para.feature:12 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| run-add-content.feature:11 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| sty-access-parfmt.feature:7 | pass / ✗ / 0.955 | pass / ✗ / 0.955 |
| sty-add-style.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| sty-latent-props.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| tab-access-tabs.feature:7 | pass / ✗ / 0.981 | pass / ✗ / 0.981 |
| tbl-add-row-or-col.feature:7 | assertion_failure / ✗ / – | pass / ✗ / 0.93 |
| tbl-props.feature:43 | assertion_failure / ✗ / – | pass / ✗ / 0.977 |
| txt-font-props.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |

### python-docx-c04 (n=21)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| blk-add-table.feature:6 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| cmt-mutations.feature:33 | pass / ✗ / 0.951 | pass / ✗ / 0.951 |
| cmt-props.feature:12 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-add-heading.feature:14 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-add-paragraph.feature:19 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-add-picture.feature:21 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-comments.feature:8 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-coreprops.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| hdr-header-footer.feature:79 | pass / ✗ / 0.993 | pass / ✗ / 0.993 |
| par-add-run.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| par-alignment-prop.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| par-style-prop.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| run-add-picture.feature:14 | pass / ✗ / 0.885 | pass / ✗ / 0.878 |
| shp-inline-shape-access.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| sty-access-latent-styles.feature:13 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| sty-latent-add-del.feature:7 | pass / ✗ / 0.992 | pass / ✗ / 0.992 |
| tab-tabstop-props.feature:17 | pass / ✗ / 0.985 | pass / ✗ / 0.985 |
| tbl-cell-access.feature:18 | assertion_failure / ✗ / – | assertion_failure / ✗ / – |
| tbl-item-access.feature:6 | assertion_failure / ✗ / – | assertion_failure / ✗ / – |
| txt-add-break.feature:12 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| txt-parfmt-props.feature:136 | pass / ✗ / 0.08 | pass / ✗ / 0.08 |

### python-docx-c05 (n=21)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| api-open-document.feature:13 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| blk-iter-inner-content.feature:22 | pass / ✗ / 0.99 | pass / ✗ / 0.99 |
| doc-access-collections.feature:12 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-settings.feature:28 | pass / ✗ / 0.151 | pass / ✓ / 1.0 |
| par-access-inner-content.feature:30 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| run-access-inner-content.feature:23 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| run-add-content.feature:6 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| run-char-style.feature:18 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| run-enum-props.feature:19 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| sct-section.feature:30 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| shp-inline-shape-size.feature:10 | pass / ✗ / 0.992 | pass / ✗ / 0.92 |
| sty-style-props.feature:84 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| tab-access-tabs.feature:17 | pass / ✗ / 0.98 | pass / ✗ / 0.98 |
| tbl-add-row-or-col.feature:15 | assertion_failure / ✗ / – | assertion_failure / ✗ / – |
| tbl-cell-props.feature:29 | pass / ✗ / 0.221 | pass / ✗ / 0.986 |
| tbl-col-props.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| tbl-merge-cells.feature:18 | assertion_failure / ✗ / – | pass / ✗ / 0.991 |
| tbl-props.feature:19 | assertion_failure / ✗ / – | pass / ✗ / 0.977 |
| tbl-row-props.feature:7 | pass / ✗ / 0.981 | pass / ✗ / 0.981 |
| tbl-style.feature:7 | assertion_failure / ✗ / – | pass / ✓ / 1.0 |
| txt-font-color.feature:19 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |

### python-docx-c06 (n=18)

| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |
|---|---|---|
| cmt-mutations.feature:50 | pass / ✗ / 0.906 | pass / ✗ / 0.906 |
| cmt-props.feature:27 | pass / ✗ / 0.895 | pass / ✗ / 0.895 |
| doc-add-heading.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-add-paragraph.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| doc-add-picture.feature:14 | pass / ✗ / 0.995 | pass / ✗ / 0.871 |
| doc-add-section.feature:7 | pass / ✗ / 0.993 | pass / ✗ / 0.993 |
| doc-add-table.feature:16 | assertion_failure / ✗ / – | pass / ✓ / 1.0 |
| doc-comments.feature:28 | pass / ✗ / 0.923 | pass / ✗ / 0.923 |
| doc-coreprops.feature:13 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| hdr-header-footer.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| hlk-props.feature:27 | pass / ✗ / 0.939 | pass / ✗ / 0.939 |
| pbk-split-para.feature:22 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| sty-access-latent-styles.feature:7 | pass / ✓ / 1.0 | pass / ✓ / 1.0 |
| sty-latent-props.feature:41 | pass / ✗ / 0.054 | pass / ✗ / 0.054 |
| tbl-cell-access.feature:6 | assertion_failure / ✗ / – | pass / ✓ / 1.0 |
| tbl-item-access.feature:21 | assertion_failure / ✗ / – | assertion_failure / ✗ / – |
| txt-font-props.feature:122 | pass / ✗ / 0.248 | pass / ✗ / 0.248 |
| txt-parfmt-props.feature:23 | pass / ✗ / 0.231 | pass / ✗ / 0.888 |


## Hạn mức ChatGPT Plus
- **21:04 ngày 18/11: dùng 1 lượt "Full reset (Weekly + 5 hr)"** (lượt hết hạn 1/12; còn 2 lượt, hết hạn 2/12 và 13/12). Lượt reset cũng đặt lại mốc khung tuần: **reset tuần tiếp theo là 21:04 ngày 25/11**.
- Sau reset, khoảng 58 lượt python-docx dùng hết khung 5 giờ (11% → 99%) và 15% khung tuần: **khoảng 1,7% khung 5 giờ và 0,26% khung tuần mỗi lượt**, cao hơn ước tính trước (0,5%). Khung 5 giờ, không phải khung tuần, là giới hạn khi sinh liên tục.
- 15:42: lần chạm hạn mức 5 giờ đầu tiên. Cơ chế cách ly chạy đúng: instance bị chặn được ghi vào `quota_events.tsv`, không tính là lỗi sinh test, và được sinh lại. Đã sửa lỗi `rate_limits` rỗng khiến script chờ mặc định 30 phút.

## Tiếp theo
- E1+ (A so với A+), các lượt lặp, E2 theo PLAN §5. Khung tuần hiện tại (đến 25/11 21:04) còn khoảng 84%.

## Việc còn mở
- `quota.tsv` chưa ghép được một số phiên Codex với instance (một phần do dừng chunk c04 giữa chừng). Sẽ đối soát trước khi tính mức tốn trung bình cho báo cáo.
- Sau E1 còn E1+ (A+), các lượt lặp và E2 theo PLAN §5.
