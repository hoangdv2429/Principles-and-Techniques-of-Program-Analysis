"""Tính số cho nghiên cứu ý kiến 1 mở rộng, đúng giao_thuc.md. Viết trước khi có kết quả; không sửa sau khi xem số.

  python3 -B tinh.py thu    quyết định sau pilot (mục 4): CHỈ in tổng số cặp lệch (gộp hai chiều), không in chiều
  python3 -B tinh.py        phân tích chính (mục 6), ghi ket_qua.txt

Đơn vị: (đợt, instance) với mutant của đợt đó. M1 của một nhánh = test đạt trên code đúng VÀ bản ghi mutation của
đúng mutant đã cài là "failed" (định nghĩa của work/WS2-hien/e2-protocol.md mục 3.2, như y-kien-1-2).
Chỉ dùng cặp đủ cả hai nhánh. Đọc runs/Y1MR-<đợt>-<nhánh>-<project>/<project>/th (cham.sh chép).
"""
import glob
import json
import random
import sys
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "y-kien-1-2"))
from phan_loai import classify  # noqa: E402

SEED = 20261128
N_INST = 173  # số instance của mẫu (sample.tsv)
MUTF = {"thu": "mutants_1.json", "chinh": "mutants_1.json", "m2": "mutants_2.json"}


def load(stage, arm):
    mut = {k: v["id"] for k, v in json.load(open(HERE / MUTF[stage])).items()}
    out = {}
    for d in glob.glob(str(HERE / f"runs/Y1MR-{stage}-{arm}-*/*/th")):
        d = Path(d)
        inst = [json.loads(l) for l in open(d / "instances.jsonl")]
        ex = {json.loads(l)["item_id"]: json.loads(l) for l in open(d / "exec.jsonl")}
        code = {}
        for l in open(d / "predictions.norm.jsonl"):
            r = json.loads(l)
            code[r["instance_id"]] = "\n".join(f["code"] for f in r.get("produced_files") or [])
        muts = defaultdict(set)
        for f in glob.glob(str(d / "mutation/w*.jsonl")):
            for l in open(f):
                r = json.loads(l)
                if mut.get(r.get("instance_id")) == r.get("mutant_id"):
                    muts[r["instance_id"]].add(r.get("outcome"))
        for r in inst:
            iid = r["instance_id"]
            ok = r.get("outcome") == "pass"
            cls = None
            if not ok:
                e = ex.get(iid) or {}
                cls = classify(code.get(iid, ""), e.get("stdout_tail"), e.get("per_step"))[0]
            out[(stage, iid)] = dict(passed=ok, m1=ok and muts.get(iid) == {"failed"},
                                     kc=bool(r.get("kill_complete")), cls=cls)
    return out


def pairs(stages):
    o, p = {}, {}
    for s in stages:
        o.update(load(s, "E2o"))
        p.update(load(s, "E2p"))
    keys = sorted(set(o) & set(p))
    return keys, o, p, sorted((set(o) | set(p)) - set(keys))


def feature(key):
    return key[1].rsplit(":", 1)[0]


def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def cluster_tests(keys, o, p, reps_boot=10000, reps_perm=100000):
    """Hiệu M1 (E2p - E2o) theo điểm %, KTC 95% bootstrap cụm feature, p hoán dấu theo cụm (hai phía)."""
    cl = defaultdict(list)
    for k in keys:
        cl[feature(k)].append(int(p[k]["m1"]) - int(o[k]["m1"]))
    cs = list(cl.values())
    n = len(keys)
    diff = 100 * sum(map(sum, cs)) / n
    rng = random.Random(SEED)
    boots = []
    for _ in range(reps_boot):
        smp = [cs[rng.randrange(len(cs))] for _ in cs]
        boots.append(100 * sum(map(sum, smp)) / sum(map(len, smp)))
    boots.sort()
    lo, hi = boots[int(0.025 * reps_boot)], boots[int(0.975 * reps_boot) - 1]
    s = [sum(c) for c in cs if sum(c) != 0]
    t0 = abs(sum(s))
    if len(s) <= 20:  # chính xác
        hits = sum(abs(sum(x if (m >> i) & 1 else -x for i, x in enumerate(s))) >= t0 for m in range(2 ** len(s)))
        pv = hits / 2 ** len(s)
    else:
        hits = sum(abs(sum(x if rng.random() < 0.5 else -x for x in s)) >= t0 for _ in range(reps_perm))
        pv = (hits + 1) / (reps_perm + 1)
    return diff, lo, hi, pv, len(cs)


def thu():
    keys, o, p, miss = pairs(["thu"])
    nd = sum(o[k]["m1"] != p[k]["m1"] for k in keys)
    n = len(keys)
    d = nd / n if n else 0
    e1, e2 = N_INST * d, (N_INST + len(json.load(open(HERE / "mutants_2.json")))) * d
    if e1 >= 30:
        rule = "chỉ chạy đợt chinh (mutant_1)"
    elif e2 >= 20:
        rule = "chạy đợt chinh, rồi đợt m2 nếu kịp mốc cắt"
    else:
        rule = "chạy đợt chinh, không chạy m2; báo trước là thiếu cỡ mẫu"
    print(f"Pilot: {n} cặp đủ hai nhánh (thiếu: {len(miss)})")
    print(f"Cặp lệch (gộp hai chiều): {nd}/{n} = {100 * d:.1f}%")
    print(f"Dự kiến cặp lệch: đợt chinh {e1:.1f}; thêm m2 {e2:.1f}")
    print(f"Quy tắc mục 4: {rule}")


def main():
    stages = [s for s in ("thu", "chinh", "m2") if glob.glob(str(HERE / f"runs/Y1MR-{s}-*"))]
    keys, o, p, miss = pairs(stages)
    L = ["# Ý kiến 1 mở rộng: E2p so với E2o (cùng máy, cùng đợt)", "Sinh bởi tinh.py. Không sửa tay.", "",
         f"Đợt: {', '.join(stages)} · cặp đủ hai nhánh: {len(keys)} · bỏ vì thiếu một nhánh: {len(miss)}", ""]
    b = sum(o[k]["m1"] and not p[k]["m1"] for k in keys)
    c = sum(p[k]["m1"] and not o[k]["m1"] for k in keys)
    both = sum(o[k]["m1"] and p[k]["m1"] for k in keys)
    L += ["## Chính: M1 bắt được lỗi cài", "",
          "| | E2p bắt | E2p bỏ sót |", "|---|---|---|",
          f"| E2o bắt | {both} | {b} |", f"| E2o bỏ sót | {c} | {len(keys) - both - b - c} |", ""]
    no, np_ = sum(o[k]["m1"] for k in keys), sum(p[k]["m1"] for k in keys)
    diff, lo, hi, pv, ncl = cluster_tests(keys, o, p)
    L += [f"- M1: E2o {no}/{len(keys)} · E2p {np_}/{len(keys)}",
          f"- Hiệu E2p − E2o: {diff:+.1f} điểm %, KTC 95% [{lo:+.1f}; {hi:+.1f}] (bootstrap {ncl} cụm feature)",
          f"- p (hoán dấu theo cụm, hai phía): {pv:.4f}"]
    k1 = [k for k in keys if k[0] != "m2"]
    b1 = sum(o[k]["m1"] and not p[k]["m1"] for k in k1)
    c1 = sum(p[k]["m1"] and not o[k]["m1"] for k in k1)
    L += [f"- Độ nhạy, chỉ mutant_1 ({len(k1)} cặp): lệch {c1} về E2p, {b1} về E2o, McNemar chính xác p = {mcnemar(b1, c1):.4f}", ""]
    L += ["## Phụ (mô tả, không kiểm định)", ""]
    for name, d in (("E2o", o), ("E2p", p)):
        fails = [k for k in keys if not d[k]["passed"]]
        L.append(f"- {name}: đạt trên code đúng {len(keys) - len(fails)}/{len(keys)}; KillComplete {sum(d[k]['kc'] for k in keys)}/{len(keys)}; "
                 f"loại trượt trên code đúng (luật phan_loai.py, chưa duyệt): {dict(Counter(d[k]['cls'] for k in fails))}")
    for proj in ("python-docx", "algorand-sdk"):
        kk = [k for k in keys if k[1].startswith(proj)]
        L.append(f"- {proj}: M1 E2o {sum(o[k]['m1'] for k in kk)}/{len(kk)} · E2p {sum(p[k]['m1'] for k in kk)}/{len(kk)}")
    L += ["", "Nhãn chép lỗi (M2) do AI đề xuất, Hoàng duyệt, gán trên gói ẩn nhánh: chưa có trong file này."]
    (HERE / "ket_qua.txt").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    thu() if sys.argv[1:] == ["thu"] else main()
