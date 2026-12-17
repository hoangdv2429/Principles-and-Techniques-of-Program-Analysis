"""Bước 3 của phép đo UTQ-01 ngoài mẫu: chạy luật trên 50 ca đã có nhãn (Thuỳ Anh, 17/12/2026).

Chạy sau commit nhãn (bước 2). Dùng đúng cách tách từ của `utq01/do_utq01.py`
(lấy nguyên `STOP`, `words`, `then_steps` từ tệp đó, không chép lại), trên kịch bản
trong intake của từng feature BG-09.

Chạy từ gốc repo:  python3 work/WS3-thuyanh/utq01/ngoai_mau/chay_luat.py
Ghi: work/WS3-thuyanh/utq01/ngoai_mau/ket_qua.md
"""
import ast, csv, glob, json, re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[4]
EXPORT = ROOT / "work/WS6-viet/xac_nhan/bg09/specs/export"

# Lấy STOP, words, then_steps từ do_utq01.py mà không chạy phần đo trên 415 ca.
src = (HERE.parent / "do_utq01.py").read_text(encoding="utf-8")
ns = {"re": re}
for node in ast.parse(src).body:
    if (isinstance(node, ast.FunctionDef) and node.name in ("words", "then_steps")) or \
       (isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "STOP" for t in node.targets)):
        exec(compile(ast.Module([node], []), "do_utq01.py", "exec"), ns)
words, then_steps = ns["words"], ns["then_steps"]

mau = list(csv.DictReader(open(HERE / "mau_50.csv", encoding="utf-8")))
nhan = {r["stt"]: r for r in csv.DictReader(open(HERE / "nhan_50.csv", encoding="utf-8"))}
assert len(nhan) == 50 and all(r["duyet_boi"] for r in nhan.values()), "nhãn chưa duyệt đủ"

flag = {}
for r in mau:
    d = EXPORT / f"{r['du_an']}--{r['feature']}" / r["luot_xuat"]
    targets = then_steps(open(glob.glob(str(d / "intake/*.md"))[0], encoding="utf-8").read())
    it = next(i for i in json.load(open(glob.glob(str(d / "json/test_ut/DOC-TEST_UT-*.json"))[0], encoding="utf-8"))["content"]["items"]
              if i["test_id"] == r["test_id"])
    w = words(it.get("expected", "") + " " + " ".join(it.get("steps", [])))
    flag[r["stt"]] = not any(w & t for t in targets)


def bang(nhan_cua):
    t = Counter((flag[s], nhan_cua[s] == "khong_kiem_duoc") for s in flag)
    return t


def dong(ten, nhan_cua):
    t = bang(nhan_cua)
    y = t[(True, True)] + t[(False, True)]
    bao = t[(True, True)] + t[(True, False)]
    chinh_xac = f"{t[(True, True)]}/{bao}" if bao else "không xác định (luật không báo ca nào)"
    return [f"**{ten}**", "",
            "| | `khong_kiem_duoc` | nhãn khác |", "|---|---|---|",
            f"| Luật báo | {t[(True, True)]} | {t[(True, False)]} |",
            f"| Luật không báo | {t[(False, True)]} | {t[(False, False)]} |", "",
            f"- Bắt được: {t[(True, True)]}/{y} ca `khong_kiem_duoc`" + (" (y < 5: chỉ báo số đếm, theo kế hoạch)" if y < 5 else "") + ".",
            f"- Số ca bị báo: {bao}; báo nhầm: {t[(True, False)]}; độ chính xác: {chinh_xac}.", ""]


chinh = {s: r["nhan"] for s, r in nhan.items()}
phu = dict(chinh, **{"42": "khong_kiem_duoc"})
bi_bao = [s for s in flag if flag[s]]
L = ["# UTQ-01 trên 50 ca ngoài mẫu: kết quả (bước 3)", "",
     "Sinh bởi `chay_luat.py`, sau commit nhãn (bước 2). Luật: bản viết lại `utq01/do_utq01.py`. Mô tả, không kiểm định.", "",
     "Phân bố nhãn: " + ", ".join(f"`{k}` {v}" for k, v in Counter(chinh.values()).most_common()) + ".", ""]
L += dong("Kết quả chính (nhãn đã duyệt)", chinh)
L += dong("Phân tích phụ định trước: nếu ca 42 là `khong_kiem_duoc`", phu)
L += ["Ca bị luật báo: " + (", ".join(f"ca {s} ({nhan[s]['feature']} `{nhan[s]['test_id']}`, nhãn `{chinh[s]}`)" for s in bi_bao) or "không có") + ".", ""]
(HERE / "ket_qua.md").write_text("\n".join(L), encoding="utf-8")
print("\n".join(L))
