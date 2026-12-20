# Biên bản thử bộ kiểm chứng V1.0 trên máy sạch

Người thử: Đinh Thuỳ Anh (không viết mã công cụ, không viết tài liệu cài) · Ngày: CN 20/12/2026, khoảng 11:10–11:18 · Việc trong `work/WS1-hoang/ke-hoach-nop-cuoi.md`: "Cài trên máy sạch, chạy với dữ liệu mới. Người thử không phải người viết", hạn 12:00 CN 20/12.

## Kết luận

**Cài và chạy được theo đúng `INSTALL.md` (cách 1, venv), không vướng chỗ nào.**

- 52/52 test OK.
- 3/3 kịch bản mẫu PASS.
- Đầu vào mới cho kết quả đúng như dự kiến trước khi chạy.

Không phải sửa lệnh nào, không phải đặt `TMPDIR`. Bản sửa lỗi symlink thư mục tạm trên macOS (#147) chạy được trên một máy Mac thật.

## Máy và phiên bản

| Mục | Giá trị |
|---|---|
| Máy | MacBook Air (macOS) của người thử; clone vào thư mục mới, venv mới, không dùng lại môi trường cũ |
| Python | 3.12.1 (hệ thống), venv mới tạo trong thư mục clone |
| Mã | `git clone --depth 1` nhánh `main` vào thư mục mới `~/thu-may-sach`, lúc đó ở commit `e3160215` (Merge PR #153) |
| Thư viện | Cài từ `Code/requirements.txt`: behave 1.3.3, colorama 0.4.6, cucumber-expressions 20.2.0, cucumber-tag-expressions 11.2.0, parse 1.22.4, parse_type 0.6.6, six 1.17.0 |
| Cách cài | Cách 1 (venv) của `INSTALL.md`. Không thử Docker |

## Các bước và kết quả

Log nguyên văn của Terminal ở `terminal_log.txt`, chưa sửa gì.

| Bước | Lệnh (theo `INSTALL.md`, `USAGE.md`) | Kỳ vọng | Kết quả |
|---|---|---|---|
| 1. Lấy mã | `git clone --depth 1 …` | clone được | Được, 53,55 MiB |
| 2. Cài | `python3 -m venv .venv`, `pip install -r Code/requirements.txt` | cài hết thư viện | Được, 7 gói. Chỉ có thông báo pip có bản mới, không ảnh hưởng |
| 3. Test | `python -B -m unittest test_gates test_behave_adapter` | `Ran 52 tests … OK` | `Ran 52 tests in 18.562s`, `OK` |
| 4. Ba kịch bản | `python -B run_demo.py --out /tmp/v1-demo` | 3 kịch bản PASS | `normal`: G4=warning (1 mutant sống), PASS. `boundary`: G4=no_warning (giết cả 2), PASS. `unknown`: G4=inconclusive (1 unknown), PASS |
| 5. Đầu vào mới | `python -B Code/run_review.py --trusted --project thu_moi/project --tests thu_moi/tests --manifest thu_moi/project/mutants.json --out /tmp/thu-moi` | xem mục dưới | Đúng như dự kiến |

## Đầu vào mới

`tao_dau_vao.py` tạo dự án nhỏ "phí giao hàng" trong `thu_moi/`. SHA-256 của tệp nguồn được tính trên chính máy chạy, nên không lệch ký tự xuống dòng.

- **Mã nguồn** (`shipping.py`): đến 2 kg thì 20; trên 2 kg thì 20 + 5 × (số kg − 2); giao nhanh thì nhân đôi.
- **Kịch bản:** một Scenario Outline với 3 dòng Examples: 1 kg thường → 20; 5 kg thường → 35; 3 kg nhanh → 50. **Cố ý không có ca ở đúng ranh giới 2 kg.**
- **Ba mutant:** `boundary-2kg` (`<= 2` → `< 2`), `rate-per-kg` (`5 *` → `4 *`), `express-double` (`fee * 2` → `fee + 2`).

**Dự kiến trước khi chạy:** baseline pass; `rate-per-kg` và `express-double` bị giết; `boundary-2kg` sống vì không có ca 2 kg; G4 báo cảnh báo.

**Kết quả thật:** `G2=pass G4=warning`. Có `rate-per-kg` killed, `express-double` killed, `boundary-2kg` survived; 1 survivor, 0 unknown, đánh giá 3/3 mutant (`k` mặc định 10, lớn hơn số mutant). Đúng như dự kiến: công cụ chỉ ra kịch bản thiếu ca biên, dù mọi scenario đều chạy qua.

Đầu vào này **có giới hạn**: dự án rất nhỏ, chỉ một tệp, mutant do người thử chọn. Nó chỉ cho thấy công cụ cài và chạy được trên dữ liệu mới, và báo đúng trong một trường hợp đã biết trước đáp án. Nó không đo công cụ tốt đến đâu trên dự án thật.

## Chỗ vướng và góp ý cho tài liệu

- Không có lỗi nào.
- Lần này `git clone` không hỏi đăng nhập. Máy chưa có quyền vào repo thì phải đăng nhập GitHub trước, `INSTALL.md` chưa nhắc điều này.
- `USAGE.md` ghi đúng định dạng `mutants.json`. Người không quen Python nên dùng một script sinh `mutants.json` như `tao_dau_vao.py`, thay vì tự chép mã băm.

## Chạy lại

Trên một máy có Python 3.10 trở lên, từ gốc một bản clone mới, sau khi cài theo cách 1 của `INSTALL.md`:

```sh
cp work/WS3-thuyanh/may_sach/tao_dau_vao.py . && python3 tao_dau_vao.py
python -B Code/run_review.py --trusted --project thu_moi/project --tests thu_moi/tests --manifest thu_moi/project/mutants.json --out /tmp/thu-moi
```

## Phần AI làm

- AI (Claude) soạn chuỗi lệnh theo `INSTALL.md`, viết `tao_dau_vao.py` và soạn biên bản này từ log Terminal.
- Thuỳ Anh tự gõ mọi lệnh trên máy mình và gửi log nguyên văn; AI không truy cập được máy đó.
- Thuỳ Anh đọc và duyệt biên bản.
