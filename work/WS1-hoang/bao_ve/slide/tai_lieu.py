"""Danh mục tài liệu cho slide phụ lục: tai_lieu.json.

Số thứ tự và tài liệu lấy đúng theo danh mục trong báo cáo (work/WS5-luu/bao_cao/latex/main.pdf), thông tin từng
tài liệu lấy từ work/WS2-hien/refs.bib, trình bày theo mục III.1.3 của hướng dẫn (trên 3 tác giả: "và cộng sự").

  python tai_lieu.py            # cần gói pymupdf
  python tai_lieu.py --check
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def doc_bib():
    out = {}
    for khoi in re.split(r"(?m)^@", (ROOT / "work/WS2-hien/refs.bib").read_text(encoding="utf-8"))[1:]:
        m = re.match(r"(\w+)\{([^,]+),", khoi)
        d = {}
        for f in re.finditer(r"(?ms)^\s*(\w+)\s*=\s*\{(.*?)\},?\s*(?=^\s*\w+\s*=|^\})", khoi):
            d[f.group(1).lower()] = re.sub(r"\s+", " ", re.sub(r"[{}]", "", f.group(2))).replace("\\&", "&").replace('\\"a', "ä").replace('\\"o', "ö").replace('\\"u', "ü").replace("--", "–").strip()
        out[m.group(2)] = d
    return out


def gon(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def tac_gia(a):
    ds = []
    for x in a.split(" and "):
        ho, _, ten = x.partition(", ")
        ds.append(" ".join(f"{t[0]}." for t in re.split(r"[ ]+", ten) if t) + (" " if ten else "") + ho)
    return f"{ds[0]} và cộng sự" if len(ds) > 3 else ", ".join(ds)


def dong(d):
    nguon = d.get("journal") or d.get("booktitle")
    if nguon:
        nguon = re.sub(r"^Proceedings of the", "Proc.", nguon)
        nguon += (f", vol. {d['volume']}" if d.get("volume") else "") + (f", {d['pages']}" if d.get("pages") and
                  not d["pages"][0].isdigit() else f", pp. {d['pages']}" if "–" in d.get("pages", "") else
                  f", {d['pages']}" if d.get("pages") else "")
    elif d.get("publisher"):
        nguon = d["publisher"]
    else:
        nguon = "arXiv:" + d["eprint"]
    return f"{tac_gia(d['author'])}, “{d['title']},” {nguon}, {d['year']}."


def lay():
    import pymupdf
    pdf = pymupdf.open(ROOT / "work/WS5-luu/bao_cao/latex/main.pdf")
    t = "\n".join(p.get_text() for p in pdf)
    t = t[t.rindex("TÀI LIỆU THAM KHẢO"):]
    muc = re.findall(r"(?ms)^\[(\d+)\] (.*?)(?=^\[\d+\] |\Z)", t)
    if [int(n) for n, _ in muc] != list(range(1, len(muc) + 1)):
        raise SystemExit("danh mục trong PDF không liên tục")
    bib, out = doc_bib(), []
    for n, x in muc:
        khop = [d for d in bib.values() if gon(d["title"]) in gon(x)]
        khop = [d for d in khop if len(gon(d["title"])) == max(len(gon(k["title"])) for k in khop)]
        if len(khop) != 1:
            raise SystemExit(f"[{n}] khớp {len(khop)} mục trong refs.bib: {x[:80]!r}")
        out.append([f"[{n}]", dong(khop[0])])
    return json.dumps(out, ensure_ascii=False, indent=1) + "\n"


if __name__ == "__main__":
    s, f = lay(), HERE / "tai_lieu.json"
    if "--check" in sys.argv:
        ok = f.read_text(encoding="utf-8") == s
        print("tai_lieu.json khớp danh mục báo cáo" if ok else "LỆCH: chạy lại tai_lieu.py")
        sys.exit(not ok)
    if "\\\\" in s.replace('\\\\"', ""):
        raise SystemExit("còn mã LaTeX chưa đổi trong refs.bib")
    f.write_text(s, encoding="utf-8")
    print(f"đã ghi {len(json.loads(s))} tài liệu")
