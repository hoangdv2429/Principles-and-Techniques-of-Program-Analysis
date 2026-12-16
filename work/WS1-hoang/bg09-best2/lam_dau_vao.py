"""Dựng đầu vào chấm full pool cho lượt sinh đầu của nhánh gates (BG-09).

Chỉ đọc file đã commit; ghi vào inputs/ của thư mục này. Không gọi model.
Chạy từ gốc repo:  python3 -I -B work/WS1-hoang/bg09-best2/lam_dau_vao.py
"""
import hashlib
import json
from pathlib import Path

GOC = Path(__file__).resolve().parents[3]
BG = GOC / "work/WS6-viet/xac_nhan/bg09"
RA = Path(__file__).resolve().parent / "inputs"
LO = [f"python-docx-b0{i}" for i in range(1, 5)] + [f"algorand-sdk-b0{i}" for i in range(1, 5)]


def nguon_initial(lo):
    if lo == "python-docx-b01":  # bản đã giải quyết lượt retry capacity, như request cổng 2 của Việt
        return BG / "predictions/initial/python-docx-b01/gates/resolved.predictions.jsonl"
    return BG / f"predictions/candidates/{lo}-initial.jsonl"


def doc(p):
    return {r["instance_id"]: r for r in map(json.loads, filter(str.strip, p.read_text().splitlines()))}


def van_tay(r):
    return hashlib.sha256(json.dumps(r["files"], sort_keys=True).encode()).hexdigest()


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    RA.mkdir(exist_ok=True)
    bang = []
    for lo in LO:
        src = nguon_initial(lo)
        init = doc(src)
        final = doc(BG / f"predictions/candidates/{lo}-final-gates.jsonl")
        ids_lo = [l.strip() for l in (BG / f"inputs/{lo}.ids").read_text().splitlines() if l.strip()]
        assert set(init) <= set(ids_lo) and set(final) <= set(ids_lo), lo
        khac = [i for i in ids_lo if i in init and van_tay(init[i]) != van_tay(final[i])]
        for i in ids_lo:
            if i in init:
                bang.append({"lo": lo, "instance_id": i, "nguon": str(src.relative_to(GOC)),
                             "trung_gates_cuoi": van_tay(init[i]) == van_tay(final[i])})
        if not khac:
            continue
        pred = RA / f"{lo}-initial-khac.jsonl"
        pred.write_text("".join(json.dumps(init[i], ensure_ascii=False) + "\n" for i in khac))
        ids = RA / f"{lo}-initial-khac.ids"
        ids.write_text("".join(i + "\n" for i in khac))
        print(f"{lo}: {len(init)} initial, {len(khac)} khác bản cuối  pred {sha(pred)[:12]}  ids {sha(ids)[:12]}")
    (RA / "bang_initial.json").write_text(json.dumps(bang, ensure_ascii=False, indent=1) + "\n")
    print("tổng", len(bang), "instance;", sum(not b["trung_gates_cuoi"] for b in bang), "cần chấm")


if __name__ == "__main__":
    main()
