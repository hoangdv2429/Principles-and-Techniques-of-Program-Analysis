# Lời nói bảo vệ cho các slide dựng theo khung lần 1

BG-19 (#54). File này chỉ chứa lời nói của Hoàng và của những slide mà khung lần 1 có nhưng phần của từng bạn chưa có, hoặc phải gộp hai slide. Slide nào không có ở đây thì `ghep_slide.py` chép nguyên lời nói trong `loi_noi.md` của người trình bày. Dòng `Soạn từ:` ghi nguồn; người trình bày đọc lại và sửa theo cách nói của mình. Phần trong `{…}` lấy từ `data.json` và `bien_ban.json`.

### trang_bia

Em chào thầy và các bạn. Nhóm M3 xin bảo vệ tiểu luận đề tài 1TT: sinh test từ yêu cầu bằng LLM agent, đặc tả UT và code giúp gì.

### noi_dung

Bài trình bày giữ khung năm phần như các lần báo cáo trước: bài toán, câu hỏi và cách giải quyết, cơ sở lý thuyết, kết quả, và kết luận cùng kế hoạch.

### hien_trang_quy_trinh

Soạn từ: lời nói slide 1 và 2 của Lưu, rút gọn.

Em là Lưu. Tài liệu đi từ yêu cầu khách hàng qua BRD, SRS, thiết kế cơ bản, rồi thiết kế chi tiết kèm đặc tả UT. Mỗi tài liệu qua review của BA lead, trưởng nhóm và khách hàng, xong mới sang bước sau. UT code do người làm kết hợp với AI viết, và có vòng review riêng.

Về số liệu, công cụ đang dùng ở một dự án nội bộ. Viết đặc tả UT mất ba đến tám ngày công cho mỗi feature của một module. Khoảng mười phần trăm ca UT bị sửa khi review, số này là ước lượng. Thời gian viết UT code thủ công và lỗi lọt qua UT thì bộ phận không có số.

Điểm quan trọng nhất: không có bước nào kiểm riêng đặc tả UT so với điều kiện nghiệm thu. Đó là chỗ bộ kiểm chứng của nhóm chèn vào.

HỎI: Vì sao hai dòng không có số? → Bộ phận chưa đo. Nhóm ghi "không có", không ước đoán; bảng đủ năm dòng ở phụ lục.

### y_chinh

Soạn từ: trang Tóm tắt của báo cáo và Hình 1 (`work/WS1-hoang/hinh1/`).

Em là Hoàng. Trước khi vào chi tiết, em nói ngay ý chính của đề tài trong một câu: test do agent viết thường chạy đạt mà vẫn sót lỗi, và nếu cho test chạy thử trên code đúng và trên mười lỗi cài rồi để agent sửa, thì số test bắt được mọi lỗi còn lại tăng từ {kcn_c} lên {kcn_g} trên {n_bg09} cặp.

Hàng trên là vấn đề. Trong {n_e1} kịch bản, {pass1_a} test chạy đạt, nhưng chỉ {kc1_a} test bắt được mọi lỗi cần bắt. Hàng dưới là khi thêm hai cổng: cổng 2 chặn chỗ hao hụt thứ nhất, cổng 4 chặn chỗ thứ hai. Cái giá là thêm khoảng {token} phần trăm token.

Hai hàng là hai lượt chạy khác nhau, nên thầy so trong từng hàng, không so cột trên với cột dưới. Phần còn lại của bài giải thích vì sao có các con số này.

HỎI: Bộ kiểm chứng có bốn cổng, sao ở đây chỉ có hai? → Lượt xác nhận chỉ đo cổng 2 và cổng 4, nên nhóm không nói cổng 1 và cổng 3 làm tăng con số này. Cổng 1 đang ở mức gợi ý cho người review. Chỉ dẫn "kịch bản là chuẩn" của cổng 3 được đo riêng trên code có lỗi cài, ở phần kết quả RQ2.

### bon_rq

Soạn từ: lời nói slide 1 của Duy, bỏ phần kết quả vì các bạn trình bày ở phần 4.

Em là Duy. Nhóm đặt bốn câu hỏi trên cùng một thang: một test do agent sinh phải đi qua sinh, biên dịch, nối vào framework, chạy, rồi mới tới chỗ đạt, và cuối cùng là bắt được lỗi, mà nhóm đo bằng KillComplete.

RQ1 hỏi test hỏng ở khâu nào. RQ2 hỏi cho agent thấy code và dặn "kịch bản là chuẩn" thì thay đổi gì. RQ3 hỏi test đã đạt thì tin được tới đâu. RQ4 là câu hỏi của bộ phận: đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có giúp bắt lỗi tốt hơn không, và tốn bao nhiêu.

### du_lieu

Soạn từ: ghi chú slide 6 của lần 1, chương 4 của Duy, slide 3 của Lưu.

Để trả lời, cần dữ liệu có yêu cầu, mã và test thật. Nhóm chọn Req2Test-Bench làm benchmark chính: yêu cầu là kịch bản Gherkin, có mã, test của lập trình viên và mutant dựng sẵn để đo khả năng bắt lỗi. DevBench là case study, vì yêu cầu ở đó là PRD văn xuôi. Năm repo Java của DevBench đều build được, bốn mốt trên bốn mốt test gốc đạt; nhóm dùng hai repo.

Trên Req2Test-Bench, E1 có 180 instance, so sánh A+ dùng 45 instance, và lượt xác nhận bộ kiểm chứng dùng 38 cặp chưa từng dùng trước đó. Hạn chế: Gherkin chưa phải định dạng tài liệu của công ty, và model có thể đã thấy dữ liệu công khai.

HỎI: "Instance" là gì? → Một bài của benchmark: một scenario Gherkin, chữ ký các hàm cần kiểm và một view của dự án. Agent viết test cho scenario đó.

### quy_trinh

Soạn từ: ghi chú slide 8 của lần 1, giao thức BG-09.

Quy trình chạy là một pipeline năm tầng như đã báo cáo ở lần 1. REQ lấy kịch bản và chữ ký hàm. VIEW dựng nguồn thông tin theo nhánh: che code, mở code, hoặc thêm đặc tả UT. GEN để agent sinh test, mỗi instance đúng một lần. EVAL chạy trên mã đúng để tính Pass, rồi trên mutant để tính KillComplete. STAT so theo cặp và kiểm định.

Phần mới so với lần 1 là dải dưới cùng: ở nhánh có cổng, test sinh ra qua cổng 2 rồi cổng 4, mỗi cổng cho sửa tối đa một phiên. Cổng 4 chỉ cho agent thấy 10 mutant, và kết quả chính chỉ tính trên các mutant còn lại.

HỎI: Vì sao mỗi instance chỉ sinh một lần? → Đúng giao thức @1 của benchmark, không sinh nhiều lần rồi chọn bản tốt nhất. Độ dao động được đo riêng bằng lượt lặp.

### phuong_phap_do

Soạn từ: ghi chú slide 9 của lần 1, chương 4 của Duy.

Chỉ số chính là KillComplete: test phải chạy đạt và diệt hết các mutant mà test của lập trình viên diệt được. Pass chỉ cho biết test chạy đạt trên mã đúng. Với bộ kiểm chứng, nhóm dùng KC_ngoài, chỉ tính trên các mutant mà agent chưa được thấy khi sửa. Với code có lỗi cài, nhóm đếm số test diệt đúng lỗi đã cài và số test trượt trên code đúng.

Thang kết quả bên phải cho biết test hỏng ở khâu nào. So sánh luôn theo cặp, và mỗi con số mang một trong ba nhãn bằng chứng.

### khai_niem

Soạn từ: ghi chú slide 10 của lần 1.

Em là Hiền, em trình bày phần cơ sở lý thuyết. Đề tài dựa trên bốn khái niệm của Chương 9. Oracle là cơ chế quyết định kết quả đúng hay sai; kỳ vọng của test phải lấy từ yêu cầu. Độ bao phủ đo phần mã được chạy, chưa phải phần được kiểm chứng. Kiểm thử đột biến là nền của KillComplete, và đánh giá độ đầy đủ so độ phủ với mutation score. Luận điểm chung: chạy đạt và phủ nhiều chưa đủ, phải đo khả năng bắt lỗi.

### ba_bai_goc

Soạn từ: ghi chú slide 11 của lần 1.

Ba bài gốc thầy giao cho nhóm ba luận điểm. Bài survey phân loại sinh test theo nguồn thông tin; nhóm kế thừa ý: chạy thử trên code giúp test chạy được nhưng làm oracle kém độc lập. Metamorphic Coverage chỉ ra độ phủ dòng không đo được phần code đã thực sự được kiểm chứng. NameRTS chọn test hồi quy qua tên định danh; nhóm kế thừa ý: tên trong test phản ánh ý định của test sát hơn độ phủ.

### thiet_ke_tu_bai_goc

Soạn từ: ghi chú slide 12 của lần 1, cập nhật theo RQ đã chốt 07/12.

Bảng này cho thấy nhóm dùng gì và không làm gì. Từ bài survey, biến thao tác là nguồn thông tin, thành các nhánh A, B và A+. Từ Metamorphic Coverage, lý do đo bằng mutant và cách so một cặp lần chạy, dùng cho RQ3. Từ NameRTS, cách liên kết test với code qua tên, thể hiện ở API F1. Cột cuối ghi rõ phần nhóm không thực hiện.

### khoang_trong

Soạn từ: lời nói slide 1 của Hiền, chương 2.

Nhóm tìm thêm tài liệu bằng sáu chuỗi truy vấn trên arXiv: 1.046 kết quả thô, bỏ trùng còn 527 bản ghi. Sàng theo tiêu chí viết trước rồi kiểm bản đăng, nhóm giữ lại 2 bài; cộng 7 bài bắt buộc và 3 bài chọn theo khoảng trống là 12 bài. Nhóm chỉ chạy được arXiv và Crossref.

Bốn mảng nghiên cứu dẫn tới bốn khoảng trống, tương ứng bốn câu hỏi. Riêng RQ1: test sinh từ yêu cầu chủ yếu được chấm bằng cú pháp, độ giống tài liệu hoặc cảm nhận; chưa ai phân tầng khâu hỏng.

### cai_tien

Sang phần kết quả. So với Req2Test-Bench gốc, nhóm có bốn cải tiến: cho agent thấy code, chỉ dẫn lấy kịch bản làm chuẩn, thêm đặc tả UT của công cụ BA, và bộ kiểm chứng kèm bước sửa. Mỗi cải tiến có một thí nghiệm riêng để kiểm; hai nhánh của mỗi phép so dùng cùng instance, cùng mutant, cùng cách chấm. Riêng A+ chạy khác máy và khác ngày với A, nên được đọc như mô tả. Cột cuối là kết quả, các bạn trình bày chi tiết ở những slide sau.

### bon_tra_loi

Em tóm lại bốn câu trả lời. RQ1: test hỏng chủ yếu ở khâu nối với API và framework, 72 trên 73 lượt trượt, không phải ở giá trị kỳ vọng. RQ2: thấy code giúp test chạy được nhiều hơn ở cả hai lượt, nhưng mức tăng KillComplete nhỏ hơn và từng lượt chưa đạt ngưỡng thống kê. RQ3: Pass chưa đủ, chỉ khoảng một nửa test đã đạt diệt hết mutant. RQ4: đặc tả UT một mình chưa vượt mức dao động; thêm bộ kiểm chứng thì tăng từ 15 lên 24 trên 38, theo giao thức viết trước, và tốn thêm token.

### doi_chieu

Đối chiếu với năm nội dung của hướng dẫn tiểu luận. Lần 1 nhóm mới xong hai nội dung đầu và một phần nội dung ba; đến nay cả năm đã xong. Nội dung cuối, báo cáo thực nghiệm tại công ty, có phiếu đánh giá của người phát triển công cụ và biên bản ghi nhận do trưởng bộ phận ký ngày {ngay_ky}.

### dong_gop

Soạn từ: bảng 3.2 của Duy, lời nói slide 2 của Hiền rút gọn.

Bốn đóng góp dự kiến ở lần 1 nay đã có số liệu. Một, lợi ích của việc thấy code đến chủ yếu qua việc được chạy test. Hai, nhãn của benchmark che khâu hỏng thật. Ba, chỉ dẫn lấy kịch bản làm chuẩn giúp bắt thêm lỗi cài, đổi lại có thêm test trượt trên code đúng. Bốn, cách đánh giá đặc tả UT bằng khả năng bắt lỗi, kèm bộ kiểm chứng bốn cổng.

Về triết lý, nhóm theo hậu thực chứng: mọi phép đo có sai số, nên đối chứng cặp, đổi một biến và lặp lại. Giả thuyết phải bác bỏ được: BG-09 ghi trước điều kiện p nhỏ hơn 0,05 và hiệu dương. Đăng ký trước để tách xác nhận khỏi thăm dò. Riêng bộ kiểm chứng theo Design Science: dựng, trình diễn rồi đo.

### bien_ban

Phần đóng góp cho bộ phận. Nhóm đã chuyển ba thứ: luật gợi ý cho đặc tả UT cùng đề xuất đặt cổng 2 đến 4, công cụ dòng lệnh của bộ kiểm chứng, và kết quả đánh giá. Người phát triển công cụ đã tự chạy lại công cụ dòng lệnh và ra đúng số của nhóm.

Ngày {ngay_ky}, trưởng bộ phận ký biên bản ghi nhận: xác nhận phạm vi thử nghiệm, {cau_muc_4}. Về khả năng áp dụng, bộ phận chọn mức "{kha_nang_thuong}". Biên bản xác nhận quá trình làm và phạm vi; nhóm chưa có số đo hiệu quả trên dự án thật, đó là bước tiếp theo.

HỎI: Bộ phận đang áp dụng phần nào, từ khi nào? → Chỉ nói những gì có căn cứ: công cụ BA tạo sinh đang dùng ở 1 dự án nội bộ (biên bản phỏng vấn 09/12); người phát triển công cụ đã tự chạy lại công cụ dòng lệnh của bộ kiểm chứng; luật gợi ý và đề xuất đặt cổng đã gửi PR, chủ repo công cụ quyết định gộp. Theo biên bản ký 18/12, bộ phận tính áp dụng từ 15/12/2026; chỉ cổng 1 có mã trong công cụ, ở mức gợi ý. Chưa có số đo trên dự án thật.

### ke_hoach

Bước tiếp theo là chạy với model khác, tách phần đóng góp của từng cổng, đo khả năng bắt của luật gợi ý trên dữ liệu mới, và đo trên module thật khi có thoả thuận về dữ liệu.

Ba giới hạn chính: một model và hai dự án mã nguồn mở, mutant là lỗi cài tự động chứ chưa phải lỗi thật; kết quả của bộ kiểm chứng là của cả quy trình, không tách được từng cổng; và ở bộ phận mới có một người chấm phiếu, cũng là người phát triển công cụ.

### cam_on

Phần trình bày của nhóm đến đây là hết. Em cảm ơn thầy và các bạn đã lắng nghe; nhóm xin nhận câu hỏi.
