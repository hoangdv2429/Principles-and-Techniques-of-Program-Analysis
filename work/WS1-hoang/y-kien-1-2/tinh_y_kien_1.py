"""Ý kiến 1: E2p/E2pctrl (prompt "kịch bản là chuẩn") so với E2/E2ctrl cũ, theo giao_thuc.md.

Đọc:  cũ  results/E2/runs/E2-*/…/th, results/E2ctrl/runs/E2ctrl-*/…/th
      mới y-kien-1-2/runs/E2p-*/…/th, y-kien-1-2/runs/E2pctrl-*/…/th  (do cham.sh chép)
      mutant results/E2/inputs/mutants.json; nhãn đã duyệt nhan_e2p.csv, nhan_e2pctrl.csv (nếu có)
In bảng M1, M2, M3, bảng cặp và p McNemar chính xác; ghi ket_qua_y1.txt.
Dùng: python3 -B tinh_y_kien_1.py
"""
import csv
import glob
import json
import sys
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "AGENTS.md").exists())
sys.path.insert(0, str(HERE))
from phan_loai import classify  # noqa: E402

MUT = {k: v["id"] for k, v in json.load(open(ROOT / "results/E2/inputs/mutants.json")).items()}
IDS = sorted(MUT)


def load(pattern):
    """instance_id -> dict(pass, kill, cls) cho các run khớp pattern (thư mục th)."""
    out = {}
    for d in glob.glob(str(pattern)):
        d = Path(d)
        inst = {json.loads(l)["instance_id"]: json.loads(l) for l in open(d / "instances.jsonl")}
        ex = {json.loads(l)["item_id"]: json.loads(l) for l in open(d / "exec.jsonl")}
        code = {}
        for l in open(d / "predictions.norm.jsonl"):
            r = json.loads(l)
            code[r["instance_id"]] = "\n".join(f["code"] for f in r.get("produced_files") or [])
        muts = {}
        for f in glob.glob(str(d / "mutation/w*.jsonl")):
            for l in open(f):
                r = json.loads(l)
                if r.get("instance_id") in MUT and r.get("mutant_id") == MUT[r["instance_id"]]:
                    muts.setdefault(r["instance_id"], set()).add(r.get("outcome"))
        for iid, r in inst.items():
            if iid not in MUT:
                continue
            ok = r.get("outcome") == "pass"
            cls = None
            if not ok:
                e = ex.get(iid) or {}
                cls = classify(code.get(iid, ""), e.get("stdout_tail"), e.get("per_step"))[0]
            out[iid] = dict(passed=ok, kill=ok and muts.get(iid) == {"failed"}, cls=cls)
    return out


def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def proj(iid):
    return iid.split("/")[0]


def main():
    old_t = load(ROOT / "results/E2/runs/E2-*/*/th")
    old_c = load(ROOT / "results/E2ctrl/runs/E2ctrl-*/*/th")
    new_t = load(HERE / "runs/E2p-*/*/th")
    new_c = load(HERE / "runs/E2pctrl-*/*/th")
    # Nhãn lỗi nối / lỗi oracle đã duyệt (nhan_e2pctrl.csv) thay đề xuất của phan_loai.py khi đủ chữ ký.
    labf = HERE / "nhan_e2pctrl.csv"
    labs_c = {r["instance_id"]: r for r in csv.DictReader(open(labf, encoding="utf-8"))} if labf.exists() else {}
    fails_c = [i for i, r in new_c.items() if not r["passed"]]
    m3_ok = bool(fails_c) and all(labs_c.get(i, {}).get("duyet_boi", "").strip() for i in fails_c)
    if m3_ok:
        for i in fails_c:
            new_c[i]["cls"] = labs_c[i]["nhan"]
    L = ["# Ý kiến 1: E2p/E2pctrl so với E2/E2ctrl cũ (1 lượt, sơ bộ)", "Sinh bởi tinh_y_kien_1.py. Không sửa tay.", ""]
    miss = {n: [i for i in IDS if i not in d] for n, d in
            (("E2 cũ", old_t), ("E2ctrl cũ", old_c), ("E2p", new_t), ("E2pctrl", new_c))}
    for n, m in miss.items():
        if m:
            L.append(f"THIẾU {n}: {len(m)}/30 instance chưa có kết quả: {', '.join(x.split('/', 1)[1] for x in m)}")
    ids = [i for i in IDS if all(i in d for d in (old_t, old_c, new_t, new_c))]
    full = len(ids) == 30
    L.append(f"Số instance đủ cả bốn lượt: {len(ids)}/30" + ("" if full else " — CHƯA ĐỦ, không gán nhãn đọc"))
    L.append("")

    def cnt(d, key, sub=None):
        return sum(1 for i in ids if (sub is None or proj(i) == sub) and key(d[i]))

    L += ["| Số đo | Project | Cũ | Mới |", "|---|---|---|---|"]
    rows = [("M1 bắt được lỗi cài (E2 → E2p)", old_t, new_t, lambda r: r["kill"]),
            ("(a) trượt trên code đúng, E2 → E2p (cận trên M2)", old_t, new_t, lambda r: not r["passed"]),
            ("M3 báo động giả (E2ctrl → E2pctrl)", old_c, new_c, lambda r: not r["passed"]),
            ("M3, phần lỗi nối", old_c, new_c, lambda r: r["cls"] == "noi"),
            ("M3, phần lỗi oracle", old_c, new_c, lambda r: r["cls"] == "oracle"),
            ("M3, không đọc được lỗi", old_c, new_c, lambda r: r["cls"] == "khac")]
    for name, o, n, k in rows:
        for sub in ("python-docx", "algorand-sdk", None):
            tot = sum(1 for i in ids if sub is None or proj(i) == sub)
            L.append(f"| {name} | {sub or 'tổng'} | {cnt(o, k, sub)}/{tot} | {cnt(n, k, sub)}/{tot} |")
    L.append("")

    # Bảng cặp M1
    a = sum(1 for i in ids if old_t[i]["kill"] and new_t[i]["kill"])
    b = sum(1 for i in ids if not old_t[i]["kill"] and new_t[i]["kill"])
    c = sum(1 for i in ids if old_t[i]["kill"] and not new_t[i]["kill"])
    d = len(ids) - a - b - c
    p = mcnemar(b, c)
    L += ["Bảng cặp M1 (hàng: E2 cũ, cột: E2p)", "",
          "| | E2p bắt | E2p bỏ sót |", "|---|---|---|",
          f"| E2 bắt | {a} | {c} |", f"| E2 bỏ sót | {b} | {d} |", "",
          f"McNemar chính xác (hai phía): b = {b}, c = {c}, p = {p:.3f}".replace(".", ","), ""]

    # M2
    lab_file = HERE / "nhan_e2p.csv"
    fails = [i for i in ids if not new_t[i]["passed"]]
    m2 = None
    if lab_file.exists():
        labs = {r["instance_id"]: r for r in csv.DictReader(open(lab_file, encoding="utf-8"))
                if r.get("loai") == "truot_code_dung"}
        if fails and all(labs.get(i, {}).get("duyet_boi", "").strip() for i in fails):
            m2 = sum(1 for i in fails if labs[i]["nhan"] == "chep_loi")
    m2_old = sum(1 for i in ids if not old_t[i]["passed"])  # E2 cũ: 0 ca trượt nên 0 ca chép lỗi
    L.append(f"M2 chép lỗi: cũ {m2_old}/{len(ids)} (E2 cũ không có ca trượt trên code đúng) → mới "
             + (f"{m2}/{len(ids)}" if m2 is not None else f"chưa duyệt (cận trên = số trượt trên code đúng = {len(fails)})"))
    L.append("")

    # Nhãn đọc
    dm1 = (a + b) - (a + c)
    o_or = cnt(old_c, lambda r: r["cls"] == "oracle")
    n_or = cnt(new_c, lambda r: r["cls"] == "oracle")
    if not full:
        lab = "chưa gán (thiếu instance)"
    elif abs(dm1) <= 2:
        lab = "chưa thấy khác"
    elif dm1 < -2:
        lab = "M1 giảm"
    elif n_or <= o_or:
        lab = "tín hiệu tốt"
    else:
        lab = "có đánh đổi"
    L.append(f"Chênh M1 (mới − cũ): {dm1:+d} ca; lỗi oracle E2pctrl so với E2ctrl: {o_or} → {n_or}"
             + (" (nhãn E2pctrl đã duyệt, nhan_e2pctrl.csv)" if m3_ok else " (nhãn E2pctrl AI đề xuất, chưa duyệt)"))
    L.append(f"Nhãn đọc (giao_thuc.md): **{lab}**")
    L.append("")

    L.append("Instance đổi kết quả M1 (cũ → mới):")
    for i in ids:
        if old_t[i]["kill"] != new_t[i]["kill"]:
            L.append(f"- {i}: {'bắt' if old_t[i]['kill'] else 'bỏ sót'} → {'bắt' if new_t[i]['kill'] else 'bỏ sót'}")
    L.append("")
    L.append("Instance E2p bỏ sót lỗi cài (xem tay, nhãn ở nhan_e2p.csv):")
    for i in ids:
        if not new_t[i]["kill"]:
            L.append(f"- {i}: {'trượt trên code đúng' if not new_t[i]['passed'] else 'đạt trên code đúng, mutant sống'}")
    txt = "\n".join(L) + "\n"
    (HERE / "ket_qua_y1.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
