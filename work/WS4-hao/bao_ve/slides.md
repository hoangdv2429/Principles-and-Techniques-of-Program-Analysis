# Slide 1 – Bối cảnh: bộ phận cần biết đặc tả UT của công cụ có giúp test bắt lỗi không

**Bộ phận và công cụ**
- Một bộ phận phát triển phần mềm tại công ty đang phát triển **công cụ BA tạo sinh**: từ yêu cầu khách hàng (RF) viết BRD, SRS, thiết kế cơ bản, thiết kế chi tiết và **đặc tả UT**, IT, ST; các tài liệu nối với nhau bằng truy vết.
- Bước sau: agent lập trình đọc yêu cầu (kèm hoặc không kèm đặc tả UT) rồi viết test chạy trên mã nguồn.

**Câu hỏi của bộ phận → RQ4**
- Đặc tả UT có làm test do agent sinh bắt lỗi tốt hơn không, cái giá bao nhiêu, cần kiểm gì để tin một test đạt?
- Test đạt (Pass) chưa có nghĩa là bắt được lỗi (KillComplete).

**Nguồn và phạm vi**
- Một buổi phỏng vấn chung hai người; nội dung về công cụ chủ yếu từ P1, người phát triển chính [B]. Hỏi bổ sung 14/12: P1 trả lời [B §8], một thành viên nhóm làm tại bộ phận trả lời [H].
- Tài liệu và mã nguồn của bộ phận thuộc thoả thuận bảo mật → mọi kết quả là **đánh giá công cụ của bộ phận trên benchmark công khai**, không phải triển khai tại doanh nghiệp.

Nguồn: `work/WS4-hao/bao_cao/ch1.md` (1.1, 1.2, 1.6). Không có số.

# Slide 2 – TO-BE: chèn bộ kiểm chứng 4 cổng, giữ nguyên hai vòng review

![Hình 1.2. Quy trình đề xuất (TO-BE) với bộ kiểm chứng 4 cổng](../bao_cao/hinh/to_be.png)

- **Giữ nguyên** chuỗi tài liệu và luồng review cũ [B §5]. Kết quả cổng 1 (kiểm đặc tả UT) về vòng review tài liệu; cổng 2–4 (kiểm test) về vòng review UT code [B §5; H câu 3]. Cách chia này là nhóm đọc, **chưa được P1 xác nhận**.
- **Ai chạy:** cổng chạy tự động, TL xem kết quả [H câu 3]. **Ngoại lệ:** người phụ trách task thảo luận với team, kết luận và chịu trách nhiệm [H câu 2].
- **Ngưỡng:** P1 muốn **chặn** khi đặc tả chưa rõ hoặc có thể sai, chỉ **cảnh báo** khi nguồn chuẩn không bị ảnh hưởng [B §8 câu 1]. Nhóm giữ cổng 1 ở mức **gợi ý** (quyết định 15/12): luật UTQ-01 báo nhầm 51/153 trên mẫu gốc và **chưa rõ khả năng bắt trên dữ liệu mới** (mục 6.1.6). Cổng 2–4: cảnh báo.
- **Điều kiện đưa vào quy trình:** khách hàng đồng ý dùng quy trình mới [B §5].

Nguồn: `work/WS4-hao/khao_sat/to_be.md`, `ch1.md` (1.5); hình: `bao_cao/hinh/to_be.tikz`. Số 51/153: `work/WS1-hoang/cong1-cong-cu/cong1_ket_qua.md` (chương 6.1.6).

# Slide 3 – Case study DevBench: đặc tả UT từ PRD văn xuôi hỏng chủ yếu ở khâu nối

2 repo Java của DevBench (idcenter, java_heap), chọn theo độ rõ PRD; 52 ca UT của công cụ được dịch thành JUnit. *Mô tả.*

| Repo | Sinh | Biên dịch | **Nối** | Thực thi | **Đạt** |
|---|---|---|---|---|---|
| idcenter | 20 | 20 | 20 | 20 | 18 |
| java_heap | 32 | 32 | 20 | 20 | 20 |
| Cả hai | 52 | 52 | **40** | 40 | **38** |

- **Khâu hỏng chính là nối:** 12/52 ca (đều ở java_heap) đòi thành phần code không có; công cụ biến mục tiêu đo hiệu năng của PRD thành module chức năng.
- **2 ca trượt** nằm đúng ở mâu thuẫn của PRD (N hay 2N ID) mà công cụ **đã hỏi** ở bước SRS, nhưng đặc tả UT vẫn chốt một cách hiểu, không đánh dấu.
- 43/52 ca bám đúng PRD. Độ phủ dòng tăng 19,8 điểm (idcenter) và 27,0 điểm (java_heap); **chưa chấm mutation**, nên chưa biết test bắt lỗi tới đâu.
- Giới hạn: 2 repo, một lượt công cụ; AI dịch và đề xuất nhãn, Hào duyệt, không có người thứ hai.

Nguồn: `work/WS4-hao/bao_cao/ch6_devbench.md` (mục 6.3); số do `bao_cao/so_lieu.py` sinh (`so_lieu.md`).

# Slide 4 – Đánh giá của bộ phận: người phát triển công cụ đánh giá bộ kiểm chứng

P1 xem gói kết quả lượt xác nhận và 2 ca chọn theo quy tắc ghi trước khi có kết quả, trả lời phiếu ngày 16/12. *Mô tả; ý kiến của một người.*

| # | Ý kiến về bộ kiểm chứng | Điểm (1–5) |
|---|---|---|
| L1 | Tin test đã qua các cổng hơn test sinh một lần | 5 |
| L2 | Báo cáo của các cổng hữu ích cho người review | 5 |
| L3 | Chi phí thêm của các cổng chấp nhận được | 4 |
| L4 | Có thể đưa vào quy trình của bộ phận | 5 |

- **Giữ cả 4 cổng** (M1): ý kiến của P1; lượt xác nhận chỉ đo cổng 2 và 4, nên không phải bằng chứng cho cổng 1 và 3.
- **Chặn khi đụng tới đặc tả, nguồn chuẩn**, cần người duyệt (M2), khớp [B §8 câu 1]; không nêu ngưỡng từng cổng.
- **L2 và chi phí:** P1 kỳ vọng cổng giúp truy lỗi nhanh, gián tiếp giảm token; số đo của lượt xác nhận: token sinh và sửa của nhánh có cổng **cao hơn khoảng 63%**.
- **L4 kèm điều kiện** (M3): cần có dự án sẵn sàng dùng quy trình AI.
- P1 cũng tự chạy lại CLI ngoại tuyến trên dữ liệu của lượt xác nhận: khớp 2/38 (G2) và 15/38 (G4) với số tham chiếu (mục 6.2; *kiểm tích hợp ngoại tuyến*, không phải bằng chứng hiệu quả).
- **Biên bản ký 18/12:** bộ phận tự đánh giá mức "đã hoặc đang áp dụng vào quy trình" từ 15/12. Phạm vi: chỉ **cổng 1** có mã trong công cụ (gợi ý); cổng 2–4 mới có đặc tả và đề xuất vị trí; PR ở repo công cụ **chưa gộp** (mục 8.5).
- Giới hạn: P1 phát triển công cụ, có lợi ích gắn với công cụ; một người, 2 ca, benchmark công khai; chưa có số đo hiệu quả trên dự án thật.

Nguồn: `work/WS4-hao/bao_cao/ch6_bg10.md` (mục 6.4); 2/38, 15/38: `work/WS6-viet/gates_offline/replay_p1/`, mục 6.2; phiếu chép nguyên ở `work/WS1-hoang/bg10/phieu_p1.md`; 63%: `work/WS6-viet/xac_nhan/ket_qua.md` (mục 4, 5); biên bản ký: `Confirmation/README.md`, mục 8.5.
