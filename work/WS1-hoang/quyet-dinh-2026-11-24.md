# Quyết định của Hoàng, 24/11/2026

AI trên máy chính ghi theo lời duyệt của Hoàng. Tiếp nối `quyet-dinh-2026-11-23.md`.

## 1. AI máy chính soạn slide M2 của Hoàng và khung chung

Hoàng duyệt chiều 24/11.

- **Bối cảnh:** đến 14:44 ngày 24/11 (hạn slide), trên `main` mới có slide của WS3 và WS5. Hoàng phải ghép deck và tập dượt trước buổi M2 ngày 25/11.
- **Ngoại lệ mục "Máy chính" của `AGENTS.md`** (AI máy chính chỉ đóng gói lô chạy, chấm mutation, kiểm tra nhánh). Trong `work/WS1-hoang/m2/`, AI máy chính được:
  1. soạn slide và lời nói phần của Hoàng: mở đầu, kết quả E1, kết luận;
  2. viết `make_data.py` cho các số trên đó (quy tắc 10);
  3. làm khung slide dùng chung (`mau/`), `nguon_so.md` và script ghép deck (`ghep.sh`).
- **Giữ nguyên:**
  - AI máy chính không soạn slide hay lời nói cho thành viên khác.
  - `nguon_so.md` chỉ trỏ tới chỗ số đã có trên `main`, không viết diễn giải thay người trình bày.
  - Ai trễ slide thì theo `PHAN_CONG.md`: báo trong nhóm, ghi việc chuyển người vào file này, rồi mới làm.
- **Kết quả E1 ở phần của Hoàng:** trong `PHAN_CONG.md` không ai nhận trình bày kết quả E1 (B so với A). Hoàng nói phần này ngay sau thiết kế.

## 2. Công cụ dựng slide trên máy chính

- Máy chính không có LaTeX. Hoàng duyệt dùng Tectonic, một file chạy, không cần sudo.
- Vị trí cài: `~/r2t-work/tectonic/`. Không cài vào `tools/`, vì quy tắc 1 của `AGENTS.md` không cho sửa `tools/`.
- Do Hoàng tự tải và cài.

## 3. Thứ tự trình bày

Đề xuất ở `m2/nguon_so.md`, Hoàng chưa chốt. Chốt xong thì ghi vào đây và sửa `ORDER` trong `m2/ghep.sh`.
