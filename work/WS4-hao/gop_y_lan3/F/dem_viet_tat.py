"""Đếm từ viết tắt trong bản ghép của báo cáo để chọn danh mục từ viết tắt (góp ý lần 3, mục "Hình thức").

Chạy từ gốc repo (chỉ cần Python 3, thư viện chuẩn):
    python3 -I -B work/WS4-hao/gop_y_lan3/F/dem_viet_tat.py

Đầu vào: work/WS5-luu/bao_cao/latex/gen/ch*.md (tám chương), gen/pl*.md (hai phụ lục),
phan_dau/tom_tat.tex (Tóm tắt) và phan_dau/viet_tat.tex (danh mục đang có).
Không đếm trong đoạn mã `...`, khối mã, chú thích HTML, \\cite{...} và đường dẫn tệp.

In ra:
  (1) từng mục của danh mục: số lần trong chương, phụ lục, Tóm tắt; có ở tiêu đề hay bảng không; đạt quy tắc không.
  (2) các từ viết hoa khác đạt quy tắc mà không có trong danh mục, kèm lý do không đưa vào.
Quy tắc chọn: xuất hiện từ 2 lần trở lên (chương + phụ lục + Tóm tắt), hoặc có ở tiêu đề, bảng, đầu đề bảng.
Thoát mã 1 nếu có mục trong danh mục không đạt quy tắc, hoặc có từ đạt quy tắc mà chưa xét.
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TEX = ROOT / "work/WS5-luu/bao_cao/latex"

# Từ viết hoa đạt quy tắc nhưng không đưa vào danh mục, và lý do.
LOAI = {
    "KillComplete": "tên chỉ số của benchmark, không phải viết tắt (viết tắt của nó là KC)",
    "DevBench": "tên benchmark", "DevEval": "tên kho benchmark", "TestGen": "tên công trình (TestGen-LLM)",
    "SWT": "tên benchmark (SWT-Bench)", "ACH": "tên công trình của Meta", "CiRA": "tên công cụ",
    "McNemar": "tên người (phép kiểm McNemar)", "JUnit": "tên framework", "JaCoCo": "tên công cụ đo độ phủ",
    "IdWorker": "tên lớp trong mã nguồn", "GPT": "tên model", "ChatGPT": "tên sản phẩm",
    "IEEE": "tên tổ chức trong tên cơ sở dữ liệu IEEE Xplore", "ACM": "tên tổ chức trong tên ACM Digital Library",
    "UTQ": "mã luật UTQ-01, không phải viết tắt", "REQ": "mã yêu cầu REQ-0017 và tên tầng của pipeline",
    "WS": "mã thư mục thành viên (WS1-WS7), không phải thuật ngữ của báo cáo",
    "IDs": "dạng số nhiều của ID", "AS": "một phần của AS-IS", "IS": "một phần của AS-IS",
    "TO": "một phần của TO-BE", "BE": "một phần của TO-BE",
    "FDR": "chỉ xuất hiện một lần, không định nghĩa trong chương",
    "SHA": "chỉ dùng trong tên hàm băm SHA-256",
    "README": "tên tệp", "GitHub": "tên nền tảng", "TMDB": "tên dịch vụ, một lần trong bảng \"Độ rõ PRD và quyết định chọn repo\" (chương 6)",
}

MAU_TU = re.compile(r"(?<![\w-])([A-Z][A-Za-z]*[A-Z][A-Za-z]*|[A-Z]{2,})(\d{0,2})(?![\w])")


def lam_sach(s, latex=False):
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    s = re.sub(r"```.*?```", " ", s, flags=re.S)
    s = re.sub(r"`[^`\n]*`", " ", s)
    s = re.sub(r"\\(cite[tp]?|ref|label|includegraphics|input)(\[[^\]]*\])?\{[^}]*\}", " ", s)
    s = re.sub(r"https?://\S+", " ", s)
    s = re.sub(r"\b(?:work|results|tools|Code|Paper|Reference|Presentation|Report)/\S+", " ", s)
    if latex:
        s = re.sub(r"%.*", " ", s)
        s = re.sub(r"\\[A-Za-z]+", " ", s)
    return s


def dem(tep_list, latex=False):
    tong, cho = Counter(), {}
    for tep in tep_list:
        for dong in lam_sach(tep.read_text(encoding="utf-8"), latex).split("\n"):
            d = dong.lstrip()
            loai = ("tiêu đề" if d.startswith("#") else
                    "bảng" if d.startswith("|") or d.startswith("Table:") or re.match(r"\*Bảng\s", d) else None)
            for m in MAU_TU.finditer(dong):
                tu = m.group(1)
                tong[tu] += 1
                if loai:
                    cho.setdefault(tu, set()).add(f"{loai} {tep.stem}")
    return tong, cho


def dem_mot(tep_list, tu, latex=False):
    mau = re.compile(r"(?<![\w-])" + re.escape(tu) + r"\d{0,2}(?![\w])")
    return sum(len(mau.findall(lam_sach(t.read_text(encoding="utf-8"), latex))) for t in tep_list)


def main():
    chuong = sorted((TEX / "gen").glob("ch*.md"))
    phu_luc = sorted((TEX / "gen").glob("pl*.md"))
    tom_tat = [TEX / "phan_dau/tom_tat.tex"]
    vt = (TEX / "phan_dau/viet_tat.tex").read_text(encoding="utf-8")
    danh_muc = re.findall(r"^([^\s&%\\][^&]*?) & (.*?)\\\\$", vt, re.M)
    danh_muc = [(k.strip(), v.strip()) for k, v in danh_muc if k.strip() != r"\textbf{Từ viết tắt}"]

    c_ch, cho_ch = dem(chuong)
    c_pl, cho_pl = dem(phu_luc)
    c_tt, _ = dem(tom_tat, latex=True)
    tong = c_ch + c_pl + c_tt
    cho = {k: cho_ch.get(k, set()) | cho_pl.get(k, set()) for k in set(cho_ch) | set(cho_pl)}

    print(f"Đầu vào: {len(chuong)} chương, {len(phu_luc)} phụ lục, Tóm tắt; danh mục hiện có {len(danh_muc)} mục.")
    print("Quy tắc: >= 2 lần, hoặc có ở tiêu đề/bảng.\n")
    print("(1) Danh mục trong phan_dau/viet_tat.tex")
    print(f"{'Từ':<8} {'chương':>6} {'phụ lục':>7} {'tóm tắt':>7} {'tổng':>5}  ở tiêu đề/bảng | đạt")
    loi = 0
    xau = sorted(danh_muc, key=lambda x: x[0].lower()) != danh_muc
    for tu, _ in danh_muc:
        a, b, c = dem_mot(chuong, tu), dem_mot(phu_luc, tu), dem_mot(tom_tat, tu, latex=True)
        o = ", ".join(sorted(cho.get(tu, set()))[:3])
        dat = a + b + c >= 2 or bool(o)
        loi += not dat
        print(f"{tu:<8} {a:>6} {b:>7} {c:>7} {a + b + c:>5}  {o or '-'} | {'có' if dat else 'KHÔNG'}")
    print(f"Thứ tự A, B, C: {'đúng' if not xau else 'SAI'}")
    loi += xau

    co = {k for k, _ in danh_muc}
    print("\n(2) Từ viết hoa khác đạt quy tắc, không có trong danh mục")
    chua_xet = 0
    for tu, n in tong.most_common():
        if tu in co or not (n >= 2 or tu in cho):
            continue
        ly_do = LOAI.get(tu)
        if ly_do is None:
            chua_xet += 1
            ly_do = "CHƯA XÉT"
        print(f"{tu:<12} {n:>4}  {ly_do}")
    print(f"\nMục không đạt quy tắc: {loi}; từ đạt quy tắc mà chưa xét: {chua_xet}")
    sys.exit(1 if loi or chua_xet else 0)


if __name__ == "__main__":
    main()
