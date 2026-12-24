# Biên bản dựng Dockerfile

- **Người làm:** Đỗ Việt Hoàng (Claude Code trên máy chính). **Ngày:** 23/12/2026. Theo góp ý lần 3 của thầy, mục 5.
- **Đầu vào:** `Dockerfile` và `Code/` ở commit `87ee762` (PR #183, đã có bản sửa #182), từ một bản clone mới.
- **Kết quả** (`bien_ban.txt`, đầu ra thật):

| Bước | Kết quả |
|---|---|
| `docker build --no-cache --pull`, đúng lệnh `INSTALL.md`, không chỉnh gì | đạt, khoảng 8 giây (lớp nền `python:3.12-slim` đã có sẵn trên máy) |
| Ba kịch bản mẫu, không mạng | 3/3 PASS |
| Bộ test, không mạng | chạy 58 test: 57 đạt, 1 bỏ qua (image không có Git) |
| Đầu vào mới `hon_hop.feature`: Scenario Outline đứng trước Scenario thường | G2 `pass`, G4 `no_warning`, hai mutant đều bị diệt |

- **Giới hạn:** máy này đã từng dựng image khác, nên đây là bản dựng sạch không dùng cache, không phải một máy chưa từng cài gì. Đầu vào mới dùng lại dự án mẫu `Code/demo/project`.
- **Chạy lại:** các lệnh nằm trong `bien_ban.txt` và `INSTALL.md` cách 2.
- **Phần dùng AI:** Claude Code chạy lệnh và ghi biên bản.
