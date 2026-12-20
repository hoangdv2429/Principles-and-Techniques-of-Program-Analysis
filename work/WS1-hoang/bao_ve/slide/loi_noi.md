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

Em là Hoàng. Trước khi vào chi tiết, em nói ngay ý chính của đề tài trong một câu: test do agent viết thường chạy đạt mà vẫn sót mutant, tức lỗi cài tự động; và nếu cho test qua hai cổng kiểm rồi để agent sửa, thì số test diệt hết các mutant còn lại tăng từ {kcn_c} lên {kcn_g} trên {n_bg09} cặp.

Hàng trên là vấn đề. Trong {n_e1} kịch bản, {pass1_a} test chạy đạt, nhưng chỉ {kc1_a} test đạt KC, tức diệt đủ mutant mà test của lập trình viên diệt được. Hàng dưới là khi thêm hai cổng và bước sửa: cổng 2 nhắm chỗ hao hụt thứ nhất, cổng 4 nhắm chỗ thứ hai. Mức tăng là kết quả chung, nhóm chưa đo riêng từng cổng. Cái giá là thêm ít nhất khoảng {token} phần trăm token.

Hai hàng là hai lượt chạy khác nhau, nên thầy so trong từng hàng, không so cột trên với cột dưới. Phần còn lại của bài giải thích vì sao có các con số này.

HỎI: Bộ kiểm chứng có bốn cổng, sao ở đây chỉ có hai? → Lượt xác nhận chỉ đo cổng 2 và cổng 4, nên nhóm không nói cổng 1 và cổng 3 làm tăng con số này. Cổng 1 đang ở mức gợi ý cho người review. Chỉ dẫn "kịch bản là chuẩn" của cổng 3 được đo riêng trên code có lỗi cài, ở phần kết quả RQ2.

### bon_rq

Soạn từ: lời nói slide 1 của Duy, bỏ phần kết quả vì các bạn trình bày ở phần 4.

Em là Duy. Nhóm đặt bốn câu hỏi trên cùng một thang: một test do agent sinh phải đi qua sinh, biên dịch, nối vào framework, chạy, rồi mới tới chỗ đạt, và cuối cùng là bắt được lỗi, mà nhóm đo bằng KillComplete.

RQ1 hỏi test hỏng ở khâu nào. RQ2 hỏi cho agent thấy code và dặn "kịch bản là chuẩn" thì thay đổi gì. RQ3 hỏi test đã đạt thì tin được tới đâu. RQ4 là câu hỏi của bộ phận: đặc tả UT của công cụ BA tạo sinh, trước và sau bộ kiểm chứng, có giúp bắt lỗi tốt hơn không, và tốn bao nhiêu.

### du_lieu

Soạn từ: ghi chú slide 6 của lần 1, chương 4 của Duy, slide 3 của Lưu.

Để trả lời, cần dữ liệu có yêu cầu, mã và test thật. Nhóm chọn Req2Test-Bench làm benchmark chính: yêu cầu là kịch bản Gherkin, có mã, test của lập trình viên và mutant dựng sẵn để đo khả năng bắt lỗi. DevBench là case study, vì yêu cầu ở đó là PRD văn xuôi. Năm repo Java của DevBench đều build được, bốn mốt trên bốn mốt test gốc đạt; nhóm dùng hai repo.

Trên Req2Test-Bench, E1 có 180 instance, so sánh A+ dùng 45 instance, chỉ dẫn "kịch bản là chuẩn" đo trên 320 cặp. Lượt xác nhận bộ kiểm chứng dùng 38 cặp chưa từng dùng trước đó, và đo chung cổng 2, cổng 4 với bước sửa. Hạn chế: 38 cặp này là instance mới nhưng vẫn của hai dự án cũ; Gherkin chưa phải định dạng tài liệu của công ty; model có thể đã thấy dữ liệu công khai.

HỎI: 38 cặp được chọn thế nào? → Chọn 40 instance theo mã băm trước khi có kết quả, trong phần chưa dùng của benchmark. Hai cặp bị bỏ ở cả hai nhánh vì công cụ BA chạm trần lượt gọi nên không có đặc tả UT.

HỎI: "Instance" là gì? → Một bài của benchmark: một scenario Gherkin, chữ ký các hàm cần kiểm và một view của dự án. Agent viết test cho scenario đó.

### thiet_ke

Soạn từ: lời nói slide 2 của Duy; thêm giới hạn của phép so A với B (góp ý soát slide 20/12).

Mỗi phép so ghép cặp trên cùng instance. Điều em muốn nói rõ ngay ở đây là mỗi phép so cho biết gì. Ở RQ2, nhánh B khác A ở hai chỗ cùng lúc: thấy code, và nhờ đó chạy được test. Vì vậy hiệu giữa A và B là của cả gói, nhóm không quy cho riêng việc thấy code. Nhóm có thử sơ bộ một ô trung gian, thấy code mà không chạy được test; ô còn lại, che code mà chạy được, thì chưa đo. Tương tự, nhánh có cổng gồm cổng 2, cổng 4 và bước sửa, đo chung.

Bảng dưới ghi cỡ mẫu, phép kiểm chính và loại bằng chứng. Cụm thống kê là file feature, vì các kịch bản cùng file không độc lập.

HỎI: Nhánh A có chạy được test không? → Agent ở nhánh A vẫn gọi được lệnh chạy, nhưng thân hàm bị che nên test dừng ở đó. Đếm trong log hai lượt E1: python-docx không phiên nào chạy được, algorand-sdk có 5 trên 114 phiên thử chạy và cả năm đều báo lỗi ở phần bị che.

### quy_trinh

Soạn từ: ghi chú slide 8 của lần 1, giao thức BG-09.

Quy trình chạy là một pipeline năm tầng như đã báo cáo ở lần 1. REQ lấy kịch bản và chữ ký hàm. VIEW dựng nguồn thông tin theo nhánh: che thân hàm, mở code và cho chạy test, hoặc thêm đặc tả UT. GEN để agent sinh test, mỗi instance đúng một lần. EVAL chạy trên mã đúng để tính Pass, rồi trên mutant để tính KillComplete. STAT so theo cặp và kiểm định.

Phần mới so với lần 1 là dải dưới cùng: ở nhánh có cổng, test sinh ra qua cổng 2 rồi cổng 4, mỗi cổng cho sửa tối đa một phiên. Cổng 4 chỉ cho agent thấy 10 mutant, và kết quả chính chỉ tính trên các mutant còn lại.

HỎI: Vì sao mỗi instance chỉ sinh một lần? → Đúng giao thức @1 của benchmark, không sinh nhiều lần rồi chọn bản tốt nhất. Độ dao động được đo riêng bằng lượt lặp.

### phuong_phap_do

Soạn từ: ghi chú slide 9 của lần 1, chương 4 của Duy; thêm mẫu số và giới hạn của KC.

Chỉ số chính là KillComplete, viết tắt KC. Một test đạt KC khi chạy đạt và diệt hết mutant tham chiếu, tức những mutant mà test của lập trình viên diệt được. Tỷ lệ KC lấy số instance đạt KC chia cho n, và test trượt tính là không đạt. Ở E1, n là 180 cho mỗi nhánh, không instance nào bị loại. Với bộ kiểm chứng, nhóm dùng KC_ngoài: bỏ mười mutant mà agent đã được thấy khi sửa.

KC là thước đo đại diện. Mutant là lỗi cài tự động, và KC bỏ qua những mutant mà chính test của lập trình viên không bắt được. Nhóm chưa đo trên lỗi thật, nên khi nói "bắt lỗi" ở các slide sau, xin hiểu là diệt mutant.

HỎI: Sao không dùng mutation score thường? → KC chặt hơn: sót một mutant tham chiếu là không đạt. Nhược điểm là mất thông tin mức độ, nên bản báo cáo có ghi thêm recall trung bình.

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

Sang phần kết quả. Hình trên là quy trình của benchmark gốc; các ô đỏ là chỗ nhóm thay đổi. Một, cho agent thấy code và chạy được test. Hai, thêm đặc tả UT của công cụ BA. Ba, chỉ dẫn lấy kịch bản làm chuẩn. Bốn, cho test qua cổng 2, cổng 4 và bước sửa.

Mỗi dòng có cỡ mẫu và kết quả chính; hai nhánh của mỗi phép so dùng cùng instance, cùng mutant, cùng cách chấm. Riêng A+ chạy khác máy và khác ngày với A, nên chỉ đọc như mô tả. Các bạn trình bày chi tiết ở những slide sau.

### ket_qua_rq1

Soạn từ: lời nói slide 3 của Hiền; sửa câu về rà soát nhãn (góp ý soát slide 20/12).

RQ1 hỏi test hỏng ở khâu nào. Gộp 59 lượt trượt của E1 và 14 lượt của A+, có 73 lượt. Trong đó 72 lượt hỏng ở khâu nối hoặc gọi API, chỉ một lượt ở giá trị kỳ vọng. Riêng lỗi dùng context.table của behave đã chiếm 59 lượt, nên đây là một kiểu lỗi lặp lại nhiều lần, không phải 72 kiểu lỗi khác nhau.

Nhãn của benchmark ghi cả 73 lượt là lỗi assertion; phải đọc từng ca mới thấy lỗi nối. Nhánh A+ có thêm đặc tả UT mà cả 14 lượt trượt vẫn dừng ở nối.

Về độ tin cậy: nhãn do AI đề xuất, em duyệt, Thuỳ Anh xem lại và đồng ý cả 73, nhưng có thấy nhãn của em, nên chưa phải mã hoá mù độc lập.

HỎI: Vậy kết luận 72/73 có chắc không? → Phần lớn kiểm được bằng log: lỗi ở bước trượt đầu tiên có trong bằng chứng của cả 73 dòng. Phần chưa kiểm là để một người ngoài nhóm gán lại mà không thấy nhãn; nhóm ghi ở kế hoạch tiếp theo.

### ket_qua_rq2

Soạn từ: lời nói slide 1 của Việt; sửa cách quy kết của phép so A với B (góp ý soát slide 20/12).

Em là Việt. Ở RQ2, khi agent thấy code và chạy được test, số test chạy đạt tăng ở cả hai lượt: 8,3 và 6,7 điểm, khoảng tin cậy đều nằm trên 0. KC cũng tăng ở cả hai lượt, 4,4 và 5,0 điểm. Riêng lượt 2, khoảng tin cậy nằm trên 0, nhưng kiểm định cặp chưa lượt nào đạt 0,05. Vì vậy nhóm nói KC có dấu hiệu tăng, chưa nói là đã chứng minh.

Kết quả này là của cả hai điều kiện cộng lại. B vừa thấy code vừa chạy được test, còn A không có cả hai, nên phép so này không cho biết yếu tố nào có tác dụng. Thử sơ bộ trên 45 instance, thấy code mà không chạy được thì Pass chỉ bằng A. Điều đó gợi ý vai trò của việc chạy test, chưa phải bằng chứng, vì chưa có ô "che code mà chạy được".

Trên code có lỗi cài, chỉ dẫn lấy kịch bản làm chuẩn tăng số cặp bắt được lỗi từ {m1_o} lên {m1_p} trên {n_y1}, đổi lại số test trượt trên code đúng tăng từ {gia_o} lên {gia_p}.

HỎI: Vậy nhóm có kết luận được "chạy test" mới là nguyên nhân không? → Chưa. Muốn kết luận phải có đủ bốn ô của thiết kế 2×2, trong đó ô che code mà vẫn chạy được test cần một runner kín. Nhóm chưa chạy ô này; thiết kế ở slide phụ lục.

HỎI: KC lượt 2 có khoảng tin cậy trên 0 mà p = 0,064, vậy tin cái nào? → Kế hoạch viết trước ghi cả hai phép, và ở lượt 2 hai phép lệch nhau. Nhóm báo cả hai và chỉ nói là có dấu hiệu tăng. Gộp hai lượt thì tăng 4,7 điểm, khoảng tin cậy trên 0, nhưng phép gộp làm sau khi xem số. Tính thêm phép hoán dấu theo cụm sau khi xem số: lượt 1 p = 0,233, lượt 2 p = 0,047; sau khi hiệu chỉnh nhiều phép kiểm thì cả hai lượt đều không đạt. Nhóm báo đủ, không chọn số đẹp.

### ket_qua_rq3

Soạn từ: lời nói slide 3 của Duy; đổi bảng thành biểu đồ, thêm giới hạn của KC.

RQ3 hỏi test đã đạt thì tin được tới đâu. Mỗi cột là 180 instance của một nhánh trong một lượt. Phần đỏ là test đạt KC, phần xám là test chạy đạt nhưng còn để sót mutant, phần tối là test trượt. Chỉ tính trong các test đã đạt thì khoảng 54 đến 58 phần trăm đạt KC.

Mutant còn sống phần lớn vì test không chạy tới đoạn code đó. Độ phủ so với test tham chiếu dự báo KC khá tốt, nhưng khi dùng thật thì không có test tham chiếu. Vì vậy nhóm đề xuất cổng 4: chấm mutation trên một mẫu nhỏ.

Cần nhớ KC đo trên mutant. Nhóm chưa đối chiếu với lỗi thật.

### bg09

Soạn từ: lời nói slide 2 của Việt, rút gọn; thêm kết quả chung và đối chứng cùng ngân sách (góp ý soát slide 20/12).

Đây là lượt xác nhận, giao thức viết trước khi sinh test. Hai nhánh dùng cùng đặc tả UT; một nhánh sinh một lần, nhánh kia qua cổng 2, cổng 4 và được sửa, mỗi cổng tối đa một phiên. Trên {n_bg09} cặp, số test đạt KC_ngoài tăng từ {kcn_c} lên {kcn_g}, tức 23,68 điểm, p bằng 0,0156 theo phép hoán dấu theo cụm. Chín cặp hơn, không cặp nào kém, 29 cặp như cũ. Duy đã tính lại độc lập số chính.

Con số này là kết quả chung của hai cổng và bước sửa. Nhóm không biết riêng cổng 2, cổng 4 hay việc được thử thêm đóng góp bao nhiêu, vì giao thức không có nhánh cho từng cổng và không có đối chứng cùng ngân sách token.

Cái giá: token sinh và sửa tăng ít nhất khoảng {token} phần trăm. Nói "ít nhất" vì một phiên của nhánh có cổng bị lỗi và không có log token. Số này chưa gồm thời gian máy chạy cổng và chấm.

HỎI: Cổng nào có tác dụng? → Chưa tách được. Có 6 cặp chỉ sửa sau cổng 2, 4 cặp tốt hơn, và 15 cặp chỉ sửa sau cổng 4, 5 cặp tốt hơn. Nhưng đường sửa do kết quả kiểm quyết định, không phải chia ngẫu nhiên, nên chỉ là mô tả.

### bon_tra_loi

Em tóm lại bốn câu trả lời. RQ1: test hỏng chủ yếu ở khâu nối với API và framework, 72 trên 73 lượt trượt. RQ2: khi agent thấy code và chạy được test, số test chạy đạt tăng ở cả hai lượt; KC cũng tăng, ít hơn và chưa chắc chắn. Nhóm chưa tách được phần của việc thấy code với phần của việc chạy test. RQ3: Pass chưa đủ, chỉ khoảng một nửa test đã đạt là đạt KC. RQ4: đặc tả UT một mình chưa vượt mức dao động; qua cổng 2, cổng 4 và bước sửa thì tăng từ 15 lên 24 trên 38, theo giao thức viết trước, và tốn thêm token.

Cả bốn câu đều trong phạm vi một model, hai dự án, và đo bằng mutant chứ chưa phải lỗi thật.

### doi_chieu

Đối chiếu với năm nội dung của hướng dẫn tiểu luận. Lần 1 nhóm mới xong hai nội dung đầu và một phần nội dung ba; đến nay cả năm đã xong. Nội dung cuối, báo cáo thực nghiệm tại công ty, có phiếu đánh giá của người phát triển công cụ và biên bản ghi nhận do trưởng bộ phận ký ngày {ngay_ky}.

### dong_gop

Soạn từ: bảng 3.2 của Duy, lời nói slide 2 của Hiền rút gọn.

Bốn đóng góp dự kiến ở lần 1 nay đã có số liệu. Một, đo tác dụng của việc thấy code và chạy được test trên toàn kho mã; hai yếu tố này nhóm chưa tách được. Hai, nhãn của benchmark che khâu hỏng thật. Ba, chỉ dẫn lấy kịch bản làm chuẩn giúp bắt thêm lỗi cài, đổi lại có thêm test trượt trên code đúng. Bốn, cách đánh giá đặc tả UT bằng khả năng bắt lỗi, kèm bộ kiểm chứng bốn cổng.

Về triết lý, nhóm theo hậu thực chứng: mọi phép đo có sai số, nên đối chứng cặp và lặp lại; phép so nào đổi cả gói yếu tố thì nói rõ là cả gói. Giả thuyết phải bác bỏ được: BG-09 ghi trước điều kiện p nhỏ hơn 0,05 và hiệu dương. Đăng ký trước để tách xác nhận khỏi thăm dò. Riêng bộ kiểm chứng theo Design Science: dựng, trình diễn rồi đo.

### bien_ban

Phần đóng góp cho bộ phận. Nhóm đã chuyển ba thứ: luật gợi ý cho đặc tả UT cùng đề xuất đặt cổng 2 đến 4, công cụ dòng lệnh của bộ kiểm chứng, và kết quả đánh giá. Người phát triển công cụ đã tự chạy lại công cụ dòng lệnh và ra đúng số của nhóm.

Ngày {ngay_ky}, trưởng bộ phận ký biên bản ghi nhận: xác nhận phạm vi thử nghiệm, {cau_muc_4}. Về khả năng áp dụng, bộ phận chọn mức "{kha_nang_thuong}". Biên bản xác nhận quá trình làm và phạm vi; nhóm chưa có số đo hiệu quả trên dự án thật, đó là bước tiếp theo.

HỎI: Bộ phận đang áp dụng phần nào, từ khi nào? → Chỉ nói những gì có căn cứ: công cụ BA tạo sinh đang dùng ở 1 dự án nội bộ (biên bản phỏng vấn 09/12); người phát triển công cụ đã tự chạy lại công cụ dòng lệnh của bộ kiểm chứng; luật gợi ý và đề xuất đặt cổng đã gửi PR, chủ repo công cụ quyết định gộp. Theo biên bản ký 18/12, bộ phận tính áp dụng từ 15/12/2026; chỉ cổng 1 có mã trong công cụ, ở mức gợi ý. Chưa có số đo trên dự án thật.

### ke_hoach

Em ghép từng giới hạn với việc cần làm để gỡ nó; các việc bên phải đều chưa làm.

Một, để biết lợi ích ở RQ2 đến từ thấy code hay từ chạy được test, cần thí nghiệm 2×2 với runner kín. Hai, để biết phần của từng cổng, cần năm nhánh cùng trần token. Ba, KC dựa trên mutant, nên cần đo trên lỗi có bản sửa thật và trên dự án chưa dùng. Bốn, chạy lại với model khác, và nhờ hai người ngoài nhóm mã hoá mù các nhãn. Năm, ở bộ phận mới có một người chấm phiếu, cũng là người phát triển công cụ; bước tiếp theo là chạy chế độ cảnh báo trên một module thật khi có thoả thuận dữ liệu.

HỎI: Nếu chỉ làm được một việc thì chọn việc nào? → Năm nhánh cùng trần token, vì nó trả lời thẳng câu bộ phận cần: nên bỏ tiền vào cổng nào, hay chỉ cần sinh thêm vài lần.

### cam_on

Phần trình bày của nhóm đến đây là hết. Em cảm ơn thầy và các bạn đã lắng nghe; nhóm xin nhận câu hỏi.
