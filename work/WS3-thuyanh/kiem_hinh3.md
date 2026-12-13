# BG-17 · Kiểm lại Hình 3 trên ảnh (kiem_hinh3.py)

Dựng trang 13 của `Reference/pdf/04_qi2026req2test.pdf` thành ảnh 400 dpi, đo chiều cao cột Codex/Sol ở hàng Target-hidden theo pixel, quy về phần trăm bằng vạch 0 và vạch 100 của trục. Cách đo này độc lập với cách đọc toạ độ vector trong `doi_chieu_bai_goc.py`.

| Dự án | Pass@1 (ảnh) | KC@1 (ảnh) | Pass@1 (vector) | KC@1 (vector) | Chênh lớn nhất |
|---|---:|---:|---:|---:|---:|
| python-docx | 87,9% | 56,0% | 88,2% | 56,1% | 0,3 điểm |
| Algorand SDK | 78,2% | 45,7% | 78,4% | 45,9% | 0,2 điểm |

Một pixel ứng với khoảng 0,29 điểm phần trăm. Chênh dưới 0,5 điểm nghĩa là số đọc từ vector khớp với hình in trong bài.
