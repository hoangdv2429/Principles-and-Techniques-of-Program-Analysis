"""BG-13: ghép bản arXiv từ phần tiếng Anh của từng thành viên (Hoàng ghép).

Đọc (chỉ đọc) các tệp `work/WS<n>-<tên>/arxiv/*.md` theo bố cục BG-13 (#54, 13/12 và 15/12/2026),
nâng hoặc hạ cấp heading cho khớp bố cục, đánh số mục, rồi ghi:
  - paper.md         bản đọc: \\cite{...} đổi thành [n], cuối bài có danh mục tài liệu từ refs.bib;
  - paper_pandoc.md  (khi có --pandoc) bản cho pandoc: \\cite{a,b} đổi thành [@a; @b].
Phần chưa có thì để khung "[CHƯA CÓ ...]" ngay trong bài và liệt kê khi chạy.

Kiểm (--check, trả mã 1 nếu có lỗi):
  1. phần còn thiếu;
  2. quy tắc 9: dùng chính mẫu tìm của Lưu (work/WS5-luu/bg14/tim_ten.py), không chép tên vào đây;
  3. mọi khoá \\cite có trong work/WS2-hien/refs.bib;
  4. quy tắc 10 cho phần của Hoàng (abstract.md, figure1.md, conclusion.md, confirmation.md): mọi số có trong bảng số chương 8
     (work/WS1-hoang/bao_cao/ch8_so.md, do ch8_so.py sinh); Abstract không quá 1920 ký tự (giới hạn của arXiv);
  5. chữ tiếng Việt sót trong văn bản (trừ tên người);
  6. chỗ còn để trong ngoặc vuông chờ điền.

  python3 -I -B work/WS1-hoang/arxiv/ghep.py            # ghép, in báo cáo
  python3 -I -B work/WS1-hoang/arxiv/ghep.py --check    # ghép và kiểm
  python3 -I -B work/WS1-hoang/arxiv/ghep.py --pandoc   # ghi thêm paper_pandoc.md
"""
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE, capture_output=True,
                           text=True, check=True).stdout.strip())
BIB = ROOT / "work/WS2-hien/refs.bib"
CH8_SO = ROOT / "work/WS1-hoang/bao_cao/ch8_so.md"

TITLE = ("Toward More Reliable Agent-Generated Tests from Requirements: Failure Analysis and Verification Gates")
# Hoàng chọn 19/12 (phương án C). "Toward" làm nhẹ chữ "reliable"; Abstract định nghĩa reliable là bắt được lỗi mà
# test của nhà phát triển bắt, không chỉ chạy đạt. Tên cũ: 16/12 "... for Reliable LLM-Generated Tests";
# 17/12 "Do Agent-Generated Tests Catch Faults? Requirement-to-Test Generation with UT Specifications and Verification Gates".
# Thứ tự tác giả Hoàng chốt 16/12.
AUTHORS = ("Đỗ Việt Hoàng, Lê Hoàng Duy, Trần Tuấn Việt, Ngô Văn Tấn Lưu, Đoàn Chính Hào, Đinh Thuỳ Anh, "
           "Nguyễn Thị Thu Hiền  \nHanoi University of Science and Technology")

# Bố cục theo 11 phần của thông báo TT (17/12/2026): Title/Authors; Abstract+Keywords; Introduction+RQs+
# Contributions; Background & Related Work; Proposed Method and System Architecture; Experimental Design;
# Results and Discussion; Industrial Case Study/Evaluation; Threats; Conclusion; References. Đổi 19/12 từ bố cục
# BG-13 (#54, 13/12 và 15/12/2026). Mỗi mục: (tiêu đề hoặc None, danh sách phần).
# Phần: ("file", đường dẫn, độ lệch heading[, "bỏ heading"])
#     | ("muc", đường dẫn, độ lệch, tên mục "##"): chỉ lấy một mục "##" của tệp
#     | ("thumuc", thư mục, độ lệch, người, mô tả, mẫu tên tệp)
#  - độ lệch heading: +1 nghĩa là "##" của tệp thành "###" (tệp là một phần con của mục);
#  - "thumuc": lấy mọi *.md trừ README.md có tên khớp mẫu, theo thứ tự tên tệp; chưa có thì để khung.
BO_CUC = [
    (None, [("file", "work/WS1-hoang/arxiv/abstract.md", 0)]),
    ("Introduction", [
        ("thumuc", "work/WS4-hao/arxiv", 1, "Hào (Lưu)",
         "context: the department, AS-IS/TO-BE (anonymised), the problem (~400 words of the ~700)",
         r"context|boi_canh|intro|as_?is|to_?be"),
        ("file", "work/WS1-hoang/arxiv/figure1.md", 0),
        ("file", "work/WS7-duy/arxiv/introduction_rq_contributions.md", 1),
    ]),
    (None, [("file", "work/WS2-hien/arxiv/background_related_work.md", 0)]),
    ("Proposed Method and System Architecture", [
        ("thumuc", "work/WS6-viet/arxiv", 1, "Việt",
         "the proposed four-gate verification method and the architecture of the gate runner V1.0 "
         "(CLI core, Behave adapter, inputs and outputs; figure from Code/architecture.svg), "
         "~300-400 words, file work/WS6-viet/arxiv/architecture.md", r"architecture"),
    ]),
    ("Experimental Design", [
        ("file", "work/WS7-duy/arxiv/study_design.md", 0, "bỏ heading"),
        ("file", "work/WS2-hien/arxiv/philosophy_methodology.md", 1),
        ("thumuc", "work/WS3-thuyanh/arxiv", 1, "Thuỳ Anh",
         "relation to the original Req2Test-Bench study: what is inherited, what was changed, and which results "
         "are comparable with the original paper (per-project figures), ~200-300 words, "
         "file work/WS3-thuyanh/arxiv/original_study.md", r"original"),
    ]),
    ("Results and Discussion", [
        ("file", "work/WS2-hien/arxiv/rq1.md", 1),
        ("file", "work/WS6-viet/arxiv/rq2.md", 1),
        ("file", "work/WS7-duy/arxiv/rq3.md", 1),
        ("thumuc", "work/WS3-thuyanh/arxiv", 1, "Thuỳ Anh",
         "RQ4, UT specifications: coding of 415 UT cases, A+ vs A, UTQ-01 (~800 words)", r"."),
        ("file", "work/WS6-viet/arxiv/verification_gates.md", 1),
        ("muc", "work/WS7-duy/arxiv/discussion_threats.md", 1, "Discussion"),
    ]),
    # Thứ tự theo Hào (#125): DevBench trước, đánh giá của bộ phận sau, rồi biên bản ký 18/12.
    # 19/12: đổi tên mục thành "Industrial Evaluation" theo thông báo, vì đã có biên bản ký.
    ("Industrial Evaluation", [
        ("thumuc", "work/WS4-hao/arxiv", 1, "Hào",
         "case study: UT specifications from prose PRDs (DevBench)", r"devbench"),
        ("thumuc", "work/WS4-hao/arxiv", 1, "Hào",
         "department assessment of the verification gates (BG-10)", r"."),
        ("file", "work/WS1-hoang/arxiv/confirmation.md", 1),
    ]),
    (None, [("muc", "work/WS7-duy/arxiv/discussion_threats.md", 0, "Threats to Validity")]),
    (None, [("file", "work/WS1-hoang/arxiv/conclusion.md", 0)]),
    ("Data Availability", [
        ("thumuc", "work/WS5-luu/arxiv", 1, "Lưu",
         "public repository, Zenodo DOI, make_tables.sh (~300 words)", r"."),
    ]),
    # 20/12: Hoàng duyệt chuyển bảng CRediT và khai báo AI đầy đủ sang Paper/Supplementary/ để bài về 12 trang;
    # trong bài chỉ giữ một đoạn ngắn. latex.py chép bản đầy đủ của Duy.
    (None, [("file", "work/WS1-hoang/arxiv/credit_short.md", 0)]),
]
PHU_LUC = {"credit_ai.md": "work/WS7-duy/arxiv/credit_ai.md"}  # tên trong Paper/Supplementary/ -> nguồn
KHONG_DANH_SO = {"Abstract", "Data Availability", "Author Contributions and AI Usage",
                 "References"}
TEN_NGUOI = re.compile(r"Đỗ Việt Hoàng|Lê Hoàng Duy|Nguyễn Thị Thu Hiền|Đinh Thuỳ Anh|Đoàn Chính Hào|"
                       r"Ngô Văn Tấn Lưu|Trần Tuấn Việt|Hoàng|Hiền|Thuỳ Anh|Hào|Lưu|Việt|Duy")
CHU_VIET = re.compile("[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.I)


def doc(path):
    return (ROOT / path).read_text(encoding="utf-8").strip("\n")


def lech_heading(text, lech, bo_dau=False):
    """Dời cấp mọi heading Markdown đi `lech` dấu #; bo_dau=True bỏ heading đầu tiên của tệp."""
    out, da_bo = [], False
    for line in text.splitlines():
        m = re.match(r"^(#{1,6}) (.*)$", line)
        if m and bo_dau and not da_bo:
            da_bo = True
            continue
        if m:
            line = "#" * min(6, len(m.group(1)) + lech) + " " + m.group(2)
        out.append(line)
    return "\n".join(out).strip("\n")


def lay_muc(text, ten):
    """Lấy mục "## ten" (tới mục "##" kế tiếp) của một tệp."""
    m = re.search(rf"^## {re.escape(ten)}\s*$.*?(?=^## |\Z)", text, flags=re.S | re.M)
    if not m:
        raise SystemExit(f"không thấy mục '## {ten}'")
    return m.group(0).strip("\n")


def ghep():
    khoi, thieu, nguon = [f"# {TITLE}", "", AUTHORS, ""], [], []
    for tieu_de, phan in BO_CUC:
        if tieu_de:
            khoi += [f"## {tieu_de}", ""]
        for p in phan:
            if p[0] == "file":
                path, lech = p[1], p[2]
                bo = len(p) > 3
                khoi += [lech_heading(doc(path), lech, bo), ""]
                nguon.append(path)
                continue
            if p[0] == "muc":
                path, lech, ten = p[1], p[2], p[3]
                khoi += [lech_heading(lay_muc(doc(path), ten), lech), ""]
                if path not in nguon:
                    nguon.append(path)
                continue
            _, thu_muc, lech, nguoi, mo_ta, mau = p
            tep = sorted(f for f in (ROOT / thu_muc).glob("*.md")
                         if f.name.lower() != "readme.md" and re.search(mau, f.stem, re.I)
                         and str(f.relative_to(ROOT)) not in nguon) if (ROOT / thu_muc).is_dir() else []
            if tep:
                for f in tep:  # tệp đã ghép ở mục trước thì không ghép lại
                    rel = str(f.relative_to(ROOT))
                    khoi += [lech_heading(f.read_text(encoding="utf-8").strip("\n"), lech), ""]
                    nguon.append(rel)
            else:
                khoi += [f"> **[CHƯA CÓ: {nguoi}, `{thu_muc}/`]** {mo_ta}", ""]
                thieu.append(f"{nguoi}: {thu_muc}/ ({mo_ta})")
    return "\n".join(khoi).rstrip("\n") + "\n", thieu, nguon


def danh_so(text):
    """Đánh số mục cấp ## và ###, trừ các mục không đánh số."""
    out, h2, h3 = [], 0, 0
    for line in text.splitlines():
        m = re.match(r"^(##|###) (.*)$", line)
        if m and m.group(2) not in KHONG_DANH_SO and not m.group(2).startswith("[CHƯA CÓ"):
            if m.group(1) == "##":
                h2, h3 = h2 + 1, 0
                line = f"## {h2} {m.group(2)}"
            elif h2:
                h3 += 1
                line = f"### {h2}.{h3} {m.group(2)}"
        out.append(line)
    return "\n".join(out) + "\n"


# ---------- tài liệu tham khảo ----------
def doc_bib():
    text, out = BIB.read_text(encoding="utf-8"), {}
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        i, sau = m.end(), 1
        j = i
        while j < len(text) and sau:
            sau += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        body, f = text[i:j - 1], {}
        for fm in re.finditer(r"(\w+)\s*=\s*", body):
            k, s = fm.group(1).lower(), fm.end()
            if s < len(body) and body[s] == "{":
                d, e = 1, s + 1
                while e < len(body) and d:
                    d += {"{": 1, "}": -1}.get(body[e], 0)
                    e += 1
                f[k] = body[s + 1:e - 1]
            elif s < len(body) and body[s] == '"':
                e = body.index('"', s + 1)
                f[k] = body[s + 1:e]
            else:
                f[k] = re.match(r"[^,\n]*", body[s:]).group(0).strip()
        out[m.group(2)] = (m.group(1).lower(), f)
    return out


def tac_gia(s):
    ten = [re.sub(r"[{}]", "", a.strip()) for a in re.split(r"\s+and\s+", s or "") if a.strip()]
    ten = [(a.split(",")[0].strip() if "," in a else a.split()[-1]) for a in ten]
    if len(ten) > 2:
        return ten[0] + " et al."
    return " and ".join(ten) or "[no author]"


def muc_tai_lieu(n, key, bib):
    if key not in bib:
        return f"[{n}] [KHÔNG CÓ TRONG refs.bib: {key}]"
    _, f = bib[key]
    noi = f.get("journal") or f.get("booktitle") or (f"arXiv:{f['eprint']}" if f.get("eprint") else "") \
        or f.get("howpublished") or f.get("publisher") or ""
    title = re.sub(r"[{}]", "", f.get("title", ""))
    noi = re.sub(r"[{}]", "", noi)
    nam = f.get("year", "n.d.")
    return ("[%d] %s (%s). %s. %s" % (n, tac_gia(f.get("author")), nam, title, noi)).rstrip(". ") + "."


CITE = re.compile(r"\\cite[tp]?\{([^}]*)\}")


def trich_dan(text, bib, pandoc=False):
    thu_tu = []
    for m in CITE.finditer(text):
        for k in m.group(1).split(","):
            k = k.strip()
            if k and k not in thu_tu:
                thu_tu.append(k)
    so = {k: i + 1 for i, k in enumerate(thu_tu)}
    if pandoc:
        return CITE.sub(lambda m: "[" + "; ".join("@" + k.strip() for k in m.group(1).split(",")) + "]", text), thu_tu
    text = CITE.sub(lambda m: "[" + ", ".join(str(so[k.strip()]) for k in m.group(1).split(",")) + "]", text)
    text += "\n## References\n\n" + "\n\n".join(muc_tai_lieu(so[k], k, bib) for k in thu_tu) + "\n"
    return text, thu_tu


# ---------- kiểm ----------
def mau_ten():
    spec = importlib.util.spec_from_file_location("tim_ten", ROOT / "work/WS5-luu/bg14/tim_ten.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.PATTERNS


SO = re.compile(r"(?<![\w/`.@-])[+−-]?\d+(?:[.,]\d+)?%?(?:/\d+)?")


def so_cua_hoang():
    """Số trong abstract.md, conclusion.md không có trong bảng số chương 8 (đổi dấu phẩy thập phân)."""
    bang = CH8_SO.read_text(encoding="utf-8")
    bang = re.sub(r"(\d),(\d)", r"\1.\2", bang) + " 0.05 "
    thieu = []
    for ten in ("abstract.md", "figure1.md", "conclusion.md", "confirmation.md"):
        t = (HERE / ten).read_text(encoding="utf-8")
        t = re.sub(r"\[Signed note[^\]]*\]", "", re.sub(r"\]\([^)]*\)", "]", t))  # bỏ chỗ chờ điền, đường dẫn hình
        for n in sorted(set(SO.findall(t))):
            if re.fullmatch(r"\d{1,2}|20\d\d|\d{1,2}/12", n) or n in bang:
                continue
            thieu.append(f"{ten}: {n}")
    return thieu


def kiem(paper, thieu, bib, khoa):
    loi = []
    loi += [f"phần chưa có: {t}" for t in thieu]
    for ma, pat in mau_ten().items():
        for i, line in enumerate(paper.splitlines(), 1):
            if pat.search(line):
                loi.append(f"quy tắc 9 ({ma}) ở dòng {i} của paper.md")
    loi += [f"khoá trích dẫn không có trong refs.bib: {k}" for k in khoa if k not in bib]
    loi += [f"quy tắc 10, số không có trong ch8_so.md: {s}" for s in so_cua_hoang()]
    tom_tat = doc("work/WS1-hoang/arxiv/abstract.md").split("\n", 1)[1].split("**Keywords")[0].strip()
    if len(tom_tat) > 1920:
        loi.append(f"Abstract dài {len(tom_tat)} ký tự, quá 1920")
    canh_bao = []
    for i, line in enumerate(paper.splitlines(), 1):
        if CHU_VIET.search(TEN_NGUOI.sub("", line)) and not line.startswith("> **[CHƯA CÓ") \
                and "[Signed note" not in line:
            canh_bao.append(f"chữ tiếng Việt ở dòng {i}: {line[:90]}")
    cho = re.findall(r"\[Signed note[^\]]*\]", paper)
    canh_bao += [f"chỗ chờ điền: {c[:80]}" for c in cho]
    return loi, canh_bao


def main():
    paper, thieu, nguon = ghep()
    paper = danh_so(paper)
    bib = doc_bib()
    doc_ban, khoa = trich_dan(paper, bib)
    (HERE / "paper.md").write_text(doc_ban, encoding="utf-8")
    if "--pandoc" in sys.argv:
        pd, _ = trich_dan(paper, bib, pandoc=True)
        pd = pd.replace("hinh1_en.png)", "hinh1_en.pdf)").replace("![**Figure 1.** ", "![")  # LaTeX tự đánh số hình
        (HERE / "paper_pandoc.md").write_text(pd, encoding="utf-8")
    than = re.sub(r"\n## References\n.*", "", doc_ban, flags=re.S)
    tu = len(re.findall(r"\w+", re.sub(r"[|`*#>]", " ", than)))
    print(f"Ghép {len(nguon)} tệp, {len(khoa)} trích dẫn, khoảng {tu} từ (chưa kể tài liệu tham khảo).")
    for p in nguon:
        so_tu = len(re.findall(r"\w+", (ROOT / p).read_text(encoding="utf-8")))
        print(f"  - {p}: {so_tu} từ")
    if thieu:
        print("Phần chưa có:")
        print("\n".join(f"  - {t}" for t in thieu))
    if "--check" in sys.argv:
        loi, canh_bao = kiem(than, thieu, bib, khoa)
        print("Lỗi:", "không" if not loi else "")
        print("\n".join(f"  - {x}" for x in loi))
        print("Cảnh báo:", "không" if not canh_bao else "")
        print("\n".join(f"  - {x}" for x in canh_bao))
        sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()
