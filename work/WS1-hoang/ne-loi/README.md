# Test chạy đạt mà bỏ sót lỗi khi agent thấy code có lỗi

- **Người làm:** Đỗ Việt Hoàng (máy chính). **Ngày:** 20/12/2026.
- **Loại bằng chứng:** *sau khi xem số*, ngoài giao thức của `../y1-mo-rong`. Chỉ mô tả, không kiểm định. Không gọi model, không chấm lại.
- **Dùng ở:** slide 4, 16, 24 và 26 của bài bảo vệ (hai số 55 và 15), câu hỏi dự kiến của slide 16.

## Câu hỏi

Ở thí nghiệm "kịch bản là chuẩn", agent thấy code có một lỗi cài sẵn. Giao thức đếm số cặp bắt được lỗi (M1) và số test trượt trên code đúng. Phần này đếm thêm nhóm còn lại: test chạy đạt trên code đúng nhưng không bắt được lỗi đã cài.

## Kết quả

320 cặp (đợt, instance) từ 173 instance; mỗi cặp có đúng một lỗi cài.

| Prompt | Bắt được lỗi | Đạt mà bỏ sót lỗi | Trượt trên code đúng |
|---|---:|---:|---:|
| Gốc (E2o) | 245 | **55** | 20 |
| "Kịch bản là chuẩn" (E2p) | 280 | **15** | 25 |

Cột đầu và cột cuối trùng với `../y1-mo-rong/ket_qua.txt`; script dừng nếu lệch.

**Vì sao gọi là "né lỗi"** (Hoàng duyệt cách gọi và các số trong mục này tối 20/12). "Né lỗi" là tên của hành vi: test chạy đạt, và sót đúng lỗi đang có trong code agent thấy. Tên này không nói agent cố ý. Hai mốc so:

| Cùng lỗi đó, test đạt mà sót | Số test |
|---|---:|
| Agent thấy code **đúng** (E1 nhánh B, lượt 1 / lượt 2) | 7/320 / 7/320 |
| Agent thấy code **có lỗi**, prompt gốc | 55/320 |
| Agent thấy code **có lỗi**, "kịch bản là chuẩn" | 15/320 |

| Cùng instance, cùng prompt (147 instance, hai đợt, mỗi đợt một lỗi) | Lỗi đang cài | Lỗi của đợt kia, không cài |
|---|---:|---:|
| Prompt gốc | 55/294 | 10/294 |
| "Kịch bản là chuẩn" | 15/294 | 10/294 |

**Từng cặp:** ở E1, nhánh B thấy code đúng. Test của hai lượt đó bắt đúng lỗi này ở 300 và 298 trên 320 cặp; cả hai lượt cùng bắt ở 289 cặp. Trong 289 cặp này, prompt gốc bỏ sót 45 (python-docx 14/184, algorand-sdk 31/105), prompt mới bỏ sót 8. 45 cặp đó thuộc 38 instance, 21 file feature.

## Chú thích của agent trong test (nhãn AI đề xuất, chờ Hoàng duyệt)

`binh_luan.csv` có 19 chú thích trích nguyên văn từ các test thuộc 55 ca bỏ sót:

| Nhãn | Nghĩa | Số ca |
|---|---|---:|
| `mo_ta_loi` | chú thích nói đúng hành vi của lỗi đã cài, rồi test đi đường khác | 15 |
| `di_vong` | test tránh hàm có lỗi hoặc đổi dữ liệu để qua, không nói hàm đó sai | 4 |

Ví dụ (`algorand-sdk/features/unit/v2algodclient_responses.feature:5`): "The no-argument execute() does not set the type used by body()."; test tự gán kiểu thay cho code.

Cột `duyet_boi` còn trống: chưa có nhãn nào được người duyệt, nên **chưa dùng số 15 và 4 ở slide, báo cáo hay bài báo**.

## Đọc đúng mức

- Không nói cả 55 ca đều là né: mức sót nền khoảng 7/320, và có 5 ca mà test sinh trên code đúng cũng sót ở cả hai lượt. Không nói agent cố ý; chú thích chỉ cho thấy có những ca agent nhận ra hành vi sai rồi viết test đi vòng.
- E1 nhánh B sinh ở đợt khác với thí nghiệm này. Mốc so cùng instance không vướng điểm đó, vì mỗi test được xét với cả hai lỗi: lỗi đang cài trong code agent thấy lúc sinh test đó, và lỗi của đợt kia.
- Prompt của cả hai nhánh yêu cầu test phải chạy đạt trên code đang có ("run and pass against the unmodified production code"), nên có động cơ để đi vòng.
- Lỗi cài là mutant, không phải lỗi thật. Một model, hai dự án.
- "Không ca nào chép lỗi" ở `../y1-mo-rong` nói về các test **trượt** trên code đúng. Nó không nói gì về 55 ca ở đây.

## Chạy lại (từ gốc repo, Python 3, không cần thư viện)

```sh
python3 -I -B work/WS1-hoang/ne-loi/dem_ne_loi.py           # ghi ket_qua.json, ca_bo_sot.csv
python3 -I -B work/WS1-hoang/ne-loi/dem_ne_loi.py --check   # so với tệp đã lưu; kiểm từng trích dẫn có nguyên văn trong test
```

**Đầu vào:** `../y1-mo-rong/runs/`, `mutants_1.json`, `mutants_2.json`, `ket_qua.txt`; `results/E1/runs`, `results/E1r2/runs` (nhánh B).

## Phần dùng AI

Claude Code viết script, chọn trích dẫn, đối chiếu từng chú thích với mã nguồn SDK và đề xuất nhãn. Hoàng duyệt nhãn (chưa làm) và quyết định dùng số nào; tối 20/12 đã duyệt tên gọi "né lỗi" và hai mốc so.
