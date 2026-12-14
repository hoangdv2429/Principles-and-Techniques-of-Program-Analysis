# BG-10 · Gói gửi P1

- **Người làm:** Hào. **Ngày:** 14/12/2026 (lịch kéo sớm, #54; `work/WS1-hoang/bg10/quyet_dinh.md` mục 3b).
- **Đầu vào:** `work/WS6-viet/xac_nhan/ket_qua.md` (đã lên `main` qua #83, có đối chiếu của Duy #82); receipt máy chính `work/WS1-hoang/bg09-may-chinh/runs/`; candidate, đặc tả UT và task trong `work/WS6-viet/xac_nhan/bg09/`.
- **Quy tắc chọn ca:** `../README.md` mục "Quy tắc chọn ca", Hào duyệt 12/12, commit `8bfcb8e`, lên `main` qua #76 trước `ket_qua.md`.
- **Trạng thái (14/12, tối):** Việt đã kiểm kỹ thuật (#85, hai review): khớp số và ca, không sai lệch. Đã sửa theo review (mục dưới). Phần "Cải thiện quan sát được" của `02_so_lieu.md` chép từ `ket_qua.md` mục 5, **chờ #88 gộp rồi chạy lại `dung_goi.py`**; trước đó tệp chỉ có mục "Giới hạn và diễn giải".

## Tệp gửi P1

| Tệp | Nội dung | Cách có |
|---|---|---|
| `01_giai_thich.md` | Cổng 2, cổng 4, KC_ngoài là gì; các nhóm ca | viết tay (AI soạn nháp, Hào duyệt) |
| `02_so_lieu.md` | Số tổng hợp, chép nguyên từ `ket_qua.md`: mục 5 (cải thiện, giới hạn, chi phí) rồi bảng và đoạn của mục 2–4 | `dung_goi.py` |
| `chon_ca.md` | Số ca mỗi nhóm và ca minh hoạ | `chon_ca.py chon` |
| `ca_N1.md`, `ca_N3.md` | Mỗi ca: kịch bản, đặc tả UT, báo cáo cổng 2 và cổng 4, test hai nhánh | `dung_goi.py` |
| `../phieu_danh_gia.md` | Phiếu | Hào duyệt 12/12 |

Tệp làm việc, không gửi P1: `cap.tsv` (bảng từng cặp), `chon_ca.json`.

## Kết quả chọn ca

| Nhóm | Số ca | Ca minh hoạ |
|---|---:|---|
| N1 | 9 | `python-docx/features/txt-font-props.feature:62` |
| N2 | 0 | không có ca |
| N3 | 2 | `python-docx/features/txt-parfmt-props.feature:118` |
| N4 | NA | không xác định được: `ket_qua.md` mục 3 ghi chưa có nhãn hợp đồng scenario được duyệt, FDR = NA |

Theo quy tắc: nhóm rỗng ghi "không có ca", không lấy ca từ nhóm khác. N4 cần nhãn Việt duyệt; nếu Việt duyệt nhãn trước khi gửi thì chạy lại `chon_ca.py chon` với cột `canh_bao_gia_hop_dong` đã điền.

## Sửa theo review của Việt (#85, 14/12)

| Điểm | Sửa |
|---|---|
| 1. "báo đúng", "agent chưa thấy", cổng 2 | `01_giai_thich.md`: cảnh báo cổng 4 là theo benchmark; KC_ngoài tính trên mutant ngoài mẫu feedback (phiên sửa không nhận diff/kết quả), không nói "chưa từng thấy"; test trượt cổng 2 có thể do oracle. Mỗi tệp ca có mục "Lưu ý khi đọc" nói cùng ý |
| 2. N3 mutant sống sau sửa | `dung_goi.py`: sau lần sửa ghi "kết quả kiểm lại, không có thêm phiên sửa"; bước after-g2-g4 của ca không sửa cổng 2 ghi "test lần đầu (đã qua cổng 2, không phải sửa)" |
| 3. Thiếu bối cảnh FPR, NA, chi phí BA | `dung_goi.py` chép thêm nguyên hai đoạn của `ket_qua.md`: FPR trước sửa và FDR là NA, FPR cuối bằng 0 theo định nghĩa; chi phí BA dùng chung |
| 4. Sửa ở nguồn dựng gói | Mọi sửa của tệp sinh ra nằm trong `dung_goi.py`; gói sinh lại từ script |
| 5. Ca N1 | "Lưu ý khi đọc" của `ca_N1.md`: bản sửa đổi cách dựng dữ liệu thử; KC_ngoài tăng có thể đến từ đường thực thi rộng hơn, không tự chứng minh assertion nghiệp vụ chặt hơn |
| 6. N4 khi nhãn một phần | `chon_ca.py`: ghi số cặp đã duyệt / chưa duyệt, không đọc số đếm thành tổng số cảnh báo giả. Gói hiện tại toàn NA nên kết quả không đổi; kiểm lại trên dữ liệu giả, ca chọn không đổi |

Thêm theo yêu cầu của Hoàng (#83): `02_so_lieu.md` mở đầu bằng mục 5 của `ket_qua.md` (cải thiện, giới hạn và chi phí, câu kết), rồi mới tới bảng chi tiết. Đã thử phần chép này trên bản `ket_qua.md` của #88.

## Chạy lại (từ gốc repo)

```sh
python3 -B work/WS4-hao/pilot/chon_ca.py bang --ra work/WS4-hao/pilot/goi/cap.tsv
python3 -B work/WS4-hao/pilot/chon_ca.py chon --vao work/WS4-hao/pilot/goi/cap.tsv --ra work/WS4-hao/pilot/goi
python3 -B work/WS4-hao/pilot/dung_goi.py
```

Chạy thử trên dữ liệu giả (trước khi chạy trên kết quả thật, commit `1c4038f`):

```sh
python3 -B work/WS4-hao/pilot/chon_ca.py gia --ra work/WS4-hao/pilot/thu_gia
python3 -B work/WS4-hao/pilot/chon_ca.py chon --vao work/WS4-hao/pilot/thu_gia/cap_gia.tsv --ra work/WS4-hao/pilot/thu_gia/ket_qua_gia
```

## Đã kiểm

- Bảng từng cặp dựng từ receipt ra đúng các số của `ket_qua.md`: KC_ngoài control 15/38, gates 24/38; 9 cải thiện, 0 suy giảm; gates còn 2 cảnh báo cổng 4 cuối, đúng hai ID ghi ở `ket_qua.md` mục 3. Đây chỉ là kiểm khớp; số trong gói chép từ `ket_qua.md`, không lấy từ bảng này.
- Phép chọn trên dữ liệu giả được kiểm lại bằng một đoạn tính riêng: khớp số ca và ca chọn ở cả 4 nhóm.
- `dung_goi.py` dừng nếu gói có tên công cụ BA hoặc đường dẫn máy cá nhân (quy tắc 9). Đặc tả UT gốc có câu nêu tên công cụ; gói chỉ lấy các dòng `TC-UT-…`.

## AI

Ngày 14/12, Claude Code viết `chon_ca.py`, `dung_goi.py`, nháp `01_giai_thich.md` và README này theo quy tắc đã duyệt; Hào duyệt trước khi gửi Việt kiểm.
