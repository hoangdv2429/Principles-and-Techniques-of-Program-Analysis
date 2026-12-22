# BG-07 · Quy trình TO-BE với bộ kiểm chứng 4 cổng

Người làm: Đoàn Chính Hào · Khung 07/12/2026; điền từ biên bản 11/12/2026 · AI (Claude Code) soạn khung từ tài liệu trong repo và điền các ô có trong biên bản, theo yêu cầu của Hào; Hào duyệt.

**Nguồn.** [B] biên bản phỏng vấn ẩn danh `work/WS1-hoang/phong_van/bien_ban_phong_van.md` (một buổi chung 09/12/2026, nội dung về công cụ chủ yếu từ P1, người phát triển chính công cụ). [S1] slide báo cáo tiến độ lần 1, slide 4 (vòng review). Hàng "kỹ thuật", "công cụ" và "bằng chứng hiện có" lấy từ tài liệu đã có trong repo, không từ phỏng vấn. Số liệu không chép vào đây, chỉ dẫn nguồn.

**Biên bản trả lời ở mức cả bộ kiểm chứng, không theo từng cổng** [B §5]: cả 4 cổng đều hữu ích; TL chạy; kết quả đi ngược theo luồng review cũ; điều kiện đưa vào quy trình là khách hàng đồng ý. Ô nào biên bản không nói thì ghi "không có (biên bản không nêu)", không suy đoán. **Cập nhật 14/12** theo trả lời 7 câu hỏi bổ sung: ô "ngưỡng chặn" theo P1 [B §8 câu 1]; ô "xử lý ngoại lệ" và "ai chạy" theo Hoàng [H câu 2, 3] (`work/WS1-hoang/phong_van/tra_loi_bo_sung_H_14-12.md`), **không phải lời P1**.

Mỗi cổng ghi đúng các mục `BAN_GIAO.md` BG-07 yêu cầu: ai chạy, công cụ, ngưỡng chặn, kết quả đi đâu, xử lý ngoại lệ, cách bộ phận nghiệm thu. Cổng đánh số theo thứ tự trên thang kết quả, từ trái sang phải (`work/WS1-hoang/m2/dan_y_m2.md` mục 20). Đặt cạnh hình AS-IS của Lưu (`work/WS5-luu/hien_trang/as_is.md`; đối chiếu ở [`doi_chieu_as_is.md`](doi_chieu_as_is.md)).

## Luồng TO-BE

```mermaid
flowchart LR
    RF[RF<br/>yêu cầu khách hàng] --> BA[Công cụ BA tạo sinh<br/>BRD, SRS, BD, DD, đặc tả UT]
    BA --> C1{Cổng 1<br/>đặc tả}
    C1 -- ca đạt --> AG[Agent sinh test]
    C1 -- gợi ý cho người review --> RVD
    AG --> C2{Cổng 2<br/>nối}
    C2 -- lỗi nối --> AG
    C2 -- chạy được --> C3{Cổng 3<br/>assertion}
    C3 -- cờ test bị chỉnh theo code --> RVC
    C3 -- đạt --> C4{Cổng 4<br/>đạt → bắt lỗi}
    C4 -- mutant sống --> RVC
    C4 -- không cảnh báo --> RVC

    subgraph RVD[Review tài liệu: đặc tả UT]
        direction LR
        BAr[BA] --> BAL[BA lead]
        BAL --> TLd[TL]
        TLd --> KHd[Review với khách hàng]
    end
    subgraph RVC[Review UT code]
        direction LR
        DEV[Dev bước DD] ~~~ TST[Tester]
        TST ~~~ TLc[TL<br/>xem kết quả các cổng]
        TLc ~~~ KHc[Khách hàng]
    end
    RVD --> AG
    RVC --> NT[Đưa vào bộ test]
```

Hình theo [B §5] và trả lời bổ sung [H câu 3] (chép ở `work/WS5-luu/hien_trang/as_is.md`, mục "Trả lời bổ sung"; [H] là hiểu biết nội bộ của Hoàng, không phải lời P1). Biên bản ghi TL chạy bộ kiểm chứng [B §5]; trả lời bổ sung nói rõ hơn: cổng chạy tự động, TL xem kết quả ("human in the loop") [H câu 3, 14/12]. Kết quả các cổng đi theo luồng review cũ [B §5], và mỗi cổng theo vòng review của thứ nó kiểm: cổng 1 kiểm đặc tả UT, là tài liệu, nên đi theo vòng review tài liệu BA → BA lead → TL → khách hàng; cổng 2–4 kiểm test, tức UT code, nên đi theo vòng review UT code: dev của bước DD, tester, TL, khách hàng [H câu 3]. Nguồn không nêu thứ tự bốn người review UT code, nên hình nối họ bằng nét không mũi tên. Việc tách theo thứ cổng kiểm là cách nhóm đọc [B §5] cùng [H câu 3], không phải lời P1, và chưa được P1 xác nhận. Nhánh "lỗi nối → agent sinh lại" ở cổng 2 lấy từ thiết kế cổng của nhóm, không từ biên bản.

## Bảng TO-BE theo cổng

| Mục | Cổng 1 · đặc tả | Cổng 2 · nối | Cổng 3 · assertion | Cổng 4 · đạt → bắt lỗi |
|---|---|---|---|---|
| Kiểm cái gì | Đặc tả UT có kiểm được và bám yêu cầu gốc không | Test sinh ra có gọi đúng framework/API, chạy được không | Assertion có bị chỉnh cho khớp code hiện có (kể cả code sai) không | Test đạt có bắt được lỗi không |
| Kỹ thuật (từ repo) | Checklist và truy vết đặc tả UT với yêu cầu gốc; ca biên, ca lỗi đánh dấu "cần xác nhận" | Chạy thử test trong sandbox; luật tĩnh cho bẫy đã biết | Chỉ dẫn "kịch bản là chuẩn, code có thể sai"; cờ test bị chỉnh | Chấm mutation chọn lọc, báo mutant sống theo vùng code |
| Công cụ (từ repo) | Luật gợi ý UTQ-01 trong báo cáo chất lượng của công cụ BA tạo sinh (`work/WS1-hoang/cong1-cong-cu/`) | Pipeline lượt xác nhận BG-09 (`work/WS6-viet/xac_nhan/`) | Chỉ dẫn trong prompt của agent (`work/WS1-hoang/y1-mo-rong/`) | Chấm mutation trên máy chính (`work/WS1-hoang/bg09-may-chinh/`) |
| Ai chạy | Cổng chạy tự động, TL xem kết quả [B §5; H câu 3] | như cổng 1 | như cổng 1 | như cổng 1 |
| Ngưỡng chặn | P1 muốn **chặn** khi đặc tả có dấu hiệu chưa rõ hoặc có thể sai: dừng lại, người đủ thẩm quyền đọc và duyệt [B §8 câu 1]. Nhóm giữ mức **gợi ý** cho người review (Hoàng quyết 15/12, #96, `work/WS1-hoang/cong1-cong-cu/README.md`), vì luật UTQ-01 báo nhầm khoảng một phần ba số cảnh báo trên mẫu gốc (51/153) và khả năng bắt trên feature khác chưa đo được: lần đo 50 ca ngoài mẫu (17/12) không có ca nào không kiểm được, luật báo 1 ca và ca đó là báo nhầm; đo lại 109 ca đặc tả sinh lại của hai feature đã dùng khi chọn luật (20/12) thì luật bắt 108/109 (mục 6.1.6; sửa 19/12 theo #54, 22/12 theo phép đo 109 ca). Chỉ chuyển sang chặn khi đo trên feature khác cho thấy luật bắt được ca không kiểm được mà ít báo nhầm | Chỉ **cảnh báo** khi nguồn chuẩn (đặc tả, kịch bản) không bị ảnh hưởng, vì có harness ngăn sai sót lan rộng [B §8 câu 1]. Cổng 2 sửa test, không đổi kịch bản hay giá trị mong đợi, nên theo ý này là cảnh báo (nhóm áp dụng) | như cổng 2 (nhóm áp dụng). Riêng cờ test bị chỉnh theo code: nếu cho thấy đặc tả có thể sai thì theo P1 nên chặn [B §8 câu 1]; nhóm vẫn để cảnh báo, cùng lý do giữ cổng 1 ở mức gợi ý | như cổng 2 (nhóm áp dụng); khớp đề xuất cảnh báo khi có mutant sống (BAN_GIAO BG-08) |
| Kết quả đi đâu | Ngược theo luồng review cũ [B §5], vòng review tài liệu: BA → BA lead → TL → review với khách hàng [B §5] | Luồng review cũ [B §5], vòng review UT code: dev bước DD, tester, TL, khách hàng [H câu 3] | như cổng 2 | như cổng 2 |
| Xử lý ngoại lệ | Khi cổng báo sai hoặc người dùng không đồng ý: người phụ trách task thảo luận với team, đưa ra kết luận và chịu trách nhiệm với task [H câu 2] | như cổng 1 | như cổng 1 | như cổng 1 |
| Nghiệm thu của bộ phận | Có bước review của BA [B §5]; điều kiện đưa vào quy trình: khách hàng đồng ý dùng quy trình sản xuất mới [B §5] | như cổng 1 | như cổng 1 | như cổng 1 |
| Ý kiến của bộ phận | Cả 4 cổng đều hữu ích để đánh giá chất lượng bộ UT đã sinh [B §5] | | | |
| Bằng chứng hiện có | `work/WS1-hoang/quan_sat/cong1.md` và `work/WS1-hoang/cong1-cong-cu/` (*sau khi xem số*, trần lợi ích); case study DevBench: câu hỏi mở của công cụ không được mang xuống đặc tả UT (`work/WS4-hao/bao_cao/ch6_devbench.md`, *sau khi xem số*) | `quan_sat/cong2_algorand.md`, `quan_sat/sua_context_table.md` (*sau khi xem số*); xác nhận trên dữ liệu mới ở BG-09 | `work/WS1-hoang/y1-mo-rong/` (theo giao thức) | `quan_sat/cong4.md` (*sau khi xem số*: cách đo ghi trước nhưng chạy trên dữ liệu cũ, chỉ mô tả; `EXPERIMENTS.md`); xác nhận ở BG-09 |

Khi chép số vào báo cáo: số của cổng 1, cổng 2 (R2b) và sửa `context.table` ghi là *trần lợi ích sau khi xem số* (BAN_GIAO mục 6); số cổng 4 và cổng 2 trên dữ liệu mới lấy từ kết quả BG-09.

## So với AS-IS

| AS-IS (`work/WS5-luu/hien_trang/as_is.md` và biên bản) | TO-BE |
|---|---|
| Không có bước kiểm riêng đặc tả UT với điều kiện nghiệm thu [B §4] | Cổng 1 kiểm đặc tả trước khi sinh test, gợi ý cho người review |
| Tin test dựa vào chạy đạt và độ phủ [B §2 câu 5] | Cổng 3, 4 kiểm thêm assertion có bị chỉnh theo code không và test đạt có bắt lỗi không |
| Review tài liệu: BA lead, TL, khách hàng [B §4]; review UT code: dev bước DD, tester, TL, khách hàng [H câu 3] | Giữ nguyên hai vòng review; cổng chạy tự động, TL xem kết quả [B §5; H câu 3]; cổng 1 về vòng review tài liệu, cổng 2–4 về vòng review UT code |
| Lỗi lọt: edge case, lệch hiểu nghiệp vụ giữa module, phát hiện ở IT/ST rồi bổ sung ngược vào UT [B §2 câu 3] | Không đổi: bộ kiểm chứng kiểm từng test đơn vị, chưa nhắm tới lỗi giữa module (giới hạn). Vòng IT/ST không vẽ vào hình (Hào quyết 12/12) |

## Việc còn lại

- [x] Hào duyệt các ô đã điền từ biên bản (13/12/2026).
- [x] Sửa lệch với AS-IS bản 13/12 của Lưu (#47, rà soát sau #66): kết quả cổng 2–4 đi theo vòng review UT code [H câu 3], cổng 1 theo vòng review tài liệu (14/12/2026). Chờ P1 xác nhận qua câu hỏi bổ sung; P1 trả lời khác [H] thì sửa theo P1.
- [x] Hỏi bổ sung (gửi 14/12, [`cau_hoi_bo_sung.md`](cau_hoi_bo_sung.md) câu 1–3): P1 trả lời câu 1 (ngưỡng chặn, [B §8 câu 1]); Hoàng trả lời câu 2, 3 ([H]). Điền vào bảng 14/12/2026. Áp ngưỡng chặn của P1 vào từng cổng là nhóm áp dụng, ghi rõ trong ô.
- [ ] Lưu kiểm lại hai hình AS-IS và TO-BE sau bản này (#47).
- [x] Đối chiếu chữ dùng cho cổng với `work/WS7-duy/dong_gop.md` (BG-04, gộp #43 ngày 13/12): file đó gọi cổng theo số (cổng 1, 2, 4; "bộ kiểm chứng 4 cổng"), cổng 1 là bỏ ca UT `khong_kiem_duoc`, khớp "cổng 1 · đặc tả" ở đây; không có tên nào lệch.
