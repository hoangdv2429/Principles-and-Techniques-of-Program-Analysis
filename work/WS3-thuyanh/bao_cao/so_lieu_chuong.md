# Số liệu cho chương 5.1 (A+) và chương 6 (A+, đặc tả UT)

Sinh bởi `bao_cao/so_lieu_chuong.py` từ dữ liệu gốc (danh sách nguồn ở đầu script). File này chỉ có số và nguồn; câu chữ của chương do Thuỳ Anh viết.

## 1. Pass và KillComplete trên 45 instance A+ mẫu vừa

Nhánh A và B lấy đúng các instance này từ E1 (lượt 1) và E1r2 (lượt 2). A+ lượt 1 là `Aplus2`, A+ lượt 2 là `Aplus2r2`. Loại bằng chứng: *theo giao thức* (nhánh và mẫu định trước); so sánh A với A+ là *mô tả* vì khác máy, tài khoản và ngày chạy.

| Chỉ số | Phạm vi | A lượt 1 | A lượt 2 | A+ lượt 1 | A+ lượt 2 | B lượt 1 | B lượt 2 |
|---|---|---|---|---|---|---|---|
| Pass | tất cả (45) | 37/45 = 82,2% | 36/45 = 80,0% | 37/45 = 82,2% | 34/45 = 75,6% | 42/45 = 93,3% | 42/45 = 93,3% |
| Pass | algorand-sdk (21) | 20/21 = 95,2% | 19/21 = 90,5% | 19/21 = 90,5% | 16/21 = 76,2% | 21/21 = 100,0% | 21/21 = 100,0% |
| Pass | python-docx (24) | 17/24 = 70,8% | 17/24 = 70,8% | 18/24 = 75,0% | 18/24 = 75,0% | 21/24 = 87,5% | 21/24 = 87,5% |
| KillComplete | tất cả (45) | 20/45 = 44,4% | 22/45 = 48,9% | 23/45 = 51,1% | 19/45 = 42,2% | 21/45 = 46,7% | 25/45 = 55,6% |
| KillComplete | algorand-sdk (21) | 11/21 = 52,4% | 11/21 = 52,4% | 11/21 = 52,4% | 8/21 = 38,1% | 10/21 = 47,6% | 13/21 = 61,9% |
| KillComplete | python-docx (24) | 9/24 = 37,5% | 11/24 = 45,8% | 12/24 = 50,0% | 11/24 = 45,8% | 11/24 = 45,8% | 12/24 = 50,0% |

### Cặp lệch (McNemar chính xác hai phía, chỉ để đọc chiều, không phải phép kiểm định đăng ký trước)

| Chỉ số | So sánh | Bên trái đạt, bên phải trượt | Bên trái trượt, bên phải đạt | p |
|---|---|---|---|---|
| Pass | A+ lượt 1 so với A lượt 1 | 1 | 1 | 1.000 |
| Pass | A+ lượt 1 so với A lượt 2 | 2 | 1 | 1.000 |
| Pass | A+ lượt 2 so với A lượt 1 | 1 | 4 | 0.375 |
| Pass | A+ lượt 2 so với A lượt 2 | 2 | 4 | 0.688 |
| Pass | A lượt 1 so với A lượt 2 | 1 | 0 | 1.000 |
| Pass | A+ lượt 1 so với A+ lượt 2 | 5 | 2 | 0.453 |
| KillComplete | A+ lượt 1 so với A lượt 1 | 4 | 1 | 0.375 |
| KillComplete | A+ lượt 1 so với A lượt 2 | 2 | 1 | 1.000 |
| KillComplete | A+ lượt 2 so với A lượt 1 | 3 | 4 | 1.000 |
| KillComplete | A+ lượt 2 so với A lượt 2 | 2 | 5 | 0.453 |
| KillComplete | A lượt 1 so với A lượt 2 | 0 | 2 | 0.500 |
| KillComplete | A+ lượt 1 so với A+ lượt 2 | 7 | 3 | 0.344 |

Hai dòng cuối mỗi chỉ số là **mức dao động giữa hai lượt cùng nhánh**: số instance đổi kết quả chỉ vì chạy lại. Khác biệt A+ so với A nhỏ hơn hoặc bằng mức này thì chưa phát hiện được tác dụng của đặc tả UT.

**Ngưỡng phát hiện với 45 instance.** McNemar chính xác trong trường hợp thuận lợi nhất cần tối thiểu 6 instance lệch cùng một chiều, 0 instance lệch chiều ngược lại, để đạt p < 0,05 (p = 0,0312; 5/0 cho p = 0,0625). 6/45 là 13,3 điểm phần trăm.

## 2. A+ pilot (13 instance, 3 feature)

| Chỉ số | A lượt 1 | A lượt 2 | A+ pilot |
|---|---|---|---|
| Pass | 7/13 = 53,8% | 8/13 = 61,5% | 7/13 = 53,8% |
| KillComplete | 3/13 = 23,1% | 5/13 = 38,5% | 3/13 = 23,1% |

## 3. Khâu hỏng của các lượt A+ trượt (cho mục 5.1)

Từ `work/WS2-hien/fail_causes.csv` (Hiền phân loại, Thuỳ Anh rà soát và đồng ý 73/73). Đã kiểm số dòng A+ khớp số lượt trượt trong `instances.jsonl`.

- Số lượt A+ trượt đã phân loại: 14 (pilot 6, mẫu vừa lượt 1: 8). 11 lượt trượt của mẫu vừa lượt 2 (`Aplus2r2`) chưa phân loại khi chốt số.
- Theo nhãn: `goi_sai_api` 14.
- Trong đó 9/14 lượt đã phân loại hỏng vì dùng `context.table` (biến behave tự đặt lại giữa các bước).

### 3b. 11 lượt trượt của A+ lượt 2, phân loại sau khi chốt số

Từ `work/WS4-hao/gop_y_lan3/A/phan_loai_11_luot.csv` (23/12: AI đề xuất, người duyệt ghi ở cột `duyet_boi`). Đã kiểm 11 dòng khớp đúng 11 instance trượt của `Aplus2r2`. Chưa gộp vào số 14 ở trên.

- Theo nhãn chốt: `goi_sai_api` 11.
- Người duyệt: Thuỳ Anh 11.

## 4. Nhãn 415 ca UT (`ut_codes.csv`)

| Nhãn | Pilot | A+ mẫu vừa | Tổng |
|---|---|---|---|
| `lap_examples` | 48 | 248 | 296/415 = 71,3% |
| `khong_kiem_duoc` | 38 | 69 | 107/415 = 25,8% |
| `ca_bien` | 0 | 11 | 11/415 = 2,7% |
| `mau_thuan` | 0 | 1 | 1/415 = 0,2% |
| `ca_loi` | 0 | 0 | 0/415 = 0,0% |
| Tổng | 86 | 329 | 415 |

- `khong_kiem_duoc` vì kiểm lệch đối tượng: 102/107 (đếm chữ "lệch đối tượng" trong `ly_do`).
- Đã duyệt: 415/415.
- Đồng thuận mã hoá (κ trước và sau thống nhất, số ca lệch): xem `agreement.md` (sinh bởi `agreement.py`).
- Nối nhãn với kết quả A+: xem `ut_vs_aplus.md` (sinh bởi `ut_vs_aplus.py`).

## 5. A+ lượt 2 bị chặn hạn mức (BG-18)

`results/Aplus2r2/quota_events.tsv`: 6 dòng `kind = quota`, 6 instance khác nhau, tức 6/45 instance bị chặn rồi sinh lại. Khớp số Duy chốt ở `EXPERIMENTS.md` (BG-18).

  - `algorand-sdk/features/unit/atomic_transaction_composer.feature:7`
  - `algorand-sdk/features/unit/v2algodclient_paths.feature:83`
  - `algorand-sdk/features/unit/v2algodclient_paths.feature:94`
  - `algorand-sdk/features/unit/v2algodclient_responses.feature:15`
  - `algorand-sdk/features/unit/v2algodclient_responses.feature:5`
  - `algorand-sdk/features/unit/v2algodclient_responses.feature:65`
