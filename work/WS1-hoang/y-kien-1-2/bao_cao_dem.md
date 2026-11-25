# Báo cáo đêm 25–26/11/2026 · ý kiến 1–2

AI máy chính ghi, theo uỷ quyền của Hoàng (kế hoạch mục 1a, 26/11 00:37). Giờ theo +07:00.

## Quyết định của Hoàng trước khi chạy (00:40–00:45, trong phiên)

- Đổi prompt bằng driver riêng trong `y-kien-1-2/` (thay `build_prompt` lúc chạy), không sửa `tools/` hay bản clone.
- Đổi **cả hai** câu "run and pass against the unmodified production code".
- Chặn chạy test bằng driver riêng: làm rỗng gói `behave` trong sandbox sinh test.
- Đầu ra thô để ở `~/r2t-work` và `~/.req2test/runs`. Chỉ commit phần cần thiết vào `y-kien-1-2/`, không ghi `results/`.
- Tách lỗi nối / lỗi oracle bằng luật (`phan_loai.py`). Nhãn do AI đề xuất, chưa duyệt.

## Nhật ký

| Giờ | Việc | Phiên Codex |
|---|---|---|
| 00:43 | Thư mục tạm cũ đã mất; dựng worktree `ws1-hoang` ở `~/r2t-work/wt-ws1`, cập nhật từ `main` (`61e1f25`) | 0 |
| 00:47:12 | Commit giao thức `91d5a36`, trước mọi lần sinh test | 0 |
| 00:47–00:50 | Chạy thử E2p: python-docx 1, algorand-sdk 1. E2pctrl: python-docx 1. Cả ba exit 0. Log phiên: prompt mới có mặt, câu cũ đã bỏ, gpt-6.1-sol high, view B. Mutant được `apply_mutant` gài; hàm này dừng nếu byte gốc lệch | 3 |
| 00:50 | Chạy thử B-norun lần 1 dừng trước khi gọi Codex: driver không tìm thấy `behave`, vì pack mount rootfs ở `/r2t-rt/rootfs/…`. Sửa đường dẫn, kiểm bằng `YK_DRY` | 0 |
| 00:51:39 | Commit `5b7dea6`: script chấm, phân loại, tính số (viết trước khi có số) | 0 |
| 00:51–00:52 | Chạy thử B-norun lần 2 (3 instance), cả ba exit 0, nộp 1 file. Log: driver làm rỗng `/r2t-rt/rootfs/usr/local/lib/python3.12/site-packages/behave`. Một phiên gọi `python -m behave` thì nhận `No module named behave`. Không phiên nào có dòng tổng kết scenario. Vẫn là view B ("nothing is hidden"). **Chặn kín** | 3 |
| 00:51–01:11 | Chạy thật: E2p python-docx 20/20, algorand-sdk 10/10; E2pctrl python-docx 20/20, algorand-sdk 10/10. Mỗi lô 1 vòng, không thử lại, không chạm hạn mức | 60 |
| 01:11 | B-norun (45) tự bắt đầu; chấm E2p, E2pctrl (`cham.sh`) | — |
| 01:11–01:20 | B-norun: **32/45** prediction. 13 instance bị chặn hạn mức 5 giờ (100%, hồi lúc 05:27; hạn mức tuần đã dùng 16%). `gen.py --max-resets 0` dừng theo mục 7, **không sinh lại**. Thiếu: run-access-inner-content:23, run-add-content:6, tbl-props:19, doc-add-section:7, pbk-split-para:22, hlk-props:27, doc-add-table:16, sty-latent-props:41, doc-add-heading:7, sty-access-latent-styles:7, doc-add-paragraph:7, doc-add-picture:14, cmt-mutations:50 | 45 (13 bị chặn) |
| 01:21 | Kiểm chặn kín trên log phiên (`tinh_y_kien_2.py phien`): 13/45 phiên có thử chạy test, **0 phiên chạy được** | 0 |
| 01:21 | Xếp chấm 32 prediction B-norun sau khi chấm E2p, E2pctrl xong | — |

| 01:11–04:36 | Chấm E2p (01:11–03:00) và E2pctrl (03:00–04:36). Riêng algorand-sdk mất 1,5 giờ mỗi lô | 0 |
| 04:37 | `tinh_y_kien_1.py`. Đối chiếu M1 và (a) bằng `e2_analysis.py --unlabeled` của Hiền: khớp. Xem tay 2 ca E2p bỏ sót, đề xuất nhãn vào `nhan_e2p.csv`. Commit `19c1af7` | 0 |
| 04:36–04:48 | Chấm 32 prediction B-norun; `tinh_y_kien_2.py`. Kiểm theo từng instance: Pass của B-norun trùng A ở cả 32 instance, nên KTC [0; 0] là thật. Viết `ket_qua.md` | 0 |

**Tổng phiên Codex: 111/130.** Gồm chạy thử 6 (E2p 2, E2pctrl 1, B-norun 3; lần thử B-norun đầu dừng trước khi gọi Codex), chạy thật E2p và E2pctrl 60, B-norun 45. Đếm theo file phiên trong `codex-home/sessions/2026/11/25/`, có thư mục làm việc ở `r2t-work/{yk-thu,E2p,E2pctrl,Bnorun}`.
| 00:53 | Xếp `bash chay.sh y2` (B-norun, 45) chạy sau khi y1 xong không lỗi | — |

## Còn chờ Hoàng

1. Có sinh nốt 13 instance B-norun sau 05:27 không (13 phiên, tổng sẽ là 124/130). Sinh nốt thì chạy `bash chay.sh y2` (tự bỏ qua instance đã có), `bash cham.sh Bnorun`, `python3 -B tinh_y_kien_2.py phien`, `python3 -B tinh_y_kien_2.py`.
2. Duyệt 2 nhãn trong `nhan_e2p.csv` (Hoàng hoặc Hiền), rồi chạy lại `tinh_y_kien_1.py` để M2 thành số chính thức.
3. Push nhánh `ws1-hoang` (worktree `~/r2t-work/wt-ws1`). Ghi ngoại lệ quy tắc 4 vào `DECISIONS.md`.

## Kiểm theo mục 8

- [x] Giao thức commit lúc 00:47:12 (`91d5a36`), trước lần chạy thật đầu tiên (00:51:46).
- [x] Chạy lại `tinh_y_kien_1.py`, `tinh_y_kien_2.py` ra đúng số trong `ket_qua.md`.
- [x] B-norun: 0 phiên chạy được test.
- [x] Chỉ sửa `work/WS1-hoang/y-kien-1-2/`.
- [x] Không có file đăng nhập hay token trong commit.
- [x] `ket_qua.md` ghi "1 lượt, sơ bộ" và tách phần quan sát chi tiết.
- [x] Tổng phiên 111 ≤ 130.
- [x] Chưa push.
