"""Tính C1, C2, B2, B2max, G theo kế hoạch ở README.md (viết trước khi chấm).

Chỉ đọc file đã commit. Python 3 thư viện chuẩn. Chạy từ gốc repo:
    python3 -I -B work/WS1-hoang/bg09-best2/tinh.py            # in bảng, ghi ket_qua.json
    python3 -I -B work/WS1-hoang/bg09-best2/tinh.py --check    # kiểm ket_qua.json khớp
"""
import json
import sys
from collections import Counter
from pathlib import Path

GOC = Path(__file__).resolve().parents[3]
DAY = Path(__file__).resolve().parent
XN = GOC / "work/WS6-viet/xac_nhan"
MAY = GOC / "work/WS1-hoang/bg09-may-chinh/runs"
LO = dict([(f"python-docx-b0{i}", "20261210") for i in range(1, 5)] + [(f"algorand-sdk-b0{i}", "20261213") for i in range(1, 5)])
TOKEN = {"control_initial": 5539572, "gates_initial": 5891941, "gates_tong": 9026788}  # ket_qua.md mục 4


def jsonl(p):
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


G = {r["instance_id"]: set(r["mutant_ids"]) for r in jsonl(XN / "effective_pools.jsonl")}
S = {r["instance_id"]: set(r["mutant_ids"]) for r in json.loads((XN / "mutant_sample.json").read_text())["rows"]}


def doc_run(d):
    """instance -> (passed, {mutant: outcome})"""
    out = {r["instance_id"]: (bool(r["passed"]), {}) for r in jsonl(d / "instances.jsonl")}
    for r in jsonl(d / "mutation.jsonl"):
        out[r["instance_id"]][1][r["mutant_id"]] = r["outcome"]
    return out


def kc_ngoai(iid, passed, outc):
    if not passed:
        return 0
    can = G[iid] - S[iid]
    thieu = [m for m in can if outc.get(m) not in ("failed", "passed")]
    if thieu:
        raise SystemExit(f"{iid}: {len(thieu)} mutant ngoài mẫu chưa có outcome xác định")
    return int(all(outc[m] == "failed" for m in can))


def main():
    bang = {b["instance_id"]: b for b in json.loads((DAY / "inputs/bang_initial.json").read_text())}
    rows = []
    for lo, ngay in LO.items():
        ctl = doc_run(MAY / f"BG09-{lo}-control-final-{ngay}")
        gat = doc_run(MAY / f"BG09-{lo}-gates-final-{ngay}")
        moi = DAY / f"runs/BG09B2-{lo}-gates-initial-full-20261215"
        ini_moi = doc_run(moi) if moi.exists() else {}
        for iid in gat:
            b = bang[iid]
            ini = gat[iid] if b["trung_gates_cuoi"] else ini_moi[iid]
            c1 = kc_ngoai(iid, *ctl[iid])
            c2 = kc_ngoai(iid, *ini)
            g = kc_ngoai(iid, *gat[iid])
            p1, p2 = ctl[iid][0], ini[0]
            b2 = c2 if (p2 and not p1) else c1          # chọn theo Pass; hoà thì lấy mẫu 1
            rows.append({"instance_id": iid, "project": iid.split("/")[0], "lo": lo,
                         "pass_c1": int(p1), "pass_c2": int(p2), "C1": c1, "C2": c2, "B2": b2,
                         "B2max": max(c1, c2), "G": g, "sua": not b["trung_gates_cuoi"]})
    assert len(rows) == 38, len(rows)
    tong = {k: sum(r[k] for r in rows) for k in ("pass_c1", "pass_c2", "C1", "C2", "B2", "B2max", "G")}
    # Kiểm khớp với kết quả đã công bố (ket_qua.md mục 2)
    assert (tong["C1"], tong["G"], tong["pass_c1"]) == (15, 24, 33), tong
    theo_proj = {}
    for p in ("python-docx", "algorand-sdk"):
        rr = [r for r in rows if r["project"] == p]
        theo_proj[p] = dict(n=len(rr), **{k: sum(r[k] for r in rr) for k in ("C1", "C2", "B2", "B2max", "G")})
    so_G = {k: dict(Counter(("tot_hon" if r["G"] > r[k] else "kem_hon" if r["G"] < r[k] else "bang")
                            for r in rows)) for k in ("C1", "C2", "B2", "B2max")}
    kq = {"n": 38, "tong": tong, "theo_project": theo_proj, "G_so_voi": so_G,
          "token": dict(TOKEN, hai_lan_sinh=TOKEN["control_initial"] + TOKEN["gates_initial"]),
          "tung_instance": rows}
    out = DAY / "ket_qua.json"
    if "--check" in sys.argv:
        cu = json.loads(out.read_text())
        print("khớp" if cu == json.loads(json.dumps(kq)) else "KHÔNG KHỚP")
        return
    out.write_text(json.dumps(kq, ensure_ascii=False, indent=1) + "\n")
    print("Tổng trên 38:", tong)
    print("Theo project:", theo_proj)
    print("G so với từng cách (tốt hơn / kém hơn / bằng):", so_G)
    print("Token: hai lần sinh", kq["token"]["hai_lan_sinh"], "| gates", TOKEN["gates_tong"])


if __name__ == "__main__":
    main()
