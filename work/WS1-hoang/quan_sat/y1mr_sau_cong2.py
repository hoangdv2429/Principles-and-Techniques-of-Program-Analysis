"""RQ2 sau cổng 2: số chính của y1-mo-rong (M1, E2p − E2o) khi thay các lượt python-docx đã sửa context.table bằng
kết quả chấm lại. Độ nhạy sau khi xem số, không thay kết quả chính (ket_qua.txt). Dùng lại hàm của tinh.py.

  python3 -B work/WS1-hoang/quan_sat/y1mr_sau_cong2.py     (chạy từ gốc repo)
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "work/WS1-hoang/y1-mo-rong"))
import tinh  # noqa: E402
from sua_context_table import inst, m1_outcomes  # noqa: E402

keys, o, p, _ = tinh.pairs(["thu", "chinh", "m2"])
d0, lo0, hi0, pv0, nc = tinh.cluster_tests(keys, o, p)
MUT = {s: {k: v["id"] for k, v in json.load(open(ROOT / f"work/WS1-hoang/y1-mo-rong/{f}")).items()}
       for s, f in (("thu", "mutants_1.json"), ("chinh", "mutants_1.json"), ("m2", "mutants_2.json"))}
doi = 0
for m in json.load(open(HERE / "runs/meta.json")):
    if m["nhom"] != "y1-mo-rong":
        continue
    st, arm = m["nguon"].split("-")[1:3]
    th = HERE / f"runs/CT-{m['lo']}/python-docx/th"
    r = inst(th)[m["iid"]]
    ok = r.get("outcome") == "pass"
    tgt = (o if arm == "E2o" else p)[(st, m["iid"])]
    new = ok and m1_outcomes(th, MUT[st]).get(m["iid"]) == {"failed"}
    doi += new != tgt["m1"]
    tgt.update(passed=ok, m1=new)
d1, lo1, hi1, pv1, _ = tinh.cluster_tests(keys, o, p)
n = len(keys)
L = ["# y1-mo-rong sau cổng 2 (độ nhạy, sau khi xem số)", "", "Sinh bởi `y1mr_sau_cong2.py`. Kết quả chính vẫn là `../y1-mo-rong/ket_qua.txt`.", "",
     f"- Số lượt đổi M1 sau khi thay bản sửa context.table: {doi}", "",
     "| | M1 E2o | M1 E2p | Hiệu (điểm %) | KTC 95% | p |", "|---|---|---|---|---|---|"]
keys0, o0, p0, _ = tinh.pairs(["thu", "chinh", "m2"])
L.append(f"| Chính (ket_qua.txt) | {sum(o0[k]['m1'] for k in keys0)}/{n} | {sum(p0[k]['m1'] for k in keys0)}/{n} | {d0:+.1f} | [{lo0:+.1f}; {hi0:+.1f}] | {pv0:.4f} |")
L.append(f"| Sau cổng 2 | {sum(o[k]['m1'] for k in keys)}/{n} | {sum(p[k]['m1'] for k in keys)}/{n} | {d1:+.1f} | [{lo1:+.1f}; {hi1:+.1f}] | {pv1:.4f} |")
L.append(f"| Đạt trên code đúng sau cổng 2 | {sum(o[k]['passed'] for k in keys)}/{n} | {sum(p[k]['passed'] for k in keys)}/{n} | | | |")
(HERE / "y1mr_sau_cong2.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
