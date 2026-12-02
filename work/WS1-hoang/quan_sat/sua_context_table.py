"""Thử sửa tự động context.table (quan sát sau kết quả, ghi trước khi chấm: README mục "Thử sửa tự động").

  python3 -B work/WS1-hoang/quan_sat/sua_context_table.py chon    chọn lượt, sửa, ghi ~/r2t-work/CT/pred/b<k>.jsonl
  python3 -B work/WS1-hoang/quan_sat/sua_context_table.py tinh    so trước/sau, ghi sua_context_table.md

Lượt được sửa: mọi lượt python-docx (mọi thí nghiệm) có code test gán `context.table = ...`, kể cả lượt đã đạt.
Phép sửa: thay mọi `context.table` (đúng từ) bằng `context.r2t_table` trong mọi file của lượt. Không sửa gì khác.
Chấm lại như cũ: req2test evaluate --metrics all. Lượt được gom thành lô sao cho mỗi lô không trùng instance.
"""
import glob, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
H = Path.home()
CT = H / "r2t-work/CT"
ASSIGN = re.compile(r"\bcontext\.table\s*=(?!=)")
SUB = re.compile(r"\bcontext\.table\b")
Y1 = ROOT / "work/WS1-hoang/y1-mo-rong/runs"
YK = ROOT / "work/WS1-hoang/y-kien-1-2/runs"


def sources():
    """(nhóm, tên nguồn, thư mục th đã chấm). Prediction lấy từ predictions.norm.jsonl của chính lượt chấm
    (đã kiểm: trùng nội dung với prediction gốc ở E1-A-python-docx-c01, 21/21; E1r2 python-docx không còn file gốc)."""
    for e in ("E1", "E1r2"):
        for d in sorted(glob.glob(str(ROOT / f"results/{e}/runs/{e}-*-python-docx-c*"))):
            yield "E1", Path(d).name, Path(d) / "python-docx/th"
    for e, rid in (("Aplus", "Aplus-pilot"), ("Aplus2", "Aplus2"), ("Aplus2r2", "Aplus2r2")):
        yield "A+", rid, ROOT / f"results/{e}/runs/{rid}-python-docx/python-docx/th"
    for d in sorted(glob.glob(str(YK / "*-python-docx"))):
        yield "y-kien-1-2", Path(d).name, Path(d) / "python-docx/th"
    for d in sorted(glob.glob(str(Y1 / "Y1MR-*-python-docx"))):
        yield "y1-mo-rong", Path(d).name, Path(d) / "python-docx/th"


def chon():
    items = []
    for g, name, th in sources():
        for l in open(th / "predictions.norm.jsonl"):
            n = json.loads(l)
            fs = n.get("produced_files") or []
            if any(ASSIGN.search(f.get("code") or "") for f in fs):
                r2 = dict(instance_id=n["instance_id"], model_name_or_path=n["model_name_or_path"], view="th",
                          files=[dict(path=f["file_path"], content=SUB.sub("context.r2t_table", f.get("code") or "")) for f in fs])
                items.append((g, name, str(th), r2))
    batches = []
    for it in items:
        for b in batches:
            if it[3]["instance_id"] not in {x[3]["instance_id"] for x in b}:
                b.append(it); break
        else:
            batches.append([it])
    (CT / "pred").mkdir(parents=True, exist_ok=True)
    meta = []
    for k, b in enumerate(batches):
        with open(CT / f"pred/b{k:02d}.jsonl", "w") as f:
            for g, name, th, r in b:
                f.write(json.dumps(r) + "\n"); meta.append(dict(lo=f"b{k:02d}", nhom=g, nguon=name, th=th, iid=r["instance_id"]))
        (CT / f"pred/b{k:02d}.ids").write_text("\n".join(r["instance_id"] for *_, r in b) + "\n")
    json.dump(meta, open(CT / "meta.json", "w"), indent=0)
    print(len(items), "lượt,", len(batches), "lô:", [len(b) for b in batches], Counter(i[0] for i in items))


if __name__ == "__main__":
    {"chon": chon}[sys.argv[1]]()
