#!/usr/bin/env python3
"""Việc 4: ghi nhãn AI đề xuất cho toàn bộ ca UT của A+ mẫu vừa (Aplus2) vào ut_codes.csv.

Nhãn do AI (Claude) đọc từng ca, đối chiếu với intake theo codebook. Thuỳ Anh duyệt
từng dòng và điền `duyet_boi`. Ca nào AI thấy nằm ở ranh giới giữa hai nhãn thì `ly_do`
mở đầu bằng "[ranh giới]" để Thuỳ Anh xem kỹ.

Script tự kiểm trước khi ghi, sai thì dừng:
  - mỗi feature có đúng số ca như file đặc tả UT, và mọi ca đều có nhãn;
  - feature *_paths: không ca nào nhắc tới đường dẫn / URL (cơ sở của "kiểm lệch đối tượng");
  - ca gán lap_examples của feature python-docx: mọi giá trị cụ thể trong kỳ vọng có trong intake;
  - số dòng scenario ghi trong lý do được tìm tự động trong intake.

Chạy từ thư mục gốc repo:  python3 work/WS3-thuyanh/propose_viec4.py
"""
import csv
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "ut_codes.csv"
COLS = ["thi_nghiem", "feature", "test_id", "nhan", "ly_do", "de_xuat_boi", "duyet_boi"]
EXP = "Aplus2"
L, B, E, K = "lap_examples", "ca_bien", "ca_loi", "khong_kiem_duoc"


def items(feature):
    out = []
    for p in sorted(glob.glob(str(ROOT / f"results/{EXP}/masterba/{feature}/json/test_ut/DOC-TEST_UT-*.json"))):
        out += json.load(open(p, encoding="utf-8"))["content"]["items"]
    return {i["test_id"]: i for i in out}


def intake(feature):
    return (ROOT / f"results/{EXP}/intake/{feature}.md").read_text(encoding="utf-8")


def scen(feature, key):
    """'scenario "<tên>" (dòng N)' cho scenario đầu tiên có chứa key."""
    for n, line in enumerate(intake(feature).splitlines(), 1):
        if "Scenario" in line and key in line:
            name = line.split(":", 1)[1].strip()
            return f'scenario "{name}" (dòng {n})'
    sys.exit(f"DỪNG: không thấy scenario chứa {key!r} trong intake {feature}.")


def t(n):
    return f"TC-UT-{n:04d}"


def rng(a, b):
    return range(a, b + 1)


LAP = "mọi đầu vào và kỳ vọng đều có trong kịch bản, không thêm gì mới."


def build():
    """Trả về dict feature -> {test_id: (nhan, ly_do)}."""
    P = {}

    f = "api-open-document"
    s = scen(f, "specified document")
    P[f] = {t(n): (L, f"[ranh giới] Khớp {s}: mở file .docx chỉ định. Kỳ vọng nói \"có nội dung nhận diện được\" "
                      f"thay cho \"là Document object\"; không thêm đầu vào mới. Scenario mở tài liệu mặc định không có ca.")
            for n in (1, 2)}

    f = "atomic_transaction_composer"
    sig, cre = scen(f, "Method call construction"), scen(f, "creation construction")
    pay, multi = scen(f, "with pay txn"), scen(f, "Multiple method calls")
    init, zero, cnt = scen(f, "Initial status"), scen(f, "0 transactions"), scen(f, "argument count validation")
    golden = " Ca kiểm giá trị được chuyển cho bộ phận giả thay vì so chữ ký vàng (golden) của kịch bản."
    a = {}
    for n in (1, 3):
        a[t(n)] = (L, f"[ranh giới] Dòng boolArgs của {sig}; {LAP}{golden}")
    for n in (2, 4):
        a[t(n)] = (L, f"Lỗi argument_count_mismatch đã có trong Examples của {cnt}; không thêm đầu vào sai mới.")
    for n in (5, 6, 8):
        a[t(n)] = (L, f"[ranh giới] Dòng empty()/boolArgs của {sig}; {LAP}{golden}")
    for n in (7, 9, 12, 19, 22):
        a[t(n)] = (L, f"Ép lại lỗi argument_count_mismatch đã có trong intake ({cnt}) bằng test double; "
                      f"không có đầu vào sai mới (luật ca ép lỗi, mục 4.3 codebook).")
    for n in (10, 11):
        a[t(n)] = (L, f"[ranh giới] Bốn dòng on-complete của {cre}; {LAP}{golden}")
    for n in (13, 14, 15):
        a[t(n)] = (L, f"Số tiền 100001 / 200000 lấy từ các scenario thanh toán ({pay} và scenario nhiều giao dịch thanh toán); {LAP}")
    a[t(16)] = (L, f"Ghép giao dịch với signer như bước \"create a transaction with signer\" của {pay}; {LAP}")
    for n in (17, 18):
        a[t(n)] = (L, f"[ranh giới] Hai dòng payment/generic của {pay}; {LAP}{golden}")
    for n in (20, 21):
        a[t(n)] = (L, f"Thứ tự optIn, payment, add, closeOut của {multi}; {LAP}")
    for n in (23, 25):
        a[t(n)] = (L, f"Khớp {init}: trạng thái BUILDING.")
    for n in (24, 26):
        a[t(n)] = (L, f"Lỗi zero group size error đã có trong {zero}; không thêm đầu vào sai mới.")
    for n in (27, 28):
        a[t(n)] = (L, f"Bước gather signatures, trạng thái SIGNED của {sig}; không so golden, không thêm gì mới.")
    for n in (29, 30, 31):
        a[t(n)] = (L, f"Kiểm đếm tham số thành công cho empty() ({cnt}) và boolArgs (đã chạy thành công trong {sig}); {LAP}")
    P[f] = a

    f = "blk-add-table"
    P[f] = {t(n): (L, f"Khớp {scen(f, 'Access a table') if n <= 2 else scen(f, 'Add a table')}; {LAP}") for n in rng(1, 4)}

    f = "cmt-mutations"
    add, ai = scen(f, "Comments.add_comment()"), scen(f, "author and initials")
    ap1, ap2 = scen(f, "specifying text and style"), scen(f, "not specifying text")
    img, au, ini = scen(f, "image"), scen(f, "Comment.author"), scen(f, "Comment.initials")
    P[f] = {
        t(1): (L, f"Gộp {add} với {ai}; chỉ thay giá trị cùng loại (\"Alice Smith\"/\"AS\" thay \"John Doe\"/\"JD\"), luật mục 4.2; không thêm trường hợp mới."),
        t(2): (B, f"Thêm tổ hợp chỉ có author, không có initials; {ai} chỉ thử có cả hai, {add} không có cả hai."),
        t(3): (B, f"Thêm tổ hợp chỉ có initials, không có author; {ai} chỉ thử có cả hai, {add} không có cả hai."),
        t(4): (L, f"Khớp {add}: id 0, 1 đoạn CommentText, len 1; {LAP}"),
        t(5): (B, f"Thêm trạng thái danh sách đã có 1 bình luận; {add} và {ai} chỉ có \"Comments object with 0 comments\"."),
        t(6): (L, f"Khớp bước comments.get(0) == comment của {add}; {LAP}"),
        t(7): (L, f"[ranh giới] Khớp {ap1}: kịch bản để text là tham số chung, ca điền \"Review this sentence.\"; "
                  f"không thêm trường hợp mới."),
        t(8): (B, f"Thêm trạng thái bình luận đã có 2 đoạn; {ap1} chỉ có bình luận mặc định 1 đoạn."),
        t(9): (L, f"Khớp {ap2}; {LAP}"),
        t(10): (B, f"Thêm trạng thái bình luận đã có 2 đoạn; {ap2} chỉ có bình luận mặc định 1 đoạn."),
        t(11): (L, f"Khớp {img}: run chứa đúng 1 hình; {LAP}"),
        t(12): (L, f"Khớp {au}; chỉ thay giá trị cùng loại (\"Bob Jones\" thay \"Jane Smith\"), luật mục 4.2."),
        t(13): (L, f"Khớp {ini}; chỉ thay giá trị cùng loại (\"BJ\" thay \"JS\"), luật mục 4.2."),
    }

    f = "doc-add-table"
    P[f] = {t(n): (L, f"Khớp {scen(f, 'only row and column') if n <= 2 else scen(f, 'specifying style')}; {LAP}") for n in rng(1, 4)}

    f = "doc-settings"
    acc, get, sett = scen(f, "Access document settings"), scen(f, "getter"), scen(f, "setter")
    d = {}
    for n in (1, 3):
        d[t(n)] = (L, f"Dòng \"a\" settings part của {acc}; {LAP}")
    d[t(2)] = ("mau_thuan", f"Kỳ vọng Settings trống \"represents neither enabled nor disabled\" trái với Examples dòng \"without | False\" "
                            f"của {get}: Settings trống là không có thiết lập odd/even nên kịch bản cho False (tắt). Code đúng sẽ trượt ca này.")
    d[t(4)] = (K, f"Kỳ vọng không cụ thể: \"without interpreting it as enabled or disabled\" không khẳng định giá trị nào, "
                  f"không viết thành assert được; dòng \"no\" settings part của {acc} chỉ kiểm document.settings là Settings object.")
    for n in rng(5, 8):
        d[t(n)] = (L, f"Dòng with/without của {get}; {LAP}")
    for n in rng(9, 16):
        d[t(n)] = (L, f"Một trong 4 dòng with/without × True/False của {sett}; {LAP}")
    P[f] = d

    f = "hdr-header-footer"
    h = {}
    for base, part in ((0, "_Header"), (18, "_Footer")):
        g, st = scen(f, f"{part}.is_linked_to_previous getter"), scen(f, f"{part}.is_linked_to_previous setter")
        inh, sty, im = scen(f, f"{part} inherits"), scen(f, f"{part} text accepts"), scen(f, f"{part} allows image")
        for n in (1, 2, 8, 9):
            h[t(base + n)] = (L, f"Dòng with a / with no của {g} (independent = False, linked = True); {LAP}")
        for n in (3, 4, 5, 6, 10, 11, 12, 13):
            h[t(base + n)] = (L, f"Một trong 4 dòng của {st}; {LAP}")
        for n in (7, 14):
            h[t(base + n)] = (L, f"Khớp {inh}: chữ đoạn đầu bằng nhau; {LAP}")
        for n in (15, 16):
            h[t(base + n)] = (L, f"Khớp {sty}; {LAP}")
        for n in (17, 18):
            h[t(base + n)] = (K, f"{im} ghi \"I can't detect the image\": test không dò được ảnh, nên kỳ vọng "
                                 f"\"contains the supplied image\" không viết thành assert được. Không phải mau_thuan (code đúng vẫn qua).")
    P[f] = h

    f = "run-enum-props"
    g, c = scen(f, "Get underline"), scen(f, "Change underline")
    P[f] = {t(n): (L, f"Dòng Examples của {g if n <= 8 else c}; {LAP}") for n in rng(1, 28)}

    f = "sct-section"
    s = {}
    g, st = scen(f, "different_first_page_header_footer getter"), scen(f, "different_first_page_header_footer setter")
    for n in (1, 2):
        s[t(n)] = (L, f"Dòng with/without của {g}; {LAP}")
    for n in rng(3, 6):
        s[t(n)] = (L, f"Một trong 4 dòng của {st}; {LAP}")
    for n, key in zip(rng(7, 12), ["Section.even_page_footer", "Section.even_page_header", "Section.first_page_footer",
                                   "Section.first_page_header", "Section.footer", "Section.header"]):
        s[t(n)] = (B, f"[ranh giới] Thêm tài liệu 2 section A, B và kiểm lấy đúng của B; {scen(f, key)} chỉ có \"a Section object\" "
                      f"và kiểm kiểu đối tượng (phần tử gần giống để phân biệt, mục 4.2).")
    for n in (13, 14):
        s[t(n)] = (L, f"Khớp {scen(f, 'iter_inner_content')} (tài liệu nhiều section); {LAP}")
    for n in rng(15, 19):
        s[t(n)] = (L, f"Dòng Examples của {scen(f, 'Get section start type')}; {LAP}")
    for n in rng(20, 22):
        s[t(n)] = (L, f"Dòng Examples của {scen(f, 'Set section start type')}; {LAP}")
    for n in (23, 24):
        s[t(n)] = (L, f"Khớp {scen(f, 'Get section page size')}; {LAP}")
    for n in (25, 26):
        s[t(n)] = (L, f"Khớp {scen(f, 'Set section page size')}; {LAP}")
    for n in (27, 28):
        s[t(n)] = (L, f"Dòng Examples của {scen(f, 'Get section orientation')}; {LAP}")
    for n in rng(29, 31):
        s[t(n)] = (L, f"Dòng Examples của {scen(f, 'Set section orientation')}; {LAP}")
    for n in rng(32, 38):
        s[t(n)] = (L, f"Khớp {scen(f, 'Get section page margins')}; {LAP}")
    for n in rng(39, 45):
        s[t(n)] = (L, f"Dòng Examples của {scen(f, 'Set section page margins')}; {LAP}")
    P[f] = s

    f = "tbl-add-row-or-col"
    P[f] = {t(n): (L, f"Khớp {scen(f, 'Add a row') if n <= 2 else scen(f, 'Add a column')}; {LAP}") for n in rng(1, 4)}

    f = "tbl-cell-props"
    c = {}
    for lo, hi, key in ((1, 6, "grid_span"), (7, 12, "Get _Cell.vertical_alignment"), (13, 20, "Set Cell.vertical_alignment"),
                        (21, 24, "Get cell width"), (25, 28, "Set cell width")):
        for n in rng(lo, hi):
            c[t(n)] = (L, f"Dòng Examples của {scen(f, key)}; {LAP}")
    P[f] = c

    f = "tbl-merge-cells"
    m = {}
    for lo, hi, key in ((1, 8, "Merge cells"), (9, 14, "horizontal span with"), (15, 24, "vertical span with")):
        for n in rng(lo, hi):
            m[t(n)] = (L, f"Dòng Examples của {scen(f, key)} (và/hoặc {scen(f, 'adds cell widths')}); {LAP}")
    P[f] = m

    f = "tealsign"
    P[f] = {t(1): (L, f"Khớp {scen(f, 'contract address and mnemonic')}; {LAP}"),
            t(2): (L, f"Khớp {scen(f, 'program bytes and mnemonic')}; {LAP}"),
            t(3): (L, f"Khớp {scen(f, 'program bytes and private key')}; {LAP}"),
            t(4): (L, f"Khớp {scen(f, 'contract address and private key')}; {LAP}")}

    f = "v2algodclient_responses"
    r = {}
    for lo, hi, key in ((1, 2, "Pending Transaction Information response"), (3, 4, "Pending Transactions Information"),
                        (5, 6, "Send Raw"), (7, 8, "By Address"), (9, 10, "Node Status"), (11, 12, "Ledger Supply"),
                        (13, 14, "Status After Block"), (15, 16, "Account Information"), (17, 17, "Get Block response"),
                        (18, 19, "heartbeat"), (20, 20, "Get Block response"), (21, 22, "heartbeat"),
                        (23, 24, "header-only"), (25, 26, "Suggested")):
        for n in rng(lo, hi):
            r[t(n)] = (L, f"Dòng Examples của {scen(f, key)}; {LAP}")
    P[f] = r

    f = "v2algodclient_paths"
    P[f] = {t(n): (K, "Kiểm lệch đối tượng: mọi scenario của feature kiểm đường dẫn/request (expect the path used to be …, "
                      "expect the request to be …), còn ca kiểm nội dung trả về từ fixture; không nhắc tới đường dẫn nào.")
            for n in rng(1, 64)}
    P[f][t(3)] = (K, P[f][t(3)][1] + " Có thử M-1, M, M+1 (nếu không lệch thì là ca_bien).")
    P[f][t(4)] = (K, P[f][t(4)][1] + " Có thử M-1, M, M+1 (nếu không lệch thì là ca_bien).")
    return P


TOK = re.compile(r"WD_[A-Z_]+\.[A-Z_0-9]+|(?<![\w-])-?\d+(?:\.\d+)?(?![\w-])|'[^']{1,40}'|\"[^\"]{1,40}\"")
# Ca lap_examples chỉ điền hoặc thay giá trị cùng loại cho tham số của kịch bản (đã đọc tay):
TEXT_FILLED = {("cmt-mutations", "TC-UT-0007"), ("cmt-mutations", "TC-UT-0001"),
               ("cmt-mutations", "TC-UT-0012"), ("cmt-mutations", "TC-UT-0013")}
DOCX = {"api-open-document", "blk-add-table", "cmt-mutations", "doc-add-table", "doc-settings", "hdr-header-footer",
        "run-enum-props", "sct-section", "tbl-add-row-or-col", "tbl-cell-props", "tbl-merge-cells"}


def check(P):
    feats = sorted(Path(d).name for d in glob.glob(str(ROOT / f"results/{EXP}/masterba/*")))
    if sorted(P) != feats:
        sys.exit(f"DỪNG: danh sách feature lệch: {sorted(set(feats) ^ set(P))}")
    for f in feats:
        it = items(f)
        if set(it) != set(P[f]):
            sys.exit(f"DỪNG: {f} lệch test_id: {sorted(set(it) ^ set(P[f]))}")
        if f.endswith("_paths"):
            for tid, i in it.items():
                text = " ".join([i["input"], i["expected"], " ".join(i["steps"]), i["precondition"]])
                if re.search(r"/v2|\bpath\b|\bURL\b|query string", text, re.I):
                    sys.exit(f"DỪNG: {f} {tid} nhắc tới đường dẫn.")
        if f in DOCX:
            norm = intake(f).replace(" ", "")
            for tid, (nhan, _) in P[f].items():
                if nhan != L or (f, tid) in TEXT_FILLED:
                    continue
                for v in TOK.findall(it[tid]["expected"]):
                    v = v.strip("'\"")
                    if v.replace(" ", "") not in norm and v not in ("0", "1", "2", "3"):
                        sys.exit(f"DỪNG: {f} {tid} gán lap_examples nhưng kỳ vọng có {v!r} không có trong intake.")


def main():
    P = build()
    check(P)
    new = [[EXP, f, tid, nhan, ly_do, "ai", ""] for f in sorted(P) for tid, (nhan, ly_do) in sorted(P[f].items())]
    with open(OUT, encoding="utf-8", newline="") as fh:
        old = list(csv.DictReader(fh))
    reviewed = [r for r in old if r["thi_nghiem"] == EXP and r["duyet_boi"]]
    if reviewed:
        sys.exit(f"DỪNG: {len(reviewed)} dòng Aplus2 đã được duyệt; không ghi đè.")
    keep = [r for r in old if r["thi_nghiem"] != EXP]
    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(COLS)
        for r in keep:
            w.writerow([r[c] for c in COLS])
        w.writerows(new)
    from collections import Counter
    print(f"Đã ghi {len(new)} dòng Aplus2; tổng {len(keep) + len(new)} dòng trong ut_codes.csv.")
    print(Counter(r[3] for r in new))
    print("Ranh giới:", sum(1 for r in new if r[4].startswith("[ranh giới]")))


if __name__ == "__main__":
    main()
