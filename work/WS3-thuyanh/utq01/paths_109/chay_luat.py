"""Bước 3 của phép đo lại UTQ-01 trên 109 ca *_paths: chạy luật trên nhãn đã duyệt (Thuỳ Anh, 20/12/2026).

Chạy sau commit nhãn (bước 2). Dùng đúng cách tách từ của `utq01/do_utq01.py`
(lấy nguyên `STOP`, `words`, `then_steps` từ tệp đó, không chép lại), trên kịch bản
trong intake của từng feature. Đặt cạnh số cũ của hai feature này trên 415 ca.

Chạy từ gốc repo:  python3 work/WS3-thuyanh/utq01/paths_109/chay_luat.py
Ghi: work/WS3-thuyanh/utq01/paths_109/ket_qua.md
"""
import ast, csv, glob, json, re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[4]
EXPORT = ROOT / "work/WS6-viet/xac_nhan/bg09/specs/export"

src = (HERE.parent / "do_utq01.py").read_text(encoding="utf-8")
ns = {"re": re}
for node in ast.parse(src).body:
    if (isinstance(node, ast.FunctionDef) and node.name in ("words", "then_steps")) or \
       (isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "STOP" for t in node.targets)):
        exec(compile(ast.Module([node], []), "do_utq01.py", "exec"), ns)
words, then_steps = ns["words"], ns["then_steps"]

ca = list(csv.DictReader(open(HERE / "ca_109.csv", encoding="utf-8")))
nhan = {r["stt"]: r for r in csv.DictReader(open(HERE / "nhan_109.csv", encoding="utf-8"))}
assert len(ca) == len(nhan) == 109 and all(r["duyet_boi"] for r in nhan.values()), "nhãn chưa duyệt đủ"

flag, feat, trung = {}, {}, {}
for r in ca:
    d = EXPORT / f"{r['du_an']}--{r['feature']}" / r["luot_xuat"]
    targets = then_steps(open(glob.glob(str(d / "intake/*.md"))[0], encoding="utf-8").read())
    it = next(i for i in json.load(open(glob.glob(str(d / "json/test_ut/DOC-TEST_UT-*.json"))[0], encoding="utf-8"))["content"]["items"]
              if i["test_id"] == r["test_id"])
    w = words(it.get("expected", "") + " " + " ".join(it.get("steps", [])))
    flag[r["stt"]] = not any(w & t for t in targets)
    feat[r["stt"]] = r["feature"]
    trung[r["stt"]] = sorted({x for t in targets for x in (w & t)})

# Số cũ của hai feature này trên 415 ca (ut_codes.csv và utq01_flags.csv)
cu = list(csv.DictReader(open(HERE.parents[1] / "ut_codes.csv", encoding="utf-8")))


def dong(ten, ids):
    t = Counter((flag[s], nhan[s]["nhan"] == "khong_kiem_duoc") for s in ids)
    y = t[(True, True)] + t[(False, True)]
    bao = t[(True, True)] + t[(True, False)]
    cx = f"{t[(True, True)]}/{bao}" if bao else "không xác định (luật không báo ca nào)"
    return [f"**{ten}** ({len(ids)} ca)", "",
            "| | `khong_kiem_duoc` | nhãn khác |", "|---|---|---|",
            f"| Luật báo | {t[(True, True)]} | {t[(True, False)]} |",
            f"| Luật không báo | {t[(False, True)]} | {t[(False, False)]} |", "",
            f"- Bắt được: {t[(True, True)]}/{y} ca `khong_kiem_duoc`" + (" (y < 5: chỉ báo số đếm, theo kế hoạch)" if y < 5 else "") + ".",
            f"- Số ca bị báo: {bao}; báo nhầm: {t[(True, False)]}; độ chính xác: {cx}.", ""]


L = ["# UTQ-01 trên 109 ca sinh lại của hai feature `*_paths`: kết quả (bước 3)", "",
     "Sinh bởi `chay_luat.py`, sau commit nhãn (bước 2). Luật: bản viết lại `utq01/do_utq01.py`, giữ nguyên. Mô tả, không kiểm định.", "",
     "Phân bố nhãn: " + ", ".join(f"`{k}` {v}" for k, v in Counter(r["nhan"] for r in nhan.values()).most_common()) + ".", ""]
L += dong("Gộp hai feature", list(flag))
for f in ("v2algodclient_paths", "v2indexerclient_paths"):
    L += dong(f, [s for s in flag if feat[s] == f])
khong_bao = [s for s in flag if not flag[s]]
L += ["Ca luật không báo: " + (", ".join(f"ca {s} ({feat[s]} `{nhan[s]['test_id']}`, nhãn `{nhan[s]['nhan']}`, trùng từ với bước `Then`: {', '.join(f'`{x}`' for x in trung[s])})" for s in khong_bao) or "không có") + ".", ""]
L += ["**Đặt cạnh số cũ (415 ca, chỉ để mô tả):** " + "; ".join(
    f"{f}: {sum(1 for r in cu if r['feature'] == f and r['nhan'] == 'khong_kiem_duoc')}/{sum(1 for r in cu if r['feature'] == f)} ca `khong_kiem_duoc`"
    for f in ("v2algodclient_paths", "v2indexerclient_paths")) + ", luật bắt cả (theo `utq01_doi_chieu.md`).", "",
      "**Giới hạn:** vẫn là hai feature đã dùng khi chọn luật, ca mới giống ca cũ về câu chữ; một người gán nhãn; bản viết lại của luật, không phải mã của công cụ. Kết quả không nói gì về feature khác.", ""]
(HERE / "ket_qua.md").write_text("\n".join(L), encoding="utf-8")
print("\n".join(L))
