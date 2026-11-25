# Phân tích ca · E1: phiên sinh test có chạy thử test không

Người làm: Đỗ Việt Hoàng · Ngày: 25/11/2026 · Trạng thái: **AI máy chính viết script, chờ Hoàng duyệt**

Theo ngoại lệ ở `../quyet-dinh-2026-11-25.md`, mục 1.

## Sản phẩm

| File | Nội dung |
|---|---|
| `chay_thu.py` | Script hai bước: `trich` (đọc log phiên Codex, chỉ chạy trên máy chính) và `dem` (đếm, ai cũng chạy được) |
| `phien_chay_thu.tsv` | 720 dòng, mỗi dòng một instance của E1 hoặc E1r2, nhánh A hoặc B: số phiên, tên file phiên cuối, `thu_chay`, `chay_duoc` |
| `chay_thu.md` | Bảng đếm do `dem` sinh ra; nguồn của các số trên slide |

Kết quả (gộp E1 và E1r2):
- Nhánh B: 218/218 phiên chạy được test thì đạt khi chấm. Cả 16/16 lượt trượt đều là phiên không chạy được test.
- Nhánh A: python-docx 0/246 phiên chạy được test. algorand-sdk 5/114; cả 5 đều báo lỗi khi chạy trong workspace, vì thân hàm đích bị che.

Đây là quan sát, không phải thí nghiệm: phiên tự chọn có chạy thử hay không. Slide chỉ được nói "gắn với", không nói "do".

## Đầu vào

- Log phiên Codex: `codex-home/sessions/**/rollout-*.jsonl` trên máy chính. **Không commit** (quy tắc 3 của `AGENTS.md`). Chỉ lấy các phiên có thư mục làm việc ở `r2t-work/E1*/gen/<A|B>/<chunk>/workspaces/<k>`.
- Ghép phiên với instance: `results/E1/E1-*.run_agent.log`, `results/E1r2/E1r2-*.run_agent.log`, nối số workspace với instance.
- Kết quả chấm: `results/E1*/runs/*/*/th/instances.jsonl`.

Định nghĩa `thu_chay` và `chay_duoc` ở đầu `chay_thu.py`. Tóm tắt: "chạy được" nghĩa là đầu ra trong phiên có tổng kết của behave với ít nhất một scenario đạt, trượt hoặc lỗi, hoặc dòng `Tests run` của Maven với ít nhất một test không bị bỏ qua. `--dry-run` không tính.

Với workspace có nhiều phiên (21 workspace, do chạy lại), script lấy phiên cuối. Lấy "phiên bất kỳ" thì số không đổi.

## Chạy lại

```sh
python3 -B work/WS1-hoang/phan-tich-ca/chay_thu.py trich   # chỉ máy chính; ghi lại phien_chay_thu.tsv
python3 -B work/WS1-hoang/phan-tich-ca/chay_thu.py dem     # mọi máy; ghi lại chay_thu.md
```

`dem` dừng nếu TSV thiếu instance nào của E1, E1r2 so với `instances.jsonl`.

## Phần dùng AI

AI máy chính (Claude Code, Claude Opus 5.5) viết `chay_thu.py` và chạy hai bước để sinh `phien_chay_thu.tsv`, `chay_thu.md`. Hoàng duyệt định nghĩa "chạy được" và câu chữ trước khi đưa lên slide.

Phân loại nguyên nhân lượt trượt không làm ở đây: đó là Việc 4 của Hiền (`PHAN_CONG.md`). Bảng này là đầu vào cho việc đó.

## Các script khác trong thư mục

Phân tích ca E1, E1+, E2 (24–25/11, phiên claude.ai của Hoàng, chưa commit): `e1_luot_truot.py`, `e1_dat_chua_kc.py`,
`paths_execute.py`, `e2_chinh_test.py`, `aplus_theo_feature.py`, `cong_cu_ba_duong_dan.py`, `repro_context_table.py`,
`tao_ket_qua.py`, `common.py`; đầu ra ở `ket_qua.md`. Mô tả, tóm tắt quan sát và bảng kiểm 7 suy đoán: `kiem_suy_doan.md`.
