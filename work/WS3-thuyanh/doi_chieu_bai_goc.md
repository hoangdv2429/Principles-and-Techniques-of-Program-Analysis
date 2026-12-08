# BG-17 · Đối chiếu KillComplete với bài Req2Test gốc theo từng dự án

Sinh bởi `doi_chieu_bai_goc.py`. Loại bằng chứng: **mô tả**.

## Vì sao cần đối chiếu

Nhánh A của nhóm đạt KillComplete 47,8% (E1 lượt 1), còn bài gốc báo 31,3% cho Codex/Sol ở view Target-hidden. Hai số này không so trực tiếp được: số của bài là **trung bình không trọng số trên 8 dự án**, còn nhóm chỉ dùng 2 dự án (python-docx, algorand-sdk).

## Số của bài gốc theo dự án (Codex/Sol, Target-hidden)

Bài không in số theo dự án; số dưới đây đọc từ toạ độ cột trong Hình 3 (hình vector, trang 13). Kiểm chứng: trung bình 8 dự án đọc từ hình là Pass@1 73.5%, KillComplete@1 31.3%, khớp số in trong bài (73.5%, 31.3%).

| Dự án | N (bài) | Pass@1 | KillComplete@1 |
|---|---|---|---|
| python-docx | 237 | 88.2% | 56.1% |
| Kapua | 330 | 70.0% | 47.0% |
| Algorand SDK | 111 | 78.4% | 45.9% |
| Sylius | 319 | 83.1% | 29.8% |
| coddy-agent | 274 | 76.6% | 23.7% |
| e-petitions | 98 | 69.4% | 23.5% |
| PrestaShop | 348 | 52.0% | 21.0% |
| CoreShop | 334 | 70.7% | 3.6% |

python-docx đứng thứ 1 và Algorand SDK đứng thứ 3 về KillComplete trong 8 dự án: hai dự án nhóm dùng đều nằm trong **3 dự án dễ nhất** với cấu hình này.

## So với nhánh A của nhóm trên cùng dự án

| Dự án | Bài gốc, Codex/Sol (Pass / KC) | Nhóm, E1 lượt 1 (Pass / KC) | Nhóm, E1r2 lượt 2 (Pass / KC) |
|---|---|---|---|
| python-docx | 88.2% / 56.1% | 85.4% / 49.6% (n = 123) | 86.2% / 49.6% (n = 123) |
| Algorand SDK | 78.4% / 45.9% | 93.0% / 43.9% (n = 57) | 93.0% / 50.9% (n = 57) |
| **Gộp 2 dự án** (bài: theo cỡ mẫu của nhóm) | 85.1% / 52.9% | 87.8% / 47.8% (n = 180) | 88.3% / 50.0% (n = 180) |

## Đọc kết quả

- Trên **cùng 2 dự án**, KillComplete của bài gốc (gộp theo cỡ mẫu của nhóm) là 52.9%; nhánh A của nhóm là 47.8% (lượt 1) và 50.0% (lượt 2). Tức là cấu hình của nhóm **không tốt hơn** bài gốc; khoảng cách 47,8% so với 31,3% đến từ việc chỉ dùng 2 dự án dễ.
- Khi trích 47,8% trong báo cáo, ghi kèm: "trên 2 dự án python-docx và algorand-sdk; bài gốc đạt 56.1% và 45.9% trên hai dự án này (31,3% là trung bình 8 dự án)".

## Giới hạn

- Số của bài đọc từ hình, không phải bảng số; độ chính xác theo toạ độ vẽ (đã kiểm bằng trung bình in trong bài).
- Nhóm dùng một phần instance của 2 dự án (180 trên 348 instance Target-hidden), không phải toàn bộ.
- Phiên bản khác nhau: bài dùng Codex CLI 0.157.1 với GPT-6 Sol; nhóm dùng Codex 0.161.0 với gpt-6.1-sol, reasoning high.
