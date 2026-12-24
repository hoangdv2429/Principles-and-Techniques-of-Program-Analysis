"""BG-19: ghép slide bảo vệ của cả nhóm thành slide_bao_ve.pptx, theo slide báo cáo tiến độ lần 1.

Chuẩn lần 1 (Hoàng chốt 17/12) áp cho cả hai mặt:
- Mẫu: layout, nền, logo, font, màu của Presentation/Report_1/*.pptx; nhãn phần ở góc phải; ghi chú có thời lượng gợi ý
  và "NẾU BỊ HỎI".
- Luồng nội dung: khung năm phần của lần 1, nối tiếp từ báo cáo tiến độ 2 (M2) bằng slide tu_m2 (Hoàng yêu cầu 20/12). Cột LAN1
  trong THU_TU ghi slide lần 1 tương ứng; "mới" là slide lần 1 chưa có.

Nội dung: slide và lời nói của từng người trong work/WS<n>/bao_ve/, chương báo cáo, data.json. Biên bản ghi nhận của bộ phận
lấy từ bien_ban.json (xem trường trang_thai: "giả định" hay "đã ký").

  python ghep_slide.py            # cần python-pptx; chạy từ bất kỳ đâu
  python ghep_slide.py --check    # kiểm: số có nguồn, slide chép nguyên đủ chữ, nguồn chưa đổi, không có tên riêng (quy tắc 9)
  python ghep_slide.py --chot     # như --check, và báo lỗi nếu biên bản còn là giả định; chạy trước khi trình bày
"""
import copy
import datetime
import hashlib
import importlib.util
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

from lxml import etree
from PIL import Image, ImageFont
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_TICK_LABEL_POSITION
from pptx.enum.dml import MSO_LINE
from pptx.enum.dml import MSO_THEME_COLOR as TC
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import CONTENT_TYPE as CT
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.parts.chart import ChartPart
from pptx.parts.embeddedpackage import EmbeddedXlsxPart
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = HERE / "slide_bao_ve.pptx"
MAU_LAN1 = ROOT / "Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx"
INFO = ROOT / "work/WS5-luu/bao_cao/latex/info.tex"  # giảng viên (dùng chung với báo cáo)
# Tên đề tài như slide lần 1, lần 2 và biên bản (Hoàng chọn 24/12); báo cáo giữ tên riêng ở info.tex.
TEN_DE_TAI = "Đánh giá khả năng phát hiện lỗi của kiểm thử do tác tử LLM sinh từ đặc tả yêu cầu"
NGAY = "26/12/2026"

NGUOI = {
    "WS1-hoang": "Đỗ Việt Hoàng", "WS2-hien": "Nguyễn Thị Thu Hiền", "WS3-thuyanh": "Đinh Thuỳ Anh",
    "WS4-hao": "Đoàn Chính Hào", "WS5-luu": "Ngô Văn Tấn Lưu", "WS6-viet": "Trần Tuấn Việt",
    "WS7-duy": "Lê Hoàng Duy",
}
W1, W2, W3, W4, W5, W6, W7 = NGUOI

PHAN = {  # 5 phần như lần 1 -> dòng mô tả ở slide Nội dung
    "1 · Bài toán": "Vấn đề tại bộ phận, thay đổi từ M2, hiện trạng, ý chính",
    "2 · Câu hỏi và cách giải quyết": "4 câu hỏi nghiên cứu, benchmark, thiết kế, cách đo, bốn cổng",
    "3 · Cơ sở lý thuyết": "Chương 9 và ba bài gốc, bốn khoảng trống",
    "4 · Kết quả": "Cải tiến, RQ1–RQ4, một ca cụ thể, ý kiến ban đầu ở bộ phận",
    "5 · Kết luận và kế hoạch": "Tóm tắt bốn RQ, đóng góp, biên bản của bộ phận, kế hoạch",
}
P1, P2, P3, P4, P5 = PHAN

# Thứ tự trình bày: (phần, người trình bày, hàm dựng, slide gốc của người đó, slide lần 1 tương ứng, lời nói).
# Lời nói: None = mục cùng tên trong loi_noi.md; hoặc danh sách (thư mục, slide, câu dừng) chép từ loi_noi.md của từng người.
THU_TU = [
    ("Mở đầu", W1, "trang_bia", None, "1", None),
    ("Mở đầu", W1, "noi_dung", None, "2", None),
    (P1, W4, "bai_toan", 1, "3", [(W4, 1, None)]),
    (P1, W1, "tu_m2", None, "mới", None),
    (P1, W5, "hien_trang_quy_trinh", None, "4", None),
    (P1, W1, "y_chinh", None, "mới", None),
    (P2, W7, "bon_rq", None, "5", None),
    (P2, W5, "du_lieu", None, "6", None),
    (P2, W7, "thiet_ke", 2, "7", None),
    (P2, W7, "phuong_phap_do", None, "9", None),
    (P2, W4, "to_be", 2, "mới", None),
    (P3, W2, "ly_thuyet", None, "10–12", None),
    (P3, W2, "khoang_trong", 1, "13", None),
    (P4, W1, "cai_tien", None, "14", None),
    (P4, W2, "ket_qua_rq1", 3, "17", None),
    (P4, W6, "ket_qua_rq2", 1, "17", None),
    (P4, W7, "ket_qua_rq3", 3, "17", None),
    (P4, W7, "ca_sot_loi", None, "mới", None),
    (P4, W3, "ca_ut_415", 1, "19", [(W3, 1, None)]),
    (P4, W3, "a_aplus", 2, "19", None),
    (P4, W6, "bg09", 2, "mới", None),
    (P4, W4, "case_devbench", 3, "mới", [(W4, 3, None)]),
    (P4, W4, "bg10", 4, "mới", None),
    (P5, W1, "bon_tra_loi", None, "18", None),
    (P5, W1, "doi_chieu", None, "20", None),
    (P5, W2, "dong_gop", None, "21", None),
    (P5, W1, "bien_ban", None, "mới", None),
    (P5, W1, "ke_hoach", None, "22", None),
    (P5, W1, "cam_on", None, "23", None),
]
# Người nói (Hoàng, 24/12): mỗi phần một hoặc hai người, đổi một lần. Cột thứ hai của THU_TU là người soạn nội dung, vẫn dùng để
# lấy nguồn và để biết ai trả lời câu hỏi. (người nói, slide cuối người đó nói tới)
LUOT_NOI = [(W1, "tu_m2"), (W5, "y_chinh"), (W3, "thiet_ke"), (W4, "to_be"), (W2, "khoang_trong"), (W7, "ca_sot_loi"), (W6, "bg10"),
            (W2, "dong_gop"), (W1, "cam_on")]
NOI, _i = {}, 0
for _t in THU_TU:
    NOI[_t[2]] = LUOT_NOI[_i][0]
    _i += _t[2] == LUOT_NOI[_i][1]
# Lời chép nguyên từ bài của người soạn, nay người khác đọc: đổi chỗ xưng "em" chỉ người soạn. hàm -> [(cũ, mới)]
DOI_XUNG = {
    "ca_ut_415": [("Em xếp 415", "Thuỳ Anh xếp 415"), ("em duyệt; Hiền và anh Hoàng", "Thuỳ Anh duyệt; Hiền và Hoàng")],
    "case_devbench": [("nên em thử", "nên Hào thử")],
}
DANG_NOI = None  # người nói của slide đang dựng

# Phụ lục: slide gốc của từng người đã rút gọn ở phần chính, giữ nguyên chữ để tra cứu. (tiêu đề, thư mục, slide, hàm)
PHU_LUC = [
    ("Phụ lục: hiện trạng tại bộ phận, đủ năm chỉ số", W5, 1, "hien_trang"),
    ("Phụ lục: quy trình đề xuất (TO-BE), chi tiết", W4, 2, "to_be_chu"),
    ("Phụ lục: ba nguyên tắc phương pháp luận", W2, 2, "ba_nguyen_tac"),
    ("Phụ lục: DevBench, dữ liệu nền", W5, 3, "nen_devbench"),
    ("Phụ lục: luật gợi ý UTQ-01", W3, 3, "utq01"),
    ("Phụ lục: ba việc để đặc tả UT có ích", W3, 4, "ba_viec"),
]
# Phụ lục dựng thêm ngày 20/12 theo góp ý soát slide: chi tiết phương pháp chuyển khỏi slide chính. (tiêu đề, hàm, câu dẫn khi mở)
PHU_LUC_THEM = [
    ("Phụ lục: phép kiểm, đơn vị, cụm và khoảng tin cậy", "thong_ke", "Mở khi được hỏi về thống kê: đơn vị phân tích, phân cụm, hiệu chỉnh nhiều phép kiểm."),
    ("Phụ lục: chi phí của lượt xác nhận", "chi_phi", "Mở khi được hỏi con số 63% gồm gì và thiếu gì."),
    ("Phụ lục: KC đo gì, mẫu số và loại trừ", "kc_do_gi", "Mở khi được hỏi KC có phải là khả năng bắt lỗi thật không."),
    ("Phụ lục: thấy code hay chạy được test? Thiết kế 2×2", "hai_nhan_hai", "Mở khi được hỏi lợi ích ở RQ2 đến từ đâu. Ba ô có số là dữ liệu cũ; ô thứ tư chưa chạy."),
    ("Phụ lục: tách phần của từng cổng, cùng ngân sách", "tach_cong", "Mở khi được hỏi cổng nào có tác dụng. Bên trái là mô tả trên dữ liệu cũ; bên phải là đề xuất, chưa chạy."),
    ("Phụ lục: ai gán nhãn, kiểm lại thế nào", "nguoi_gan_nhan", "Mở khi được hỏi về độ tin cậy của nhãn."),
    ("Phụ lục: bốn cải tiến, chi tiết", "cai_tien_bang", "Bảng đầy đủ của slide Cải tiến."),
    ("Phụ lục: quy trình thực nghiệm", "quy_trinh", "Mở khi được hỏi các bước chạy thí nghiệm."),
    ("Phụ lục: khái niệm nền từ Chương 9", "khai_niem", "Mở khi được hỏi về khái niệm của Chương 9."),
    ("Phụ lục: ba bài báo gốc, luận điểm chính", "ba_bai_goc", "Mở khi được hỏi bài gốc làm gì."),
    ("Phụ lục: từ ba bài gốc đến thiết kế của nhóm", "thiet_ke_tu_bai_goc", "Mở khi được hỏi phần nào của bài gốc nhóm không thực hiện."),
]
# Bốn slide cuối của PHU_LUC_THEM vốn là slide chính, chuyển xuống phụ lục tối 20/12 để vào phần kết quả sớm hơn; giữ nguyên nội dung.
CHUYEN_PL = {"quy_trinh": W7, "khai_niem": W2, "ba_bai_goc": W2, "thiet_ke_tu_bai_goc": W2}
GIU_NGUYEN = {"ca_ut_415", "case_devbench", "bg10"}  # slide chính chép nguyên chữ của người làm (trừ tiêu đề)

# Góp ý lần 3 của thầy (23/12): câu trong bài riêng phải sửa trên slide chung. File của ai người đó sửa; trong lúc chờ, script đổi câu khi đọc.
# file -> [(câu cũ, câu mới)]. Chủ file đã sửa thì câu cũ không còn, cặp đó hết tác dụng. Không thấy cả hai câu: in LƯU Ý để đọc lại.
B3, B4 = f"work/{W3}/bao_ve", f"work/{W4}/bao_ve"
THAY_CAU = {
    f"{B3}/slides.pptx": [  # cùng câu với PR #180
        ("bắt 108/109, 0 báo nhầm", "bắt 108/109; chưa đo được báo nhầm vì cả 109 ca không kiểm được")],
    f"{B3}/loi_noi.md": [
        ("luật bắt 108 ca, không báo nhầm.", "luật bắt 108 ca. Cả 109 ca đều không kiểm được, nên lần đo này không cho biết luật báo nhầm bao nhiêu."),
        ("Trên 109 ca sinh lại thì không báo nhầm, nhưng vẫn là hai feature đã dùng để chọn luật.",
         "Trên 109 ca sinh lại thì không đo được báo nhầm, vì cả 109 ca đều không kiểm được; đó cũng là hai feature đã dùng để chọn luật.")],
    f"{B4}/slides.md": [
        ("luật UTQ-01 báo nhầm 51/153 trên mẫu gốc; đo lại", "luật UTQ-01 bắt 102/107 ca trên mẫu gốc nhưng 51/153 cảnh báo là báo nhầm; đo lại"),
        ("2 ca chọn theo quy tắc ghi trước khi có kết quả, trả lời", "2 ca chọn bằng hàm băm (quy tắc chốt 12/12, trước báo cáo tổng hợp, khi đã có kết quả thô của 20/38 cặp), trả lời"),
        ("*Mô tả; ý kiến của một người.*", "*Mô tả; ý kiến ban đầu của một người, cũng là người phát triển công cụ.*"),
        ('- **Biên bản ký 18/12:** "đã hoặc đang áp dụng" từ 15/12; chỉ **cổng 1** có mã (gợi ý), cổng 2–4 mới là đề xuất; PR công cụ **chưa gộp**.',
         "- **Cổng 1 đang thử ở dạng gợi ý:** chỉ cổng này có mã trong công cụ, **đã gộp 24/12**; cổng 2–4 mới là đề xuất. Biên bản ký 18/12 chọn mức "
         "“đã hoặc đang áp dụng”, tính từ 15/12.")],
    f"{B4}/loi_noi.md": [
        ("ca chọn bằng quy tắc commit trước khi có kết quả;", "ca chọn bằng hàm băm theo quy tắc chốt ngày 12/12, trước báo cáo tổng hợp. Lúc đó kho đã có kết quả thô của 20 trên 38 cặp, gồm cả hai ca này, nên nhóm không nói là chốt khi chưa có kết quả;"),
        ("vì luật báo nhầm 51 trên 153 cảnh báo;", "vì trên mẫu gốc luật bắt 102 trên 107 ca không kiểm được, nhưng 51 trên 153 cảnh báo là báo nhầm;")],
}
CHUA_KHOP = set()  # cặp mà file nguồn không có câu cũ lẫn câu mới


def thay_cau(f, t, kiem_du=False):
    """Đổi các câu của file f trong đoạn chữ t; kiem_du: t là cả file, nên phải thấy câu cũ hoặc câu mới."""
    for cu, moi in THAY_CAU.get(f, []):
        if kiem_du and cu not in t and moi not in t:
            CHUA_KHOP.add(f"{f}: {cu[:60]}…")
        t = t.replace(cu, moi)
    return t


def doc_bai(ws, ten):
    """Đọc slides.md hoặc loi_noi.md của một người, đã đổi các câu trong THAY_CAU."""
    f = f"work/{ws}/bao_ve/{ten}"
    return thay_cau(f, (ROOT / f).read_text(encoding="utf-8"), True)


AN = {"doi_chieu"}  # slide ẩn khi trình chiếu (Hoàng, 20/12): vẫn giữ số trang, không tính giờ, PDF bỏ qua

# Câu hỏi dự kiến -> slide, theo thứ tự câu trong loi_noi.md của từng người (Hoàng: tra_loi_bao_ve.md).
HOI = {
    W1: ["bg09"] * 5 + ["to_be", "bg09", "cam_on", "bg09", "bien_ban"],
    W2: ["ket_qua_rq1"] * 4 + ["dong_gop", "ca_ut_415"] + ["khoang_trong"] * 2,
    W3: ["ca_ut_415"] * 3 + ["a_aplus"] * 3,
    W4: ["bai_toan", "to_be", "to_be", "case_devbench", "case_devbench", "case_devbench", "bg10", "bg10", "bg10", "bg10", "case_devbench"],
    W5: ["hien_trang_quy_trinh"] * 5 + ["du_lieu"] * 2,
    W6: ["bg09"],
    W7: ["ket_qua_rq2", "thiet_ke", "a_aplus", "ket_qua_rq3"],
}

# Nguồn của các con số trên từng slide (quy tắc 10); slide không ghi thì không có số cần nguồn.
BC = {w: f"work/{w}/bao_cao" for w in NGUOI}
NGUON_SO = {
    "bai_toan": ["data.json"],
    "tu_m2": ["work/WS1-hoang/phan-tich-ca/kiem_suy_doan.md", f"work/{W2}/e2_results.md", "Presentation/Report_2/bao-cao-tien-do-2-1TT-25-11.pptx", "data.json",
              "work/WS1-hoang/ne-loi/ket_qua.json", f"work/{W4}/bao_ve/slides.md", "USAGE.md"],
    "hien_trang_quy_trinh": [f"work/{W5}/bao_ve/slides.pptx"],
    "y_chinh": ["work/WS1-hoang/hinh1/hinh1.json", "data.json", f"{BC[W7]}/ch4.md"],
    "du_lieu": ["data.json", "thong_ke_them.json", f"{BC[W7]}/ch4.md", f"work/{W5}/bao_ve/slides.pptx", f"{BC[W4]}/ch6_devbench.md"],
    "thiet_ke": ["work/WS1-hoang/y-kien-1-2/ket_qua.md", f"work/{W7}/bao_ve/slides.md", f"{BC[W7]}/ch4.md"],
    "quy_trinh": [f"{BC[W7]}/ch4.md", "Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx"],
    "phuong_phap_do": ["thong_ke_them.json", f"{BC[W7]}/ch4.md"],
    "to_be": [f"work/{W4}/bao_ve/slides.md", "data.json", "USAGE.md"],
    "khoang_trong": [f"work/{W2}/bao_ve/slides.md", f"{BC[W2]}/ch2.md"],
    "ly_thuyet": ["Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx"],
    "ba_bai_goc": ["Presentation/Report_1/bao-cao-tien-do-1TT-19-11.pptx"],
    "thiet_ke_tu_bai_goc": ["tai_lieu.json"],
    "cai_tien": ["data.json"],
    "ket_qua_rq1": [f"work/{W2}/bao_ve/slides.md", f"work/{W3}/bao_ve/data.json"],
    "ket_qua_rq2": ["data.json", "thong_ke_them.json", f"work/{W6}/bao_ve/slides.md", "work/WS1-hoang/ne-loi/ket_qua.json"],
    "ket_qua_rq3": ["thong_ke_them.json", f"work/{W7}/bao_ve/slides.md", f"work/{W7}/bao_ve/loi_noi.md", f"{BC[W7]}/ch5_3.md"],
    "ca_sot_loi": ["ca_sot_loi.json"],
    "a_aplus": [f"work/{W3}/bao_ve/slides.pptx", f"work/{W7}/aplus_vs_noise.md", "results/Aplus2/README.md", "data.json", f"work/{W7}/aplus_vs_noise.md"],
    "bg09": ["data.json", "thong_ke_them.json", f"work/{W6}/bao_ve/slides.md", f"work/{W6}/xac_nhan/ket_qua.md", "work/WS1-hoang/bg09-best2/README.md",
             f"work/{W6}/test_diff/README.md"],
    "bon_tra_loi": ["data.json", f"work/{W3}/bao_ve/data.json", f"{BC[W7]}/ch5_3.md"],
    "doi_chieu": ["data.json", "tai_lieu.json", "bien_ban.json", f"work/{W2}/bao_ve/slides.md"],
    "dong_gop": ["data.json", f"work/{W6}/bao_ve/slides.md", f"{BC[W7]}/ch4.md", f"work/{W7}/bao_ve/slides.md", f"{BC[W7]}/ch3_1_3_3.md", f"work/{W2}/bao_ve/slides.md",
                 "work/WS1-hoang/ne-loi/ket_qua.json"],
    "bien_ban": ["data.json", "bien_ban.json", f"work/{W3}/bao_ve/data.json"],
    "ke_hoach": ["data.json", "tai_lieu.json"],
    # phụ lục dựng thêm
    "thong_ke": ["thong_ke_them.json", "data.json", f"work/{W2}/bao_ve/slides.md", f"work/{W6}/bao_ve/slides.md", f"work/{W7}/bao_ve/slides.md",
                 "work/WS1-hoang/y1-mo-rong/ket_qua.txt"],
    "chi_phi": ["thong_ke_them.json", f"work/{W6}/xac_nhan/ket_qua.md", f"work/{W7}/ops.md"],
    "kc_do_gi": ["thong_ke_them.json", f"work/{W6}/bao_ve/slides.md", "data.json"],
    "hai_nhan_hai": ["work/WS1-hoang/y-kien-1-2/ket_qua.md", "work/WS1-hoang/y-kien-1-2/ket_qua_y2.txt"],
    "tach_cong": ["data.json", "thong_ke_them.json", f"work/{W6}/bao_ve/loi_noi.md", "work/WS1-hoang/bg09-best2/README.md"],
    "nguoi_gan_nhan": [f"work/{W2}/bao_ve/slides.md", f"work/{W3}/agreement.md", f"{BC[W3]}/ch6.md", f"work/{W4}/bao_ve/slides.md"],
    "cai_tien_bang": ["data.json"],
}


def goi(ws):
    return "Thuỳ Anh" if ws == W3 else NGUOI[ws].split()[-1]


TL_MOI = 11  # số tài liệu mỗi trang; 12 thì tràn khi danh mục có thêm ba bài (23/12)


def so_slide(ham):
    return next(i for i, t in enumerate(THU_TU, 1) if t[2] == ham)


def so_pl(ham):
    """Số trang của một slide phụ lục dựng thêm, hoặc của slide nguyên chữ trong PHU_LUC."""
    tl = -(-len(json.loads((HERE / "tai_lieu.json").read_text(encoding="utf-8"))) // TL_MOI)
    cu = [h for *_, h in PHU_LUC]
    if ham in cu:
        return len(THU_TU) + tl + cu.index(ham) + 1
    return len(THU_TU) + tl + len(cu) + 1 + [h for _, h, _ in PHU_LUC_THEM].index(ham) + 1


def duong(f):
    return HERE / f if (HERE / f).exists() else ROOT / f


# Bảng màu của slide lần 1
INK, CHI, RED, PINK, GREY, LINE, CAM, WHITE = (
    "262626", "595959", "C00000", "FBE9E9", "F2F2F2", "A6A6A6", "D98E04", "FFFFFF")
THEME = dict(dk2=INK, lt2=GREY, accent1=RED, accent2=PINK, accent3=CHI, accent4=LINE, accent5=CAM, accent6="7F7F7F")
MAU_THEME = {INK: TC.TEXT_2, GREY: TC.BACKGROUND_2, RED: TC.ACCENT_1, PINK: TC.ACCENT_2, CHI: TC.ACCENT_3,
             LINE: TC.ACCENT_4, CAM: TC.ACCENT_5, WHITE: TC.BACKGROUND_1}
CLR_MAP = dict(bg1="lt1", tx1="dk1", bg2="lt2", tx2="dk2")  # nền 2 là màu nhạt, chữ 2 là màu đậm
FONT, MONO = "Times New Roman", "Courier New"
X0, X1, Y0, Y1 = 0.5, 9.5, 1.05, 6.7   # vùng nội dung (inch), khổ 10 x 7,5 như lần 1
NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"


# ---------- đo chữ (TeX Gyre Termes/Cursor cùng độ rộng với Times New Roman/Courier New) ----------

TG = Path("/usr/share/texmf/fonts/opentype/public/tex-gyre")
_fonts = {}


def font(bold=False, italic=False, mono=False):
    k = (bool(bold), bool(italic), bool(mono))
    if k not in _fonts:
        kieu = {(0, 0): "regular", (1, 0): "bold", (0, 1): "italic", (1, 1): "bolditalic"}[(int(bool(bold)), int(bool(italic)))]
        _fonts[k] = ImageFont.truetype(str(TG / f"texgyre{'cursor' if mono else 'termes'}-{kieu}.otf"), 200)
    return _fonts[k]


def rong(text, size, bold=False, italic=False, mono=False):
    """Độ rộng (inch) của một dòng chữ cỡ size pt."""
    return font(bold, italic, mono).getlength(text) / 200 * size / 72


def so_dong(runs, size, width):
    """Số dòng khi xuống dòng theo từ. runs: [(chữ, {b,i,m})]."""
    tu, dong, x = [], 1, 0.0
    for text, f in runs:
        for manh in re.findall(r"[^\S\xa0]+|(?:\S|\xa0)+", text):
            tu.append((manh, f))
    i = 0
    while i < len(tu):
        if tu[i][0].isspace():
            x += rong(" ", size)
            i += 1
            continue
        w, j = 0.0, i
        while j < len(tu) and not tu[j][0].isspace():  # một từ có thể gồm nhiều run
            t, f = tu[j]
            w += rong(t, size, f.get("b"), f.get("i"), f.get("m"))
            j += 1
        if x > 0 and x + w > width:
            dong, x = dong + 1, 0.0
        while w > width:                                # từ dài hơn cả dòng
            dong, w = dong + 1, w - width
        x += w
        i = j
    return dong


def cao(paras, size, width, sau=0.35):
    """Chiều cao (inch) của các đoạn; sau = khoảng cách sau đoạn, tính theo cỡ chữ."""
    h = 0.0
    for p in paras:
        s = size * p.get("k", 1)
        h += so_dong(p["runs"], s, width - (0.22 if p.get("bullet") else 0)) * s * 1.2 / 72 + sau * size / 72
    return h - (sau * size / 72 if paras else 0)


def vua(paras, width, height, tu=20, den=12):
    s = tu
    while s > den and cao(paras, s, width) > height:
        s -= 0.5
    if cao(paras, s, width) > height:
        raise SystemExit(f"tràn chữ ở cỡ {s}: {paras[0]['runs'][0][0][:60]!r} "
                         f"({cao(paras, s, width):.2f} > {height:.2f} inch)")
    return s


# ---------- đọc markdown, lời nói ----------

def runs_md(s):
    """**đậm**, *nghiêng*, `mã` -> [(chữ, định dạng)]."""
    s = re.sub(r"(?<=\d) → (?=\d)|(?<=\bp) (?=[<=])|(?<=\bp[ \xa0][<=]) (?=\d)|(?<=\bn) (?==)|(?<=\bn[ \xa0]=) (?=\d)", lambda m: m.group(0).replace(" ", "\xa0"), s.replace("\\|", "|"))
    out, f, i = [], {}, 0
    buf = ""

    def day():
        nonlocal buf
        if buf:
            out.append((buf, dict(f)))
            buf = ""
    while i < len(s):
        if s.startswith("\\*", i):  # dấu sao thật
            buf += "*"; i += 2
        elif s.startswith("**", i):
            day(); f["b"] = not f.get("b"); i += 2
        elif s[i] == "*":
            day(); f["i"] = not f.get("i"); i += 1
        elif s[i] == "`":
            day(); f["m"] = not f.get("m"); i += 1
        else:
            buf += s[i]; i += 1
    day()
    return [(t, {k: v for k, v in g.items() if v}) for t, g in out]


def md_goc(ws, n):
    """Nguyên văn một slide markdown (kể cả tiêu đề)."""
    t = doc_bai(ws, "slides.md")
    return re.search(rf"(?ms)^# Slide {n}\s*[–-]\s*(.*?)(?=^# Slide |\Z)", t).group(1)


def doc_slides_md(ws):
    """-> {số: dict(title, blocks)}; block = (loại, dữ liệu)."""
    path, out = ROOT / f"work/{ws}/bao_ve/slides.md", {}
    for n in re.findall(r"(?m)^# Slide (\d+)", path.read_text(encoding="utf-8")):
        title, than = md_goc(ws, int(n)).split("\n", 1)
        blocks, lines, i = [], than.splitlines(), 0
        while i < len(lines):
            ln = lines[i].rstrip()
            if not ln.strip():
                i += 1
            elif ln.startswith("- "):
                items = []
                while i < len(lines) and lines[i].startswith("- "):
                    items.append(runs_md(lines[i][2:].strip())); i += 1
                blocks.append(("bullets", items))
            elif ln.startswith("|"):
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    cells = re.split(r"(?<!\\)\|", lines[i].strip())[1:-1]
                    if not all(re.fullmatch(r"\s*:?-+:?\s*", c) for c in cells):
                        rows.append([runs_md(c.strip()) for c in cells])
                    i += 1
                blocks.append(("table", rows))
            elif m := re.match(r"!\[(.*?)\]\((.*?)\)", ln):
                blocks.append(("image", (m.group(1), (path.parent / m.group(2)).resolve()))); i += 1
            elif ln.startswith("Nguồn:"):
                blocks.append(("source", runs_md(ln))); i += 1
            elif re.fullmatch(r"\*\*[^*]+\*\*", ln.strip()):
                blocks.append(("head", runs_md(ln.strip()))); i += 1
            else:
                blocks.append(("para", runs_md(ln.strip()))); i += 1
        out[int(n)] = dict(title=title.strip(), blocks=blocks)
    return out


def tach_dau(runs):
    """Tách phần dẫn (đậm ở đầu, hoặc chữ trước ': ' đầu tiên) khỏi phần còn lại."""
    if runs and runs[0][1].get("b") and len(runs) > 1 and re.match(r"\s*[:.(]", runs[1][0]) is not None \
            or runs and runs[0][1].get("b") and runs[0][0].rstrip().endswith((":", ".")):
        dau = runs[0][0].strip().rstrip(":")
        con = [(re.sub(r"^\s*:?\s*", "", runs[1][0]), runs[1][1])] + runs[2:]
        return [(dau, {"b": True})], con
    n, mo = 0, 0
    for k, (t, f) in enumerate(runs):
        for j, c in enumerate(t):
            mo += (c == "(") - (c == ")")
            if c == ":" and mo == 0 and not f.get("m") and t[j + 1:j + 2] == " " and n + j <= 110:
                dau = [(a, {**g, "b": True}) for a, g in runs[:k]] + ([(t[:j], {**f, "b": True})] if t[:j] else [])
                con = ([(t[j + 2:], f)] if t[j + 2:] else []) + runs[k + 1:]
                m = re.fullmatch(r"(.+?) (\(.*\))", "".join(a for a, _ in dau))
                if m and len(m.group(0)) > 30:  # chú thích dài trong ngoặc: để ở phần nội dung
                    dau, con = [(m.group(1), {"b": True})], [(m.group(2) + ": ", {})] + con
                if sum(len(a) for a, _ in dau) > 50:  # câu dài, không phải phần dẫn
                    return None, runs
                return dau, con
        n += len(t)
        if n > 110:
            break
    return None, runs


def doc_loi_noi(ws):
    """Lời nói trong loi_noi.md của từng người -> {số slide: lời nói}; bỏ câu chuyển ý vì thứ tự ghép khác."""
    t = doc_bai(ws, "loi_noi.md")
    if ws == W6:  # hai đoạn, mỗi đoạn một slide
        doan = [p.strip() for p in t.split("\n## ")[0].split("\n\n")[1:] if p.strip()]
        if len(doan) != 2:
            raise SystemExit(f"loi_noi.md của WS6 có {len(doan)} đoạn, cần 2")
        return {1: doan[0], 2: doan[1]}
    out = {}
    for m in re.finditer(r"(?ms)^#{2,3} Slide (\d+)\b[^\n]*\n(.*?)(?=^#{2,3} |\Z)", t):
        dong = [re.sub(r"^>\s?", "", ln) for ln in m.group(2).splitlines() if not re.match(r"\*Chuyển ý:\*", ln)]
        out[int(m.group(1))] = re.sub(r"\n{2,}", "\n", "\n".join(dong)).strip().replace("`", "")
    return out


def doc_loi_khung(D):
    """loi_noi.md của thư mục này -> {hàm: (lời nói, nguồn soạn, [(hỏi, đáp)])}."""
    b, so = D["bb"], D["so"]
    kn = b["kha_nang_ap_dung"]
    thay = {"ngay_ky": b["ngay_ky"], "kha_nang_thuong": kn[0].lower() + kn[1:],
            "cau_muc_4": "đã xem các kết quả chính" + (", đồng ý góp ý và đánh giá lượt xác nhận bộ kiểm chứng"
                                                       if b["muc_4_gop_y_danh_gia"] else "")}
    out = {}
    for m in re.finditer(r"(?ms)^### (\w+)\n(.*?)(?=^### |\Z)", (HERE / "loi_noi.md").read_text(encoding="utf-8")):
        t = re.sub(r"\{(\w+)\}", lambda k: str(thay.get(k.group(1)) or so[k.group(1)]), m.group(2).strip())
        tu = re.match(r"Soạn từ: (.+)\n+", t)
        t = t[tu.end():] if tu else t
        hoi = re.findall(r"(?m)^HỎI: (.+?) → (.+)$", t)
        noi = re.sub(r"\n{2,}", "\n", re.sub(r"(?m)^HỎI: .*$", "", t)).strip()
        out[m.group(1)] = (noi, tu.group(1) if tu else None, hoi)
    return out


def bo_md(t):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    return re.sub(r"(?m)^- ", "• ", t.replace("**", "").replace("`", "")).strip()


def doc_hoi(D):
    """Câu hỏi dự kiến của từng người -> {hàm: [(hỏi, đáp, người soạn)]}."""
    out = {}
    for ws, cho in HOI.items():
        if ws == W1:
            t = (HERE.parent / "tra_loi_bao_ve.md").read_text(encoding="utf-8")
            cau = []
            for m in re.finditer(r"(?ms)^## Câu (\d+)(?: \(nhóm tự thêm\))?\. (.*?)\n(.*?)(?=^## |\Z)", t):
                dap = re.search(r"(?s)\*\*Trả lời\.\*\* (.*?)(?=\n\n\*\*(?:Căn cứ|Nguồn|Đường sửa|Hiện trạng|Giới hạn)|\Z)",
                                m.group(3)).group(1)
                dap = re.sub(r"\n+", "\n", dap)
                dap = re.sub(r" ?\[nếu kịp[^\]]*\]", "", dap)  # lời dặn khi soạn, không phải câu trả lời
                dap = re.sub(r"\*\*\[điền ô được tích[^\]]*\]\*\*", f'"{D["bb"]["kha_nang_ap_dung"]}"', dap)
                if "[điền" in dap:
                    raise SystemExit(f"tra_loi_bao_ve.md câu {m.group(1)} còn chỗ trống")
                cau.append((m.group(2), f"{dap} (căn cứ, giới hạn: tra_loi_bao_ve.md, câu {m.group(1)})"))
        else:
            t = doc_bai(ws, "loi_noi.md")
            if ws == W3:
                cau = re.findall(r"(?m)^- \*\*(.+?)\*\* (.+)$", t.split("## Nếu thầy hỏi")[1])
            elif ws == W6:
                cau = [("Cổng 2 khác gì cho agent thấy code?", t.split("\n## ")[1].split("\n\n", 1)[1])]
            else:
                hang = re.findall(r"(?m)^\| (.+?) \| (.+?) \|$", t.split("## Câu hỏi có thể gặp")[1])
                cau = [h for h in hang if h[0] != "Câu hỏi" and not set(h[0]) <= set("- ")]
        if len(cau) != len(cho):
            raise SystemExit(f"{ws}: có {len(cau)} câu hỏi dự kiến, HOI ghi {len(cho)}")
        for (q, a), k in zip(cau, cho):
            out.setdefault(k, []).append((bo_md(q), bo_md(a), ws))
    return out


# ---------- vẽ ----------

KIEU = {"xam": (GREY, None, INK, RED), "hong": (PINK, None, INK, RED), "do": (RED, None, WHITE, WHITE),
        "vien": (WHITE, RED, INK, RED), "trang": (WHITE, None, INK, RED)}
LE, LE_D = 0.15, 0.1  # lề trong thẻ


def to(fill, rgb):
    fill.solid()
    fill.fore_color.theme_color = MAU_THEME[rgb]


def tex(ten):
    m = re.search(r"\\newcommand\{\\%s\}\{(.*?)\}\s*$" % ten, INFO.read_text(encoding="utf-8"), re.M | re.S)
    return m.group(1).replace("--", "–")


def P(text, bullet=False, **f):
    d = dict(runs=runs_md(text) if isinstance(text, str) else text, bullet=bullet, k=f.pop("k", 1))
    rgb = f.pop("rgb", None)
    if f:
        d["runs"] = [(t, {**g, **f}) for t, g in d["runs"]]
    if rgb:
        d["rgb"] = rgb
    return d


def ghi(tf, paras, size, rgb=INK, can=None, sau=0.3):
    """Ghi các đoạn vào text frame. para = dict(runs, bullet, k, rgb)."""
    tf.word_wrap = True
    for i, p in enumerate(paras):
        q = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        q.alignment = can if can is not None else PP_ALIGN.LEFT
        s = size * p.get("k", 1)
        if i < len(paras) - 1:
            q.space_after = Pt(round(sau * size, 1))
        if p.get("bullet"):
            pPr = q._p.get_or_add_pPr()
            pPr.set("marL", str(int(0.18 * 914400))); pPr.set("indent", str(-int(0.18 * 914400)))
            bu = etree.SubElement(pPr, qn("a:buFont")); bu.set("typeface", "Arial")
            bu = etree.SubElement(pPr, qn("a:buChar")); bu.set("char", "•")
        for t, f in p["runs"]:
            r = q.add_run()
            r.text = t
            r.font.size = Pt(round(s * 2) / 2)
            r.font.bold = bool(f.get("b"))
            r.font.italic = True if f.get("i") else None
            r.font.name = f.get("font") or (MONO if f.get("m") else FONT)
            if f.get("font"):  # ký hiệu không có trong Times New Roman
                for the_ in ("a:ea", "a:sym"):
                    etree.SubElement(r._r.get_or_add_rPr(), qn(the_)).set("typeface", f["font"])
            to(r.font.fill, f.get("c") or p.get("rgb") or rgb)


def khoi(s, x, y, w, h, nen, kieu=MSO_SHAPE.ROUNDED_RECTANGLE, vien=None, ten=None):
    sh = s.shapes.add_shape(kieu, Inches(x), Inches(y), Inches(w), Inches(h))
    if nen:
        to(sh.fill, nen)
    else:
        sh.fill.background()
    if vien:
        to(sh.line.fill, vien)
        sh.line.width = Pt(1)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    if kieu == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = min(0.09 / min(w, h), 0.5)
    if ten:
        sh.name = ten
    return sh


def hop(s, x, y, w, h, paras, size, rgb=INK, anchor=MSO_ANCHOR.TOP, can=None, ten=None, sau=0.3):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    ghi(tf, paras, size, rgb, can, sau)
    if ten:
        tb.name = ten
    return tb


def the(s, x, y, w, h, paras, size, kieu="xam", anchor=MSO_ANCHOR.TOP, can=None, ten=None, sau=0.3):
    """Một thẻ, chữ nằm ngay trong khối."""
    nen, vien, chu, _ = KIEU[kieu]
    sh = khoi(s, x, y, w, h, nen, vien=vien, ten=ten)
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = Inches(LE)
    tf.margin_top = tf.margin_bottom = Inches(LE_D)
    tf.vertical_anchor = anchor
    ghi(tf, paras, size, chu, can, sau)
    return sh


def co_dau(dau, con, kieu="xam", k=1.12):
    """Đoạn cho một thẻ: dòng đầu đậm + nội dung (runs hoặc danh sách đoạn)."""
    if con and not isinstance(con[0], dict):
        a, f = con[0]
        if dau and not f.get("m") and re.match(r"[^\W\d_]+(?![\w-]*\d)", a):  # dòng riêng thì viết hoa chữ đầu
            con = [(a[0].upper() + a[1:], f)] + con[1:]
        elif not dau and f.get("b"):  # không có dòng đầu: cụm đậm đầu tiên cùng màu với dòng đầu các thẻ khác
            con = [(a, {**f, "c": KIEU[kieu][3]})] + con[1:]
        con = [dict(runs=con)]
    return ([dict(runs=dau, k=k, rgb=KIEU[kieu][3])] if dau else []) + con


def gach(items):
    return [dict(runs=r, bullet=True) for r in items]


def thanh(s, y, paras, kieu="hong", tu=14, x=X0, w=X1 - X0, h_max=0.8, ten="Thanh nhấn"):
    """Thanh nhấn chạy ngang (hồng hoặc đỏ). Trả về mép dưới."""
    size = vua(paras, w - 2 * LE, h_max - 0.2, tu, 11.5)
    h = cao(paras, size, w - 2 * LE, 0.3) + 0.26
    the(s, x, y, w, h, paras, size, kieu, MSO_ANCHOR.MIDDLE, ten=ten)
    return y + h


def vien_thuoc(s, x, y, w, h, paras, size, do=False, ten=None):
    """Nhãn bo tròn: nền đỏ, hoặc nền trắng."""
    sh = khoi(s, x, y, w, h, RED if do else WHITE, ten=ten)
    sh.adjustments[0] = 0.5
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = Inches(0.06)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    ghi(tf, paras, size, WHITE if do else CHI, PP_ALIGN.CENTER)
    return sh


def luoi(s, items, x, y, w, h, cols, kieu=None, tu=14, den=11.5, gap=0.18, gian=0.3):
    """Lưới thẻ, một cỡ chữ cho cả lưới; items = [(dòng đầu, nội dung)]."""
    kieu = kieu or ["xam"] * len(items)
    rows = [list(zip(items[i:i + cols], kieu[i:i + cols])) for i in range(0, len(items), cols)]
    cw, hh = (w - gap * (cols - 1)) / cols, h - gap * (len(rows) - 1)

    def can_(size):
        return [max(cao(co_dau(*it, k), size, cw - 2 * LE, 0.3) for it, k in r) + 2 * LE_D + 0.06 for r in rows]
    size = tu
    while size > den and sum(can_(size)) > hh:
        size -= 0.5
    hs = can_(size)
    if sum(hs) > hh + 0.01:
        raise SystemExit(f"lưới thẻ tràn: {sum(hs):.2f} > {hh:.2f} ở cỡ {size}")
    du = min((hh - sum(hs)) / len(rows), gian)
    yy, i = y, 0
    for r, hr in zip(rows, hs):
        for c, (it, k) in enumerate(r):
            i += 1
            the(s, x + c * (cw + gap), yy, cw, hr + du, co_dau(*it, k), size, k, ten=f"Thẻ {i}")
        yy += hr + du + gap
    return yy - gap, size


def bang(s, rows, x, y, w, h_max, cot=None, tu=13, den=11, ten="Bảng", dau=True, dam=True, dem=0.06):
    """Bảng kiểu lần 1: hàng đầu đỏ, hàng xen xám. Trả về (mép dưới, cỡ chữ)."""
    nc = len(rows[0])
    tong = [max(2.5, *(sum(len(t) for t, _ in r[c]) for r in rows)) for c in range(nc)]
    cot = cot or [v ** 0.6 for v in tong]
    ws = [w * v / sum(cot) for v in cot]
    mx, my = 0.08, 0.04
    can_ = [max(rong(u, tu, True) for r in rows for t, _ in (r[c] or [(" ", {})]) for u in re.split(r"[^\S\xa0]+", t) or [" "]) + 2 * mx + 0.05
            for c in range(nc)]
    thieu = [max(0, a - b) for a, b in zip(can_, ws)]
    rong_nhat = ws.index(max(ws))
    ws = [a if b else c for a, b, c in zip(can_, thieu, ws)]
    ws[rong_nhat] -= sum(thieu)

    def hang(size):
        return [max(cao([dict(runs=[(t, {**f, "b": f.get("b") or dau and i == 0 or dam and k == 0}) for t, f in c] or [(" ", {})])],
                        size, ws[k] - 2 * mx) for k, c in enumerate(r)) + 2 * my + dem for i, r in enumerate(rows)]
    size = tu
    while size > den and sum(hang(size)) > h_max:
        size -= 0.5
    hs = hang(size)
    if sum(hs) > h_max + 0.01:
        raise SystemExit(f"bảng tràn: {sum(hs):.2f} > {h_max:.2f}")
    gf = s.shapes.add_table(len(rows), nc, Inches(x), Inches(y), Inches(w), Inches(sum(hs)))
    gf.name = ten
    tb = gf.table
    tb.horz_banding, tb.first_row = False, dau
    for k, v in enumerate(ws):
        tb.columns[k].width = Inches(v)
    so = [all(re.fullmatch(r"[\d\s/%(),.+→–-]*", "".join(t for t, _ in r[c])) for r in rows[1:]) for c in range(nc)]
    for i, r in enumerate(rows):
        tb.rows[i].height = Inches(hs[i])
        for k, c in enumerate(r):
            cell = tb.cell(i, k)
            cell.margin_left = cell.margin_right = Inches(mx)
            cell.margin_top = cell.margin_bottom = Inches(my)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            la_dau = dau and i == 0
            to(cell.fill, RED if la_dau else (GREY if (i % 2 == 0) == dau else WHITE))
            tcPr = cell._tc.get_or_add_tcPr()
            for j, canh in enumerate(("lnL", "lnR", "lnT", "lnB")):
                ln = etree.Element(qn(f"a:{canh}")); ln.set("w", "9525")
                etree.SubElement(etree.SubElement(ln, qn("a:solidFill")), qn("a:srgbClr")).set("val", "BFBFBF")
                tcPr.insert(j, ln)
            runs = [(t, {**f, "b": True}) for t, f in c] if la_dau or k == 0 and dam else c
            ghi(cell.text_frame, [dict(runs=runs or [("", {})])], size,
                WHITE if la_dau else RED if k == 0 and dam else INK, PP_ALIGN.CENTER if so[k] and k else None)
    return y + sum(hs), size


def slide_moi(prs, layout, title, phan=None, ws=None):
    s = prs.slides.add_slide(prs.slide_layouts.get_by_name(layout))
    for ph in list(s.placeholders):
        if ph.placeholder_format.type != 1:
            ph._element.getparent().remove(ph._element)
    if title:
        tf, size = s.shapes.title.text_frame, 24 if layout == "1_Title Only" else 26
        while rong(title, size, True) > s.shapes.title.width / 914400 - 0.45 and size > 18:
            size -= 1
        if rong(title, size, True) > s.shapes.title.width / 914400 - 0.3:
            raise SystemExit(f"tiêu đề dài quá một dòng: {title!r}")
        r = tf.paragraphs[0].add_run()
        r.text, r.font.size, r.font.bold = title, Pt(size), True
        if layout == "1_Title Only":
            to(r.font.fill, RED)
    for ph in s.slide_layout.placeholders:  # số trang, người trình bày: placeholder của mẫu
        loai = ph.placeholder_format.type
        if loai == 13 or loai == 15 and ws:
            el = copy.deepcopy(ph._element)
            ls = el.find(".//" + qn("a:lstStyle"))
            for c in list(ls):
                ls.remove(c)
            s.shapes._spTree.append(el)
            if loai == 13:
                el.findall(".//" + qn("a:t"))[0].text = str(len(prs.slides))
            else:
                p = el.find(".//" + qn("a:p"))
                for c in list(p):
                    p.remove(c)
                etree.SubElement(p, qn("a:pPr")).set("algn", "ctr")
                r = etree.SubElement(p, qn("a:r"))
                rp = etree.SubElement(r, qn("a:rPr")); rp.set("lang", "vi-VN"); rp.set("sz", "1100"); rp.set("b", "0")
                etree.SubElement(etree.SubElement(rp, qn("a:solidFill")), qn("a:schemeClr")).set("val", "accent3")
                etree.SubElement(rp, qn("a:latin")).set("typeface", FONT)
                etree.SubElement(r, qn("a:t")).text = NGUOI[DANG_NOI or ws]
    if phan in PHAN or phan == "Phụ lục":  # nhãn phần ở góc phải, như lần 1
        hop(s, 5.0, 0.785, 4.5, 0.2, [P(phan, b=True)], 10.5, RED, can=PP_ALIGN.RIGHT, ten="Nhãn phần")
    return s


def nguon(s, blocks):
    """Dòng Nguồn ở chân slide; trả về (khối còn lại, mép dưới của vùng nội dung)."""
    ng = [b for k, b in blocks if k == "source"]
    if ng:
        paras = [dict(runs=ng[0])]
        size = vua(paras, X1 - X0, 0.34, 10, 8)
        hop(s, X0, 6.5, X1 - X0, 0.34, paras, size, CHI, MSO_ANCHOR.BOTTOM, ten="Nguồn")
    return [(k, b) for k, b in blocks if k != "source"], 6.42 if ng else Y1


def chep_chart(dst, src_part, mau_doi, k):
    goc = etree.fromstring(src_part.blob)
    for el in goc.iter():
        if isinstance(el.tag, str) and etree.QName(el).localname in ("rPr", "defRPr", "endParaRPr") and el.get("sz"):
            el.set("sz", str(round(int(el.get("sz")) * k / 50) * 50))
    for el in goc.iter(qn("a:srgbClr")):
        el.set("val", mau_doi.get(el.get("val"), el.get("val")))
    for el in goc.iter(qn("a:latin"), qn("a:ea"), qn("a:cs")):
        el.set("typeface", FONT)
    pkg = dst.part.package
    part = ChartPart.load(pkg.next_partname(ChartPart.partname_template), CT.DML_CHART, pkg,
                          etree.tostring(goc, xml_declaration=True, encoding="UTF-8", standalone=True))
    for r in src_part.rels.values():
        if r.reltype == RT.PACKAGE:
            rid = part.relate_to(EmbeddedXlsxPart.new(r.target_part.blob, pkg), RT.PACKAGE)
            part._element.find(qn("c:externalData")).set(qn("r:id"), rid)
    return dst.part.relate_to(part, RT.CHART)


def dat_chart(s, src_sh, x, y, w, h, mau_doi, k, ten):
    el = copy.deepcopy(src_sh._element)
    cel = el.find(".//" + qn("c:chart"))
    cel.set(qn("r:id"), chep_chart(s, src_sh.chart.part, mau_doi, k))
    s.shapes._spTree.append(el)
    gf = s.shapes[-1]
    gf.left, gf.top, gf.width, gf.height = (Inches(v) for v in (x, y, w, h))
    gf.name = ten


# ---------- mở đầu ----------

def trang_bia(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Title and Content", None)
    pic = s.shapes.add_picture(io.BytesIO(D["logo"]), Emu(413012), Emu(317038), Emu(2576374), Emu(936215))
    pic.name = "Logo"
    pic._element.nvPicPr.cNvPr.set("descr", "Logo Đại học Bách khoa Hà Nội")
    hop(s, 0.55, 2.0, 7.4, 1.5, [P(TEN_DE_TAI, b=True)], 30, RED, ten="Tên đề tài", sau=0)
    ds = D["thanh_vien"]
    if sorted(t for _, t in ds) != sorted(NGUOI.values()):
        raise SystemExit(f"danh sách thành viên ở slide lần 1 lệch: {ds}")
    hop(s, 0.55, 3.6, 6.5, 3.0, [P("Bảo vệ tiểu luận · " + NGAY, b=True, k=1.3, rgb=INK), P("Giảng viên: " + tex("giangVien"), rgb=INK),
        P("Đề tài 1TT Nhóm M3:")] + [P(f"{m}  {t}") for m, t in ds], 14, CHI, ten="Nhóm", sau=0.12)
    return s, []


def noi_dung(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Title Only", "Nội dung trình bày")
    for i, (p, mo_ta) in enumerate(PHAN.items()):
        y = 1.27 + i * 1.13
        sh = khoi(s, 3.9, y, 0.62, 0.62, RED, MSO_SHAPE.OVAL, ten=f"Số {i + 1}")
        tf = sh.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        ghi(tf, [P(str(i + 1), b=True)], 18, WHITE, PP_ALIGN.CENTER)
        ai = []
        for c, _, ham, *_ in THU_TU:
            if c == p and goi(NOI[ham]) not in ai:
                ai.append(goi(NOI[ham]))
        hop(s, 4.75, y - 0.02, 4.85, 1.05, [P(p.split(" · ")[1], b=True, k=1.35), P(mo_ta, rgb=CHI), P(", ".join(ai), rgb=RED, i=True)],
            13, ten=f"Phần {i + 1}", sau=0.08)
    return s, []


def dau_muc(s, x, y, w, chu, size=14.5):
    hop(s, x, y, w, 0.28, [P(chu, b=True)], size, ten="Đề mục")


def chan(s, chu, y=6.44, h=0.4):
    """Dòng chú thích xám ở chân slide, như lần 1."""
    paras = [P(chu)]
    hop(s, X0, y, X1 - X0, h, paras, vua(paras, X1 - X0, h, 11, 9), CHI, MSO_ANCHOR.BOTTOM, ten="Chú thích")


KC = "**KC** (KillComplete): chạy đạt và diệt hết mutant mà test của lập trình viên diệt được."


def chan_kc(s, chu, kc=KC, y=6.36, h=0.48):
    """Chân slide kết quả: định nghĩa KC (chữ đậm màu, cỡ lớn hơn) rồi mới tới chú thích."""
    paras = [P([(t, {**f, "c": RED if f.get("b") else INK}) for t, f in runs_md(kc)] + [(" " + t, {**f, "c": CHI}) for t, f in runs_md(chu)])]
    hop(s, X0, y, X1 - X0, h, paras, vua(paras, X1 - X0, h, 12, 11), INK, MSO_ANCHOR.BOTTOM, ten="Định nghĩa KC")


def anh(s, ten, y, w, mo_ta):
    iw, ih = Image.open(HERE / f"hinh/{ten}.png").size
    h = w * ih / iw
    pic = s.shapes.add_picture(str(HERE / f"hinh/{ten}.png"), Inches(5 - w / 2), Inches(y), Inches(w), Inches(h))
    pic.name = mo_ta.split(":")[0]
    pic._element.nvPicPr.cNvPr.set("descr", mo_ta)
    return y + h


def chong(ch, chu):
    """Đổi biểu đồ cột sang dạng chồng: nhãn số nằm giữa từng phần, màu chữ theo chu."""
    pl = ch.plots[0]
    pl.overlap = 100
    for q, m in zip(pl.series, chu):
        dl = q.data_labels
        if not m:  # không ghi số trong phần này
            dl.show_value = False
            continue
        dl.show_value, dl.position = True, XL_LABEL_POSITION.CENTER
        dl.number_format, dl.number_format_is_linked = "0", False
        dl.font.name, dl.font.size, dl.font.bold = FONT, Pt(13), True
        dl.font.color.theme_color = MAU_THEME[m]


def chevron(s, o, y, h, size=14, gop=0.24, x=X0, w=X1 - X0):
    """Dải mũi tên; o = [(đoạn, nền)]."""
    cw = (w + gop * (len(o) - 1)) / len(o)
    for i, (paras, nen) in enumerate(o):
        xx = x + i * (cw - gop)
        sh = khoi(s, xx, y, cw, h, nen, MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON, ten=f"Bước {i + 1}")
        sh.adjustments[0] = 0.3
        lui = 0.3 * h
        hop(s, xx + (0.08 if i == 0 else lui), y, cw - lui - (0.1 if i == 0 else lui) - 0.02, h, paras, size,
            INK if nen in (GREY, LINE, PINK) else WHITE, MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, f"Chữ bước {i + 1}", sau=0.05)


def ba_the(s, o, x=5.95, y=Y0, w=X1 - 5.95, h=1.4, gap=0.14, size=13):
    """Cột thẻ bên phải biểu đồ như slide 17 của lần 1: hồng (số lớn), xám, trắng viền đỏ. h: một số, hoặc danh sách chiều cao từng thẻ."""
    hs = h if isinstance(h, (list, tuple)) else [h] * len(o)
    for i, ((dau, chu), h) in enumerate(zip(o, hs)):
        kieu = ("hong", "xam", "vien")[i % 3]
        paras = [P(dau, b=True, rgb=INK if kieu == "xam" else RED, k=1.55 if i == 0 else 1.12)] + [P(c) for c in chu.split("\n")]
        sz = vua(paras, w - 2 * LE, h - 2 * LE_D, size, 11)
        the(s, x, y + sum(hs[:i]) + i * gap, w, h, paras, sz, kieu, MSO_ANCHOR.MIDDLE, ten=f"Thẻ {i + 1}", sau=0.12)
    return y + sum(hs) + (len(o) - 1) * gap


def bieu_do(s, kieu, nhom, day, x, y, w, h, mau, ten, dinh_dang="0.0", gap=60, tu=0, den=None, chu=12, nhan=True):
    """Biểu đồ PowerPoint (sửa được) theo màu lần 1."""
    cd = CategoryChartData(number_format=dinh_dang)
    cd.categories = nhom
    for t, v in day:
        cd.add_series(t, v)
    gf = s.shapes.add_chart(kieu, Inches(x), Inches(y), Inches(w), Inches(h), cd)
    gf.name = ten
    ch = gf.chart
    ch.font.name, ch.font.size = FONT, Pt(chu)
    ch.font.color.theme_color = TC.TEXT_2
    ch.has_title = False
    ch.has_legend = len(day) > 1
    if ch.has_legend:
        ch.legend.position, ch.legend.include_in_layout = XL_LEGEND_POSITION.BOTTOM, False
    va, ca = ch.value_axis, ch.category_axis
    va.visible, va.has_major_gridlines = False, False
    va.minimum_scale = tu
    if den:
        va.maximum_scale = den
    ca.format.line.color.theme_color = MAU_THEME[LINE]
    ca.has_major_gridlines = False
    if kieu == XL_CHART_TYPE.BAR_CLUSTERED:
        ca.reverse_order = True
    pl = ch.plots[0]
    pl.gap_width, pl.overlap = gap, 0
    pl.has_data_labels = True
    dl = pl.data_labels
    dl.number_format, dl.number_format_is_linked = dinh_dang, False
    dl.position = XL_LABEL_POSITION.CENTER if kieu == XL_CHART_TYPE.COLUMN_STACKED else XL_LABEL_POSITION.OUTSIDE_END
    dl.font.name, dl.font.size, dl.font.bold = FONT, Pt(chu), True
    for q, m in zip(pl.series, mau):
        q.format.fill.solid()
        q.format.fill.fore_color.theme_color = MAU_THEME[m]
        q.invert_if_negative = False
    return ch


# ---------- 1 · Bài toán ----------

def bai_toan(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Bài toán tại bộ phận", phan, ws)
    hop(s, X0, Y0 - 0.02, X1 - X0, 0.28, [P("Công cụ BA tạo sinh: từ yêu cầu khách hàng (RF), dùng LLM viết tài liệu thiết kế và đặc tả UT")],
        14, ten="Công cụ")
    chevron(s, [([P(t, b=True)], RED) for t in ("RF", "BRD / SRS", "BD", "DD + đặc tả UT")], Y0 + 0.38, 0.75, 14, 0.15, w=7.3)
    the(s, 7.9, Y0 + 0.38, 1.6, 0.75, [P("Test bắt được lỗi?", b=True, rgb=RED)], 14, "vien", MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, "Đích")
    hop(s, 3.5, Y0 + 1.2, 6.0, 0.25, [P("agent lập trình đọc yêu cầu, có hoặc không có đặc tả UT, rồi viết test")], 12, CHI,
        can=PP_ALIGN.RIGHT, ten="Chú thích bước")
    y = Y0 + 1.7
    the(s, X0, y, X1 - X0, 1.4, [P("Câu hỏi đặt ra", b=True, rgb=RED, k=0.72),
        P("Test do AI agent sinh từ đặc tả có thực sự bắt được lỗi, hay chỉ “chạy đạt”?", b=True)],
        19, "hong", MSO_ANCHOR.MIDDLE, ten="Câu hỏi đặt ra", sau=0.15)
    luoi(s, [([("Chạy đạt chưa chắc bắt được lỗi", {"b": True})], runs_md(
                f"E1, lượt 1, agent không thấy thân hàm cần kiểm: **{d['pass1_a']}/{d['n_e1']}** test chạy đạt, nhưng chỉ **{d['kc1_a']}** test diệt hết "
                "mutant mà test của lập trình viên diệt được.")),
             ([("Bộ phận cần biết", {"b": True})], runs_md(
                "Đặc tả UT của công cụ có làm test bắt lỗi tốt hơn không, cái giá bao nhiêu, cần kiểm gì để tin một test đạt?"))],
         X0, y + 1.6, X1 - X0, 1.95, 2, tu=16.5)
    chan(s, "Tài liệu và mã nguồn của bộ phận thuộc thoả thuận bảo mật (NDA), nên thí nghiệm chạy trên benchmark công khai.")
    return s, []


def ca_goi(d):
    """Câu phải đứng cạnh con số 15 → 24/38 (góp ý lần 3, mục 4)."""
    return f"của cả gói cổng 2, cổng 4 và bước sửa; tốn thêm khoảng {d['token']}% token"


def ne_loi():
    return json.loads((ROOT / "work/WS1-hoang/ne-loi/ket_qua.json").read_text(encoding="utf-8"))


def tu_m2(prs, phan, ws, n, D):
    """Nối tiếp báo cáo tiến độ 2: kết luận nào đổi, phần nào mới. Cột M2 theo slide 10–14, 19 (slide này là ảnh), 21, 24, 27 của bài M2."""
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Từ M2 đến nay: kết luận nào đổi, phần nào mới", phan, ws)
    rows = [("", "Ở M2 (25/11)", "Nay"),
            ("RQ1: khâu hỏng", "58/59 lượt trượt, phân loại sơ bộ", f"**{d['rq1']}** lượt trượt hỏng ở khâu nối"),
            ("RQ2: KC khi thấy code, chạy được test", "“Tăng có ý nghĩa” (gộp hai lượt)", f"**“Có dấu hiệu tăng”**: p = {d['kc1_p']} và {d['kc2_p']}"),
            ("RQ2: code có lỗi", "30 ca, bắt lỗi 26 → 28", f"{d['n_y1']} cặp, bắt lỗi **{d['m1_o']} → {d['m1_p']}**"),
            ("RQ4", "Lan truyền thay đổi yêu cầu, hoãn", "**Cập nhật theo góp ý của thầy:** đặc tả UT và bộ kiểm chứng giúp gì cho bộ phận"),
            ("Bộ kiểm chứng", "Đề xuất 4 cổng, chưa đo", f"Có công cụ **V1.0**. Đo bằng script thí nghiệm: KC_ngoài **{d['kcn_c']} → {d['kcn_g']}/{d['n_bg09']}**, {ca_goi(d)}")]
    y, size = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0 - 0.02, X1 - X0, 4.45, [2.1, 2.7, 4.2], tu=16.5, den=14, dem=0.08)
    thanh(s, y + 0.12, [P("**Không thay đổi từ M2:** khoảng một nửa test đạt có KC (RQ3); chưa phát hiện đặc tả UT làm tăng KC (RQ4).")], tu=15, h_max=0.75)
    chan_kc(s, "p: McNemar từng lượt.")
    return s, [size]


def hien_trang_quy_trinh(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Hiện trạng: quy trình AS-IS tại bộ phận", phan, ws)
    y = anh(s, "as_is", Y0 - 0.03, 9.4, "Hình AS-IS: từ RF tới UT code và các vòng review") + 0.12
    cw = (X1 - X0 - 0.3) / 3
    for i, (so, chu) in enumerate((("3–8 ngày công", "viết đặc tả UT cho một feature của module"),
                                   ("khoảng 10%", "ca UT bị sửa khi review (ước lượng)"), ("1 dự án", "nội bộ đang dùng công cụ"))):
        the(s, X0 + i * (cw + 0.15), y, cw, 0.82, [P(so, b=True, rgb=RED, k=1.3), P(chu)], 12.5, anchor=MSO_ANCHOR.MIDDLE,
            can=PP_ALIGN.CENTER, ten=f"Số {i + 1}", sau=0.02)
    thanh(s, y + 0.94, [P("→ Bộ kiểm chứng của nhóm bổ sung vào khoảng trống", b=True, rgb=RED)], tu=16, h_max=0.6)
    chan(s, f"Nguồn: biên bản phỏng vấn ẩn danh, 12/2026; trình bày khái quát do ràng buộc bảo mật. Đủ năm chỉ số: slide {so_pl('hien_trang')}.", 6.56, 0.28)
    return s, []


def ghim_bieu_do(ch, x, y, w, h):
    """Ghim vùng vẽ (tỷ lệ theo khung) để chữ đặt giữa các cột không lệch khi PowerPoint tự dàn."""
    pa = ch._chartSpace.chart.plotArea
    for cu in pa.findall(qn("c:layout")):
        pa.remove(cu)
    pa.insert(0, etree.fromstring(
        '<c:layout xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart"><c:manualLayout><c:layoutTarget val="inner"/>'
        '<c:xMode val="edge"/><c:yMode val="edge"/>' + "".join(f'<c:{k} val="{v}"/>' for k, v in zip("xywh", (x, y, w, h)))
        + "</c:manualLayout></c:layout>"))


def y_chinh(prs, phan, ws, n, D):
    """Câu ý chính và Hình 1 (cùng số với bài báo và báo cáo: work/WS1-hoang/hinh1/hinh1.json)."""
    h = json.loads((ROOT / "work/WS1-hoang/hinh1/hinh1.json").read_text(encoding="utf-8"))
    a, b = h["a"], h["b"]
    s = slide_moi(prs, "1_Section Header", "Ý chính: chạy đạt chưa đủ, phải kiểm và sửa", phan, ws)
    cau = [P(f"Test do agent viết thường chạy đạt mà vẫn sót mutant. Cho test qua hai cổng kiểm rồi để agent sửa: số test diệt hết "
             f"mutant còn lại tăng từ **{b['kc'][0]} lên {b['kc'][1]}** trên {b['n']} cặp. Đây là kết quả {ca_goi(D['so'])} so với sinh một lần.")]
    if str(b["token_them_pct"]) != D["so"]["token"]:
        raise SystemExit("hinh1.json và data.json ghi hai số token khác nhau")
    the(s, X0, Y0 - 0.02, X1 - X0, 1.08, cau, vua(cau, X1 - X0 - 2 * LE, 1.08 - 2 * LE_D, 16, 14), "hong", MSO_ANCHOR.MIDDLE, ten="Ý chính")
    w3 = (X1 - X0) / 3
    chevron(s, [([P(t, b=True)], m) for t, m in (("Agent viết test", GREY), ("Chạy đạt trên code đúng", GREY),
                                                 ("Diệt đủ mutant (KC)", RED))], Y0 + 1.18, 0.46, 13.5, 0.12)

    def hang(y, cao_, tieu_de, day, mau, gap, ten, ty):
        dau_muc(s, X0, y, X1 - X0, tieu_de, 13.5)
        ch = bieu_do(s, XL_CHART_TYPE.COLUMN_CLUSTERED, ["Viết", "Đạt", "Đạt KC"], day, X0, y + 0.28, X1 - X0, cao_, mau, ten, "0", gap,
                     den=round(day[0][1][0] * 1.22), chu=13)
        ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.NONE
        ghim_bieu_do(ch, 0, 0.01, 1, ty)

    y1, y2 = Y0 + 1.72, Y0 + 3.36
    hang(y1, 1.3, f"Vấn đề: n = {a['n']} kịch bản, viết một lần, không kiểm (nhánh A, lượt 1)", [("Số test", (a["n"], a["dat"], a["kc"]))], [LINE], 115,
         "Biểu đồ hao hụt", 0.98)
    for i, chu in enumerate((f"{a['trot']} trượt: gọi sai API hoặc framework", f"{a['sot']} đạt nhưng sót mutant")):
        hop(s, X0 + (i + 1) * w3 - 0.7, y1 + 0.62, 1.4, 0.85, [P(chu, b=True, rgb=RED)], 12, RED, MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER,
            f"Hao hụt {i + 1}")
    hang(y2, 1.55, f"Thêm cổng 2, cổng 4 và bước sửa: n = {b['n']} cặp chưa từng dùng, cùng đặc tả UT",
         [("Không cổng", (b["n"], b["dat"][0], b["kc"][0])), ("Qua cổng 2, cổng 4 và sửa", (b["n"], b["dat"][1], b["kc"][1]))],
         [LINE, RED], 190, "Biểu đồ có cổng", 0.79)
    for i, (dau, chu) in enumerate((("Cổng 2", "chạy trên code đúng"), ("Cổng 4", "chạy trên 10 mutant"))):
        the(s, X0 + (i + 1) * w3 - 0.62, y2 + 0.68, 1.24, 0.8, [P(dau, b=True), P(chu)], 11.5, "vien", MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER,
            dau, sau=0.05)
    chan_kc(s, "Hàng dưới bỏ 10 mutant đã dùng ở cổng 4. Mutant chưa phải lỗi thật. Hai hàng là hai lượt chạy "
               "khác nhau; chưa biết riêng từng cổng đóng góp bao nhiêu.", y=6.42, h=0.44)
    return s, []


# ---------- 2 · Câu hỏi và cách giải quyết ----------

def bon_rq(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Bốn câu hỏi nghiên cứu", phan, ws)
    o = [("RQ1", f"§9.2 · {so_tl('LLM-Based Test Generation: Information Sources')}", "Đặc tả thành test chạy được: đạt điều kiện nghiệm thu tới đâu, hỏng ở khâu nào?"),
         ("RQ2", f"§9.8 · {so_tl('LLM-Based Test Generation: Information Sources')}", "**a.** Cho agent thấy code thì khả năng phát hiện lỗi và tỷ lệ oracle sai thay đổi ra sao?\n**b.** Trên code có lỗi, chỉ dẫn “kịch bản là chuẩn” "
          "thay đổi tỷ lệ bắt lỗi và tỷ lệ chép hoặc né lỗi ra sao?"),
         ("RQ3", f"§9.3–9.5 · {so_tl('Metamorphic Coverage')}", "Chỉ số Pass có đủ để tin test bắt lỗi? Trong các test đã chạy đạt, coverage dự báo KC tốt đến đâu?"),
         ("RQ4", "đã cập nhật theo góp ý của thầy", "**a.** Đặc tả UT có làm test bắt lỗi tốt hơn không?\n**b.** Thêm kiểm và sửa thì sao, tốn bao nhiêu?\n"
          "**c.** Người phát triển công cụ ở bộ phận đánh giá ra sao?")]
    w, h, gap = 4.41, 1.95, 0.18
    doan = [[P(rq, b=True, rgb=RED, k=1.4)] + [P(c) for c in cau.split("\n")] for rq, _, cau in o]
    sz = min(vua(q, w - 2 * LE, h - 2 * LE_D, 17, 13) for q in doan)
    for i, (rq, nhan, _) in enumerate(o):
        x, y = X0 + (i % 2) * (w + gap), Y0 + (i // 2) * (h + gap)
        the(s, x, y, w, h, doan[i], sz, "hong" if i == 3 else "xam", ten=f"Thẻ {rq}", sau=0.3)
        wn = rong(nhan, 12, False, False) + 0.35
        vien_thuoc(s, x + w - wn - 0.12, y + 0.14, wn, 0.32, [P(nhan)], 12, ten=f"Liên hệ {rq}")
    y = Y0 + 2 * h + gap + 0.2
    the(s, X0, y, X1 - X0, 1.0, [P("Thang kết quả dùng chung cho bốn câu hỏi", b=True, k=0.85),
        P("đặc tả → sinh → biên dịch → nối → thực thi → assertion → đạt (Pass) → diệt đủ mutant (KC)", b=True)], 14.5, "do",
        MSO_ANCHOR.MIDDLE, ten="Thang kết quả", sau=0.15)
    chan(s, f"Câu hỏi ghi bản rút gọn, nguyên văn ở báo cáo và README. {so_tl('LLM-Based Test Generation: Information Sources')} Survey sinh test bằng LLM · {so_tl('Metamorphic Coverage')} Metamorphic Coverage. KC (KillComplete): chạy đạt và diệt hết mutant mà test của lập trình "
            "viên diệt được.")
    return s, []


def du_lieu(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Dữ liệu: chọn benchmark và lý do", phan, ws)
    rows = [("Tiêu chí", f"Req2Test-Bench {so_tl('Benchmarking LLM Agents for Behaviorally')} (chính)", f"DevBench {so_tl('Prompting Large Language Models to Tackle')} (case study)"),
            ("Yêu cầu dạng văn bản", "Kịch bản Gherkin (.feature)", "PRD dạng văn xuôi"),
            ("Có mã và test của lập trình viên", "Có", "Có, 5 repo Java, 41/41 test gốc đạt"),
            ("Đo được khả năng bắt lỗi", "Mutant có sẵn, KillComplete", "Đo độ phủ; chưa chấm mutation"),
            ("Phần nhóm dùng", "python-docx, algorand-sdk (bỏ Kapua vì nặng)", "idcenter, java_heap")]
    y, size = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0, X1 - X0, 2.8, [2.6, 3.4, 3.0], tu=14, dem=0.14)
    d = D["so"]
    dau_muc(s, X0, y + 0.14, 8, "Cỡ mẫu n của bốn phép so")
    o = [(d["n_e1"], "instance · A so với B, hai lượt (python-docx 123, algorand-sdk 57)"),
         (d["n_y1"], "cặp trên code có lỗi cài · chỉ dẫn “kịch bản là chuẩn”"),
         (d["n_aplus"], "instance · A+ so với A, hai lượt"),
         (d["n_bg09"], "cặp chưa dùng · đo chung cổng 2, cổng 4 và bước sửa")]
    cw = (X1 - X0 - 0.36) / 4
    for i, (so, chu) in enumerate(o):
        the(s, X0 + i * (cw + 0.12), y + 0.46, cw, 1.42, [P(so, b=True, rgb=RED, k=1.8), P(chu)], 12.5, "hong" if i == 3 else "xam", MSO_ANCHOR.MIDDLE,
            PP_ALIGN.CENTER, f"Mẫu {i + 1}", sau=0.03)
    thanh(s, y + 2.02, [P("**Hạn chế:** hai dự án, dữ liệu công khai model có thể đã thấy; Gherkin chưa phải định dạng tài liệu của công ty; 38 cặp là "
                         "instance mới của cùng hai dự án, không phải dự án mới.")], tu=13.5, h_max=0.8, ten="Hạn chế")
    return s, [size]


def o_2x2(s, x, y, w, h, o, dau_cot, dau_hang, size=13, le=1.15, cao_dau=0.32):
    """Ma trận 2×2: o[hàng][cột] = (đoạn, kiểu thẻ); kiểu "trong" là ô chưa có dữ liệu (viền đứt)."""
    cw, ch = (w - le - 0.1) / 2, (h - cao_dau - 0.1) / 2
    for j, c in enumerate(dau_cot):
        hop(s, x + le + j * (cw + 0.1), y, cw, cao_dau - 0.04, [P(c, b=True)], size, CHI, MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, f"Cột {j + 1}")
    for i, r in enumerate(dau_hang):
        yy = y + cao_dau + i * (ch + 0.1)
        hop(s, x, yy, le - 0.1, ch, [P(r, b=True)], size, CHI, MSO_ANCHOR.MIDDLE, ten=f"Hàng {i + 1}")
        for j in range(2):
            doan, kieu = o[i][j]
            sh = the(s, x + le + j * (cw + 0.1), yy, cw, ch, doan, vua(doan, cw - 2 * LE, ch - 2 * LE_D, size, 11), "trang" if kieu == "trong" else kieu,
                     MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, f"Ô {i + 1}{j + 1}", sau=0.08)
            if kieu == "trong":
                to(sh.line.fill, RED)
                sh.line.width, sh.line.dash_style = Pt(1.25), MSO_LINE.DASH


def thiet_ke(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Cách giải quyết: thiết kế thí nghiệm", phan, ws)
    dau_muc(s, X0, Y0 - 0.06, 5.4, "RQ2: B khác A ở hai yếu tố cùng lúc", 14)
    o_2x2(s, X0, Y0 + 0.24, 5.45, 2.1,
          [[([P("B", b=True, rgb=RED, k=1.5), P(f"n = {d['n_e1']}, hai lượt")], "hong"),
            ([P("B-norun", b=True, k=1.2), P(f"sơ bộ: n = {d['n_aplus']}, một lượt")], "xam")],
           [([P("Chưa đo", b=True, rgb=RED), P("Có thể bị leak context của code từ phản hồi")], "trong"), ([P("A", b=True, rgb=RED, k=1.5), P(f"n = {d['n_e1']}, hai lượt")], "hong")]],
          ("Chạy được test", "Không chạy được"), ("Thấy code", "Che code"), 12.5)
    dau_muc(s, 6.2, Y0 - 0.06, 3.3, "RQ4: thêm vào A", 14)
    for i, (a, b_) in enumerate((("A+", "A cộng đặc tả UT của công cụ BA"), ("Cổng", "A+ qua cổng 2, cổng 4 và sửa; cả ba đo chung"))):
        the(s, 6.2, Y0 + 0.24 + i * 1.05, 3.3, 0.95, [P(a, b=True, rgb=RED, k=1.3), P(b_)], 13, "xam", MSO_ANCHOR.MIDDLE, ten=f"Nhánh {a}", sau=0.05)
    rows = [("So sánh", "n (đơn vị ghép cặp)", "Phép chính", "Loại bằng chứng"),
            ("A so với B", "180 instance, 80 file feature, hai lượt", "McNemar chính xác từng lượt", "theo giao thức"),
            ("“Kịch bản là chuẩn”", "320 cặp trên code có một lỗi cài", "Hoán dấu theo cụm feature", "theo giao thức"),
            ("A+ so với A", "45 instance, hai lượt", "Không định trước; so với mức dao động", "sau khi xem số"),
            ("Có cổng so với sinh một lần", "38 cặp chưa dùng, cùng đặc tả UT", "Hoán dấu theo cụm, trên KC_ngoài", "theo giao thức")]
    rows = [[runs_md(c) for c in r] for r in rows]
    rows[3][3] = [("sau khi xem số", {"b": True, "c": RED})]
    y, size = bang(s, rows, X0, Y0 + 2.42, X1 - X0, 2.2, [2.2, 2.75, 2.65, 1.4], tu=13, dem=0.06)
    thanh(s, y + 0.14, [P("**Đọc đúng mức:** A so với B là hiệu của cả gói “thấy code và chạy được test”; nhánh Cổng là hiệu của cả gói “kiểm và sửa”. "
                         "Không quy cho riêng một yếu tố.")], tu=13.5, h_max=0.7)
    chan(s, f"Agent ở mọi nhánh: Codex CLI 0.161.0 + gpt-6.1-sol, suy luận high. Thống kê: slide {so_pl('thong_ke')}. Thiết kế tách yếu tố: slide "
            f"{so_pl('hai_nhan_hai')}, {so_pl('tach_cong')}.", 6.56, 0.28)
    return s, [size]


def quy_trinh(prs, phan, ws, n, D, ten="Quy trình thực nghiệm"):
    s = slide_moi(prs, "1_Section Header", ten, phan, ws)
    o = [("REQ", "Yêu cầu", "Scenario Gherkin và chữ ký các hàm cần kiểm."),
         ("VIEW", "Nguồn thông tin", "A: che thân hàm. B: mở code, chạy được test. A+: A cộng đặc tả UT."),
         ("GEN", "Sinh test", "Codex + gpt-6.1-sol trong sandbox. Mỗi instance sinh một lần (@1)."),
         ("EVAL", "Chấm", "Mã đúng → Pass, khâu hỏng. Mutant → recall, KillComplete."),
         ("STAT", "Kiểm định", "So theo cặp; McNemar hoặc hoán dấu; bootstrap theo cụm.")]
    gap = 0.14
    cw, h = (X1 - X0 - 4 * gap) / 5, 2.0
    for i, (ma, ten, chu) in enumerate(o):
        the(s, X0 + i * (cw + gap), Y0, cw, h, [P([(ma, {"b": True, "m": True, "c": RED})], k=1.3), P(ten, b=True, k=1.1), P(chu, rgb=CHI)],
            12.5, ten=f"Tầng {ma}", sau=0.15)
    for i, t in enumerate(("tasks.jsonl", "workspace", "predictions", "instances")):  # file trung gian giữa hai tầng
        xc = X0 + (i + 1) * (cw + gap) - gap / 2
        sh = khoi(s, xc - 0.58, Y0 + h + 0.08, 1.16, 0.28, INK, ten=f"File {t}")
        sh.text_frame.margin_left = sh.text_frame.margin_right = sh.text_frame.margin_top = sh.text_frame.margin_bottom = 0
        sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        ghi(sh.text_frame, [P([(t, {"b": True, "m": True})])], 10, WHITE, PP_ALIGN.CENTER)
    y = thanh(s, Y0 + h + 0.52, [P([("Đường phụ cho nhánh A+", {"b": True, "c": RED}), (" · công cụ BA tạo sinh: feature → BRD → SRS → BD → DD "
              "+ đặc tả UT → chọn ca UT theo truy vết → VIEW", {})])], tu=13.5, h_max=0.8, ten="Đường phụ A+")
    dau_muc(s, X0, y + 0.18, 9, "Mới so với lần 1: nhánh có cổng")
    chevron(s, [([P("Test vừa sinh", b=True)], LINE), ([P("Cổng 2", b=True), P("nối được chưa?", k=0.85)], RED),
                ([P("Sửa", b=True), P("tối đa một phiên", k=0.85)], GREY), ([P("Cổng 4", b=True), P("10 mutant", k=0.85)], RED),
                ([P("Sửa", b=True), P("tối đa một phiên", k=0.85)], GREY), ([P("EVAL", b=True), P("mutant còn lại", k=0.85)], LINE)],
            y + 0.55, 0.85, 13, 0.2)
    thanh(s, y + 1.6, [P("**Chạy lại được:** đầu vào, prediction, log và kết quả chấm của mọi lượt được lưu; mọi số trong báo cáo có script, "
                        "không gọi model.")], "xam", 13.5, h_max=0.8, ten="Tái lập")
    return s, []


def phuong_phap_do(prs, phan, ws, n, D):
    tk = D["tk"]
    g = tk["kc"]["gộp"]
    s = slide_moi(prs, "1_Section Header", "Cách giải quyết: phương pháp đo", phan, ws)
    w = 5.4
    the(s, X0, Y0, w, 1.95, [P("KillComplete (KC): chỉ số chính", b=True, rgb=RED, k=1.15),
        P("Test chạy đạt **và** diệt hết mutant tham chiếu, tức mutant mà test của lập trình viên diệt được."),
        P(f"**Tỷ lệ KC = số instance đạt KC / n.** Test trượt tính là 0. E1: n = {g['n']} mỗi nhánh, không loại instance nào; mỗi instance có "
          f"{g['nho_nhat']}–{g['lon_nhat']} mutant tham chiếu, trung vị {g['trung_vi']:g}.")], 13, "hong", MSO_ANCHOR.MIDDLE, ten="KC", sau=0.25)
    o = [("Pass", "Test sinh ra chạy đạt trên code đúng"),
         ("KC_ngoài", "KC sau khi bỏ 10 mutant đã dùng để kiểm ở cổng 4"),
         ("Bắt lỗi cài · báo động giả", "Test diệt đúng lỗi đã cài · test trượt trên code đúng")]
    for i, (a, b_) in enumerate(o):
        the(s, X0, Y0 + 2.07 + i * 0.83, w, 0.73, [P(a, b=True, k=1.1), P(b_, rgb=CHI)], 13, "xam", MSO_ANCHOR.MIDDLE, ten=a, sau=0.02)
    x, wr = 6.15, X1 - 6.15
    dau_muc(s, x, Y0 - 0.04, wr, "Thang kết quả")
    thang = ["sinh", "biên dịch", "nối (binding)", "thực thi", "assertion", "đạt (Pass)", "diệt đủ mutant (KC)"]
    for i, t in enumerate(thang):
        lui = i * 0.09
        sh = khoi(s, x + lui, Y0 + 0.32 + i * 0.59, wr - 2 * lui, 0.5, RED if i > 4 else GREY, ten=f"Khâu {t}")
        sh.text_frame.margin_left = sh.text_frame.margin_right = Inches(0.04)
        sh.text_frame.margin_top = sh.text_frame.margin_bottom = 0
        sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        ghi(sh.text_frame, [P(t, b=i > 4)], 14, WHITE if i > 4 else INK, PP_ALIGN.CENTER)
    the(s, X0, Y0 + 4.6, X1 - X0, 0.82, [P(f"**KC là thước đo đại diện, chưa phải khả năng bắt lỗi thật.** Mutant là lỗi cài tự động. Với test sinh từ code, trong cùng một mô hình, "
        f"mutation score chỉ tương quan yếu với bắt lỗi thật {so_tl('Do Coverage and Mutation')}.")], 14, "vien", MSO_ANCHOR.MIDDLE, ten="Giới hạn của KC")
    chan(s, f"Mẫu số, loại trừ và những mutant KC không tính: slide {so_pl('kc_do_gi')}. Phép kiểm: slide {so_pl('thong_ke')}. Chi phí: slide {so_pl('chi_phi')}. Quy trình chạy: slide {so_pl('quy_trinh')}.",
         6.56, 0.28)
    return s, []


def to_be(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Cách giải quyết: bộ kiểm chứng 4 cổng (TO-BE)", phan, ws)
    y = anh(s, "to_be", Y0 - 0.03, 9.05, "Hình TO-BE: quy trình đề xuất với bộ kiểm chứng 4 cổng")
    thanh(s, y + 0.06, [
        P("**Công cụ V1.0 (dòng lệnh):** kiểm test theo cổng 2 và cổng 4 cho dự án Python/Behave; chỉ báo kết quả, không tự sửa test."),
        P(f"**Số đo ở RQ4:** của hệ thống script thí nghiệm có bước agent sửa test, không phải của V1.0. "
          f"**Trong công cụ BA:** chỉ cổng 1 có mã, đang thử ở dạng gợi ý.")], tu=13.5, h_max=1.0)
    chan(s, f"Chia cổng theo hai vòng review là nhóm đọc từ phỏng vấn, chưa được người phát triển công cụ xác nhận. Chi tiết từng cổng: slide {so_pl('to_be_chu')}.",
         6.56, 0.28)
    return s, []


# ---------- 3 · Cơ sở lý thuyết ----------

def ly_thuyet(prs, phan, ws, n, D):
    """Gộp slide 10, 11, 12 của lần 1; bản đầy đủ ở phụ lục (khai_niem, ba_bai_goc, thiet_ke_tu_bai_goc)."""
    s = slide_moi(prs, "1_Section Header", "Cơ sở lý thuyết: Chương 9 và ba bài gốc", phan, ws)
    dau_muc(s, X0, Y0 - 0.06, 9, "Bốn khái niệm của Chương 9", 14)
    o = [("Oracle", "§9.8", "Quyết định kết quả đúng hay sai. Kỳ vọng phải lấy từ yêu cầu.", "→ RQ1, RQ2"),
         ("Độ bao phủ", "§9.3–9.4", "Đo mã được chạy qua, chưa phải mã được kiểm.", "→ RQ3"),
         ("Kiểm thử đột biến", "§9.5", "Cấy lỗi nhỏ (mutant); test tốt phải diệt. Nền của KC.", "→ RQ2, RQ3, RQ4"),
         ("Độ đầy đủ", "§9.10", "So độ phủ với mutation score để biết bộ test tốt tới đâu.", "→ RQ3")]
    gap, h = 0.12, 1.72
    w = (X1 - X0 - 3 * gap) / 4
    doan = [[P(a, b=True, rgb=RED, k=1.12), P(muc, rgb=CHI, k=0.9), P(noi), P(rq, b=True, rgb=RED, k=0.95)] for a, muc, noi, rq in o]
    sz = min(vua(q, w - 2 * LE, h - 2 * LE_D, 14, 12) for q in doan)
    for i, q in enumerate(doan):
        the(s, X0 + i * (w + gap), Y0 + 0.24, w, h, q, sz, ten=o[i][0], sau=0.2)
    dau_muc(s, X0, Y0 + 2.1, 9, "Ba bài gốc: kế thừa gì, dùng ở đâu", 14)
    rows = [("Bài", "Luận điểm nhóm kế thừa", "Trong đề tài"),
            (f"{so_tl('LLM-Based Test Generation: Information Sources')} Survey sinh test bằng LLM", "Chạy thử trên code giúp test chạy được, nhưng làm oracle kém độc lập",
             "Nguồn thông tin là biến thao tác: nhánh A, B, A+ (RQ1, RQ2, RQ4)"),
            (f"{so_tl('Metamorphic Coverage')} Metamorphic Coverage", "Độ phủ dòng không đo được phần code đã thực sự được kiểm chứng", "Đo bằng KC trên cặp (mã gốc, mutant) (RQ3)"),
            ("NameRTS", "Tên trong test phản ánh ý định của test sát hơn độ phủ", "API F1: so tập hàm mà test gọi (RQ3)")]
    y, size = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0 + 2.4, X1 - X0, 2.35, [2.0, 3.7, 3.3], tu=14, dem=0.12)
    thanh(s, y + 0.14, [P("**Luận điểm chung:** chạy đạt và phủ nhiều chưa đủ; phải đo khả năng bắt lỗi, ở đây qua mutant.")], tu=15, h_max=0.65)
    chan(s, f"Chi tiết: slide {so_pl('khai_niem')} (khái niệm), {so_pl('ba_bai_goc')} (ba bài gốc), {so_pl('thiet_ke_tu_bai_goc')} (phần nhóm không thực hiện). "
            "NameRTS: arXiv 2605.25356.", 6.56, 0.28)
    return s, [sz, size]


def khai_niem(prs, phan, ws, n, D, ten="Khái niệm nền từ Chương 9"):
    """Slide 10 lần 1, bỏ liên hệ chọn test hồi quy vì RQ4 đã đổi (07/12)."""
    s = slide_moi(prs, "1_Section Header", ten, phan, ws)
    o = [("Bộ tiên tri kiểm thử / Oracle", "§9.8", "Cơ chế quyết định một kết quả là đúng hay sai. Test sinh từ đặc tả phải lấy "
          "kết quả mong đợi từ yêu cầu.", "→ RQ1, RQ2"),
         ("Tiêu chí độ bao phủ", "§9.3–9.4", "Đo phần mã được thực thi. Mã được chạy qua chưa chắc đã tương đương kiểm chứng kết quả.", "→ RQ3"),
         ("Kiểm thử đột biến", "§9.5", "Cấy lỗi nhỏ (mutant) vào mã; test tốt phải phát hiện, tức “diệt” mutant. Là nền của KillComplete.",
          "→ RQ2, RQ3, RQ4"),
         ("Đánh giá độ đầy đủ", "§9.10", "So sánh coverage và mutation score như thước đo chất lượng của một bộ test.", "→ RQ3")]
    w, h, gap = 4.41, 2.0, 0.18
    for i, (ten, muc, noi, rq) in enumerate(o):
        x, y = X0 + (i % 2) * (w + gap), Y0 + (i // 2) * (h + gap)
        the(s, x, y, w, h, [P(ten, b=True, rgb=RED, k=1.12), P(noi)], 15, ten=ten, sau=0.4)
        hop(s, x + w - 1.0, y + 0.14, 0.85, 0.25, [P(muc, b=True)], 13, CHI, can=PP_ALIGN.RIGHT, ten=f"Mục {muc}")
        vien_thuoc(s, x + 0.15, y + h - 0.42, 1.65, 0.3, [P(rq, b=True, rgb=RED)], 12, ten=f"RQ của {muc}")
    thanh(s, Y0 + 2 * h + gap + 0.22, [P("**Liên hệ:** §9.2 sinh ca kiểm thử tự động (RQ1)"),
          P("**Luận điểm chung:** test “chạy đạt” và “phủ nhiều” chưa đủ; phải đo khả năng bắt lỗi.")], tu=15, h_max=1.0)
    return s, []


def ba_bai_goc(prs, phan, ws, n, D, ten="Ba bài báo gốc: luận điểm chính"):
    s = slide_moi(prs, "1_Section Header", ten, phan, ws)
    o = [(so_tl('LLM-Based Test Generation: Information Sources'), "LLM-Based Test Generation: Information Sources, Generation Strategies, and Quality Evidence", "arXiv 2610.05001 · survey",
          "Tổng hợp 95 nguồn theo bốn chiều: mục tiêu kiểm thử, thông tin có khi sinh, cơ chế sinh, bằng chứng đánh giá",
          "Chạy thử trên code giúp test chạy được, nhưng làm oracle kém độc lập"),
         (so_tl('Metamorphic Coverage'), "Metamorphic Coverage", "Proc. ACM on Software Engineering, 2026",
          "Đo phần code khác biệt được thực thi giữa một cặp lần chạy; tương quan với số bug mạnh hơn line coverage",
          "Độ phủ dòng không đo được phần code đã thực sự được kiểm chứng"),
         ("NameRTS", "Names Are All You Need: Effective and Safe Regression Test Selection for Python", "arXiv 2605.25356",
          "Đồ thị nối phần tử code với tên định danh; chọn test khi phần tử bị sửa đi tới được từ tên trong test, không dựng call graph",
          "Tên trong test phản ánh ý định của test sát hơn coverage")]
    gap = 0.15
    w, h = (X1 - X0 - 2 * gap) / 3, 5.45
    for i, (ma, ten, nguon_, lam, ke) in enumerate(o):
        x = X0 + i * (w + gap)
        the(s, x, Y0, w, h, [P("")], 12, ten=f"Bài {ma}")
        hop(s, x + 0.18, Y0 + 0.12, w - 0.36, 0.4, [P(ma, b=True)], 20, RED, ten=f"Mã {ma}")
        hop(s, x + 0.18, Y0 + 0.58, w - 0.36, 1.3, [P(ten, b=True), P(nguon_, rgb=RED, k=0.95)], 12.5, ten=f"Tên bài {ma}", sau=0.1)
        hop(s, x + 0.18, Y0 + 2.0, w - 0.36, 1.75, [P("Bài báo làm gì", b=True, rgb=CHI, k=0.9), P(lam)], 13.5, ten=f"Nội dung {ma}", sau=0.25)
        the(s, x + 0.12, Y0 + 3.87, w - 0.24, 1.45, [P("Luận điểm nhóm kế thừa", b=True, rgb=RED, k=0.9), P(ke, b=True)], 13.5, "trang",
            MSO_ANCHOR.MIDDLE, ten=f"Kế thừa {ma}", sau=0.1)
    return s, []


def thiet_ke_tu_bai_goc(prs, phan, ws, n, D, ten="Từ ba bài gốc đến thiết kế của nhóm"):
    s = slide_moi(prs, "1_Section Header", ten, phan, ws)
    rows = [("Bài", "Nhóm kế thừa", "Thể hiện trong đề tài", "Phần nhóm không thực hiện"),
            (f"{so_tl('LLM-Based Test Generation: Information Sources')} Survey", "Biến thao tác là nguồn thông tin", "Nhánh A (che thân hàm), B (thấy code, chạy được test), A+ (A cộng đặc tả UT); RQ1, RQ2, RQ4",
             "Không tái lập phân loại của survey"),
            (f"{so_tl('Metamorphic Coverage')} Metamorphic Coverage", "Coverage chưa đủ; ý tưởng so sánh một cặp lần chạy",
             "KillComplete; cặp (mã gốc, mutant): mutant sống vì test không chạy tới hay chạy tới mà không kiểm (RQ3)",
             "Không làm kiểm thử biến hình, không tính MC theo định nghĩa"),
            ("NameRTS", "Liên kết test với code qua tên", "API F1 (hàm test gọi) đặt cạnh độ phủ khi dự báo KC (RQ3)",
             "Không làm chọn test hồi quy")]
    y, size = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0, X1 - X0, 4.6, [1.6, 2.1, 3.3, 2.0], tu=15.5, dem=0.36)
    thanh(s, y + 0.35, [P("→ Muốn biết test tốt không, phải đo khả năng bắt lỗi (ở đây qua mutant), không chỉ độ phủ", b=True, rgb=RED)],
          tu=15.5, h_max=0.9)
    chan(s, "NameRTS: arXiv 2605.25356. MC: Metamorphic Coverage. API F1: so tập hàm mà test sinh ra và test của lập trình viên gọi.")
    return s, [size]


def khoang_trong(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Từ tài liệu đến bốn khoảng trống", phan, ws)
    chevron(s, [([P("1.046", b=True, k=1.5), P("kết quả thô, sáu chuỗi truy vấn arXiv")], LINE),
                ([P("527", b=True, k=1.5), P("bản ghi sau khi bỏ trùng")], CHI),
                ([P("12", b=True, k=1.5), P("công trình giữ lại")], RED)], Y0, 0.95, 13, 0.3)
    y = Y0 + 1.1
    w1, w2 = 4.1, 4.4
    dau_muc(s, X0, y, w1, "Đã có"); dau_muc(s, X1 - w2, y, w2, "Khoảng trống → câu hỏi của nhóm")
    o = [("RQ1", "Test sinh từ yêu cầu, chấm bằng cú pháp, độ giống, cảm nhận; gần đây có mutant", "Chưa phân tầng khâu hỏng trên thang sinh → … → oracle"),
         ("RQ2", "Đo việc thấy code trên từng hàm", "Chưa đo với tác tử trên toàn kho mã, chạy được mã, kể cả khi code có lỗi"),
         ("RQ3", "Độ phủ và mutant với test người viết, hoặc LLM sinh từ mã nguồn", "Chưa có với test do tác tử sinh từ kịch bản yêu cầu"),
         ("RQ4", "Đặc tả do LLM sinh, chấm bằng độ giống, cảm nhận, coverage và Pass", "Chưa chấm đặc tả UT bằng khả năng diệt mutant; chưa đo lợi ích kèm chi phí của cổng trên test BDD")]
    h, gap = 0.84, 0.12
    for i, (rq, a, b_) in enumerate(o):
        yy = y + 0.36 + i * (h + gap)
        the(s, X0, yy, w1, h, [P(a)], 13.5, anchor=MSO_ANCHOR.MIDDLE, ten=f"Đã có {rq}")
        m = khoi(s, X0 + w1 + 0.06, yy + h / 2 - 0.14, 0.38, 0.28, LINE, MSO_SHAPE.RIGHT_ARROW, ten=f"Mũi tên {rq}")
        the(s, X1 - w2, yy, w2, h, [P([(rq + "  ", {"b": True, "c": RED}), (b_, {})])], 13.5, "hong", MSO_ANCHOR.MIDDLE, ten=f"Khoảng trống {rq}")
    chan(s, "12 công trình: 7 bài bắt buộc, 3 bài chọn theo khoảng trống, 2 bài từ sàng lọc trên arXiv và Crossref. Ngoài 12 bài: 3 bài theo góp ý "
            "của giảng viên, 5 bài từ lượt tìm bổ sung trên OpenAlex (23/12).")
    return s, []


# ---------- 4 · Kết quả ----------

def cai_tien(prs, phan, ws, n, D):
    """Slide 14 lần 1, dựng lại thành hình: bốn chỗ nhóm thay đổi trên quy trình của benchmark gốc. Bảng đầy đủ: cai_tien_bang."""
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Cải tiến so với Req2Test-Bench gốc", phan, ws)
    chevron(s, [([P(a, b=True)] + ([P(b_, k=0.9)] if b_ else []), m) for a, b_, m in (
        ("Kịch bản", "", GREY), ("Thông tin", "(1) (2)", RED), ("Chỉ dẫn", "(3)", RED), ("Sinh test", "", GREY), ("Kiểm, sửa", "(4)", RED),
        ("Pass, KC", "", GREY))], Y0 - 0.02, 0.78, 14.5, 0.16)
    o = [("Thấy code và chạy được test (B)", f"so với A, n = {d['n_e1']} instance, hai lượt",
          f"Pass {d['pass1_a']} → {d['pass1_b']}, {d['pass2_a']} → {d['pass2_b']}", "KC cũng tăng ở cả hai lượt, chưa chắc chắn"),
         ("Thêm đặc tả UT của công cụ BA (A+)", f"so với A, n = {d['n_aplus']} instance, hai lượt", "Chưa thấy khác A", "chênh lệch nằm trong mức dao động"),
         ("Chỉ dẫn “kịch bản là chuẩn”", f"n = {d['n_y1']} cặp trên code có một lỗi cài", f"Bắt lỗi cài {d['m1_o']} → {d['m1_p']}",
          f"test trượt trên code đúng {d['gia_o']} → {d['gia_p']}"),
         ("Cổng 2, cổng 4 và bước sửa, đo chung", f"n = {d['n_bg09']} cặp chưa dùng, giao thức viết trước", f"KC_ngoài {d['kcn_c']} → {d['kcn_g']}",
          f"của cả gói; tốn thêm khoảng {d['token']}% token")]
    h, gap, y0 = 0.98, 0.12, Y0 + 0.92
    for i, (a, b_, kq, phu) in enumerate(o):
        y = y0 + i * (h + gap)
        khoi(s, X0, y, 5.35, h, GREY, ten=f"Nền {i + 1}")
        sh = khoi(s, X0 + 0.14, y + h / 2 - 0.27, 0.54, 0.54, RED, MSO_SHAPE.OVAL, ten=f"Số {i + 1}")
        sh.text_frame.margin_left = sh.text_frame.margin_right = 0
        sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        ghi(sh.text_frame, [P(str(i + 1), b=True)], 18, WHITE, PP_ALIGN.CENTER)
        hop(s, X0 + 0.82, y, 4.45, h, [P(a, b=True, k=1.14), P(b_, rgb=CHI)], 14, anchor=MSO_ANCHOR.MIDDLE, ten=f"Cải tiến {i + 1}", sau=0.08)
        m = khoi(s, 5.9, y + h / 2 - 0.15, 0.3, 0.3, LINE, MSO_SHAPE.RIGHT_ARROW, ten=f"Mũi tên {i + 1}")
        the(s, 6.25, y, X1 - 6.25, h, [P(kq, b=True, rgb=RED, k=1.3), P(phu)], 13, "hong", MSO_ANCHOR.MIDDLE, ten=f"Kết quả {i + 1}", sau=0.05)
    chan_kc(s, f"KC_ngoài bỏ 10 mutant đã dùng để kiểm ở cổng 4. Bảng chi tiết: slide {so_pl('cai_tien_bang')}.")
    return s, []


def ket_qua_rq1(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Section Header", "Kết quả RQ1: 72/73 lượt trượt đã phân loại hỏng ở khâu nối", phan, ws)
    bieu_do(s, XL_CHART_TYPE.BAR_CLUSTERED, ["context.table (behave)", "getRequestUrl() sớm", "Setter boolean false",
            "So chuỗi URL thô", "Sai kiểu ABI", "Oracle sai"], [("Số lượt trượt", (59, 6, 4, 2, 1, 1))],
            X0 - 0.1, Y0 + 0.3, 5.45, 4.0, [RED], "Biểu đồ nguyên nhân", "0", 45, den=70, chu=12.5)
    dau_muc(s, X0, Y0 - 0.04, 5.2, "Nguyên nhân của n = 73 lượt trượt đã phân loại")
    ba_the(s, [("98,6% ở khâu nối", "72/73 lượt; KTC 95% [92,6; 99,97], chưa tính cụm. Phần lớn là một lỗi lặp lại: context.table"),
               ("Nhãn benchmark che khâu hỏng", "Cả 73 lượt mang nhãn assertion_failure; đọc từng ca mới thấy lỗi nối"),
               ("A+ vẫn hỏng ở khâu nối", "14/14 lượt trong 73. 11 lượt trượt của A+ lượt 2 phân loại sau (23/12), cũng ở khâu nối, không tính vào 73")], h=1.38)
    thanh(s, Y0 + 4.6, [P("**Ý nghĩa:** đặc tả UT hiện tại không nói cách gọi framework (0/415 ca); agent cần thông tin này.")], tu=14, h_max=0.7)
    chan(s, "Mô tả. n gồm 59 lượt trượt của E1 (hai lượt) và 14 của A+; hai dự án, một model. Nhãn do AI đề xuất, Hiền duyệt; Thuỳ Anh xem lại và đồng ý "
            f"73/73 nhưng có thấy nhãn trước đó, nên chưa phải mã hoá mù độc lập (slide {so_pl('nguoi_gan_nhan')}).")
    return s, []


def ket_qua_rq2(prs, phan, ws, n, D):
    d, h = D["so"], D["tk"]["hien"]
    ne = ne_loi()
    nen, nen2 = (x["bo_sot"] for x in ne["E1_B_code_dung"])  # cùng mutant, test sinh khi agent thấy code đúng
    if nen != nen2:
        raise SystemExit("ne-loi: hai lượt E1 nhánh B khác nhau, câu chữ trên slide RQ2 không còn đúng")
    s = slide_moi(prs, "1_Section Header", "Kết quả RQ2: Pass tăng rõ, KC có dấu hiệu tăng", phan, ws)
    p = d["pt_e1"]
    khoa = ("1_a", "1_b", "2_a", "2_b")
    dau_muc(s, X0, Y0 - 0.04, 5.3, f"Tỷ lệ % trên n = {d['n_e1']} instance mỗi nhánh, mỗi lượt", 13.5)
    bieu_do(s, XL_CHART_TYPE.COLUMN_CLUSTERED, ["Lượt 1 · A", "Lượt 1 · B", "Lượt 2 · A", "Lượt 2 · B"],
            [("Pass", [p[f"pass{k}"] for k in khoa]), ("KC", [p[f"kc{k}"] for k in khoa])],
            X0 - 0.1, Y0 + 0.2, 5.45, 4.0, [LINE, RED], "Biểu đồ E1", den=105, chu=12)
    ba_the(s, [(f"Pass {h['Pass1']['hieu']} và {h['Pass2']['hieu']} điểm", "Cả hai lượt p < 0,001"),
               (f"KC {h['KC1']['hieu']} và {h['KC2']['hieu']} điểm", f"p = {d['kc1_p']} và {d['kc2_p']}: có dấu hiệu tăng, bằng chứng chưa đủ mạnh"),
               ("Code có lỗi: agent né lỗi", f"Test đạt mà sót lỗi‡: **{ne['E2o']['bo_sot']}/{d['n_y1']}** (code đúng: {nen}).\nNhắc “kịch bản là chuẩn”: còn "
                f"**{ne['E2p']['bo_sot']}/{d['n_y1']}**; trượt trên code đúng {d['gia_o']} → {d['gia_p']}")],
           h=[0.98, 1.3, 1.84], gap=0.1, size=14.5)
    nr = d["norun"]
    thanh(s, Y0 + 4.42, [P(f"**Lợi ích gắn với việc chạy được test (sơ bộ):** chỉ thấy code, Pass {nr[1]}%, bằng A; thêm chạy test, {nr[2]}%. "
                           f"{d['n_aplus']} instance, một lượt.")], tu=15.5, h_max=0.8)
    chan_kc(s, f"‡: tính sau khi xem số. A: che thân hàm. B: thấy code, chạy được test. Thống kê: slide {so_pl('thong_ke')}; 2×2: slide {so_pl('hai_nhan_hai')}.")
    return s, []


def ket_qua_rq3(prs, phan, ws, n, D):
    tk = D["tk"]
    s = slide_moi(prs, "1_Section Header", "Kết quả RQ3: chạy đạt @Pass chưa đủ để tin test", phan, ws)
    pb, song = tk["phan_bo"], tk["mutant_song_algorand"]
    dau_muc(s, X0, Y0 - 0.04, 5.3, f"E1: n = {tk['kc']['gộp']['n']} instance mỗi nhánh, mỗi lượt", 13.5)
    ch = bieu_do(s, XL_CHART_TYPE.COLUMN_STACKED, [r["cot"] for r in pb],
                 [("Đạt KC", [r["dat_kc"] for r in pb]), ("Đạt nhưng sót mutant", [r["dat_sot"] for r in pb]), ("Trượt", [r["truot"] for r in pb])],
                 X0 - 0.1, Y0 + 0.2, 5.45, 2.95, [RED, LINE, CHI], "Biểu đồ phân bố", "0", 45, den=200, chu=12)
    chong(ch, [WHITE, INK, None])
    ghim_bieu_do(ch, 0, 0, 1, 0.8)
    for i, r in enumerate(pb):  # phần trượt quá mỏng để chứa số: ghi số trên đầu cột
        hop(s, X0 - 0.1 + (i + 0.5) * 5.45 / 4 - 0.6, Y0 + 0.2, 1.2, 0.24, [P(f"trượt {r['truot']}", b=True)], 12, CHI, MSO_ANCHOR.BOTTOM, PP_ALIGN.CENTER,
            f"Trượt {i + 1}")
    vs = [P("Vì sao mutant còn sống (test đạt nhưng chưa KC)", b=True, k=1.05),
          P(f"**Không chạy qua dòng chứa mutant:** 93,3% ở python-docx (3394/3636), 68% ở algorand-sdk ({song[0]}/{song[1]})."),
          P("**Đã chạy qua nhưng chưa diệt được:** 6,7% và 32%."),
          P("Đếm lượt mutant sống, cộng trên các test; một mutant có thể được đếm nhiều lần.", rgb=CHI, k=0.92)]
    the(s, X0, Y0 + 3.2, 5.25, 1.28, vs, vua(vs, 5.25 - 2 * LE, 1.28 - 2 * LE_D, 13, 11), ten="Vì sao", anchor=MSO_ANCHOR.MIDDLE, sau=0.12)
    ba_the(s, [("54–58%", "số test đã đạt là đạt KC. Mẫu số là test đã đạt: 86/158, 94/173; lượt 2: 90/159, 99/171"),
               ("Độ phủ giống test tham chiếu thì dễ đạt KC", "AUC 0,87–0,91 (0,5 là ngẫu nhiên). Cần test tham chiếu nên khi dùng thật không làm cổng được"),
               ("KC là thước đo đại diện", "Mutant là lỗi cài tự động; nhóm chưa đối chiếu với lỗi thật")], h=1.4)
    thanh(s, Y0 + 4.6, [P("**Ý nghĩa:** với test đạt, nên chấm mutation trên một mẫu nhỏ. Đó là cổng 4 của bộ kiểm chứng.")], tu=14, h_max=0.65)
    chan_kc(s, f"Tỷ lệ và AUC: mô tả. Phân loại mutant sống: sau khi xem số. KC không tính gì: slide {so_pl('kc_do_gi')}.")
    return s, []


def ca_sot_loi(prs, phan, ws, n, D):
    """Một ca cụ thể: hai test cùng đạt, một test sót 6 mutant. Số: ca_sot_loi.json."""
    c = json.loads((HERE / "ca_sot_loi.json").read_text(encoding="utf-8"))
    a, b = c["luot"]["A1"], c["luot"]["B1"]
    if not c["b_hai_luot_song_trung_nhau"] or any(c["luot"][f"{k}1"][m] != c["luot"][f"{k}2"][m] for k in "AB" for m in ("dat", "kc", "bi_bat")):
        raise SystemExit("ca_sot_loi.json: hai lượt khác nhau, câu chữ trên slide không còn đúng")
    s = slide_moi(prs, "1_Section Header", "Một ca cụ thể: test chạy đạt mà vẫn bỏ sót lỗi", phan, ws)
    the(s, X0, Y0 - 0.02, X1 - X0, 0.82, [
        P([("Kịch bản: ", {"b": True, "c": RED}), ("đoạn văn có 0, 1 hoặc 2 dấu ngắt trang thì ", {}), ("contains_page_break", {"m": True}),
           (" phải trả về sai, đúng, đúng.", {})]),
        P([("python-docx · par-access-inner-content.feature:7 · cả hai test đều kiểm bằng ", {}), ("assert actual is expected", {"m": True})], rgb=CHI, k=0.88)],
        14, ten="Kịch bản", anchor=MSO_ANCHOR.MIDDLE, sau=0.1)
    w, gap, y = 4.41, 0.18, Y0 + 0.94
    cot = [("Nhánh B: tự dựng tài liệu", ["document = Document()", "p = document.add_paragraph(…)", "run._r.append(OxmlElement(…))"], b, "hong"),
           ("Nhánh A: mở tài liệu mẫu", ["document = Document(fixture)", "p = document.paragraphs[i]"], a, "xam")]
    for i, (td, ma, r, kieu) in enumerate(cot):
        x = X0 + i * (w + gap)
        the(s, x, y, w, 2.42, [P("")], 12, kieu, ten=f"Nền {td[:7]}")
        hop(s, x + LE, y + 0.1, w - 2 * LE, 0.3, [P(td, b=True, rgb=RED if i == 0 else INK)], 15, ten=td)
        sh = khoi(s, x + LE, y + 0.46, w - 2 * LE, 0.86, WHITE, vien=LINE, ten=f"Code {td[:7]}")
        sh.text_frame.margin_left, sh.text_frame.margin_right = Inches(0.1), Inches(0.05)
        sh.text_frame.margin_top = sh.text_frame.margin_bottom = 0
        sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        ghi(sh.text_frame, [P([(m, {"m": True})]) for m in ma], 12, INK, sau=0.1)
        hop(s, x + LE, y + 1.42, w - 2 * LE, 0.92, [
            P([("Chạy đạt", {"b": True}), (" · diệt ", {}), (f"{r['bi_bat']}/{r['mutant']}", {"b": True, "c": RED}), (" mutant", {})], k=1.25),
            P(f"Sót {r['con_song']} mutant, giống nhau ở hai lượt: chưa đạt KC" if r["con_song"] else "Không sót mutant nào, cả hai lượt: đạt KC")],
            13, ten=f"Kết quả {td[:7]}", anchor=MSO_ANCHOR.MIDDLE, sau=0.15)
    y += 2.42 + 0.14
    vd = next(x for x in b["song"] if x["file"].endswith("docx/document.py"))
    toi = c["b_song_khong_chay_toi"]
    the(s, X0, y, X1 - X0, 1.22, [P("Lỗi nào bị sót?", b=True, rgb=RED, k=1.05),
        P([("Ví dụ ", {}), (f"document.py:{vd['dong']}", {"m": True}), (": hàm ", {}), ("document.paragraphs", {"m": True}), (" bị đổi thành ", {}), ("return None", {"m": True}),
           (". Test A trượt, tức bắt được; test B vẫn đạt, vì không đọc lại đoạn văn từ tài liệu.", {})]),
        P(f"Trong {b['con_song']} mutant: {toi} nằm ở code test B không chạy tới, {b['con_song'] - toi} có chạy qua mà chưa bị diệt.")], 13.5, "vien", MSO_ANCHOR.MIDDLE, ten="Lỗi bị sót", sau=0.15)
    thanh(s, y + 1.34, [P("**Ý nghĩa:** chỉ nhìn “đạt” thì hai test như nhau. Chấm trên mutant mới thấy khác, đó là cổng 4.")], tu=14.5, h_max=0.62)
    return s, []


def a_aplus(prs, phan, ws, n, D):
    """Slide 2 của Thuỳ Anh (PR #171), dựng theo mẫu chung; dòng cuối là bản Hoàng sửa tay 20/12. Chú thích ở chân slide gốc chuyển sang ghi chú."""
    s, c = mo_w3(prs, phan, ws, n, D, "Kết quả RQ4: chưa phát hiện khác biệt giữa A+ và A")
    hoi, a, kc_a, pa_a, ap, kc_p, pa_p, dn, vi_sao, ly_do, nghia, _ = c
    if "đã đổi 2 (A) và 10 (A+)" in ly_do:  # góp ý 24/12: so cùng một đại lượng (Bảng 3 của aplus_vs_noise.md), sửa câu về ngưỡng McNemar
        ly_do = ("Trung bình mỗi cặp lượt, A và A+ khác kết quả KC ở 5,5 instance; hai lượt cùng nhánh khác nhau ở 6 instance. Chưa phát hiện khác biệt vượt mức dao động. "
         "Mẫu 45: thuận lợi nhất cũng cần 6 instance lệch cùng chiều (13,3 điểm) để p < 0,05.")
    dau_muc(s, X0, Y0 - 0.04, X1 - X0, hoi)
    gap, y, h = 0.18, Y0 + 0.34, 1.12
    w = (X1 - X0 - gap) / 2
    for i, (ten, kc, pa) in enumerate(((a, kc_a, pa_a), (ap, kc_p, pa_p))):
        the(s, X0 + i * (w + gap), y, w, h, [P(ten, b=True, rgb=RED if i else INK), P([(kc, {"b": True, "c": RED if i else INK})], k=2.0)], 14.5,
            "hong" if i else "xam", MSO_ANCHOR.MIDDLE, ten=f"Nhánh {'A+' if i else 'A'}", sau=0.05)
        hop(s, X0 + i * (w + gap) + w - 1.75, y + 0.5, 1.55, 0.5, [P(pa)], 15, anchor=MSO_ANCHOR.MIDDLE, can=PP_ALIGN.RIGHT, ten=f"Pass {'A+' if i else 'A'}")
    y += h + 0.1
    hop(s, X0, y, X1 - X0, 0.45, [P(dn.replace("KillComplete", "KC (KillComplete)").replace("lỗi cài thử", "lỗi cài thử (mutant)"))], 12.5, ten="Định nghĩa KC")
    y += 0.5
    paras = [P(vi_sao, b=True, rgb=RED), P(ly_do)]
    hl = cao(paras, 14.5, X1 - X0)
    hop(s, X0, y, X1 - X0, hl, paras, 14.5, ten="Vì sao chưa phát hiện")
    y = thanh(s, y + hl + 0.1, [P(dam_dau(nghia))], tu=14.5, h_max=0.75)
    thanh(s, y + 0.16, [P("**Ý nghĩa cho bộ phận:** công cụ cần có template ca biên và ca lỗi mới, kiểm đúng đối tượng của kịch bản, và cho test qua bộ "
                          "kiểm chứng.")], "xam", tu=14.5, h_max=0.85, ten="Ý nghĩa cho bộ phận")
    return s, []


# Góp ý lần 3, mục 4. Kiểm lại: work/WS6-viet/xac_nhan/ket_qua.md (p = 2/128 trên 7 cụm có tổng chênh khác 0).
P_NHO_NHAT = "p = 0,0156 là giá trị nhỏ nhất phép hoán dấu có thể cho khi chỉ có 7 cụm khác 0 (2/2⁷)."


def bg09(prs, phan, ws, n, D):
    d, cp = D["so"], D["tk"]["chi_phi"]
    s = slide_moi(prs, "1_Section Header", "Kết quả RQ4: kiểm rồi sửa, thêm 9 test đạt KC_ngoài", phan, ws)
    dau_muc(s, X0, Y0 - 0.04, 5.3, f"Số test trên n = {d['n_bg09']} cặp, cùng đặc tả UT", 13.5)
    bieu_do(s, XL_CHART_TYPE.COLUMN_CLUSTERED, ["Chạy đạt (Pass)", "KC_ngoài (chính)"],
            [("Sinh một lần", (33, int(d["kcn_c"]))), ("Qua cổng 2, cổng 4 và sửa", (38, int(d["kcn_g"])))],
            X0 - 0.1, Y0 + 0.2, 5.45, 3.2, [LINE, RED], "Biểu đồ BG-09", "0", 70, den=42, chu=13)
    sl = [P(f"Sinh hai lần, không phản hồi: vẫn {d['kcn_c']}/{d['n_bg09']}", b=True, rgb=RED, k=1.12),
          P(f"Tốn {cp['hai lần sinh, triệu token']} triệu token, nhiều hơn nhánh có cổng. Tính sau khi xem số.")]
    the(s, X0, Y0 + 3.46, 5.25, 0.9, sl, vua(sl, 5.25 - 2 * LE, 0.9 - 2 * LE_D, 14.5, 11), "xam", MSO_ANCHOR.MIDDLE, ten="Sinh lại", sau=0.1)
    goi_ = ca_goi(d)
    ba_the(s, [(f"{d['kcn_c']} → {d['kcn_g']}/{d['n_bg09']}", f"**{goi_[0].upper() + goi_[1:]}**\n"
                f"+23,68 điểm, KTC 95% [+11,11; +36,84]; p = {d['p_bg09']}‡"),
               ("9 cặp hơn, 0 kém, 29 như cũ", "Cả hai dự án cùng tăng"),
               (f"Đổi lại: token tăng khoảng {d['token']}%", f"{cp['control']['trieu']} → {cp['gates']['trieu']} triệu, thiếu log một phiên")],
           h=[1.95, 0.9, 1.25], gap=0.1, size=14.5)
    thanh(s, Y0 + 4.45, [P("**Chưa biết riêng từng cổng đóng góp bao nhiêu.** Còn 14/38 test chưa đạt KC_ngoài; cổng 4 không cảnh báo 12 test trong đó.")], tu=15.5, h_max=0.8)
    chan_kc(s, f"‡: {P_NHO_NHAT} Tách từng cổng: slide {so_pl('tach_cong')}; chi phí: slide {so_pl('chi_phi')}.",
            "**KC_ngoài:** chạy đạt và diệt hết mutant tham chiếu, trừ 10 mutant đã dùng để kiểm ở cổng 4.")
    return s, []


def bon_tra_loi(prs, phan, ws, n, D):
    """Trang tóm tắt bốn RQ, mỗi RQ một số chính và một giới hạn (góp ý lần 3 của thầy, mục 5)."""
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Tóm tắt bốn RQ: một số chính, một giới hạn", phan, ws)
    o = [("RQ1", "Hỏng ở khâu nào?", "mô tả", d["rq1"], "lượt trượt đã phân loại là do gọi sai API hoặc framework (khâu nối)",
          "Nhãn do AI đề xuất, nhóm duyệt; chưa có người ngoài mã hoá mù"),
         ("RQ2", "Thấy code thì sao?", "theo giao thức", f"{d['pass1_a']} → {d['pass1_b']}/{d['n_e1']}",
          f"test chạy đạt khi thấy code và chạy được test (lượt 2: {d['pass2_a']} → {d['pass2_b']})",
          f"KC mới có dấu hiệu tăng: p = {d['kc1_p']} và {d['kc2_p']}"),
         ("RQ3", "Pass đủ để tin test?", "mô tả", "54–58%", "test đã đạt là đạt KC; phần còn lại chạy đạt mà vẫn sót mutant",
          "KC đo trên mutant, chưa đối chiếu với lỗi thật"),
         ("RQ4", "Kiểm và sửa giúp gì?", "theo giao thức", f"{d['kcn_c']} → {d['kcn_g']}/{d['n_bg09']}", f"test đạt KC_ngoài, {ca_goi(d)}",
          "Chưa biết riêng từng cổng đóng góp bao nhiêu")]
    cot = [(X0, 1.95, "Câu hỏi"), (X0 + 2.05, 4.2, "Số chính"), (X0 + 6.35, X1 - X0 - 6.35, "Giới hạn")]
    for x, w, ten in cot:
        dau_muc(s, x, Y0 - 0.06, w, ten, 14)
    y0, h, gap = Y0 + 0.24, 1.0, 0.1
    doan = [([P(rq, b=True, rgb=RED, k=1.35), P(hoi, b=True), P(loai, rgb=CHI, k=0.9)], [P(so, b=True, rgb=RED, k=1.6), P(chu)], [P(gh)])
            for rq, hoi, loai, so, chu, gh in o]
    kieu, sau = ("xam", "trang", "hong"), (0.04, 0.05, 0.1)
    co = [min(vua(q[k], cot[k][1] - 2 * LE, h - 2 * LE_D, tu, 11.5) for q in doan) for k, tu in enumerate((13, 14, 13.5))]
    for i, q in enumerate(doan):
        y = y0 + i * (h + gap)
        for k, (x, w, ten) in enumerate(cot):
            sh = the(s, x, y, w, h, q[k], co[k], kieu[k], MSO_ANCHOR.MIDDLE, ten=f"{ten} {o[i][0]}", sau=sau[k])
            if kieu[k] == "trang":
                to(sh.line.fill, LINE)
                sh.line.width = Pt(1)
    thanh(s, y0 + 4 * (h + gap) + 0.02, [P(
        "Rút ra: chạy đạt chưa đủ để tin test; cần chạy, nhận phản hồi, sửa, rồi người xem lại.", b=True)], "do", 14.5, h_max=0.6)
    chan_kc(s, f"Chung cho cả bốn: một model, hai dự án. Code có lỗi: slide {so_slide('ket_qua_rq2')}; đặc tả UT (A+): slide {so_slide('a_aplus')}.")
    return s, co


def doi_chieu(prs, phan, ws, n, D):
    d, b = D["so"], D["bb"]
    s = slide_moi(prs, "1_Section Header", "Đối chiếu yêu cầu đề tài", phan, ws)
    tl = sum(bool(a) for a, *_ in json.loads((HERE / "tai_lieu.json").read_text(encoding="utf-8")))
    o = [("Tài liệu và từ khoá", f"{tl} tài liệu trong danh mục; sáu chuỗi truy vấn, 1.046 kết quả, sàng theo tiêu chí viết trước"),
         ("≥ 3 RQ, hiện trạng và quy trình tại công ty", "4 RQ; AS-IS và TO-BE dựng từ phỏng vấn bộ phận, trình bày khái quát (NDA)"),
         ("Phương án theo RQ, thử nghiệm công cụ", f"E1 và A+ hai lượt; {d['n_y1']} cặp code có lỗi cài; {d['n_bg09']} cặp xác nhận theo giao thức viết trước"),
         ("Đóng góp, triết lý, phương pháp đo", "4 đóng góp đều có số liệu; mỗi số ghi loại bằng chứng"),
         ("Báo cáo thực nghiệm tại công ty", f"Cổng 1 đang thử ở dạng gợi ý; ý kiến ban đầu của một người phát triển công cụ "
          f"({', '.join(d['likert'])} trên thang 5); biên bản ghi nhận ký {b['ngay_ky']}")]
    h, gap = 0.89, 0.1
    for i, (a, b_) in enumerate(o):
        y = Y0 + i * (h + gap)
        khoi(s, X0, y, X1 - X0, h, GREY, ten=f"Nội dung {i + 1}")
        sh = khoi(s, X0 + 0.18, y + h / 2 - 0.27, 0.54, 0.54, RED, MSO_SHAPE.OVAL, ten=f"Số {i + 1}")
        sh.text_frame.margin_left = sh.text_frame.margin_right = 0
        sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        ghi(sh.text_frame, [P(str(i + 1), b=True)], 17, WHITE, PP_ALIGN.CENTER)
        hop(s, X0 + 0.95, y, 6.55, h, [P(a, b=True, k=1.15), P(b_, rgb=CHI)], 13, anchor=MSO_ANCHOR.MIDDLE, ten=f"Chữ {i + 1}", sau=0.05)
        vien_thuoc(s, X1 - 1.45, y + h / 2 - 0.2, 1.25, 0.4, [P("Xong", b=True, rgb=WHITE)], 13, True, ten=f"Trạng thái {i + 1}")
    thanh(s, Y0 + 5 * (h + gap) + 0.04, [P("Đủ cả năm nội dung; ở M2 đã xong nội dung 1–4, nội dung 5 xong trong tháng 12", b=True, rgb=RED)], tu=14.5, h_max=0.6)
    return s, []


# ---------- 5 · Kết luận và kế hoạch ----------

def cot_the(s, o, x, y, w, h, gap, size, kieu, so=False):
    """Cột thẻ một cỡ chữ; so=True: số thứ tự lớn bên trái như slide 21 của lần 1."""
    lui = 0.42 if so else 0
    doan = [[P(a, b=True, k=1.1), P(b_, rgb=None if k == "do" else CHI)] for (a, b_), k in zip(o, kieu)]
    sz = min(vua(q, w - 2 * LE - lui, h - 2 * LE_D, size, 11) for q in doan)
    for i, (q, k) in enumerate(zip(doan, kieu)):
        yy = y + i * (h + gap)
        sh = the(s, x, yy, w, h, q, sz, k, MSO_ANCHOR.MIDDLE, ten=f"Thẻ {o[i][0][:30]}", sau=0.12)
        if so:
            sh.text_frame.margin_left = Inches(LE + lui)
            hop(s, x + 0.12, yy, lui, h, [P(str(i + 1), b=True)], 24, RED, MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, f"Số {i + 1}")


def so_tl(ten):
    """Số [n] của tài liệu theo tên bài, đọc từ tai_lieu.json: danh mục báo cáo đổi thì số trên slide đổi theo."""
    khop = [x[0] for x in json.loads((HERE / "tai_lieu.json").read_text(encoding="utf-8")) if ten.lower() in x[1].lower()]
    if len(khop) != 1 or not khop[0]:
        raise SystemExit(f"tai_lieu.json: cần đúng một tài liệu có số, tên chứa {ten!r}, thấy {khop}")
    return khop[0]


def dong_gop(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Đóng góp và triết lý khoa học", phan, ws)
    w1, w2 = 4.45, 4.35
    dau_muc(s, X0, Y0 - 0.04, w1, "Bốn đóng góp"); dau_muc(s, X1 - w2, Y0 - 0.04, w2, "Triết lý khoa học")
    o = [("Đo tác dụng của “thấy code và chạy được test”", "Pass 158 → 173 và 159 → 171/180; KC cũng tăng, từng lượt chưa đạt p < 0,05"),
         ("Nhãn benchmark che khâu hỏng thật", "73/73 lượt mang nhãn assertion, 72/73 hỏng ở khâu gọi API hoặc framework"),
         ("“Kịch bản là chuẩn” giúp bắt thêm lỗi cài", "245 → 280/320; test đạt mà bỏ sót lỗi 55 → 15; trượt trên code đúng 20 → 25"),
         ("Chấm đặc tả UT bằng KC; bộ kiểm chứng", f"A+ chưa khác A vượt mức dao động. KC_ngoài {d['kcn_c']} → {d['kcn_g']}/{d['n_bg09']}, {ca_goi(d)}")]
    cot_the(s, o, X0, Y0 + 0.32, w1, 1.17, 0.11, 14, ["xam"] * 4, True)
    o = [("Hậu thực chứng: đo được nhưng có sai số", "Đối chứng cặp, lặp lại để đo dao động; ghi rõ phép so nào đổi cả gói yếu tố"),
         ("Bác bỏ được", f"Lượt xác nhận viết trước điều kiện: p < 0,05 và hiệu > 0 · {so_tl('Logic of Scientific Discovery')}"),
         ("Đăng ký trước, khoá phân tích", "Tách xác nhận khỏi thăm dò; viết “chưa phát hiện được” thay cho “không có tác dụng”"),
         ("Design Science cho bộ kiểm chứng", "Dựng, trình diễn rồi đo trên mẫu chưa dùng, kể cả chi phí · "
          f"{so_tl('Design Science in Information Systems Research')}, {so_tl('Design Science Research Methodolog')}")]
    cot_the(s, o, X1 - w2, Y0 + 0.32, w2, 1.17, 0.11, 14, ["do", "hong", "hong", "hong"])
    chan_kc(s, "KC_ngoài bỏ 10 mutant đã dùng để kiểm ở cổng 4. Một model, hai dự án.", y=6.4, h=0.44)
    return s, []


def bien_ban(prs, phan, ws, n, D):
    """Thực trạng (cổng 1 ở dạng gợi ý, chủ repo gộp 24/12) đứng trước, biên bản dẫn sau (góp ý lần 3 của thầy, mục 2 dòng 3)."""
    d, b = D["so"], D["bb"]
    u = json.loads((ROOT / f"work/{W3}/bao_ve/data.json").read_text(encoding="utf-8"))["utq01_415"]
    s = slide_moi(prs, "1_Section Header", "Đóng góp cho bộ phận và biên bản ghi nhận", phan, ws)
    y = thanh(s, Y0 - 0.04, [P("Thực trạng: cổng 1 đang thử ở dạng gợi ý", b=True, k=1.15),
                             P("Chỉ cổng 1 có mã trong công cụ BA, chủ repo gộp ngày 24/12. Cổng 2–4 mới là đặc tả và đề xuất.")],
              "do", 14.5, h_max=0.95, ten="Thực trạng") + 0.12
    w1, w2 = 4.45, 4.35
    dau_muc(s, X0, y, w1, "Nhóm đã chuyển"); dau_muc(s, X1 - w2, y, w2, f"Trưởng bộ phận xác nhận, ký {b['ngay_ky']}")
    o = [("Luật gợi ý UTQ-01 cho đặc tả UT (cổng 1)", f"Mẫu gốc: bắt {u['bat']}/{u['kkd']} ca, nhưng {u['bao_nham']}/{u['bao']} cảnh báo là báo nhầm. "
          "Feature khác: khả năng bắt chưa đo được"),
         ("Công cụ dòng lệnh của bộ kiểm chứng", f"Người phát triển công cụ tự chạy lại ngoại tuyến, ra đúng số cảnh báo: {d['p1_g2']} ở cổng 2, {d['p1_g4']} ở cổng 4"),
         ("Kết quả trên benchmark công khai", f"Ý kiến ban đầu của một người, cũng là người phát triển công cụ: {', '.join(d['likert'])} trên thang 5")]
    h1, g1 = 0.95, 0.1
    cot_the(s, o, X0, y + 0.33, w1, h1, g1, 14, ["xam"] * 3, True)
    muc = ["Công cụ BA tạo sinh là sản phẩm bộ phận đang phát triển; đồng ý cho nhóm thử nghiệm",
           "Nhóm chỉ dùng repo mã nguồn mở, không dùng tài liệu hay mã của bộ phận và khách hàng", "Đã xem các kết quả chính của nhóm"]
    if b["muc_4_gop_y_danh_gia"]:
        muc.append("Đồng ý góp ý và đánh giá kết quả lượt xác nhận bộ kiểm chứng")
    if b["dong_y_cong_bo"]:
        muc.append("Đồng ý để nhóm công bố số liệu tổng hợp")
    gap = 0.08
    h = (3 * h1 + 2 * g1 - gap * (len(muc) - 1)) / len(muc)
    for i, t in enumerate(muc):
        the(s, X1 - w2, y + 0.33 + i * (h + gap), w2, h, [P([("✓", {"b": True, "c": RED, "font": "Segoe UI Symbol"}), ("  " + t, {})])], 13, "hong", MSO_ANCHOR.MIDDLE,
            ten=f"Xác nhận {i + 1}")
    y += 0.33 + 3 * h1 + 2 * g1 + 0.12
    thanh(s, y, [P(f"**Khả năng áp dụng, theo biên bản:** “{b['kha_nang_ap_dung']}”.", rgb=RED, k=1.08), P(f"{b['pham_vi_ap_dung']}.")], "vien", 13.5, h_max=1.0,
          ten="Khả năng áp dụng")
    chan(s, "Biên bản không phải số đo hiệu quả trên dự án của công ty. Bản gốc có tên đơn vị và chữ ký, nộp riêng cho giảng viên.", 6.56, 0.28)
    return s, []


def ke_hoach(prs, phan, ws, n, D):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", "Giới hạn và kế hoạch tiếp theo", phan, ws)
    w1, w2 = 4.15, 4.4
    dau_muc(s, X0, Y0 - 0.06, w1, "Giới hạn hiện tại"); dau_muc(s, X1 - w2, Y0 - 0.06, w2, "Kế hoạch phát triển")
    o = [("RQ2: “thấy code” và “chạy được test” đổi cùng lúc", "Thí nghiệm 2×2 với runner kín, đủ bốn ô. Đánh giá rõ hơn việc chạy được code tách hẳn với nhìn code"),
         ("RQ4: cổng 2, cổng 4 và sửa chỉ có kết quả chung", "Năm nhánh cùng trần token: không cổng, sinh nhiều lần, từng cổng, cả hai. Bao nhiêu vòng lặp thì test ngừng tốt lên"),
         ("KC dựa trên mutant, chưa phải lỗi thật", f"Đo trên lỗi có bản sửa thật, như kiểu {so_tl('SWT-Bench')}, và trên nhiều dự án khác"),
         ("Một model, hai dự án; nhãn do AI đề xuất, người trong nhóm duyệt", "Chạy lại với model khác; hai người ngoài nhóm mã hoá mù, đo κ trước khi thống nhất"),
         ("Bộ phận: mới có ý kiến ban đầu của một người, cũng là người phát triển công cụ", "Chạy chế độ cảnh báo trên một module của công ty khi có thoả thuận dữ liệu; đo thời gian review")]
    h, gap = 0.98, 0.1
    s1_, s2_ = (min(vua([P(x[k])], w - 2 * LE, h - 2 * LE_D, 14.5, 12) for x in o) for k, w in ((0, w1), (1, w2)))
    for i, (a, b_) in enumerate(o):
        y = Y0 + 0.28 + i * (h + gap)
        the(s, X0, y, w1, h, [P(a)], s1_, anchor=MSO_ANCHOR.MIDDLE, ten=f"Giới hạn {i + 1}")
        khoi(s, X0 + w1 + 0.06, y + h / 2 - 0.15, 0.33, 0.3, RED, MSO_SHAPE.RIGHT_ARROW, ten=f"Mũi tên {i + 1}")
        the(s, X1 - w2, y, w2, h, [P(b_)], s2_, "hong", MSO_ANCHOR.MIDDLE, ten=f"Việc {i + 1}")
    chan(s, "KC: test chạy đạt và diệt hết mutant mà test của lập trình viên diệt được. Chưa có số đo hiệu quả trên dự án của công ty.", 6.56, 0.28)
    return s, [s1_, s2_]


# ---------- slide chép nguyên chữ của người làm (3 slide chính và phụ lục) ----------

def mo_md(prs, phan, ws, n, D, ten):
    s = slide_moi(prs, "1_Section Header", ten, phan, ws)
    b, day = nguon(s, D["md"][ws][n]["blocks"])
    return s, b, day


def mo_pptx(prs, phan, ws, n, D, ten):
    sl = D["pptx"][ws].slides[n - 1]
    o = {sh.name: sh for sh in sl.shapes}
    return slide_moi(prs, "1_Section Header", ten, phan, ws), sl, o, None


def tieu_de_goc(g, ws):
    """Tiêu đề slide .pptx của Lưu (hộp chữ) hoặc Thuỳ Anh (placeholder)."""
    return next(sh for sh in g.shapes if (sh.name == "TextBox 2" if ws == W5 else sh.is_placeholder and sh.placeholder_format.type == 1))


def chu_w3(D, n):
    """Chữ trên slide n của Thuỳ Anh theo thứ tự đặt, bỏ placeholder, khối trống và bảng (tên khối trong file bị trùng nên không tra theo tên)."""
    return [sh.text_frame.text for sh in D["pptx"][W3].slides[n - 1].shapes
            if not sh.is_placeholder and sh.has_text_frame and sh.text_frame.text.strip()]


def mo_w3(prs, phan, ws, n, D, ten):
    return slide_moi(prs, "1_Section Header", ten, phan, ws), chu_w3(D, n)


def dam_dau(t):
    """In đậm cụm trước dấu hai chấm đầu tiên."""
    return re.sub(r"^([^:]+:)", r"**\1**", t)


def ca_ut_415(prs, phan, ws, n, D, ten="Kết quả RQ4: 71,3% số ca UT chỉ lặp lại kịch bản"):
    """Slide 1 của Thuỳ Anh (PR #171), nguyên chữ: ba thanh ngang, dài theo số ca như bản gốc."""
    s, c = mo_w3(prs, phan, ws, n, D, ten)
    hoi, cach, *hang, nghia, gh = c
    dau_muc(s, X0, Y0 - 0.04, X1 - X0, hoi)
    paras = [P(cach)]
    hop(s, X0, Y0 + 0.3, X1 - X0, 0.55, paras, vua(paras, X1 - X0, 0.3, 14, 12), ten="Cách làm")
    ca = [int(re.match(r"\d+", hang[i + 2]).group()) for i in (0, 3, 6)]
    dai = [sh.width / 914400 for sh in D["pptx"][ws].slides[n - 1].shapes if sh.name.startswith("cot_")]
    if any(abs(v / dai[0] - k / ca[0]) > 0.02 for v, k in zip(dai, ca)):
        raise SystemExit("slide 1 của Thuỳ Anh: độ dài thanh không khớp số ca")
    x, w_max, y, buoc = 4.85, 2.9, Y0 + 0.95, 1.1
    for i, (k, mau) in enumerate(zip(ca, (CHI, CAM, RED))):
        dau, phu, so = hang[3 * i:3 * i + 3]
        yy = y + i * buoc
        hop(s, X0, yy, x - X0 - 0.15, 0.95, [P(dau, b=True, rgb=RED, k=1.18), P(phu)], 14, anchor=MSO_ANCHOR.MIDDLE, ten=f"Nhóm {i + 1}", sau=0.1)
        w = w_max * k / ca[0]
        khoi(s, x, yy + 0.2, w, 0.55, mau, MSO_SHAPE.RECTANGLE, ten=f"Thanh {i + 1}")
        hop(s, x + w + 0.12, yy + 0.2, 1.55, 0.55, [P(so, b=True)], 15, anchor=MSO_ANCHOR.MIDDLE, ten=f"Số ca {i + 1}")
    thanh(s, y + 3 * buoc + 0.12, [P(dam_dau(nghia))], tu=15, h_max=0.8)
    chan(s, gh, y=6.3, h=0.5)
    return s, []


def case_devbench(prs, phan, ws, n, D, ten="Case study DevBench: hỏng chủ yếu ở khâu nối"):
    s, b, day = mo_md(prs, phan, ws, n, D, ten)
    paras = [dict(runs=b[0][1])]
    hc = cao(paras, 13, X1 - X0)
    hop(s, X0, Y0 - 0.02, X1 - X0, hc, paras, 13, ten="Mẫu")
    y, size = bang(s, b[1][1], X0, Y0 + hc + 0.1, X1 - X0, 1.8, [1.6] + [1.2] * 5, tu=14, dem=0.08)
    items = [tach_dau(r) for r in b[2][1]]
    _, size2 = luoi(s, items, X0, y + 0.18, X1 - X0, day - y - 0.18, 2, ["hong", "xam", "xam", "xam"], tu=14)
    return s, [size, size2]


def bg10(prs, phan, ws, n, D, ten="Ý kiến ban đầu của người phát triển công cụ ở bộ phận"):
    s, b, _ = mo_md(prs, phan, ws, n, D, ten)
    ng = next(sh for sh in s.shapes if sh.name == "Nguồn")  # toàn đường dẫn tệp: chuyển xuống ghi chú, lấy chỗ cho chữ
    D.setdefault("nguon_ghi_chu", {})["bg10"] = ng.text_frame.text
    ng._element.getparent().remove(ng._element)
    day = Y1
    paras = [dict(runs=b[0][1])]
    hc = cao(paras, 13, X1 - X0)
    hop(s, X0, Y0 - 0.02, X1 - X0, hc, paras, 13, ten="Cách làm")
    y, size = bang(s, b[1][1], X0, Y0 + hc + 0.1, X1 - X0, 2.0, [0.5, 7, 1.3], tu=14, dem=0.08)
    w = X1 - X0 - 2 * LE
    y_kien, gh = gach(b[2][1][:-1]), [dict(runs=b[2][1][-1])]  # gạch cuối là giới hạn
    size2 = 14.0
    while cao(y_kien, size2, w, 0.3) + cao(gh, size2, w) + 0.3 + 0.26 + 0.34 > day - y:
        size2 -= 0.5
    h = cao(y_kien, size2, w, 0.3) + 0.3
    the(s, X0, y + 0.18, X1 - X0, h, y_kien, size2, anchor=MSO_ANCHOR.MIDDLE, ten="Ý kiến")
    the(s, X0, y + h + 0.34, X1 - X0, cao(gh, size2, w) + 0.26, gh, size2, "hong", MSO_ANCHOR.MIDDLE, ten="Giới hạn")
    return s, [size, size2]


def hien_trang(prs, phan, ws, n, D, ten):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D, ten)
    rows = [[[(c.text_frame.text, {})] for c in r.cells] for r in o["Table 6"].table.rows]
    ng = o["TextBox 9"].text_frame.text
    _, day = nguon(s, [("source", [(ng, {})])])
    y, size = bang(s, rows, X0, Y0, X1 - X0, 3.9, [3.2, 4.2, 1.6], tu=15, dem=0.2)
    hop(s, X0, y + 0.25, X1 - X0, 0.3, [P(o["TextBox 7"].text_frame.text, b=True)], 16, ten="Tổng kết")
    thanh(s, y + 0.75, [P(o["Rectangle 8"].text_frame.text, b=True, rgb=RED)], tu=15.5, h_max=1.0)
    return s, [size]


def to_be_chu(prs, phan, ws, n, D, ten):
    s, b, day = mo_md(prs, phan, ws, n, D, ten)
    items = [tach_dau(r) for r in next(d for k, d in b if k == "bullets")]
    _, size = luoi(s, items, X0, Y0, X1 - X0, day - Y0, 2, ["xam", "xam", "hong", "xam"], tu=15.5, gian=0.35)
    return s, [size]


def ba_nguyen_tac(prs, phan, ws, n, D, ten):
    s, b, day = mo_md(prs, phan, ws, n, D, ten)
    _, size = luoi(s, [tach_dau(r) for r in b[0][1]], X0, Y0, X1 - X0, day - Y0, 2, ["xam"] * 3 + ["hong"], tu=17, gian=0.35)
    return s, [size]


def nen_devbench(prs, phan, ws, n, D, ten):
    s, sl, o, _ = mo_pptx(prs, phan, ws, n, D, ten)
    dat_chart(s, o["Chart 18"], X0 - 0.05, Y0, 5.35, 4.2, {"2E8B57": LINE, "D98E04": RED}, 1.0, "Biểu đồ độ phủ")
    gap, x0, hh = 0.16, 5.95, 2.02
    cw = (X1 - x0 - gap) / 2
    for i, (a, b_) in enumerate(((7, 8), (10, 11), (13, 14), (16, 17))):
        so, chu = (o[f"TextBox {j}"].text_frame.text for j in (a, b_))
        the(s, x0 + (i % 2) * (cw + gap), Y0 + (i // 2) * (hh + gap), cw, hh,
            [P(so, b=True, rgb=RED, k=1.75)] + [P(chu.replace("\n", " "))], 13.5, "hong" if i == 1 else "xam",
            MSO_ANCHOR.MIDDLE, PP_ALIGN.CENTER, f"Số {i + 1}")
    thanh(s, Y0 + 2 * hh + gap + 0.25, [P(o["Rectangle 19"].text_frame.text, b=True, rgb=RED)], tu=15, h_max=1.0)
    return s, []


def them_chu():
    """Câu ghép thêm vào slide chép nguyên -> {hàm: câu}; kiem() chỉ cho thừa đúng câu này."""
    d = json.loads((ROOT / f"work/{W3}/bao_ve/data.json").read_text(encoding="utf-8"))
    u = d["utq01_415"]
    return {"utq01": f"Trên {d['n_cases']} ca, {u['bao']} cảnh báo là của bản luật trong công cụ, {u['bao_nham']} trong đó là báo nhầm; bản nhóm viết lại báo "
                     f"{u['viet_lai_bat'] + u['viet_lai_bao_nham']} ca, cũng bắt {u['viet_lai_bat']}. Hai feature kiểm URL đã dùng khi chọn luật."}


def utq01(prs, phan, ws, n, D, ten):
    """Slide 3 của Thuỳ Anh (PR #171), nguyên chữ (trừ THAY_CAU); thêm câu ghi bản luật nào cho ra 153 cảnh báo, bao nhiêu báo nhầm."""
    s, (hoi, cach, nghia, gh) = mo_w3(prs, phan, ws, n, D, ten)
    dau_muc(s, X0, Y0 - 0.04, X1 - X0, hoi)
    paras = [P(cach)]
    hop(s, X0, Y0 + 0.36, X1 - X0, 0.6, paras, vua(paras, X1 - X0, 0.6, 14.5, 12), ten="Cách làm")
    tb = next(sh.table for sh in D["pptx"][ws].slides[n - 1].shapes if sh.has_table)
    y, size = bang(s, [[[(thay_cau(f"{B3}/slides.pptx", c.text_frame.text), {})] for c in r.cells] for r in tb.rows], X0, Y0 + 1.15, X1 - X0, 3.0, [2.6, 3.4, 3.0], tu=14.5, dem=0.16)
    thanh(s, y + 0.25, [P(dam_dau(nghia))], tu=15, h_max=0.8)
    chan(s, f"{gh} {them_chu()['utq01']}", y=6.3, h=0.5)
    return s, [size]


def ba_viec(prs, phan, ws, n, D, ten):
    """Slide 4 của Thuỳ Anh (PR #171), nguyên chữ."""
    s, c = mo_w3(prs, phan, ws, n, D, ten)
    hoi, dan, *viec, tiep, gh = c
    dau_muc(s, X0, Y0 - 0.04, X1 - X0, hoi)
    hop(s, X0, Y0 + 0.36, X1 - X0, 0.35, [P(dan, b=True)], 15, ten="Dẫn")
    y, h = Y0 + 0.85, 1.0
    for i in range(3):
        so, dau, phu = viec[3 * i:3 * i + 3]
        yy = y + i * (h + 0.14)
        the(s, X0, yy, X1 - X0, h, [P("")], 12, "xam", ten=f"Thẻ {i + 1}")
        vien_thuoc(s, X0 + 0.2, yy + 0.25, 0.5, 0.5, [P(so, b=True)], 16, do=True, ten=f"Số {i + 1}")
        hop(s, X0 + 0.95, yy, X1 - X0 - 1.1, h, [P(dau, b=True, rgb=RED, k=1.12), P(phu)], 14.5, anchor=MSO_ANCHOR.MIDDLE, ten=f"Việc {i + 1}", sau=0.12)
    thanh(s, y + 3 * h + 2 * 0.14 + 0.2, [P(tiep)], tu=14.5, h_max=0.8)
    chan(s, gh, y=6.3, h=0.5)
    return s, []


def theo_du_an(prs, D):
    s = slide_moi(prs, "1_Section Header", "Phụ lục: kết quả E1 theo từng dự án")
    rows = [["Dự án", "Lượt", "Chỉ số", "A", "B", "Chỉ A / chỉ B", "McNemar p"]]
    rows += [[da, k, ten, f"{a}/{n}", f"{b_}/{n}", f"{ca} / {cb}", p] for da, k, ten, n, a, b_, ca, cb, p in D["so"]["du_an"]]
    y, _ = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0, X1 - X0, 4.2, [2, 0.8, 1.1, 1.3, 1.3, 1.5, 1.3], tu=15, dem=0.12)
    thanh(s, y + 0.25, [P("Cùng chiều ở cả hai dự án và cả hai lượt; phép kiểm chính là số gộp 180 instance, không phải từng dự án.")], "xam", 14)
    chan(s, "p: McNemar chính xác, hai phía, chưa hiệu chỉnh nhiều phép kiểm; chỉ để tra cứu. Nguồn: results/E1, results/E1r2.")
    return s


# ---------- phụ lục dựng thêm 20/12: chi tiết phương pháp ----------

def thong_ke(prs, D, ten):
    h, d = D["tk"]["hien"], D["so"]
    s = slide_moi(prs, "1_Section Header", ten, "Phụ lục")
    rows = [("Phép so", "Đơn vị, cụm", "Phép chính", "Hiệu, điểm (KTC 95%)", "p", "p Holm†", "p theo cụm†")]
    for k in ("Pass1", "Pass2", "KC1", "KC2"):
        e = h[k]
        rows.append((f"B − A, {k[:-1]}, lượt {k[-1]}", f"{d['n_e1']} instance, 80 cụm ({e['cum_khac_0']} cụm khác 0)" if k in ("Pass1", "KC1") else
                     f"như trên ({e['cum_khac_0']} cụm khác 0)", f"McNemar chính xác; cặp lệch {e['lech']}", f"{e['hieu']} {e['ktc']}", e["p"], e["holm"], e["cum"]))
    rows += [("“Kịch bản là chuẩn”, bắt lỗi cài", f"{d['n_y1']} cặp từ 173 instance, 80 cụm", "Hoán dấu theo cụm", f"+{d['m1_hieu']} [+5,4; +16,6]", d["m1_pval"],
              h["y1"]["holm"], "phép chính"),
             ("Có cổng − sinh một lần, KC_ngoài", f"{d['n_bg09']} cặp, 13 cụm (7 cụm khác 0)", "Hoán dấu theo cụm, chính xác", "+23,68 [+11,11; +36,84]", d["p_bg09"],
              h["xn"]["holm"], "phép chính")]
    y, size = bang(s, [[runs_md(c) for c in r] for r in rows], X0, 0.98, X1 - X0, 4.1, [1.9, 1.75, 1.6, 1.75, 0.75, 0.75, 0.9], tu=12.5, den=11, dem=0.04)
    paras = [P("**Cụm = file feature:** các kịch bản cùng file không độc lập. KTC đều là bootstrap theo cụm. McNemar không tính cụm, nên có thêm cột cuối."),
             P("**KC ở E1:** kế hoạch ghi cả McNemar và KTC theo cụm; ở lượt 2 hai phép lệch nhau (KTC không chứa 0, p = 0,064). Đọc là có dấu hiệu tăng, chưa kết luận: p theo cụm 0,047 tính sau khi xem số, lượt 1 là 0,233."),
             P(f"**Lượt xác nhận:** {P_NHO_NHAT}"),
             P("**Không kiểm định:** RQ1, A+ so với A, RQ3, Pass và token của lượt xác nhận. Chạy lại cùng nhánh, KC trùng 168/180 (A) và 161/180 (B).")]
    hh = 6.36 - y - 0.12
    the(s, X0, y + 0.12, X1 - X0, hh, paras, vua(paras, X1 - X0 - 2 * LE, hh - 2 * LE_D, 13, 11), ten="Cách đọc", anchor=MSO_ANCHOR.MIDDLE, sau=0.25)
    chan(s, "† Tính sau khi xem số (20/12), trên dữ liệu đã lưu, để kiểm độ nhạy: thong_ke_them.py. Holm gộp cả sáu phép định trước của ba giao thức.", 6.46, 0.38)
    return s


def chi_phi(prs, D, ten):
    cp = D["tk"]["chi_phi"]
    s = slide_moi(prs, "1_Section Header", ten, "Phụ lục")
    dau_muc(s, X0, Y0 - 0.04, 4.4, "Token sinh và sửa, triệu (n = 38 cặp)", 13.5)
    v = [float(cp[k]["trieu"].replace(",", ".")) for k in ("control initial", "gates initial", "gates g2", "gates g4")]
    ch = bieu_do(s, XL_CHART_TYPE.COLUMN_STACKED, [f"Sinh một lần: {cp['control']['trieu']}", f"Có cổng: ≥ {cp['gates']['trieu']}"],
                 [("Sinh", (v[0], v[1])), ("Sửa sau cổng 2", (None, v[2])), ("Sửa sau cổng 4", (None, v[3]))],
                 X0 - 0.1, Y0 + 0.22, 4.5, 3.9, [LINE, CHI, RED], "Biểu đồ token", "0.00", 55, chu=12.5)
    chong(ch, [INK, WHITE, WHITE])
    for q in ch.plots[0].series:
        q.data_labels.number_format = "0.00"
    x = 5.05
    rows = [("Mục", "Sinh một lần", "Có cổng"),
            ("Phiên Codex", str(cp["control"]["phien"]), f"{cp['gates']['phien']} (39 sinh, 6 sửa cổng 2, 15 sửa cổng 4)"),
            ("Phiên thiếu log token", "0", "1 phiên lỗi, chưa rõ tốn bao nhiêu"),
            ("Thời gian phiên", "33,97 phút", "60,26 phút"),
            ("Máy chạy cổng", "0", "6814,42 giây"),
            ("Máy chấm", "3664,65 giây", "4754,50 giây")]
    y, _ = bang(s, [[runs_md(c) for c in r] for r in rows], x, Y0, X1 - x, 3.4, [1.45, 1.1, 1.9], tu=12.5, dem=0.02)
    the(s, x, y + 0.14, X1 - x, Y0 + 4.12 - y - 0.14, [P("Dùng chung cho hai nhánh", b=True, rgb=RED), P("Công cụ BA: 4.170.233 token ghi nhận được, hai lượt gọi lỗi "
        "không có số. Không tính vào con số 63%.")], 12.5, anchor=MSO_ANCHOR.MIDDLE, ten="Chi phí chung", sau=0.1)
    paras = [P(f"**Con số khoảng {cp['tăng token tối thiểu, %']}%:** nhánh có cổng thiếu log một phiên nên số này chưa gồm phiên đó. Nó chỉ gồm token sinh và sửa, "
               "không gồm máy chạy cổng, máy chấm, công cụ BA hay công người đọc cảnh báo."),
             P("**E1, token trung bình mỗi instance (lượt 2):** python-docx 102.397 (A), 106.935 (B); algorand-sdk 306.085 (A), 315.577 (B). Lượt 1 của "
               "algorand-sdk chỉ có số ở 48/57 (A) và 55/57 (B) instance.")]
    the(s, X0, Y0 + 4.28, X1 - X0, 1.2, paras, vua(paras, X1 - X0 - 2 * LE, 1.0, 13, 11.5), "hong", MSO_ANCHOR.MIDDLE, ten="Cách đọc", sau=0.25)
    chan(s, "Mô tả, không kiểm định. Không quy ra tiền: nhóm dùng gói thuê bao, không trả theo token.", 6.56, 0.28)
    return s


def kc_do_gi(prs, D, ten):
    tk = D["tk"]
    g, xn = tk["kc"], tk["xac_nhan"]
    s = slide_moi(prs, "1_Section Header", ten, "Phụ lục")
    o = [(9.0, GREY, "Mọi mutant benchmark tạo ra cho phần code của instance"),
         (7.6, LINE, "Mutant tham chiếu: test của lập trình viên diệt được, trừ danh sách loại của bộ chấm → **KC**"),
         (6.0, RED, "Bỏ tiếp 10 mutant đã dùng để kiểm ở cổng 4 → **KC_ngoài**")]
    for i, (w, m, chu) in enumerate(o):
        sh = khoi(s, 5 - w / 2, Y0 + i * 0.5, w, 0.44, m, ten=f"Tầng {i + 1}")
        sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        sh.text_frame.margin_top = sh.text_frame.margin_bottom = 0
        ghi(sh.text_frame, [P(chu)], 13, WHITE if m == RED else INK, PP_ALIGN.CENTER)
    k = g["gộp"]
    rows = [("", "E1, mỗi lượt", "Lượt xác nhận"),
            ("Mẫu số n", f"{k['n']} instance mỗi nhánh", "38 cặp; chọn trước 40, bỏ 2 cặp ở cả hai nhánh vì công cụ BA chạm trần lượt gọi"),
            ("Bị loại khi chấm", f"{g['luot1']['instance_bi_loai']}/{g['luot1']['luot_cham']} lượt chấm", f"{xn['instance_bi_loai']}/{xn['luot_cham']} lượt chấm"),
            ("Test trượt", f"tính KC = 0 ({g['luot1']['truot_tinh_0']} và {g['luot2']['truot_tinh_0']} lượt chấm)", "tính KC_ngoài = 0 (5 lượt, đều ở nhánh sinh một lần)"),
            ("Mutant tham chiếu mỗi instance", f"{k['nho_nhat']}–{k['lon_nhat']}, trung vị {k['trung_vi']:g}",
             f"{xn['pool_nho_nhat']}–{xn['pool_lon_nhat']}, trung vị {xn['pool_trung_vi']:g} (40 instance đã chọn)")]
    y, _ = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0 + 1.62, X1 - X0, 2.3, [1.9, 3.0, 4.1], tu=13, dem=0.05)
    w = (X1 - X0 - 0.18) / 2
    h = 6.4 - y - 0.16
    tr = [P("KC không cho biết", b=True, rgb=RED, k=1.1), P("Mutant mà test của lập trình viên không diệt được: bị bỏ qua", bullet=True),
          P("Trong đó có mutant nào là lỗi đáng bắt hay chỉ tương đương", bullet=True),
          P(f"Lỗi thật: với test sinh từ code, trong cùng một mô hình, mutation score chỉ tương quan yếu với bắt lỗi thật {so_tl('Do Coverage and Mutation')}", bullet=True)]
    ph = [P("Cách kiểm tiếp (chưa làm)", b=True, rgb=RED, k=1.1), P(f"Chạy test trên bản lỗi và bản sửa của lỗi có thật, kiểu {so_tl('SWT-Bench')}", bullet=True),
          P("Dự án chưa dùng, chọn trước khi xem kết quả", bullet=True), P("Báo thêm tỷ lệ mutant bị diệt bên cạnh KC dạng đạt hay không", bullet=True)]
    sz = min(vua(q, w - 2 * LE, h - 2 * LE_D, 13.5, 11.5) for q in (tr, ph))
    the(s, X0, y + 0.16, w, h, tr, sz, "xam", MSO_ANCHOR.MIDDLE, ten="Không cho biết", sau=0.15)
    the(s, X1 - w, y + 0.16, w, h, ph, sz, "hong", MSO_ANCHOR.MIDDLE, ten="Kiểm tiếp", sau=0.15)
    chan(s, "KC@1 = KC / n. Đếm từ results/E1, results/E1r2 và kết quả chấm của lượt xác nhận: thong_ke_them.py.", 6.56, 0.28)
    return s


def hai_nhan_hai(prs, D, ten):
    s = slide_moi(prs, "1_Section Header", ten, "Phụ lục")
    dau_muc(s, X0, Y0 - 0.06, 9, "Dữ liệu đang có: n = 45 instance python-docx", 14)
    so = 1.25
    o_2x2(s, X0, Y0 + 0.24, X1 - X0, 2.3,
          [[([P("B: Pass 94,4% · KC 55,6%", b=True, rgb=RED, k=so), P("trung bình hai lượt E1")], "hong"),
            ([P("B-norun: Pass 84,4% · KC 40,0%", b=True, k=so), P("một lượt, sơ bộ")], "xam")],
           [([P("Chưa đo", b=True, rgb=RED, k=so), P("đề xuất chạy ở bước tiếp theo")], "trong"),
            ([P("A: Pass 84,4% · KC 46,7%", b=True, rgb=RED, k=so), P("trung bình hai lượt E1")], "hong")]],
          ("Chạy được test", "Không chạy được test"), ("Thấy code", "Che code"), 13.5)
    w = (X1 - X0 - 0.18) / 2
    y, h = Y0 + 2.72, 2.72
    tr = [P("Đọc được tới đâu", b=True, rgb=RED, k=1.1),
          P("Đã thấy code, thêm quyền chạy test: Pass +10,0 [3,3; 17,8], KC +15,6 [6,7; 25,6] điểm", bullet=True),
          P("Không chạy được, thêm quyền thấy code: Pass 0,0 [0,0; 0,0], KC −6,7 [−14,4; 0,0] điểm", bullet=True),
          P("Gợi ý quyền chạy test có vai trò. Chưa phải bằng chứng tách yếu tố: một dự án, một lượt, 13/45 instance sinh ở đợt sau, thiếu một ô", bullet=True)]
    ph = [P("Thiết kế đề xuất (chưa chạy)", b=True, rgb=RED, k=1.1),
          P("Đủ bốn ô trên cùng instance, cùng ngày, thứ tự ngẫu nhiên, lặp ít nhất hai lượt", bullet=True),
          P("Ô còn thiếu dùng runner kín: agent gửi test, nhận đạt hay trượt; log phải lọc để không lộ thân hàm", bullet=True),
          P("Viết trước cỡ mẫu và phép chính: tác dụng của từng yếu tố và tương tác, theo cụm feature, trên cả hai dự án và dự án mới", bullet=True)]
    sz = min(vua(q, w - 2 * LE, h - 2 * LE_D, 14, 11.5) for q in (tr, ph))
    the(s, X0, y, w, h, tr, sz, "xam", MSO_ANCHOR.MIDDLE, ten="Đọc được", sau=0.2)
    the(s, X1 - w, y, w, h, ph, sz, "hong", MSO_ANCHOR.MIDDLE, ten="Đề xuất", sau=0.2)
    chan(s, "KC: chạy đạt và diệt hết mutant mà test của lập trình viên diệt được. KTC 95% bootstrap. Giao thức B-norun viết trước khi sinh; nhóm ghi kết quả là sơ bộ.", 6.5, 0.34)
    return s


def tach_cong(prs, D, ten):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", ten, "Phụ lục")
    w1, w2 = 4.35, 4.45
    dau_muc(s, X0, Y0 - 0.06, w1, "Đã có: mô tả sau khi xem số", 14)
    rows = [("Đường sửa", "Số cặp", "Số cặp tốt hơn"), ("Chỉ sửa sau cổng 2", "6", "4 (algorand-sdk)"), ("Chỉ sửa sau cổng 4", "15", "5 (python-docx)"),
            ("Sửa cả hai", "0", "0"), ("Không phải sửa", "17", "0")]
    y, _ = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0 + 0.28, w1, 2.2, [1.8, 0.9, 1.65], tu=13.5, dem=0.06)
    paras = [P("Cặp nào đi đường nào do kết quả kiểm quyết định, không phải ngẫu nhiên: không suy ra tác dụng riêng của cổng.", bullet=True),
             P(f"Sinh hai lần rồi chọn bản tốt nhất: 15/38, tốn {D['tk']['chi_phi']['hai lần sinh, triệu token']} triệu token. Qua cổng và sửa: {d['kcn_g']}/38, ít nhất 9,03 triệu. Phép so này chọn sau khi xem số, chỉ thử "
               "hai lần sinh.", bullet=True),
             P("Cổng 2 trả log chạy trên code đúng, cổng 4 trả mutant còn sống: hai kênh thông tin khác nhau.", bullet=True)]
    hh = 6.4 - y - 0.16
    the(s, X0, y + 0.16, w1, hh, paras, vua(paras, w1 - 2 * LE, hh - 2 * LE_D, 13.5, 11.5), ten="Cách đọc", anchor=MSO_ANCHOR.MIDDLE, sau=0.25)
    x = X1 - w2
    dau_muc(s, x, Y0 - 0.06, w2, "Đề xuất: năm nhánh cùng trần token (chưa chạy)", 14)
    o = [("Sinh một lần", "mốc so sánh", "xam"), ("Sinh nhiều lần", "tới hết trần token, chọn bản bằng luật viết trước", "xam"), ("Chỉ cổng 2 và sửa", "phản hồi log chạy", "hong"),
         ("Chỉ cổng 4 và sửa", "phản hồi mutant còn sống", "hong"), ("Cổng 2, cổng 4 và sửa", "như lượt xác nhận", "hong")]
    for i, (a, b_, k) in enumerate(o):
        the(s, x, Y0 + 0.28 + i * 0.66, w2, 0.58, [P([(a, {"b": True, "c": RED if k == "hong" else INK}), (" · " + b_, {})])], 13, k, MSO_ANCHOR.MIDDLE, ten=f"Nhánh {i + 1}")
    y2 = Y0 + 0.28 + 5 * 0.66 + 0.04
    paras = [P("**Giữ bằng nhau:** instance, đặc tả UT, trần token mỗi instance (tính cả sửa, chạy lại, phiên lỗi).", bullet=True),
             P("**Ghi đủ log token mọi phiên**; thiếu log thì báo khoảng.", bullet=True),
             P("**Cổng không kèm sửa không đổi test:** muốn đo phần phát hiện thì cần người gán nhãn cảnh báo đúng hay sai.", bullet=True)]
    hh = 6.4 - y2
    the(s, x, y2, w2, hh, paras, vua(paras, w2 - 2 * LE, hh - 2 * LE_D, 13, 11), "vien", MSO_ANCHOR.MIDDLE, ten="Điều kiện", sau=0.15)
    chan(s, "Tốt hơn: đạt KC_ngoài trong khi bản sinh một lần không đạt. Đường sửa đếm từ log của lượt xác nhận, n = 38 cặp.", 6.56, 0.28)
    return s


def nguoi_gan_nhan(prs, D, ten):
    s = slide_moi(prs, "1_Section Header", ten, "Phụ lục")
    rows = [("Nhãn", "Ai gán", "Kiểm lại", "Còn thiếu"),
            ("Khâu hỏng của 73 lượt trượt (RQ1)", "AI đề xuất, Hiền duyệt", "Thuỳ Anh đồng ý 73/73, có thấy nhãn của Hiền", "Mã hoá mù; chưa có κ"),
            ("Loại của 415 ca UT (RQ4)", "AI đề xuất, Thuỳ Anh duyệt; 391/415 duyệt theo nhóm", "51 ca mã hoá lại bằng tay, không xem nhãn: trùng 42/51, κ = 0,632 [0,42; 0,83]",
             "Người mã hoá lại là thành viên nhóm; Hoàng có góp ý bộ nhãn"),
            ("Chép lỗi của code (RQ2)", "AI đề xuất, Hoàng duyệt, gói ẩn nhánh", "Không có người thứ hai", "Người thứ hai, κ"),
            ("52 ca UT của DevBench", "AI dịch và đề xuất nhãn, Hào duyệt", "Không có người thứ hai", "Người thứ hai, κ"),
            ("Phiếu ở bộ phận (ý kiến ban đầu)", "Một người phát triển công cụ", "Không có", "Người dùng không phát triển công cụ")]
    y, size = bang(s, [[runs_md(c) for c in r] for r in rows], X0, Y0, X1 - X0, 4.0, [2.0, 2.2, 2.75, 2.05], tu=13.5, dem=0.1)
    thanh(s, y + 0.2, [P("**Đề xuất (chưa làm):** hai người ngoài nhóm mã hoá mù, không xem nhãn AI và không biết nhánh; đo κ trước khi thống nhất; ghi cả ca lệch."),
                       P("Pass, KC, KC_ngoài và tỷ lệ bắt lỗi cài do máy chấm, không phụ thuộc các nhãn này.")], tu=14, h_max=1.2)
    chan(s, "κ (Cohen): mức trùng vượt ngẫu nhiên. 0,632 gộp hai phần: 10 ca đầu 0,80; 41 ca sau 0,579.", 6.56, 0.28)
    return s


def cai_tien_bang(prs, D, ten):
    d = D["so"]
    s = slide_moi(prs, "1_Section Header", ten, "Phụ lục")
    rows = [
        ("Cải tiến", "Đã làm", "Thí nghiệm kiểm", "Kết quả"),
        (f"Nhánh B: agent thấy code và chạy được test (bài gốc {so_tl('Benchmarking LLM Agents for Behaviorally')} chỉ có view che code)", f"Dựng view đầy đủ cho {d['n_e1']} instance; thêm nhánh thấy code "
         "nhưng không chạy được test", "E1: A so với B, hai lượt (RQ2)", f"Pass {d['pass1_a']} → {d['pass1_b']}, {d['pass2_a']} → {d['pass2_b']}; "
         "KC cũng tăng ở cả hai lượt, chưa chắc chắn"),
        ("Chỉ dẫn “kịch bản là chuẩn, code có thể sai”", "Đổi đúng hai câu trong prompt", f"{d['n_y1']} cặp trên code có lỗi cài (RQ2)",
         f"Bắt lỗi {d['m1_o']} → {d['m1_p']}; báo động giả {d['gia_o']} → {d['gia_p']}"),
        ("Nhánh A+: thêm đặc tả UT của công cụ BA", "Công cụ viết đặc tả UT; chọn ca UT theo truy vết tới yêu cầu",
         f"A so với A+, {d['n_aplus']} instance, hai lượt (RQ4)", "Chưa thấy khác A vượt mức dao động"),
        ("Cả gói cổng 2, cổng 4 và bước sửa (đo chung)", "Cổng 2 và cổng 4 kiểm test, báo lỗi cho agent; mỗi cổng sửa tối đa một lần",
         f"Lượt xác nhận: {d['n_bg09']} cặp chưa dùng, giao thức viết trước (RQ4)", f"KC_ngoài {d['kcn_c']} → {d['kcn_g']}; tốn thêm khoảng {d['token']}% token"),
    ]
    rows = [[runs_md(c) for c in r] for r in rows]
    for r in rows[1:]:
        r[3] = [(t, {**f, "b": True, "c": RED}) for t, f in r[3]]
    y, size = bang(s, rows, X0, Y0, X1 - X0, 4.75, [2.5, 2.8, 2.0, 1.95], tu=14, dem=0.14)
    thanh(s, y + 0.22, [P("Về điều kiện: hai nhánh của mỗi phép so dùng cùng instance, cùng mutant, cùng cách chấm.", b=True, rgb=RED),
                        P("Riêng A+ chạy khác máy, khác ngày với A, nên chỉ đọc như mô tả.")], tu=14.5, h_max=0.95)
    chan_kc(s, "KC_ngoài bỏ 10 mutant đã dùng để kiểm ở cổng 4.")
    return s


def phu_luc(prs, D):
    """Slide tra cứu sau lời cảm ơn. -> [(tên section, slide, (thư mục, slide gốc) hoặc None)]."""
    ra = []
    tl = json.loads((HERE / "tai_lieu.json").read_text(encoding="utf-8"))
    k = -(-len(tl) // TL_MOI)  # chia đều cho k trang để trang cuối không trống
    moc = [round(len(tl) * i / k) for i in range(k + 1)]
    nhom = [tl[a:b] for a, b in zip(moc, moc[1:])]
    for i, g in enumerate(nhom, 1):
        s = slide_moi(prs, "1_Section Header", f"Tài liệu tham khảo ({i}/{len(nhom)})")
        bang(s, [[[(a or " ", {"b": True})], [(b_, {})], [(v, {"c": RED})]] for a, b_, v in g], X0, 0.85, X1 - X0, 5.95, [0.55, 7.0, 1.45],
             tu=12, den=10.5, dau=False, ten="Tài liệu", dem=0.03)
        ghi_chu = ("Slide tra cứu, không trình bày. Số thứ tự theo danh mục tài liệu tham khảo của báo cáo; cột phải là chỗ dùng.")
        if not all(a for a, *_ in g):
            ghi_chu += " Dòng không có số là bài gốc thứ ba, danh mục của báo cáo chưa có."
        s.notes_slide.notes_text_frame.text = ghi_chu
        ra.append(("Tài liệu tham khảo", s, None))
    for ten, ws, n, ham in PHU_LUC:
        s, _ = globals()[ham](prs, "Phụ lục", ws, n, D, ten)
        s.notes_slide.notes_text_frame.text = ("Slide tra cứu, không trình bày; mở khi được hỏi. Nội dung nguyên văn của "
                                               f"{NGUOI[ws]}.\n\n{doc_loi_noi(ws).get(n, '')}").strip()
        ra.append(("Phụ lục", s, (ws, n)))
    s = theo_du_an(prs, D)
    s.notes_slide.notes_text_frame.text = "Slide tra cứu, không trình bày; mở khi được hỏi kết quả từng dự án."
    ra.append(("Phụ lục", s, None))
    khung_ = doc_loi_khung(D)
    for ten, ham, dan in PHU_LUC_THEM:
        ws = CHUYEN_PL.get(ham)
        s = globals()[ham](prs, "Phụ lục", ws, None, D, ten)[0] if ws else globals()[ham](prs, D, ten)
        ghi_chu = f"Slide tra cứu, không trình bày. {dan}"
        if ws:
            noi, _, them = khung_[ham]
            ghi_chu += f" {goi(ws)} trả lời.\n\n{noi}" + "".join(f"\n\nNẾU BỊ HỎI: {q} → {a}" for q, a in them)
        s.notes_slide.notes_text_frame.text = ghi_chu
        if len(prs.slides) != so_pl(ham):
            raise SystemExit(f"so_pl({ham!r}) = {so_pl(ham)}, slide thật {len(prs.slides)}")
        ra.append(("Phụ lục", s, None))
    muc = re.findall(r"(?ms)^## (.*?)\n(.*?)(?=^## |\Z)", (HERE / "thuat_ngu.md").read_text(encoding="utf-8"))
    for i, (ten, than) in enumerate(muc, 1):
        rows = [[runs_md(re.sub("[¹²]", "", c.strip())) for c in ln.strip("|").split("|")] for ln in than.splitlines()
                if ln.startswith("|") and not ln.startswith("|--")][1:]
        s = slide_moi(prs, "1_Section Header", f"Phụ lục: thuật ngữ ({i}/{len(muc)}) · {ten[0].lower() + ten[1:]}")
        bang(s, rows, X0, 0.85, X1 - X0, 5.95, [2.3, 6.7], tu=13, den=11, dau=False, ten="Thuật ngữ")
        s.notes_slide.notes_text_frame.text = "Slide tra cứu, không trình bày; dùng khi được hỏi về thuật ngữ."
        ra.append(("Phụ lục", s, None))
    return ra


def cam_on(prs, phan, ws, n, D):
    s = slide_moi(prs, "1_Content with Caption", None)
    hop(s, 4.4, 3.3, 5.2, 0.9, [P("XIN CẢM ƠN!", b=True)], 46, RED, ten="Cảm ơn")
    return s, []


# ---------- khung file, kiểm ----------

def khung(D):
    prs = Presentation(str(MAU_LAN1))
    bia = prs.slides[0]
    D["logo"] = next(sh for sh in bia.shapes if sh.shape_type == 13).image.blob
    D["thanh_vien"] = re.findall(r"(?m)(\d{8}M)\s+(.+?)\s*$", "\n".join(
        sh.text_frame.text.replace("\v", "\n") for sh in bia.shapes if sh.has_text_frame))
    for el in list(prs.slides._sldIdLst):
        prs.part.drop_rel(el.get(qn("r:id")))
        prs.slides._sldIdLst.remove(el)
    goc = prs.part._element
    ext = goc.find(qn("p:extLst"))  # dữ liệu của Google Slides và hướng dẫn cũ
    for e in list(ext):
        for c in e.iter():
            rid = c.get(qn("r:id")) if isinstance(c.tag, str) else None
            if rid:
                prs.part.drop_rel(rid)
        ext.remove(e)
    goc.remove(ext)
    tp = prs.slide_master.part.part_related_by(RT.THEME)
    g = etree.fromstring(tp.blob)
    A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    cs = g.find(f".//{A}clrScheme")
    cs.set("name", "Nhom M3")
    for ten, hexv in THEME.items():
        el = cs.find(A + ten)
        for c in list(el):
            el.remove(c)
        etree.SubElement(el, A + "srgbClr").set("val", hexv)
    tp._blob = etree.tostring(g, xml_declaration=True, encoding="UTF-8", standalone=True)
    # Mẫu lần 1 nối ngược bg2 -> dk2, tx2 -> lt2: nền xám thành đen, chữ đen thành gần trắng. MAU_THEME cần cách nối thông thường.
    prs.slide_master._element.find(qn("p:clrMap")).attrib.update(CLR_MAP)
    for r in prs.part.package.iter_rels():
        if r.reltype == RT.EXTENDED_PROPERTIES:  # app.xml cũ liệt kê tiêu đề slide lần 1
            r.target_part._blob = (b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Properties xmlns="http://schemas.'
                                   b'openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Office '
                                   b'PowerPoint</Application></Properties>')
    cp = prs.core_properties
    cp.title, cp.author, cp.last_modified_by = TEN_DE_TAI, "Nhóm M3", "Nhóm M3"
    cp.subject, cp.keywords, cp.comments, cp.revision = "Slide bảo vệ, đề tài 1TT", "", "", 1
    cp.created = cp.modified = datetime.datetime(2026, 12, 17)
    return prs


def them_phan(prs, ten):
    """Section của PowerPoint theo 5 phần và phụ lục."""
    goc = prs.part._element
    ext = etree.SubElement(etree.SubElement(goc, qn("p:extLst")), qn("p:ext"))
    ext.set("uri", "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}")
    sl = etree.SubElement(ext, f"{{{NS_P14}}}sectionLst", nsmap={"p14": NS_P14})
    truoc, k = None, 0
    for c, e in zip(ten, prs.slides._sldIdLst):
        if c != truoc:
            k += 1
            se = etree.SubElement(sl, f"{{{NS_P14}}}section"); se.set("name", c)
            se.set("id", "{%08X-0000-4000-8000-000000000000}" % k)
            lst = etree.SubElement(se, f"{{{NS_P14}}}sldIdLst")
            truoc = c
        etree.SubElement(lst, f"{{{NS_P14}}}sldId").set("id", e.get("id"))


def chu_slide(s, tieu_de=True):
    out = []
    for sh in s.shapes:
        if sh.is_placeholder and sh.placeholder_format.type in (13, 15) or sh.name == "Nhãn phần":
            continue
        if not tieu_de and sh.is_placeholder and sh.placeholder_format.type == 1:
            continue
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
        elif getattr(sh, "has_table", False) and sh.has_table:
            out += [c.text_frame.text for r in sh.table.rows for c in r.cells]
    return "\n".join(out)


def tu_cua(t):
    return Counter(re.findall(r"\w+", t.replace("**", "").replace("*", "").replace("`", "").lower()))


def so_chart(s):
    return [(list(p.categories), [(q.name, tuple(q.values)) for q in p.series])
            for sh in s.shapes if getattr(sh, "has_chart", False) and sh.has_chart for p in sh.chart.plots]


def so_trong(t):
    """Các con số từ hai chữ số trở lên, bỏ dấu chấm và phẩy ("87,8", "87.8" và "1.046" so theo chữ số)."""
    return {(x, re.sub(r"\D", "", x)) for x in re.findall(r"\d+(?:[.,]\d+)*", t) if len(re.sub(r"\D", "", x)) > 1}


def so_bd(s):
    return " ".join(f"{v:g}" for _, day in so_chart(s) for _, gt in day for v in gt if v is not None)


def doc_nguon(f):
    p = duong(f)
    if p.suffix != ".pptx":
        return re.sub(r"(\d)\.0\b", r"\1", p.read_text(encoding="utf-8")) if p.suffix == ".json" else p.read_text(encoding="utf-8")
    return "\n".join(chu_slide(s) + " " + so_bd(s) for s in Presentation(str(p)).slides)


def bam_nguon():
    """SHA-256 của bài của từng người và các chương có số được dùng, để biết khi nào nguồn đổi sau lần ghép."""
    fs = {f for ds in NGUON_SO.values() for f in ds if duong(f).parent != HERE}
    for ws in NGUOI:
        fs |= {str(p.relative_to(ROOT)) for p in (ROOT / f"work/{ws}/bao_ve").glob("*") if p.name in ("slides.md", "slides.pptx", "loi_noi.md")}
    fs.add("work/WS1-hoang/bao_ve/tra_loi_bao_ve.md")
    return {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest()[:16] for f in sorted(fs)}


def kiem(prs, D):
    loi = []
    spec = importlib.util.spec_from_file_location("tim_ten", ROOT / "work/WS5-luu/bg14/tim_ten.py")
    tt = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tt)
    nm = prs.slide_master._element.find(qn("p:clrMap"))
    if any(nm.get(k) != v for k, v in CLR_MAP.items()):
        loi.append("bảng nối màu của slide master bị ngược: chữ và nền sẽ sai màu")
    ds = list(prs.slides)
    for i, s in enumerate(ds, 1):  # quy tắc 9 và ghi chú
        notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        for ma, rx in tt.PATTERNS.items():
            if rx.search(chu_slide(s) + notes):
                loi.append(f"slide {i}: có tên thuộc nhóm {ma}")
        if not notes.strip():
            loi.append(f"slide {i}: không có ghi chú")
    theo_ten = {s.shapes.title.text_frame.text: (i, s) for i, s in enumerate(ds, 1) if s.shapes.title}
    can = [(i, s, t[2]) for i, (s, t) in enumerate(zip(ds, THU_TU), 1)] + [(*theo_ten[ten], ham) for ten, ham, _ in PHU_LUC_THEM]
    for i, s, ham in can:  # quy tắc 10: số nào cũng có trong nguồn ghi ở NGUON_SO
        if ham in GIU_NGUYEN or ham in ("trang_bia", "noi_dung", "cam_on"):
            continue
        co = {b for f in NGUON_SO.get(ham, []) for _, b in so_trong(doc_nguon(f))}
        # bỏ số tài liệu tham khảo, số mục, số trang slide phụ lục
        chu = re.sub(r"\[\d+\]|§[\d.–]+|slide \d+(?:(?: \([^)]*\))?, \d+)*", " ", chu_slide(s))
        thieu = sorted(a for a, b in so_trong(chu + " " + so_bd(s)) if b not in co)
        if thieu:
            loi.append(f"slide {i} ({ham}): số không có trong nguồn {thieu}")
    tl = sum(1 for s in ds if s.shapes.title and s.shapes.title.text_frame.text.startswith("Tài liệu tham khảo"))
    chep = [(i, ws, n, ham) for i, (_, ws, ham, n, *_) in enumerate(THU_TU, 1) if ham in GIU_NGUYEN]
    chep += [(len(THU_TU) + tl + k, ws, n, ham) for k, (_, ws, n, ham) in enumerate(PHU_LUC, 1)]
    for i, ws, n, ham in chep:  # slide chép nguyên: đủ chữ của người làm (trừ tiêu đề, chú thích hình)
        s = ds[i - 1]
        co = tu_cua(chu_slide(s, False) + "\n" + "\n".join(re.findall(rf"(?m)^{re.escape(NHAN_NGUON)} (.*)$", s.notes_slide.notes_text_frame.text)))
        if ws in D["md"]:
            t = re.sub(r"!\[.*?\]\([^)]*\)", "", md_goc(ws, n).split("\n", 1)[1])
            goc = tu_cua(re.sub(r"\]\([^)]*\)", "]", t))
        else:
            g = D["pptx"][ws].slides[n - 1]
            t = thay_cau(f"work/{ws}/bao_ve/slides.pptx", chu_slide(g), ham == "utq01").replace(tieu_de_goc(g, ws).text_frame.text, "", 1)
            if ws == W5:
                t = re.sub(r"(?m)^Nhóm M3 · .*$\n^\d+$", "", t)
            goc = tu_cua(t)
            if so_chart(g) != so_chart(s):
                loi.append(f"slide {i} ({ws} {n}): số trong biểu đồ khác bản gốc")
        them = tu_cua(them_chu().get(ham, ""))  # câu thêm phải có đủ trên slide
        thieu, thua = goc + them - co, co - goc - them
        if thieu or thua:
            loi.append(f"slide {i} ({ws} {n}): thiếu {dict(thieu)}, thừa {dict(thua)}")
    cu = json.loads((HERE / "nguon_da_doc.json").read_text(encoding="utf-8"))
    doi = [f for f, v in bam_nguon().items() if cu.get(f) != v]
    if doi:
        loi.append("nguồn đã đổi sau lần ghép, đọc lại rồi chạy lại ghep_slide.py: " + ", ".join(doi))
    return loi


CHUAN_BI = """CHUẨN BỊ TRƯỚC KHI TRÌNH BÀY (không đọc):
- Mỗi người xem trước slide của mình và phần "NẾU BỊ HỎI" trong ghi chú; dòng [Tiếp theo] cho biết chuyển lời cho ai.
- Ghi chú có dòng [Soạn lại từ …] là lời mới hoặc rút gọn: người trình bày đọc lại và sửa theo cách nói của mình.
- Các slide sau "Xin cảm ơn" là tài liệu tham khảo, phụ lục và thuật ngữ: chỉ mở khi được hỏi.
- Thống nhất cách gọi: "công ty", "bộ phận" và "công cụ BA tạo sinh"; không nêu tên đơn vị hay tên công cụ."""
NHAC_BB = ("KIỂM TRƯỚC KHI TRÌNH BÀY (không đọc): slide này viết như đã có bản ký, mọi mục ở mức cao nhất. Đối chiếu từng ô với bản ký "
           "thật; ô nào khác thì sửa bien_ban.json rồi ghép lại.")
NHAN_NGUON = "[Dòng nguồn của slide]"
CO_BB = {"doi_chieu", "bien_ban"}  # slide có nội dung của biên bản


def main():
    bb = json.loads((HERE / "bien_ban.json").read_text(encoding="utf-8"))
    if bb["kha_nang_ap_dung"] not in bb["cac_muc_co_the_chon"] or bb["trang_thai"] not in ("giả định", "đã ký"):
        raise SystemExit("bien_ban.json: giá trị không có trong mẫu biên bản")
    D = {"tk": json.loads((HERE / "thong_ke_them.json").read_text(encoding="utf-8")), "md": {ws: doc_slides_md(ws) for ws in (W2, W4, W6, W7)}, "bb": bb,
         "pptx": {ws: Presentation(str(ROOT / f"work/{ws}/bao_ve/slides.pptx")) for ws in (W3, W5)}}
    gia_dinh = bb["trang_thai"] != "đã ký"
    if not {"--check", "--chot"} & set(sys.argv):
        D["so"] = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
        khung_, hoi = doc_loi_khung(D), doc_hoi(D)
        prs = khung(D)
        theo, da_noi = Counter(), set()
        for i, (phan, ws, ham, n, lan1, chep) in enumerate(THU_TU):
            global DANG_NOI
            noi_ws = DANG_NOI = NOI[ham]
            s, co = globals()[ham](prs, phan, ws, n, D)
            them, tu = [], None
            if chep:
                doan = []
                for w, k, dung in chep:
                    t = doc_loi_noi(w)[k]
                    if dung and t.count(dung) != 1:
                        raise SystemExit(f"{w} slide {k}: cần đúng một chỗ {dung!r}")
                    doan.append(t.split(dung)[0].strip() if dung else t)
                noi = "\n".join(doan)
            else:
                noi, tu, them = khung_[ham]
            if noi_ws != ws:
                for cu, moi in DOI_XUNG.get(ham, []):
                    if noi.count(cu) != 1:
                        raise SystemExit(f"DOI_XUNG {ham}: cần đúng một chỗ {cu!r}")
                    noi = noi.replace(cu, moi)
            m = re.match(r"Em là (?:%s)(?:\. |, em trình bày )" % "|".join(goi(w) for w in NGUOI), noi)
            if m:
                noi = noi[m.end()].upper() + noi[m.end() + 1:]
            if i and noi_ws not in da_noi:
                noi = f"Em là {goi(noi_ws)}, em xin trình bày tiếp. " + noi
            da_noi.add(noi_ws)
            giay = len(noi.split()) / 3.3
            if ham in AN:
                s._element.set("show", "0")
            else:
                theo[noi_ws] += giay
            ghi_chu = f"[Thời lượng gợi ý: {max(5, round(giay / 5) * 5)} giây]\n\n{noi}"
            if tu:
                ghi_chu += f"\n\n[Soạn lại từ {tu} {goi(noi_ws)} đọc lại trước khi trình bày.]"
            sau = next((k for k in range(i + 1, len(THU_TU)) if THU_TU[k][2] not in AN), None)
            if ham in AN:
                ghi_chu = "Slide ẩn, không trình chiếu; mở khi được hỏi.\n\n" + ghi_chu
            elif sau:
                ws2 = NOI[THU_TU[sau][2]]
                ghi_chu += f"\n\n[Tiếp theo: slide {sau + 1}, {'cùng người nói' if ws2 == noi_ws else NGUOI[ws2]}]"
            if i == 0:
                ghi_chu += "\n\n" + CHUAN_BI + (f"\n- Slide {', '.join(str(so_slide(h)) for h in sorted(CO_BB, key=so_slide))} đang giả định đã có "
                                                "biên bản ký ở mức cao nhất: đối chiếu với bản ký thật trước." if gia_dinh else "")
            if ham in CO_BB and gia_dinh:
                ghi_chu = NHAC_BB + "\n\n" + ghi_chu
            for q, a, *ai in them + hoi.get(ham, []):
                ghi_chu += f"\n\nNẾU BỊ HỎI: {q} → {f'({goi(ai[0] if ai else ws)} trả lời) ' if (ai[0] if ai else ws) != noi_ws else ''}{a}"
            if ham in D.get("nguon_ghi_chu", {}):
                ghi_chu += f"\n\n{NHAN_NGUON} {D['nguon_ghi_chu'][ham]}"
            s.notes_slide.notes_text_frame.text = ghi_chu
            chu = len(re.findall(r"\w+", chu_slide(s)))
            print(f"{i + 1:2d} lần 1: {lan1:3s} {goi(noi_ws):9s} {ham:20s} {chu:3d} từ · ~{giay:3.0f} giây · cỡ chữ {co or '-'}")
        DANG_NOI = None
        ten = [t[0] for t in THU_TU] + [a for a, *_ in phu_luc(prs, D)]
        them_phan(prs, ten)
        prs.save(str(OUT))
        (HERE / "nguon_da_doc.json").write_text(json.dumps(bam_nguon(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        tong = sum(theo.values())
        print("Thời gian nói (3,3 tiếng/giây):", ", ".join(f"{goi(w)} {v / 60:.1f}" for w, v in theo.items()),
              f"· tổng {tong / 60:.1f} phút")
    prs = Presentation(str(OUT))
    loi = kiem(prs, D)
    co_nhac = any("KIỂM TRƯỚC KHI TRÌNH BÀY" in s.notes_slide.notes_text_frame.text for s in prs.slides if s.has_notes_slide)
    if [i for i, s in enumerate(prs.slides, 1) if s._element.get("show") == "0"] != sorted(so_slide(h) for h in AN):
        loi.append("slide ẩn khác danh sách AN")
    if co_nhac != gia_dinh:
        loi.append("slide chưa ghép lại sau khi sửa bien_ban.json")
    print("\n".join(loi) if loi else f"Kiểm đạt: {len(prs.slides)} slide ({len(THU_TU) - len(AN)} trình bày, {len(AN)} ẩn), số có nguồn, slide chép nguyên đủ chữ, "
                                     "không có tên riêng.")
    if CHUA_KHOP:
        print("LƯU Ý: file nguồn đã đổi câu, đọc lại THAY_CAU: " + "; ".join(sorted(CHUA_KHOP)))
    if gia_dinh:
        print(f"LƯU Ý: biên bản của bộ phận còn là GIẢ ĐỊNH (slide {', '.join(str(so_slide(h)) for h in sorted(CO_BB, key=so_slide))}).")
    sys.exit(bool(loi) or ("--chot" in sys.argv and gia_dinh))


if __name__ == "__main__":
    main()
