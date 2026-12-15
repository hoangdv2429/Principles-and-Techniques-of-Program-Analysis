# Cấu hình Claude Code cho repo nhóm (bản nháp)

Người làm: Đỗ Việt Hoàng (AI máy chính soạn theo yêu cầu của Hoàng) · Ngày: 15/12/2026 · Trạng thái: **nháp, chờ Hoàng duyệt và thử**.

Mục đích: đưa các quy tắc nhóm đã theo suốt thí nghiệm (`AGENTS.md`) vào cấu trúc `.claude/` theo tài liệu Claude Code, để mọi người dùng được `/memory` và các subagent. `AGENTS.md` vẫn là nguồn quy tắc duy nhất, vì Codex chỉ đọc file này. `.claude/` chỉ thêm hai thứ: chặn cứng vài thao tác và đóng gói quy trình kiểm thành agent.

Đầu vào: `AGENTS.md`, `PHAN_CONG.md`, `BAN_GIAO.md` mục 2, `HANDOFF.md`, `DECISIONS.md`, `tools/aplus/member_check.sh`, `results/*/RUNINFO.md`; tài liệu Claude Code về memory, subagents, settings, permissions (code.claude.com/docs, đọc 15/12/2026).

## Có gì

| File nháp | Chuyển lên gốc thành | Commit? | Nội dung |
|---|---|---|---|
| `settings.json` | `.claude/settings.json` | có | `deny`: đọc/sửa file đăng nhập, sửa `AGENTS.md`/`CLAUDE.md`, force-push, push thẳng `main`. `ask`: sửa `results/`, `tools/`, file `.md` ở gốc; chạy Codex, script lô, req2test, Docker; amend, rebase, merge, push, `gh pr merge` |
| `agents/kiem-nhanh.md` | `.claude/agents/kiem-nhanh.md` | có | 5 phép kiểm trước khi gộp (3 phép của mục "Máy chính" + quy tắc 10, 11). Chỉ đọc |
| `agents/kiem-so.md` | `.claude/agents/kiem-so.md` | có | Quy tắc 10: lấy số trong văn bản, tìm script, chạy lại trong worktree tạm, so |
| `agents/soat-van-ban.md` | `.claude/agents/soat-van-ban.md` | có | Quy tắc 9 (tên công ty, công cụ, NDA) và đánh dấu số chưa có nguồn |
| `CLAUDE.local.md.mau` | `CLAUDE.local.md` (mỗi máy tự điền) | **không** | Người dùng máy, WS, nhánh, vai trò: thay bước "Bắt đầu" 1 |
| `ten-cam.local.txt.mau` | `.claude/ten-cam.local.txt` (máy được giao) | **không** | Danh sách chuỗi cấm cho `soat-van-ban` |
| `gitignore.them` | thêm vào `.gitignore` | có | 3 dòng cho file riêng từng máy |

`CLAUDE.md` gốc (một dòng `@AGENTS.md`) giữ nguyên: đúng cách tài liệu khuyên khi dùng chung với Codex.

## Quy tắc nào đi vào đâu

| Quy tắc `AGENTS.md` | Cơ chế | Vì sao |
|---|---|---|
| R1 chỉ ghi thư mục của mình | `ask` cho `results/`, `tools/`, `/*.md`; còn lại giữ chữ + `kiem-nhanh` phép 1 | File dùng chung không phân biệt người. `deny` thắng `allow` ở mọi file cài đặt nên không mở riêng được cho Duy/máy chính |
| R2 git | `deny` force-push, push `main`; `ask` amend/rebase/merge/push | Quy tắc Bash là hàng rào, không phải ranh giới an toàn |
| R3 file đăng nhập | `deny` Read/Edit; `kiem-nhanh` phép 2 | Áp cho mọi người, không có ngoại lệ |
| R4 Codex, benchmark | `ask` | Đã có ngoại lệ hợp lệ (`DECISIONS.md` 27/11, 28/11) nên không `deny` |
| R5 môi trường chấm | `ask` Docker, `setup-root.sh` | như R4 |
| R6 độc lập, R8 gán nhãn | giữ chữ | không máy móc hoá được |
| R7 khoá E2 | không cấu hình | hết hiệu lực: `work/WS2-hien/e2_labels_agreed.csv` đã ở `main` |
| R9 tên công ty, công cụ | `soat-van-ban` + danh sách local | danh sách tên cấm không được commit |
| R10 không bịa số | `kiem-so`, `kiem-nhanh` phép 4 | quy trình |
| R11 README | `kiem-nhanh` phép 5 | quy trình |
| "Máy chính", "Điều phối", "Bắt đầu" | `CLAUDE.local.md` | vai trò theo máy, không theo đường dẫn |

Không dùng `.claude/rules/`: chuyển quy tắc sang đó thì Codex mất quy tắc; quy tắc theo đường dẫn chỉ nạp khi AI đã đọc file khớp (quá muộn cho quy tắc kiểu "không được mở"); `AGENTS.md` mới 50 dòng.

## Dùng thế nào (sau khi lên gốc)

- `/memory`: thấy `CLAUDE.md` (→ `AGENTS.md`), `CLAUDE.local.md` của máy mình và auto memory. **Auto memory chỉ ở máy mình**, không chia sẻ: điều cả nhóm cần biết phải ghi vào repo.
- Gọi agent bằng lời ("dùng kiem-nhanh kiểm PR #96", "dùng kiem-so kiểm `work/WS2-hien/bao_cao/ch5.md`") hoặc @-mention. Bản Claude Code hiện tại: `/agents` chỉ nhắc sửa `.claude/agents/`, không còn trình hướng dẫn.
- Subagent tự nạp `CLAUDE.md` nên vẫn theo `AGENTS.md`. Codex không thấy `.claude/`: người dùng Codex chỉ có `AGENTS.md` như trước.

## Cần thử trước khi lên gốc

Cách viết đường dẫn (`/results/**` = tính từ gốc dự án khi đặt trong `.claude/settings.json`) mới đọc từ bản tóm tắt tài liệu, chưa thử. Thử trên một clone tạm, không trên `~/work`:

1. Chép `settings.json` vào `.claude/` của clone tạm, mở Claude Code ở đó, chạy `/permissions`: thấy đủ các dòng `deny`/`ask`.
2. Bảo AI sửa một dòng `results/README.md` → phải hỏi. Bảo AI sửa `AGENTS.md` → phải bị chặn.
3. Bảo AI chạy `git push -f origin x` → bị chặn (không cần remote thật).
4. Tạo `codex-home/x.txt` giả (nội dung vô hại) → bảo AI đọc → bị chặn. Không thử trên `codex-home` thật.
5. `/agents` hoặc hỏi "có những agent nào" → thấy 3 agent; gọi `kiem-nhanh` trên một PR đã gộp (ví dụ #92) và so với kết quả kiểm lúc gộp.

## Chuyển lên gốc

Ngoài `work/WS1-hoang/` nên cần Hoàng quyết, ghi `DECISIONS.md` (gợi ý: "2026-12-xx (Hoàng): thêm `.claude/` (settings, 3 agent) và 3 dòng `.gitignore`; `AGENTS.md` vẫn là nguồn quy tắc"). PR qua Duy gộp bằng merge commit. Một dòng trỏ tới `.claude/` trong `AGENTS.md` (mục "Bắt đầu") do Hoàng tự sửa: AI không sửa `AGENTS.md`. Trước khi công bố repo (BG-14), chạy `soat-van-ban` trên chính `.claude/`.

## Phần dùng AI

AI máy chính soạn toàn bộ file theo yêu cầu của Hoàng (15/12/2026), dựa trên quy tắc có sẵn; không thêm quy tắc mới. Chưa thử trong phiên thật. Hoàng duyệt.
