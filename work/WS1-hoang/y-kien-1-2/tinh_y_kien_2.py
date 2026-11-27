"""Ý kiến 2: ô B-norun (thấy code, không chạy được test) so với A và B của E1, theo giao_thuc.md.

Đọc:  instance  tasks/Bnorun.ids.txt (45)
      A, B      results/E1*/runs/E1*-{A,B}-python-docx-*/…/th/instances.jsonl (gộp E1 và E1r2: trung bình hai lượt)
      B-norun   y-kien-1-2/runs/Bnorun-python-docx/…/th (do cham.sh chép)
      phiên     phiên_bnorun.tsv (bước `phien` trên máy chính, đếm như phan-tich-ca/chay_thu.py)
Dùng:
  python3 -B tinh_y_kien_2.py phien   # chỉ máy chính: đọc codex-home/sessions, ghi phien_bnorun.tsv
  python3 -B tinh_y_kien_2.py         # tính số, ghi ket_qua_y2.txt
"""
import collections
import csv
import glob
import importlib.util
import json
import os
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "AGENTS.md").exists())
sys.path.insert(0, str(HERE))
from phan_loai import classify  # noqa: E402

IDS = [l.strip() for l in open(HERE / "tasks/Bnorun.ids.txt") if l.strip()]
PHIEN = HERE / "phien_bnorun.tsv"
B_SEED, B_N = 20261126, 10000


def chay_thu():
    spec = importlib.util.spec_from_file_location("ct", ROOT / "work/WS1-hoang/phan-tich-ca/chay_thu.py")
    ct = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ct)
    return ct


def phien():
    """Mỗi instance B-norun: phiên cuối có thử chạy / chạy được test không (định nghĩa của chay_thu.py)."""
    ct = chay_thu()
    ct.CWD = re.compile(r"r2t-work/((Bnorun)/gen/(Bnorun-python-docx))/workspaces/(\d+)$")
    ws = {}
    log = Path.home() / "r2t-work/Bnorun/logs/Bnorun-python-docx.run_agent.log"
    cur = {}
    for line in open(log, encoding="utf-8", errors="replace"):
        a = ct.LOG_ITEM.search(line)
        if a:
            cur[int(a.group(1))] = a.group(2)
        b = ct.LOG_EXIT.search(line)
        if b and int(b.group(1)) in cur:
            ws[(b.group(2), int(b.group(3)))] = cur[int(b.group(1))]
    home = Path(os.environ.get("CODEX_HOME", Path.home() / "work/codex-home")) / "sessions"
    by = collections.defaultdict(list)
    n_all = 0
    for f in sorted(home.rglob("rollout-*.jsonl")):
        r = ct.read_session(f)
        if r:
            n_all += 1
            by[(r[0], r[1])].append((r[2], f.name, r[3], r[4]))
    rows = []
    for k, ss in sorted(by.items()):
        ss.sort()
        rows.append(dict(instance_id=ws.get(k, "?"), so_phien=len(ss), phien_cuoi=ss[-1][1],
                         thu_chay=int(ss[-1][2]), chay_duoc=int(ss[-1][3]),
                         chay_duoc_phien_bat_ky=int(any(s[3] for s in ss))))
    with open(PHIEN, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, list(rows[0]) if rows else ["instance_id"], delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{n_all} phiên B-norun, {len(rows)} workspace -> {PHIEN.name}")


def load_runs(pattern):
    """instance_id -> list các bản ghi (mỗi lượt một bản ghi)."""
    out = collections.defaultdict(list)
    for f in sorted(glob.glob(str(pattern))):
        for l in open(f, encoding="utf-8"):
            r = json.loads(l)
            out[r["instance_id"]].append(r)
    return out


def feat(i):
    return i.rsplit(":", 1)[0]


def boot(diff_by_inst):
    """KTC 95% bootstrap theo cụm feature cho trung bình của các hiệu theo instance."""
    groups = collections.defaultdict(list)
    for i, v in diff_by_inst.items():
        groups[feat(i)].append(v)
    keys = sorted(groups)
    rng = random.Random(B_SEED)
    est = []
    for _ in range(B_N):
        vals = [v for k in (rng.choice(keys) for _ in keys) for v in groups[k]]
        est.append(sum(vals) / len(vals))
    est.sort()
    return est[int(0.025 * B_N)], est[int(0.975 * B_N) - 1]


def pct(x):
    return f"{100 * x:.1f}".replace(".", ",")


def main():
    A = load_runs(ROOT / "results/E1*/runs/E1*-A-python-docx-*/python-docx/th/instances.jsonl")
    B = load_runs(ROOT / "results/E1*/runs/E1*-B-python-docx-*/python-docx/th/instances.jsonl")
    N = load_runs(HERE / "runs/Bnorun-python-docx/python-docx/th/instances.jsonl")
    L = ["# Ý kiến 2: B-norun so với A, B của E1 trên cùng instance python-docx (1 lượt, sơ bộ)",
         "Sinh bởi tinh_y_kien_2.py. Không sửa tay.", ""]
    assert all(len(A[i]) == 2 and len(B[i]) == 2 for i in IDS), "A/B phải có đủ 2 lượt E1, E1r2"
    have = [i for i in IDS if i in N]
    if len(have) < len(IDS):
        L.append(f"THIẾU B-norun: {len(IDS) - len(have)}/{len(IDS)} instance chưa có kết quả: "
                 + ", ".join(i.split("/")[-1] for i in IDS if i not in N))
    ids = have
    L.append(f"Instance dùng: {len(ids)}/{len(IDS)}")

    # Điều kiện hợp lệ
    valid = None
    if PHIEN.exists():
        rows = list(csv.DictReader(open(PHIEN, encoding="utf-8"), delimiter="\t"))
        ran = sum(int(r["chay_duoc_phien_bat_ky"]) for r in rows)
        tried = sum(int(r["thu_chay"]) for r in rows)
        valid = ran == 0
        L.append(f"Phiên chạy test thành công: {ran} (phải = 0); phiên có thử chạy test: {tried}/{len(rows)}")
    else:
        L.append("Chưa có phien_bnorun.tsv: chưa kiểm điều kiện hợp lệ")
    L.append("")

    def m(rec, key):
        return sum(float(bool(r[key])) for r in rec) / len(rec)
    rows = []
    for key, name in (("passed", "Pass@1"), ("kill_complete", "KC@1")):
        a = {i: m(A[i], key) for i in ids}
        b = {i: m(B[i], key) for i in ids}
        n = {i: m(N[i], key) for i in ids}
        mean = lambda d: sum(d.values()) / len(d) if d else float("nan")  # noqa: E731
        lo1, hi1 = boot({i: n[i] - a[i] for i in ids}) if ids else (0, 0)
        lo2, hi2 = boot({i: b[i] - n[i] for i in ids}) if ids else (0, 0)
        rows.append((name, mean(a), mean(n), mean(b)))
        L.append(f"{name}: A {pct(mean(a))}% · B-norun {pct(mean(n))}% · B {pct(mean(b))}%")
        L.append(f"  B-norun − A: {pct(mean(n) - mean(a))} điểm, KTC 95% [{pct(lo1)}; {pct(hi1)}]")
        L.append(f"  B − B-norun: {pct(mean(b) - mean(n))} điểm, KTC 95% [{pct(lo2)}; {pct(hi2)}]")
    L.append("")

    fails = [(i, r) for i in ids for r in N[i] if not r["passed"]]
    if fails:
        d = Path(glob.glob(str(HERE / "runs/Bnorun-python-docx/python-docx/th"))[0])
        ex = {json.loads(l)["item_id"]: json.loads(l) for l in open(d / "exec.jsonl")}
        code = {json.loads(l)["instance_id"]: "\n".join(f["code"] for f in json.loads(l).get("produced_files") or [])
                for l in open(d / "predictions.norm.jsonl")}
        c = collections.Counter()
        # Nhãn đã duyệt (nhan_bnorun.csv, cột duyet_boi) thay cho đề xuất của phan_loai.py.
        labf = HERE / "nhan_bnorun.csv"
        labs = {r["instance_id"]: r for r in csv.DictReader(open(labf, encoding="utf-8"))} if labf.exists() else {}
        ok = all(labs.get(i, {}).get("duyet_boi", "").strip() for i, _ in fails)
        L.append("Lý do B-norun trượt (" + ("nhan_bnorun.csv, đã duyệt" if ok else "phan_loai.py, AI đề xuất, chưa duyệt") + "):")
        for i, _ in fails:
            lab, why = classify(code.get(i, ""), ex[i].get("stdout_tail"), ex[i].get("per_step"))
            if ok:
                lab, why = labs[i]["nhan"], labs[i]["ly_do"] + ", duyệt: " + labs[i]["duyet_boi"].strip()
            c[lab] += 1
            L.append(f"- {i.split('/')[-1]}: {lab} ({why})")
        L.append(f"Tổng: {dict(c)}")
        L.append("")

    pa, pn, pb = rows[0][1:]
    if len(ids) < len(IDS):
        lab = "chưa gán (thiếu instance)"
    elif valid is not True:
        lab = "không hợp lệ (chặn chưa kín)" if valid is False else "chưa gán (chưa kiểm điều kiện hợp lệ)"
    else:
        near_b = 100 * (pb - pn) <= 3
        near_a = 100 * (pn - pa) <= 3
        lab = "thấy code" if near_b and not near_a else "chạy được test" if near_a and not near_b else "cả hai góp phần"
    L.append(f"Nhãn đọc (giao_thuc.md, theo Pass@1): **{lab}**")
    txt = "\n".join(L) + "\n"
    (HERE / "ket_qua_y2.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    phien() if sys.argv[1:] == ["phien"] else main()
