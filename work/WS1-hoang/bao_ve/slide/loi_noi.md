# Lời nói bảo vệ cho các slide dựng theo khung lần 1

BG-19 (#54). File này chỉ chứa lời nói của Hoàng và của những slide mà khung lần 1 có nhưng phần của từng bạn chưa có, hoặc phải gộp hai slide. Slide nào không có ở đây thì `ghep_slide.py` chép nguyên lời nói trong `loi_noi.md` của người trình bày. Dòng `Soạn từ:` ghi nguồn; người trình bày đọc lại và sửa theo cách nói của mình. Phần trong `{…}` lấy từ `data.json` và `bien_ban.json`. Sửa 23/12/2026 theo góp ý lần 3 của thầy (`THAY_DOI_2012.md`, mục cuối).

### trang_bia

Em chào thầy và các bạn. Em là Hoàng. Nhóm M3 xin bảo vệ tiểu luận đề tài 1TT: đánh giá khả năng phát hiện lỗi của kiểm thử do tác tử LLM sinh từ đặc tả yêu cầu.

HỎI: Sao tên trên slide khác tên báo cáo? → Cùng một đề tài. Slide dùng tên đề tài như hai lần báo cáo trước; báo cáo dùng tên riêng, "Sinh test từ yêu cầu bằng LLM agent: đặc tả UT và code giúp gì?". Biên bản của bộ phận ghi cả hai tên.

### noi_dung

Bài trình bày giữ khung năm phần như các lần báo cáo trước, và nối tiếp từ báo cáo tiến độ 2. Phần đã trình bày ở hai lần trước nhóm nói gọn, để dành thời gian cho kết quả.

### tu_m2

Soạn từ: slide 7, 10 đến 14, 19, 21, 24 và 27 của bài M2.

Trước khi đi tiếp, em tóm tắt những gì đã đổi từ báo cáo tiến độ 2.

Có một câu nhóm phải nói lại cho đúng mức. Ở M2, nhóm viết KC tăng có ý nghĩa, dựa trên số gộp hai lượt. Phép gộp đó làm sau khi xem số; tách từng lượt thì p là 0,096 và 0,064. Lượt 2 gần ngưỡng 0,05 nhưng bằng chứng chưa đủ mạnh, nên nay nhóm chỉ nói là có dấu hiệu tăng.

Ba chỗ có thêm bằng chứng: 72 trên 73 lượt trượt đã phân loại hỏng ở khâu nối; lợi ích của nhánh thấy code gắn với việc chạy được test, nay đủ 45 ca nhưng vẫn là sơ bộ; và cách nhắc "kịch bản là chuẩn", ở M2 mới thử 30 ca và chưa thấy khác biệt, nay thử trên 320 cặp code có lỗi thì số test sót lỗi giảm từ 55 xuống 15.

Bộ kiểm chứng bốn cổng ở M2 mới là đề xuất. Nay có hai thứ, xin tách riêng: công cụ V1.0 chạy bằng dòng lệnh, kiểm test cho dự án Python dùng Behave, không tự sửa test; và số đo từ {kcn_c} lên {kcn_g} trên {n_bg09} cặp, đến từ hệ thống script thí nghiệm có bước agent sửa test, tốn thêm khoảng {token} phần trăm token.

RQ4 đã cập nhật theo góp ý của thầy: bỏ câu hỏi về lan truyền thay đổi, thay bằng câu hỏi triển khai ở bộ phận.

HỎI: Vì sao đổi câu kết luận về KC so với M2? → Số không đổi, vẫn là hai lượt đó. Nhóm đổi cách đọc: kế hoạch viết trước kiểm từng lượt, còn phép gộp làm sau khi xem số, nên không dùng phép gộp để nói "có ý nghĩa".

HỎI: Slide 7 của M2 ghi "chỉ kết luận trên số gộp", sao nay lại bỏ? → Câu đó nhóm viết khi đã có số của cả hai lượt, không phải kế hoạch viết trước. Kế hoạch ngày 18/11 chỉ ghi phép McNemar theo cặp, không ghi việc gộp hai lượt. Nhóm nhận là ở M2 đã nói quá mức, nay lấy phép kiểm từng lượt làm chính và ghi phép gộp là phân tích phụ.

HỎI: 4 trên 30 ở M2 và 55 trên 320 bây giờ có so được với nhau không? → Không so thẳng. 30 instance của M2 có nằm trong 173 instance của lượt mở rộng, nhưng lỗi cài được rút lại, test được sinh lại ở cả hai nhánh và có giao thức riêng; số của M2 không dùng lại. Mẫu ở M2 chỉ lấy lỗi mà test sinh trên code đúng đã bắt được, lượt mở rộng bỏ điều kiện này. Cả hai cùng cho thấy có test đạt mà bỏ sót lỗi.

HỎI: Ở M2 cách nhắc này tăng 26 lên 28 trên 30, p = 0,625, sao nay lại có ý nghĩa? → 30 ca quá ít, và cách hỏi cũ đã bắt sẵn 26 nên gần như không còn chỗ để tăng. Vì vậy nhóm viết giao thức mới, mở rộng mẫu và sinh lại cả hai nhánh: bắt lỗi 245 lên 280 trên 320 cặp, p = 0,0007.

### hien_trang_quy_trinh

Soạn từ: lời nói slide 1 và 2 của Lưu, rút gọn.

Em là Lưu. Quy trình này thầy đã xem ở lần trước: từ yêu cầu khách hàng qua BRD, SRS, thiết kế, tới đặc tả UT, mỗi bước đều có review. Phần mới là ba con số từ phỏng vấn: viết đặc tả UT mất ba đến tám ngày công cho mỗi feature; khoảng mười phần trăm ca UT bị sửa khi review, đây là ước lượng; và công cụ đang dùng ở một dự án nội bộ.

Điểm quan trọng nhất: không có bước nào kiểm riêng đặc tả UT so với điều kiện nghiệm thu. Đó là khoảng trống mà bộ kiểm chứng của nhóm bổ sung vào.

HỎI: Vì sao hai dòng không có số? → Bộ phận chưa đo. Nhóm ghi "không có", không ước đoán; bảng đủ năm dòng ở phụ lục.

### y_chinh

Soạn từ: trang Tóm tắt của báo cáo và Hình 1 (`work/WS1-hoang/hinh1/`).

Trước khi vào chi tiết, em nói ngay ý chính của đề tài trong một câu: test do agent viết thường chạy đạt mà vẫn sót mutant, tức lỗi cài tự động; và nếu cho test qua hai cổng kiểm rồi để agent sửa, thì số test diệt hết các mutant còn lại tăng từ {kcn_c} lên {kcn_g} trên {n_bg09} cặp.

Hàng trên là vấn đề: trong {n_e1} kịch bản, {pass1_a} test chạy đạt nhưng chỉ {kc1_a} test đạt KC, tức diệt đủ mutant mà test của lập trình viên diệt được. Hàng dưới là khi thêm hai cổng và bước sửa: mức tăng là của cả gói, và tốn thêm khoảng {token} phần trăm token. Hai hàng là hai lượt chạy khác nhau, nên xin so trong từng hàng.

HỎI: Bộ kiểm chứng có bốn cổng, sao ở đây chỉ có hai? → Lượt xác nhận chỉ đo cổng 2 và cổng 4, nên nhóm không nói cổng 1 và cổng 3 làm tăng con số này. Cổng 1 đang ở mức gợi ý cho người review. Chỉ dẫn "kịch bản là chuẩn" của cổng 3 được đo riêng trên code có lỗi cài, ở phần kết quả RQ2.

### bon_rq

Soạn từ: lời nói slide 1 của Duy, bỏ phần kết quả vì các bạn trình bày ở phần 4.

Em là Duy. Bốn câu hỏi dùng chung một thang, từ sinh test, nối vào framework, chạy đạt, tới bắt được lỗi, đo bằng KillComplete.

RQ1 hỏi từ đặc tả ra test chạy được, test đạt điều kiện nghiệm thu tới đâu, hỏng ở khâu nào. RQ2 có hai ý: cho agent thấy code thì khả năng phát hiện lỗi và tỷ lệ oracle sai thay đổi ra sao; và khi code có lỗi, dặn "kịch bản là chuẩn" thì agent bắt lỗi nhiều hơn, hay chép lỗi, né lỗi. RQ3 hỏi chỉ số Pass có đủ để tin test không, và coverage dự báo KC tốt đến đâu. RQ4 đã cập nhật theo góp ý của thầy, thành câu hỏi triển khai ở bộ phận, có ba ý: riêng đặc tả UT của công cụ BA tạo sinh có giúp không; thêm kiểm và sửa thì sao, tốn bao nhiêu; và người phát triển công cụ đánh giá ra sao.

HỎI: Tỷ lệ oracle sai thay đổi ra sao khi agent thấy code? → Gần như không có để so. Trong 59 lượt trượt của E1, chỉ một lượt sai giá trị kỳ vọng, ở nhánh A lượt 2; 58 lượt còn lại hỏng ở khâu nối. Vì vậy phần kết quả RQ2 nói bằng Pass và KC. Nhãn do AI đề xuất, Hiền duyệt.

HỎI: RQ4 trước đây là gì, sao đổi? → Ở M2, RQ4 hỏi về lan truyền thay đổi yêu cầu và đang hoãn. Thầy góp ý bỏ câu đó và thêm câu hỏi về triển khai; nhóm chốt bộ bốn câu hỏi ngày 07/12 và dùng thống nhất từ đó.

### du_lieu

Soạn từ: ghi chú slide 6 của lần 1, chương 4 của Duy, slide 3 của Lưu.

Hai benchmark giữ như đã báo cáo: Req2Test-Bench là chính vì có sẵn mutant để đo khả năng bắt lỗi; DevBench là case study vì yêu cầu ở đó là văn xuôi.

Phần mới từ M2 là 320 cặp code có lỗi cài để đo chỉ dẫn "kịch bản là chuẩn", và 38 cặp chưa từng dùng để xác nhận bộ kiểm chứng. Hạn chế: 38 cặp này là instance mới nhưng vẫn của hai dự án cũ, và model có thể đã thấy dữ liệu công khai.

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

Phần mới so với lần 1 là dải dưới cùng: ở nhánh có cổng, test sinh ra qua cổng 2 rồi cổng 4, mỗi cổng cho sửa tối đa một phiên. Cổng 4 kiểm test trên 10 mutant và chỉ báo cho agent những mutant còn sống; kết quả chính bỏ cả 10, chỉ tính trên các mutant còn lại.

HỎI: Vì sao mỗi instance chỉ sinh một lần? → Đúng giao thức @1 của benchmark, không sinh nhiều lần rồi chọn bản tốt nhất. Độ dao động được đo riêng bằng lượt lặp.

### phuong_phap_do

Soạn từ: ghi chú slide 9 của lần 1, chương 4 của Duy; thêm mẫu số và giới hạn của KC.

Chỉ số chính là KillComplete, viết tắt KC. Một test đạt KC khi chạy đạt và diệt hết mutant tham chiếu, tức những mutant mà test của lập trình viên diệt được. Tỷ lệ KC lấy số instance đạt KC chia cho n, và test trượt tính là không đạt. Ở E1, n là 180 cho mỗi nhánh, không instance nào bị loại. Với bộ kiểm chứng, nhóm dùng KC_ngoài: bỏ mười mutant mà agent đã được thấy khi sửa.

KC là thước đo đại diện. Mutant là lỗi cài tự động, và KC bỏ qua những mutant mà chính test của lập trình viên không bắt được. Nhóm chưa đo trên lỗi thật, nên khi nói "bắt lỗi" ở các slide sau, xin hiểu là diệt mutant.

HỎI: Sao không dùng mutation score thường? → KC chặt hơn: sót một mutant tham chiếu là không đạt. Nhược điểm là mất thông tin mức độ, nên bản báo cáo có ghi thêm recall trung bình.

### to_be

Soạn từ: lời nói slide 2 của Hào; thêm hai câu về công cụ V1.0, nêu đủ hai chiều của luật UTQ-01 (góp ý lần 3, 23/12).

Từ quy trình hiện tại, nhóm đề xuất chèn bộ kiểm chứng bốn cổng vào giữa đặc tả UT và test do agent sinh, giữ nguyên chuỗi tài liệu và hai vòng review. Cổng 1 kiểm đặc tả, kết quả về vòng review tài liệu; cổng 2 đến 4 kiểm test, kết quả về vòng review UT code. Cổng chạy tự động, trưởng nhóm xem kết quả.

Cần phân biệt ba thứ. Trong công cụ BA của bộ phận, chỉ cổng 1 có mã và đang thử ở dạng gợi ý, vì trên mẫu gốc luật bắt 102 trên 107 ca không kiểm được, nhưng 51 trên 153 cảnh báo là báo nhầm; trên feature khác thì khả năng bắt chưa đo được. Công cụ V1.0 của nhóm chạy cổng 2 và cổng 4 cho dự án Python dùng Behave, chỉ báo chứ không sửa test. Còn số đo ở RQ4 là của hệ thống script thí nghiệm, có bước agent sửa test.

Một số ý trên hình là hiểu biết nội bộ của một thành viên nhóm, chưa được bộ phận xác nhận.

HỎI: Công cụ V1.0 chạy được trên dự án nào? → (Việt trả lời) Dự án Python dùng Behave: có mã trong `src`, có feature và steps, người dùng tự đưa danh sách mutant. Bản này chưa hỗ trợ `environment.py`, hook hay runner riêng, và chưa chạy Java. Gặp phần không xác nhận được thì công cụ trả "chưa kết luận được", không coi là đạt. Python-docx giữ nguyên có `environment.py`, nên cổng 2 chưa kết luận được và cổng 4 không chạy; nhóm chạy lại và ra đúng như thầy thấy. Bỏ tệp đó và lấy một feature thì cổng 2 đạt (chi tiết: `work/WS4-hao/gop_y_lan3/A/v1_environment_py.md`).

HỎI: Sao không dùng V1.0 để ra con số {kcn_c} lên {kcn_g}? → V1.0 đóng gói phần kiểm của cổng 2 và cổng 4 sau khi đã đo, để người khác kiểm một bộ test mới. Lượt đo cần thêm bước gọi agent sửa test và bộ chấm của benchmark; hai phần đó nằm ở script thí nghiệm, không có trong V1.0.

### khai_niem

Soạn từ: ghi chú slide 10 của lần 1.

Đề tài dựa trên bốn khái niệm của Chương 9. Oracle là cơ chế quyết định kết quả đúng hay sai; kỳ vọng của test phải lấy từ yêu cầu. Độ bao phủ đo phần mã được chạy, chưa phải phần được kiểm chứng. Kiểm thử đột biến là nền của KillComplete, và đánh giá độ đầy đủ so độ phủ với mutation score. Luận điểm chung: chạy đạt và phủ nhiều chưa đủ, phải đo khả năng bắt lỗi.

### ba_bai_goc

Soạn từ: ghi chú slide 11 của lần 1.

Ba bài gốc thầy giao cho nhóm ba luận điểm. Bài survey phân loại sinh test theo nguồn thông tin; nhóm kế thừa ý: chạy thử trên code giúp test chạy được nhưng làm oracle kém độc lập. Metamorphic Coverage chỉ ra độ phủ dòng không đo được phần code đã thực sự được kiểm chứng. NameRTS chọn test hồi quy qua tên định danh; nhóm kế thừa ý: tên trong test phản ánh ý định của test sát hơn độ phủ.

### thiet_ke_tu_bai_goc

Soạn từ: ghi chú slide 12 của lần 1, cập nhật theo RQ đã chốt 07/12.

Bảng này cho thấy nhóm dùng gì và không làm gì. Từ bài survey, biến thao tác là nguồn thông tin, thành các nhánh A, B và A+. Từ Metamorphic Coverage, lý do đo bằng mutant và cách so một cặp lần chạy, dùng cho RQ3. Từ NameRTS, cách liên kết test với code qua tên, thể hiện ở API F1. Cột cuối ghi rõ phần nhóm không thực hiện.

### ly_thuyet

Soạn từ: slide 10, 11, 12 của lần 1, gộp lại vì đã trình bày ở hai lần trước.

Em là Hiền. Phần lý thuyết đã trình bày ở các lần trước nên em chỉ nhắc phần nhóm thật sự dùng.

Từ Chương 9 có bốn khái niệm. Oracle quyết định kết quả đúng hay sai, và kỳ vọng phải lấy từ yêu cầu. Độ bao phủ chỉ đo mã được chạy qua. Kiểm thử đột biến là nền của KillComplete. Độ đầy đủ so hai thước đo đó với nhau.

Từ ba bài gốc, nhóm kế thừa ba ý. Bài survey: chạy thử trên code giúp test chạy được nhưng oracle kém độc lập, nên nhóm chọn nguồn thông tin làm biến thao tác. Metamorphic Coverage: độ phủ dòng chưa nói lên phần đã được kiểm chứng, nên nhóm đo bằng mutant. NameRTS: tên trong test phản ánh ý định, nên nhóm so tập hàm mà test gọi.

HỎI: Nhóm có làm lại thí nghiệm của ba bài gốc không? → Không. Nhóm kế thừa luận điểm và cách so, không tái lập phân loại của survey, không tính Metamorphic Coverage theo định nghĩa, không làm chọn test hồi quy. Bảng đầy đủ ở phụ lục.

### khoang_trong

Soạn từ: lời nói slide 1 của Hiền, chương 2.

Nhóm tìm thêm tài liệu bằng sáu chuỗi truy vấn trên arXiv: 1.046 kết quả thô, bỏ trùng còn 527 bản ghi. Sàng theo tiêu chí viết trước rồi kiểm bản đăng, nhóm giữ lại 2 bài; cộng 7 bài bắt buộc và 3 bài chọn theo khoảng trống là 12 bài. Sau góp ý lần 3, nhóm tìm bổ sung trên OpenAlex và thêm 5 bài.

Bốn mảng nghiên cứu dẫn tới bốn khoảng trống, tương ứng bốn câu hỏi. Riêng RQ1: test sinh từ yêu cầu chủ yếu được chấm bằng cú pháp, độ giống tài liệu hoặc cảm nhận, gần đây có thêm mutant; nhóm chưa thấy ai phân tầng khâu hỏng.

HỎI: Công trình nào gần bộ kiểm chứng của nhóm nhất? → ReqTestAgent: chạy test trên bản chuẩn, sửa, rồi phản hồi theo mutant còn sống, có báo chi phí. Bài đó làm ở mức hàm và không có đặc tả UT; nhóm làm trên kịch bản BDD ở mức kho mã. Nhóm không nhận mutant ngoài mẫu là điểm mới.

### cai_tien

Sang phần kết quả. Hình trên là quy trình của benchmark gốc; các ô đỏ là chỗ nhóm thay đổi. Một, cho agent thấy code và chạy được test. Hai, thêm đặc tả UT của công cụ BA. Ba, chỉ dẫn lấy kịch bản làm chuẩn. Bốn, cho test qua cổng 2, cổng 4 và bước sửa.

Mỗi dòng có cỡ mẫu và kết quả chính; hai nhánh của mỗi phép so dùng cùng instance, cùng mutant, cùng cách chấm. Riêng A+ chạy khác máy và khác ngày với A, nên chỉ đọc như mô tả. Các bạn trình bày chi tiết ở những slide sau.

### ket_qua_rq1

Soạn từ: lời nói slide 3 của Hiền; sửa câu về rà soát nhãn (góp ý soát slide 20/12).

RQ1 hỏi test hỏng ở khâu nào. Gộp 59 lượt trượt của E1 và 14 lượt của A+, có 73 lượt. Trong đó 72 lượt hỏng ở khâu nối hoặc gọi API, chỉ một lượt ở giá trị kỳ vọng. Riêng lỗi dùng context.table của behave đã chiếm 59 lượt, nên đây là một kiểu lỗi lặp lại nhiều lần, không phải 72 kiểu lỗi khác nhau.

Nhãn của benchmark ghi cả 73 lượt là lỗi assertion; phải đọc từng ca mới thấy lỗi nối. Nhánh A+ có thêm đặc tả UT mà cả 14 lượt trượt đã phân loại vẫn dừng ở nối. Còn 11 lượt trượt của A+ lượt 2 được phân loại sau, ngày 23/12, cũng ở khâu nối; nhóm không tính vào 73.

Về độ tin cậy: nhãn do AI đề xuất, Hiền duyệt, Thuỳ Anh xem lại và đồng ý cả 73, nhưng có thấy nhãn của Hiền, nên chưa phải mã hoá mù độc lập.

HỎI: Vậy kết luận 72/73 có chắc không? → Phần lớn kiểm được bằng log: lỗi ở bước trượt đầu tiên có trong bằng chứng của cả 73 dòng. Phần chưa kiểm là để một người ngoài nhóm gán lại mà không thấy nhãn; nhóm ghi ở kế hoạch tiếp theo.

HỎI: 11 lượt phân loại sau có làm đổi kết luận không? → Không đổi. Lúc chốt 73 lượt thì nhóm chưa phân loại 11 lượt này. Ngày 23/12 AI đề xuất nhãn, Thuỳ Anh duyệt: cả 11 lượt đều là gọi sai API, trong đó 6 lượt python-docx cùng lỗi context.table. Có một ca ở ranh giới, atomic_transaction_composer:175: test so nguyên văn thông báo lỗi với nhãn trong kịch bản. Phụ lục M2 ghi ca này là sai kỳ vọng, AI cũng đề xuất như vậy; Thuỳ Anh xếp vào gọi sai API theo quy tắc ranh giới. Nếu tính ngược lại thì là 10 trên 11, kết luận vẫn vậy. Nhóm chưa gộp vào RQ1, nên mọi tỷ lệ ở slide này chỉ nói về 73 lượt đã chốt.

HỎI: 59 ở cột đầu và 59 lượt trượt của E1 có phải một không? → Không, trùng số thôi. 59 ở cột đầu là lượt lỗi context.table, gồm cả E1 và A+. 59 ở chân slide là tổng lượt trượt của E1, mọi nguyên nhân.

### ket_qua_rq2

Soạn từ: lời nói slide 1 của Việt; sửa cách quy kết của phép so A với B, thêm nhóm test đạt mà bỏ sót lỗi (soát slide 20/12).

Em là Việt. Ở RQ2, khi agent thấy code và chạy được test, số test chạy đạt tăng ở cả hai lượt: 8,3 và 6,7 điểm, khoảng tin cậy đều nằm trên 0. KC cũng tăng ở cả hai lượt, 4,4 và 5,0 điểm. Riêng lượt 2, khoảng tin cậy nằm trên 0 và p bằng 0,064, gần ngưỡng 0,05 nhưng bằng chứng chưa đủ mạnh. Vì vậy nhóm nói KC có dấu hiệu tăng, chưa nói là đã chứng minh.

Lợi ích này đến từ đâu? Nhóm thử thêm một nhánh: agent thấy code nhưng không chạy được test. Trên 45 instance python-docx, Pass của nhánh đó chỉ bằng A, 84,4 phần trăm, còn khi vừa thấy code vừa chạy được test thì lên 94,4. Nên lợi ích gắn với việc chạy được test và nhận phản hồi, không phải chỉ với việc đọc code. Đây là kết quả sơ bộ: một dự án, một lượt.

Ý thứ hai là khi code có lỗi, agent né lỗi để test đạt. Cùng {n_y1} lỗi đó, khi agent thấy code đúng thì chỉ 7 test đạt mà sót lỗi. Khi lỗi nằm sẵn trong code, con số là 55. Khi nhắc "kịch bản là chuẩn, code có thể sai", còn 15, số cặp bắt được lỗi tăng từ {m1_o} lên {m1_p}. Cái giá là test trượt trên code đúng tăng từ {gia_o} lên {gia_p}.

HỎI: Khoảng tin cậy của các mức tăng là bao nhiêu? → Pass: từ 3,5 đến 13,9 điểm ở lượt 1 và từ 2,7 đến 11,4 ở lượt 2. KC: từ −1,1 đến 10,9 ở lượt 1 và từ 1,0 đến 9,6 ở lượt 2. Bảng đủ ở slide phụ lục về phép kiểm.

HỎI: Vậy nhóm có kết luận được "chạy test" mới là nguyên nhân không? → Bằng chứng nghiêng về phía đó: quy tắc đọc kết quả viết trước khi sinh cho ra nhãn "chạy được test", và Pass của nhánh không chạy được trùng với A ở cả 45 instance. Nhưng nhóm ghi là sơ bộ, vì chỉ một dự án, một lượt, 13 trong 45 instance sinh ở đợt sau, và chưa có ô "che code mà chạy được" cần runner kín. Thiết kế đủ bốn ô ở slide phụ lục.

HỎI: Sao gọi là né lỗi mà không phải test sót bình thường? → Vì có mốc so. Test sinh khi agent thấy code đúng chỉ sót 7 trên {n_y1} lỗi này, ở mỗi lượt; khi lỗi nằm sẵn trong code thì sót 55. Trong 55 ca, 45 ca là lỗi mà test sinh trên code đúng bắt được ở cả hai lượt. Nhóm còn so trong cùng instance, cùng prompt: 147 instance được thử với hai lỗi khác nhau, mỗi lần cài một. Lỗi đang cài bị sót 55 trên 294 lần, lỗi không cài chỉ 10 trên 294. Phép so này làm sau khi xem số, chỉ mô tả.

HỎI: Vậy agent cố ý né à? → "Né lỗi" ở đây là tên của hành vi: test đạt, và sót đúng lỗi đang có trong code. Nhóm không kết luận về ý định, và không nói cả 55 ca đều là né: 5 ca thì test sinh trên code đúng cũng sót ở cả hai lượt. Prompt yêu cầu test phải chạy đạt trên code đang có, nên agent có động cơ đi đường khác.

HỎI: Trước đây nhóm nói không ca nào chép lỗi, sao giờ lại có 55? → Hai chuyện khác nhau. "Chép lỗi" là viết giá trị sai của code thành kỳ vọng, nên test trượt trên code đúng: 0 trên {n_y1} cặp, một người duyệt nhãn. 55 test ở đây chạy đạt trên code đúng, chỉ là không phát hiện lỗi.

HỎI: p = 0,064 gần 0,05, sao không coi là có ý nghĩa? Nếu đặt ngưỡng 0,10 thì sao? → Đúng là gần ngưỡng: dữ liệu gợi ý có thay đổi nhưng bằng chứng chưa đủ mạnh. Với một nghiên cứu thăm dò đặt trước ngưỡng 0,10 thì cả hai lượt, 0,096 và 0,064, đều dưới ngưỡng. Nhưng nhóm dùng ngưỡng 0,05 cho mọi phép kiểm và không đổi ngưỡng sau khi đã thấy số, nên chỉ nói là có dấu hiệu tăng. Muốn kết luận chắc hơn thì phải chạy thêm trên mẫu mới.

HỎI: KC lượt 2 có khoảng tin cậy trên 0 mà p = 0,064, vậy tin cái nào? → Kế hoạch viết trước ghi cả hai phép, và ở lượt 2 hai phép lệch nhau. Nhóm báo cả hai và chỉ nói là có dấu hiệu tăng. Gộp hai lượt thì tăng 4,7 điểm, khoảng tin cậy trên 0, nhưng phép gộp làm sau khi xem số. Tính thêm phép hoán dấu theo cụm sau khi xem số: lượt 1 p = 0,233, lượt 2 p = 0,047; sau khi hiệu chỉnh nhiều phép kiểm thì cả hai lượt đều không đạt. Nhóm báo đủ, không chọn số đẹp.

### ket_qua_rq3

Soạn từ: lời nói slide 3 của Duy; đổi bảng thành biểu đồ, thêm giới hạn của KC.

RQ3 hỏi test đã đạt thì tin được tới đâu. Mỗi cột là 180 instance của một nhánh trong một lượt. Phần đỏ là test đạt KC, phần xám là test chạy đạt nhưng còn để sót mutant, phần tối là test trượt. Chỉ tính trong các test đã đạt thì khoảng 54 đến 58 phần trăm đạt KC.

Mutant còn sống phần lớn vì test không chạy tới đoạn code đó: 93 phần trăm ở python-docx, 68 phần trăm ở algorand-sdk. Phần còn lại là test đã chạy qua dòng đó nhưng chưa diệt được mutant; ở algorand-sdk phần này gần một phần ba. Phép đo này chỉ xem dòng có được chạy qua hay không, nên chưa nói được là thiếu câu kiểm hay thay đổi chưa lan tới kết quả. Test nào chạy qua đúng những dòng mà test của lập trình viên chạy qua thì dễ đạt KC hơn. Nhưng muốn biết điều đó phải có sẵn test tham chiếu, khi dùng thật thì không có. Vì vậy nhóm đề xuất cổng 4: chấm mutation trên một mẫu nhỏ.

Cần nhớ KC đo trên mutant. Nhóm chưa đối chiếu với lỗi thật.

HỎI: AUC 0,87–0,91 nghĩa là gì? → Lấy ngẫu nhiên một test đạt KC và một test không đạt, xác suất test đạt KC có độ phủ giống test tham chiếu hơn là 87 đến 91 phần trăm; đoán mò là 50. Độ phủ ở đây là độ giống về dòng chạy qua so với test của lập trình viên, không phải phần trăm dòng được phủ.

HỎI: 3636 là số mutant à? → Không, là số lượt mutant sống, cộng trên mọi test đạt mà chưa KC ở E1. Cùng một mutant sống ở nhiều test thì đếm nhiều lần.

### ca_sot_loi

Soạn từ: slide 29 phụ lục bài M2, `ca_sot_loi.json`.

Đây là một ca cụ thể cho kết quả vừa rồi. Kịch bản nói: đoạn văn có không, một hoặc hai dấu ngắt trang thì contains_page_break trả về sai, đúng, đúng. Hai nhánh viết hai test, cùng câu kiểm, và cả hai đều chạy đạt ở cả hai lượt.

Khác nhau ở cách dựng dữ liệu. Test bên trái tự tạo tài liệu trống rồi chèn dấu ngắt trang. Test bên phải mở một tài liệu mẫu rồi đọc đoạn văn ra. Khi chấm trên 99 mutant, test bên phải diệt hết, test bên trái sót 6, và hai lượt sót đúng 6 mutant đó. Ví dụ nếu hàm document.paragraphs hỏng và trả về rỗng, test bên trái vẫn đạt, vì nó không đọc lại đoạn văn từ tài liệu.

Nếu chỉ nhìn chữ "đạt" thì không phân biệt được hai test này. Đó là lý do có cổng 4.

HỎI: Nhánh B được thấy code mà lại kém hơn, có ngược với RQ2 không? → Không. Đây là một ca minh hoạ, nhóm chọn sau khi xem số. Tính trên toàn bộ 180 instance thì KC của B cao hơn A ở cả hai lượt, 4,4 và 5,0 điểm.

HỎI: Vậy cứ mở tài liệu mẫu là tốt hơn? → Trong các test đạt của python-docx ở E1, nhóm mở tài liệu mẫu có 146 trên 178 test đạt KC, nhóm tự dựng có 111 trên 263. Đây là mô tả sau khi xem số, và hai nhóm khác nhau cả ở kịch bản, nên chưa nói được là nguyên nhân.

HỎI: 6 mutant đó có quan trọng không? → Cả 6 đều là hàm bị đổi thành trả về None, phần lớn ở code mở và đọc tài liệu có sẵn. Test của lập trình viên bắt được cả 6, nên theo định nghĩa KC thì test sót chúng là chưa đạt.

### a_aplus

Soạn từ: lời nói slide 2 và 4 của Thuỳ Anh, rút gọn; thêm một câu về luật UTQ-01.

Câu thứ hai: đưa đặc tả UT cho agent thì test có bắt lỗi tốt hơn không? Nhánh A chỉ có kịch bản, nhánh A+ có thêm các ca UT. Mỗi nhánh chạy hai lượt trên 45 instance.

Trung bình hai lượt, KC của cả hai đều là 46,7%; Pass là 81,1% và 78,9%. Em không nói hai nhánh bằng nhau. Lấy cùng một thước đo là số instance khác kết quả KC: trung bình mỗi cặp lượt, A và A+ khác nhau ở 5,5 instance, còn hai lượt cùng nhánh khác nhau ở 6 instance. Vậy khác biệt giữa hai nhánh chưa vượt mức dao động, nên em nói: chưa phát hiện khác biệt. Mẫu này cũng nhỏ: thuận lợi nhất cũng cần 6 instance lệch cùng chiều, khoảng 13 điểm, thì p mới dưới 0,05.

Trả lời ý a của RQ4: đặc tả UT chủ yếu lặp lại kịch bản, và chưa phát hiện nó giúp test bắt lỗi tốt hơn. Với bộ phận, công cụ cần có template cho ca biên và ca lỗi mới, kiểm đúng đối tượng của kịch bản, và cho test qua bộ kiểm chứng. Để lọc ca UT kiểm sai đối tượng, nhóm đã viết luật gợi ý UTQ-01: trên mẫu gốc bắt 102 trên 107 ca, nhưng 51 trên 153 cảnh báo là báo nhầm, và trên feature khác thì khả năng bắt chưa đo được.

HỎI: Con số 5,5 và 6 tính thế nào? → Mỗi nhánh có hai lượt. Bốn cặp lượt khác nhánh khác nhau ở 5, 3, 7 và 7 instance, trung bình 5,5. Hai cặp cùng nhánh khác nhau ở 2 instance với A và 10 instance với A+, trung bình 6. Nếu chỉ nhìn chênh lệch ròng thì A+ hơn 3 ở lượt 1 và kém 3 ở lượt 2.

HỎI: Mẫu 45 instance chọn thế nào, có đại diện không? → Chọn phân tầng theo kết quả nhánh A lượt 1, không đại diện cho 180 instance của E1. Vì vậy phép so này là mô tả, không kiểm định, và cách so với mức dao động được chọn sau khi xem số.

### bg09

Soạn từ: lời nói slide 2 của Việt, rút gọn; thêm kết quả chung và đối chứng cùng ngân sách (góp ý soát slide 20/12).

Đây là lượt xác nhận, giao thức viết trước khi sinh test. Hai nhánh dùng cùng đặc tả UT; một nhánh sinh một lần, nhánh kia qua cổng 2, cổng 4 và được sửa, mỗi cổng tối đa một phiên. Trên {n_bg09} cặp, số test đạt KC_ngoài tăng từ {kcn_c} lên {kcn_g}, tức 23,68 điểm. Mức tăng này là của cả gói cổng 2, cổng 4 và bước sửa, và tốn thêm khoảng {token} phần trăm token. Chín cặp hơn, không cặp nào kém, 29 cặp như cũ. Phép hoán dấu theo cụm cho p bằng 0,0156; chỉ có bảy cụm thay đổi nên đây cũng là giá trị nhỏ nhất phép này có thể cho. Duy đã tính lại độc lập số chính.

Có phải chỉ vì được thử thêm không? Nhóm đã kiểm: sinh hai lần độc lập, không phản hồi, rồi chọn bản tốt nhất, thì vẫn {kcn_c} trên {n_bg09}, mà tốn 11,43 triệu token, nhiều hơn cả nhánh có cổng. Phần tăng đến ở những cặp được trả kết quả kiểm rồi sửa. Phép so này làm sau khi xem số và mới thử hai lần sinh.

Nhóm chưa biết riêng từng cổng đóng góp bao nhiêu. Và qua cổng chưa phải bảo đảm: còn 14 test chưa đạt KC_ngoài, trong đó cổng 4 không cảnh báo 12. Một trong chín test tốt hơn bị đánh giá là lệch kịch bản.

Về con số {token} phần trăm: một phiên của nhánh có cổng bị lỗi và không có log token, nên số này chưa gồm phiên đó. Nó cũng chưa gồm token công cụ BA dùng chung cho hai nhánh và thời gian máy chạy cổng.

HỎI: p = 0,0156 là giá trị nhỏ nhất có thể, vậy bằng chứng mạnh hay yếu? → Trong 13 cụm chỉ có 7 cụm thay đổi, và cả 7 cùng tăng. Hai phía thì phép hoán dấu cho p nhỏ nhất là 2 chia 2 mũ 7, tức 0,0156. Nên p này nói rằng mọi cụm có thay đổi đều tăng; nó không nói mức tăng lớn cỡ nào. Độ lớn xem ở khoảng tin cậy, từ 11,11 đến 36,84 điểm.

HỎI: Cổng nào có tác dụng? → Chưa tách được. Có 6 cặp chỉ sửa sau cổng 2, 4 cặp tốt hơn, và 15 cặp chỉ sửa sau cổng 4, 5 cặp tốt hơn. Nhưng đường sửa do kết quả kiểm quyết định, không phải chia ngẫu nhiên, nên chỉ là mô tả.

HỎI: Test nào bị lệch kịch bản? → Một test của algorand-sdk: khi sửa sau cổng 2, agent bỏ phần thực thi truy vấn, chỉ kiểm URL được dựng, nên phạm vi kiểm hẹp hơn kịch bản. Việt so 21 test đã sửa, 7 test có đổi hoặc bớt assertion: 3 phù hợp, 1 lệch, 3 chưa đủ bằng chứng. Vì vậy test đã sửa vẫn cần người xem lại.

### bg10

Soạn từ: lời nói slide 4 của Hào; đưa thực trạng cổng 1 lên trước biên bản, gọi phiếu là ý kiến ban đầu (góp ý lần 3, 23/12).

Sau lượt xác nhận, nhóm gửi gói kết quả, cả cải thiện lẫn chi phí, cho một người ở bộ phận xem. Đây là ý kiến ban đầu của một người, và người này cũng phát triển công cụ. Bốn điểm là 5, 5, 4, 5: tin test qua cổng hơn, báo cáo cổng hữu ích, chi phí chấp nhận được, và có thể đưa vào quy trình. Ý kiến là giữ cả bốn cổng, nhưng lượt xác nhận chỉ đo cổng 2 và 4. Người này kỳ vọng cổng giúp giảm token, trong khi số đo cho thấy token tăng khoảng {token} phần trăm, nên nhóm ghi đây là kỳ vọng.

Về mức áp dụng: cổng 1 đang thử ở dạng gợi ý, chỉ cổng này có mã trong công cụ, chủ repo mới gộp ngày 24/12; cổng 2 đến 4 mới là đặc tả và đề xuất. Trong phạm vi đó, biên bản ký ngày {ngay_ky} chọn mức đã hoặc đang áp dụng. Nhóm chưa có số đo hiệu quả trên dự án của công ty.

### bon_tra_loi

Em tóm lại bốn câu trả lời, mỗi câu một số chính và một giới hạn.

RQ1: 72 trên 73 lượt trượt đã phân loại là do gọi sai API hoặc framework. Giới hạn: nhãn do AI đề xuất, người trong nhóm duyệt, chưa có người ngoài nhóm mã hoá mù. RQ2: khi agent thấy code và chạy được test, số test chạy đạt tăng từ {pass1_a} lên {pass1_b} trên {n_e1}, lượt 2 cũng tăng. Giới hạn: KC mới có dấu hiệu tăng. RQ3: 54 đến 58 phần trăm test đã đạt là đạt KC. Giới hạn: KC đo trên mutant, chưa đối chiếu với lỗi thật. RQ4: từ {kcn_c} lên {kcn_g} trên {n_bg09}, của cả gói cổng 2, cổng 4 và bước sửa, tốn thêm khoảng {token} phần trăm token. Giới hạn: chưa biết riêng từng cổng đóng góp bao nhiêu.

Còn hai kết quả không có trong bảng: khi code có lỗi, nhắc "kịch bản là chuẩn" giúp bắt thêm lỗi; và riêng đặc tả UT thì chưa phát hiện khác biệt.

Điều rút ra: chạy đạt chưa đủ để tin test; chạy, nhận phản hồi rồi sửa mới giúp, và test qua cổng vẫn cần người xem.

HỎI: Chỉ hai dự án thì có nói được gì chung không? → Hai dự án này là mã nguồn mở thật, không phải bài tập dựng sẵn, và khác ngôn ngữ, khác framework. Nhưng hai dự án và một model thì chưa đủ để suy rộng. Chạy lại với model khác và dự án khác đã nằm trong kế hoạch tiếp theo.

### doi_chieu

Đối chiếu với năm nội dung của hướng dẫn tiểu luận. Ở M2 nhóm đã xong bốn nội dung đầu; đến nay cả năm đã xong. Nội dung cuối, báo cáo thực nghiệm tại công ty, có cổng 1 đang thử ở dạng gợi ý, ý kiến ban đầu của một người phát triển công cụ, và biên bản ghi nhận do trưởng bộ phận ký ngày {ngay_ky}.

### dong_gop

Soạn từ: bảng 3.2 của Duy, lời nói slide 2 của Hiền rút gọn.

Bốn đóng góp dự kiến ở lần 1 nay đã có số liệu. Một, đo tác dụng của việc thấy code và chạy được test trên toàn kho mã; kết quả sơ bộ nghiêng về phía chạy được test. Hai, nhãn của benchmark che khâu hỏng thật. Ba, chỉ dẫn lấy kịch bản làm chuẩn giúp bắt thêm lỗi cài và giảm số test đạt mà bỏ sót lỗi, đổi lại có thêm test trượt trên code đúng. Bốn, cách đánh giá đặc tả UT bằng khả năng bắt lỗi, kèm bộ kiểm chứng; số đo của phần này là của cả gói cổng 2, cổng 4 và bước sửa.

Về triết lý, nhóm theo hậu thực chứng: mọi phép đo có sai số, nên đối chứng cặp và lặp lại; phép so nào đổi cả gói yếu tố thì nói rõ là cả gói. Giả thuyết phải bác bỏ được: BG-09 ghi trước điều kiện p nhỏ hơn 0,05 và hiệu dương. Đăng ký trước để tách xác nhận khỏi thăm dò. Riêng bộ kiểm chứng theo Design Science: dựng, trình diễn rồi đo.

### bien_ban

Phần đóng góp cho bộ phận. Em nói thực trạng trước: cổng 1 đang thử ở dạng gợi ý. Chỉ cổng này có mã trong công cụ BA, chủ repo gộp ngày 24/12. Cổng 2 đến 4 mới là đặc tả và đề xuất vị trí.

Nhóm đã chuyển ba thứ: luật gợi ý UTQ-01, trên mẫu gốc bắt 102 trên 107 ca nhưng 51 trên 153 cảnh báo là báo nhầm; công cụ dòng lệnh, người phát triển công cụ đã tự chạy lại và ra đúng số của nhóm; và kết quả đo, mới có ý kiến ban đầu của một người, cũng là người phát triển công cụ.

Trong phạm vi đó, ngày {ngay_ky} trưởng bộ phận ký biên bản ghi nhận: xác nhận phạm vi thử nghiệm, {cau_muc_4}, và chọn mức "{kha_nang_thuong}" cho khả năng áp dụng. Biên bản không phải số đo hiệu quả trên dự án của công ty; đó là bước tiếp theo.

HỎI: Bộ phận đang áp dụng phần nào, từ khi nào? → Chỉ nói những gì có căn cứ: chỉ cổng 1 có mã trong công cụ, đang thử ở dạng gợi ý; chủ repo công cụ gộp vào nhánh chính ngày 24/12, sau khi biên bản được ký. Cổng 2 đến 4 chưa có mã trong công cụ. Người phát triển công cụ có tự chạy lại công cụ dòng lệnh của bộ kiểm chứng, nhưng trên kết quả benchmark đã lưu. Theo biên bản ký 18/12, bộ phận tính áp dụng từ 15/12/2026. Bản thân công cụ BA đang dùng ở 1 dự án nội bộ (biên bản phỏng vấn 09/12). Chưa có số đo trên dự án của công ty.

### ke_hoach

Em ghép từng giới hạn với việc cần làm để gỡ nó; các việc bên phải đều chưa làm.

Một, để biết lợi ích ở RQ2 đến từ thấy code hay từ chạy được test, cần thí nghiệm 2×2 với runner kín. Hai, để biết phần của từng cổng, cần năm nhánh cùng trần token, và xem sau bao nhiêu vòng lặp thì test ngừng tốt lên. Ba, KC dựa trên mutant, nên cần đo trên lỗi có bản sửa thật và trên nhiều dự án khác. Bốn, chạy lại với model khác, và nhờ hai người ngoài nhóm mã hoá mù các nhãn. Năm, ở bộ phận mới có ý kiến ban đầu của một người, cũng là người phát triển công cụ; bước tiếp theo là chạy chế độ cảnh báo trên một module của công ty khi có thoả thuận dữ liệu.

HỎI: Nếu chỉ làm được một việc thì chọn việc nào? → Năm nhánh cùng trần token, vì nó trả lời thẳng câu bộ phận cần: nên bỏ tiền vào cổng nào, hay chỉ cần sinh thêm vài lần.

### cam_on

Phần trình bày của nhóm đến đây là hết. Em cảm ơn thầy và các bạn đã lắng nghe; nhóm xin nhận câu hỏi.
