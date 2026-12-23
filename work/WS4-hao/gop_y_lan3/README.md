# Bảng giải trình góp ý lần 3 của thầy

Người làm: Đoàn Chính Hào · 23/12/2026 · Đầu vào: tệp góp ý của thầy gửi sau gói nộp 22/12/2026 (không đưa vào repo). Nhánh này sửa cả nguồn của các thành viên khác, nên mỗi người đọc lại phần của mình trước khi gộp.

Trạng thái: **Đã sửa nguồn** là câu chữ đã sửa trong nguồn, bản PDF, Word và slide chính thức chờ dựng lại sau khi gộp. **Chờ** là việc chỉ người được nêu tên làm được.

## Mục 2: việc cần xong trước 23h ngày 24/12

| # | Góp ý | Đã làm | Trạng thái |
|---|---|---|---|
| 1 | Quyền xem kho và thông tin đơn vị | Sửa câu chữ ở `PLAN.md`, `EXTERNAL.md`, `ONBOARDING-Aplus2.md` theo góp ý. Câu ở bài báo mục Data Availability viết lại: kho làm việc giới hạn cho nhóm và thầy, bản sạch chỉ công bố khi thầy đồng ý | **Chờ Hoàng:** đổi quyền xem kho, cấp quyền cho thầy, tạo kho nộp mới đã làm sạch |
| 2 | PDF, Word, bài báo cũ hơn nguồn | Dựng thử từ nguồn đã gộp PR #179 và #180: báo cáo 123 trang, bài báo 12 trang, slide 53 trang, không thiếu trích dẫn | **Chờ máy chính** dựng bản chính thức (pandoc 2.5, phông Times New Roman, bản Word) |
| 3 | Biên bản 18/12 và phạm vi áp dụng | Bản nháp nửa trang: [`pham_vi_bien_ban.md`](../../../Industrial_Evaluation/pham_vi_bien_ban.md). Slide 23 và 27 nêu cổng 1 đang thử ở dạng gợi ý trước khi dẫn biên bản | **Chờ Hoàng** điền các ô `[Hoàng điền]` và gửi bản gốc cho thầy |
| 4 | Thiếu ba bài gần đề tài | Trích TestSuiteBench, RESTestBench, MutGen ở bài báo và chương 2 (mục 2.2, 2.3, 2.6). Nói rõ cổng 4 khác MutGen: test viết từ kịch bản khi không thấy phần cài đặt, 10 mutant cố định lấy từ tập có sẵn, chỉ cảnh báo, lượt xác nhận cho một lần sửa và chấm trên mutant ngoài mẫu | Đã sửa nguồn |
| 5 | Sáu tài liệu chỉ hiện tên và năm | Thêm mã arXiv vào `note` của `refs.bib`; 9 mã đã đối chiếu tên bài với arXiv. Tên tác giả giữ dấu đúng như nơi công bố. Bài báo dựng thử có 41 tài liệu, không mục nào thiếu nơi công bố hoặc mã arXiv | Đã sửa nguồn |
| 6 | Tag đặt trước 22 commit cuối | Chưa đặt tag mới | **Chờ Hoàng:** gộp, dựng xong rồi mới đặt; tên tag theo xác nhận của thầy |

## Mục 3: câu chữ và hình thức

| Vị trí | Đã làm | Tệp nguồn |
|---|---|---|
| "một biến" (chương 3, 4) | "Đổi một điều kiện, có thể gồm nhiều yếu tố". Bài báo cũng đổi hai chỗ | `WS2-hien/bao_cao/ch3.md`, `WS7-duy/bao_cao/ch4.md`, `WS7-duy/arxiv/study_design.md`, `WS2-hien/arxiv/philosophy_methodology.md` |
| 7.1, 72 ca | 54 ca hỏng trước khi tới bước kiểm, **18 ca** đã tới bước kiểm. Góp ý ghi 8 ca; con số 8 đến từ câu cũ của báo cáo, câu đó sót 10 ca của algorand-sdk. Đếm lại bằng [`R1/dem_72_ca.py`](R1/) | `WS7-duy/bao_cao/ch7.md`, `WS2-hien/bao_cao/ch5_1.md` |
| 7.2, 98/105 | Ghi rõ thuộc tập rộng hơn, gồm bốn nhóm thí nghiệm, ngoài 73 ca chính thức | `WS7-duy/bao_cao/ch7.md` |
| 6.4, UTQ-01 | Dẫn phép đo 109 ca ở 6.1.6, kèm giới hạn hai feature đã dùng khi chọn luật | `WS4-hao/bao_cao/ch6_bg10.md` |
| 5.1.3 và ghi chú nội bộ | Tiêu đề "5.1.3. Nhánh A+"; bỏ ghi chú về tệp của thành viên trong phụ lục nguồn và chương 6 | `WS2-hien/bao_cao/`, `WS3-thuyanh/bao_cao/`, `WS4-hao/bao_cao/` |
| Bài báo, câu về tính mới | Thu hẹp: đã có công trình chấm test sinh từ đặc tả bằng mutant; phần riêng là theo dõi lỗi qua từng khâu, chấm đặc tả UT bằng lỗi bắt được, đo chi phí cổng. Trang Tóm tắt của báo cáo sửa cùng ý | `WS1-hoang/arxiv/abstract.md`, `WS2-hien/arxiv/background_related_work.md`, `WS1-hoang/bao_cao/tom_tat.tex` |
| Bài báo, Contributions | C1–C4 thành bốn câu, giới hạn đặt sau | `WS7-duy/arxiv/introduction_rq_contributions.md` |
| Slide 4 | Tách V1.0 (kiểm test cho dự án Python/Behave) và hệ thống script thí nghiệm (15 lên 24, có bước agent sửa test) | `WS1-hoang/bao_ve/slide/` |
| 26 thành 27 số | Đã đổi | `REPRODUCE.md`, `Experiments/BANG_DOI_CHIEU_KET_LUAN.md` |
| Bìa, cam đoan, viết tắt | Thêm MSSV của bảy người, ngày và bảng ký ở lời cam đoan, danh mục viết tắt từ 5 lên 30 mục ([`F/`](F/)) | `WS5-luu/bao_cao/latex/` · **Chờ** bảy người ký; **chờ Hoàng** xác nhận cách ghi học hàm của thầy |
| `BAN_GIAO.md` và thư mục bảo vệ trong gói | Không xoá ở kho làm việc | **Chờ Hoàng** bỏ khi tạo kho nộp |

## Mục 4: điểm cần nói rõ hơn

| Góp ý | Đã làm |
|---|---|
| 63% token cạnh 15 lên 24 | Đặt cạnh nhau ở trang Tóm tắt, slide 21, bài báo và các chương nhắc con số này; ghi rõ là của cả gói cổng 2, cổng 4 và bước sửa |
| p = 0,0156 | Ghi là mức nhỏ nhất có thể khi chỉ bảy cụm có chênh; tính lại bằng [`R2/p_min.py`](R2/) |
| Phiếu 5, 5, 4, 5 | Gọi là ý kiến ban đầu của một người, cũng là người phát triển công cụ |
| UTQ-01 hai chiều | Bắt 102/107 nhưng 51/153 cảnh báo là báo nhầm; 50 ca ngoài mẫu không có ca nào để đo khả năng bắt |
| CRediT | Ghi ai hoàn tất phần chuyển người ngày 20/12, kèm mã commit (`CONTRIBUTIONS.md`, phụ lục CRediT). **Chờ Duy** đọc lại |
| AI_USAGE | Thêm mục về commit do AI chạy trên máy chính. **Chờ Hoàng** xác nhận ai đọc lại, đọc toàn bộ hay theo mẫu |

## Mục 5: việc trước buổi bảo vệ

| Góp ý | Đã làm | Còn lại |
|---|---|---|
| 11 lượt trượt của A+ lượt 2 | Đề xuất nhãn ([`A/phan_loai_11_luot.csv`](A/)): 6 ca python-docx cùng lỗi nối `context.table` như RQ1, 4 ca algorand-sdk gọi sai API, 1 ca sai giá trị kỳ vọng. Chưa đổi số nào trong báo cáo | **Chờ Thuỳ Anh** duyệt cột `duyet_boi`. Có đưa vào RQ1 hay không: Hiền, Duy và Hoàng quyết |
| V1.0 với `environment.py` | Tìm ra nguyên nhân trong mã và viết sẵn cách trả lời ([`A/v1_environment_py.md`](A/)) | **Chờ Việt** đọc |
| Dockerfile trên máy sạch | Dựng thử được trong container, có thêm chứng chỉ proxy nên chưa tính là máy sạch ([`A/docker_build_log.txt`](A/)) | **Chờ Lưu hoặc Hoàng** dựng trên máy sạch và lưu log |
| Tập trình diễn với đầu vào mới | Chưa làm | Cả nhóm |
| Một trang tóm tắt bốn RQ | Slide 24, mỗi RQ một số chính và một giới hạn | Hoàng đọc lại lời nói |

Mục 6 của góp ý là hướng sau học phần, chưa làm.

## Kiểm và dựng lại

- Từng nhóm việc có README riêng: [`A/`](A/), [`F/`](F/), [`R1/`](R1/), [`R2/`](R2/).
- Tự kiểm theo mục 7 trên bản dựng thử: PDF báo cáo không còn "một biến", "viết)"; "98/105" chỉ còn một chỗ, kèm phạm vi; không có tên công ty hay tên công cụ trong báo cáo và bài báo.
- Thứ tự dựng chính thức sau khi gộp: báo cáo (`WS5-luu/bao_cao/latex/ghep.py`), rồi `WS1-hoang/bao_ve/slide/tai_lieu.py` vì số thứ tự tài liệu đã đổi, rồi slide (`ghep_slide.py`), Word (`WS1-hoang/bao_cao/word/dung_word.py`) và bài báo (`WS1-hoang/arxiv/latex.py --pdf`).

**Phần dùng AI:** Claude Code đọc góp ý, sửa nguồn, viết script và bảng này theo yêu cầu của Hào. Chủ từng phần duyệt lại trước khi gộp.
