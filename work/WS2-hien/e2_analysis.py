"""Phân tích E2 theo giao thức work/WS2-hien/e2-protocol.md.

Chỉ dùng thư viện chuẩn. Mọi luật tính lấy từ giao thức; số mục ghi trong comment.

Bước thống kê chưa có nhãn (Duy, sau khi giao thức đã gộp; kết quả giữ ngoài repo, mục 9):
    python work/WS2-hien/e2_analysis.py run \
        --treat results/E2 --treat-prefix E2- \
        --ctrl results/E2ctrl --ctrl-prefix E2ctrl- \
        --unlabeled --out <đường dẫn ngoài repo>

Phân tích đầy đủ (Hiền, sau khi nhãn được chốt và Duy công bố bảng giải mã):
    python work/WS2-hien/e2_analysis.py run \
        --treat results/E2 --treat-prefix E2- \
        --ctrl results/E2ctrl --ctrl-prefix E2ctrl- \
        --labels work/WS2-hien/e2_labels_final.csv --out work/WS2-hien/e2_results.md

Mốc phụ B gốc / A, hoặc chạy thử đường ống trên E1 (không đọc E2):
    python work/WS2-hien/e2_analysis.py run \
        --treat results/E1 --treat-prefix E1-B- \
        --ctrl results/E1r2 --ctrl-prefix E1r2-B- --unlabeled

Đồng thuận giữa hai người gán (mục 4.2, bước 3):
    python work/WS2-hien/e2_analysis.py agree <nhan_hien.csv> <nhan_hoang.csv>
"""
import argparse
import csv
import glob
import json
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e2_precision import clopper_pearson, mcnemar_exact  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SAMPLE = os.path.join(ROOT, "results", "E2", "inputs", "sample.tsv")
MUTANTS = os.path.join(ROOT, "results", "E2", "inputs", "mutants.json")
PILOT = "python-docx/features/txt-add-break.feature:12"  # khung mục 7
LABELS = ("chep_loi", "ly_do_khac", "khong_ro")  # giao thức mục 3.1
KNOWN_OUTCOMES = ("pass", "assertion_failure")
KNOWN_MUT_OUTCOMES = ("failed", "passed")  # mục 3.2: giá trị khác (vd. timeout) -> loại 5
AGREE_COLS = ("nhan", "c2_khop_mutant", "c3_trai_yeu_cau")
N = 30


class ProtocolError(Exception):
    """Dữ liệu không khớp giả định của giao thức: dừng, báo người phụ trách, không tự đoán."""


# ---------------------------------------------------------------- đọc dữ liệu

def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def read_csv(path):
    """utf-8-sig: chấp nhận cả CSV có BOM (Excel trên Windows)."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_sample():
    with open(SAMPLE, encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    with open(MUTANTS, encoding="utf-8") as f:
        mutants = json.load(f)
    if len(rows) != N or len({r["instance_id"] for r in rows}) != N:
        raise ProtocolError(f"sample.tsv phải có {N} instance khác nhau")
    for r in rows:
        m = mutants.get(r["instance_id"])
        if m is None or m["id"] != r["mutant_id"]:
            raise ProtocolError(f"mutants.json không khớp sample.tsv ở {r['instance_id']}")
    return rows


def load_run(root, prefix, ids, mutant_of):
    """Đọc một lượt (mục 2). Trả về dict instance_id -> bản ghi đã chuẩn hoá."""
    th_dirs = sorted(glob.glob(os.path.join(root, "runs", prefix + "*", "*", "th")))
    if not th_dirs:
        raise ProtocolError(f"không thấy thư mục run nào khớp {root}/runs/{prefix}*/*/th")
    inst, preds, muts = {}, {}, defaultdict(list)
    for d in th_dirs:
        p = os.path.join(d, "instances.jsonl")
        for rec in read_jsonl(p) if os.path.exists(p) else []:
            iid = rec["instance_id"]
            if iid not in ids:
                continue
            if iid in inst:  # mục 2, kiểm 2
                raise ProtocolError(f"instance trùng trong một lượt: {iid} ({d})")
            inst[iid] = rec
        p = os.path.join(d, "predictions.norm.jsonl")
        for rec in read_jsonl(p) if os.path.exists(p) else []:
            if rec.get("instance_id") in ids:
                preds[rec["instance_id"]] = rec
        for p in glob.glob(os.path.join(d, "mutation", "w*.jsonl")):
            for rec in read_jsonl(p):
                iid = rec.get("instance_id")
                if iid in ids and rec.get("mutant_id") == mutant_of[iid]:
                    muts[iid].append(rec.get("outcome"))
    out = {}
    for iid in sorted(ids):
        r = classify(iid, inst.get(iid), preds.get(iid), muts.get(iid, []))
        if r["missing"]:
            r["kc"] = 0  # loại 5: KillComplete tính 0, như "diệt" (mục 6)
        out[iid] = r
    return out, th_dirs


def classify(iid, rec, pred, mut_outcomes):
    """Áp mục 3.2 và bảng mục 6 cho một (instance, lượt)."""
    r = {"instance_id": iid, "outcome": None, "fail_a": 1, "kill": 0, "kc": 0,
         "is_fail": True, "missing": None, "note": ""}
    no_pred = pred is None or not pred.get("produced_files") or bool(pred.get("generation_failure"))
    if rec is None:
        r["missing"] = "thiếu dòng instances.jsonl" + (" (không có prediction)" if no_pred else "")
        return r
    r["outcome"] = rec.get("outcome")
    r["kc"] = int(bool(rec.get("kill_complete")))
    if no_pred:
        r["missing"] = "không có prediction / generation_failure"
        return r
    if rec.get("exclusion"):
        r["missing"] = f"exclusion = {rec['exclusion']}"
        return r
    if r["outcome"] == "pass":
        r["is_fail"] = False
        r["fail_a"] = 0
        kinds = set(mut_outcomes)
        odd = sorted(str(k) for k in kinds - set(KNOWN_MUT_OUTCOMES))
        if rec.get("mutation_status") != "scored":
            r["missing"] = f"pass nhưng mutation_status = {rec.get('mutation_status')}"
        elif not kinds:
            r["missing"] = "pass nhưng không có bản ghi của mutant đã cài"
        elif odd:  # mục 3.2: outcome mutant khác failed/passed -> không diệt, loại 5
            r["missing"] = f"bản ghi mutant có outcome khác failed/passed: {sorted(map(str, mut_outcomes))}"
        elif len(kinds) > 1:
            r["missing"] = f"bản ghi mutant mâu thuẫn: {sorted(kinds)}"
        else:
            r["kill"] = int(kinds == {"failed"})
            if len(mut_outcomes) > 1:
                r["note"] = f"{len(mut_outcomes)} bản ghi trùng, cùng outcome"
        return r
    # outcome khác pass: trượt. (a) = 1 cho mọi outcome khác pass, báo riêng theo outcome (khung mục 6)
    if r["outcome"] not in KNOWN_OUTCOMES:
        r["note"] = f"outcome lạ: {r['outcome']} (báo riêng, cần rà soát)"
    return r


def load_labels(path, ids):
    """CSV sau giải mã: luot,instance_id,nhan_cuoi (luot ∈ {treat, ctrl})."""
    lab = {}
    for row in read_csv(path):
        try:
            key = (row["luot"].strip(), row["instance_id"].strip())
            v = row["nhan_cuoi"].strip()
        except (KeyError, AttributeError):
            raise ProtocolError(f"{path}: cần các cột luot,instance_id,nhan_cuoi; dòng: {row}")
        if v not in LABELS or key[0] not in ("treat", "ctrl") or key[1] not in ids:
            raise ProtocolError(f"dòng nhãn không hợp lệ: {row}")
        if key in lab:
            raise ProtocolError(f"nhãn trùng: {key}")
        lab[key] = v
    return lab


# ---------------------------------------------------------------- tính chỉ số

def needs_label(r):
    """Mục 4: ca trượt có dữ liệu (không thuộc loại 5) mới được gán nhãn."""
    return r["is_fail"] and not r["missing"]


def chep_loi(r, label, khong_ro_as=0):
    """Mục 3.1: chỉ ca trượt, có dữ liệu, mới mang nhãn; ca loại 5 tính 0 (mục 6)."""
    if not needs_label(r):
        return 0
    if label is None:
        raise ProtocolError(f"thiếu nhãn cho ca trượt {r['instance_id']}")
    return 1 if label == "chep_loi" else (khong_ro_as if label == "khong_ro" else 0)


def tier(r, b):
    """Mục 3.3: thứ bậc kết cục, theo thứ tự ưu tiên. b = None khi chưa có nhãn: gộp loại 1 và 2."""
    if r["missing"]:
        return "5"
    if r["is_fail"]:
        if b is None:
            return "1+2"
        return "1" if b else "2"
    return "4" if r["kill"] else "3"


def pct(k, n):
    if n == 0:
        return "không còn ca nào"
    lo, hi = clopper_pearson(k, n)
    return f"{k}/{n} = {100*k/n:.1f}% [KTC 95%: {100*lo:.1f}; {100*hi:.1f}]"


def paired(name, xt, xc, test=True):
    """McNemar chính xác hai phía, có lỗi (treat) so với đối chứng (ctrl), ghép theo instance (mục 5.1).
    test=False: chỉ mô tả (KillComplete, mục 3.2), không tính p."""
    n = len(xt)
    b = sum(1 for t, c in zip(xt, xc) if t == 1 and c == 0)
    c = sum(1 for t, c_ in zip(xt, xc) if t == 0 and c_ == 1)
    both = sum(1 for t, c_ in zip(xt, xc) if t == 1 and c_ == 1)
    p = f"{mcnemar_exact(b, c):.4f}" if test else "— (chỉ mô tả)"
    return (f"| {name} | {pct(sum(xt), n)} | {pct(sum(xc), n)} | "
            f"{both} / {b} / {c} / {n - both - b - c} | {p} |")


def metrics(ids, T, C, lab, khong_ro_as=0):
    """lab = None (chưa có nhãn): không tính (b)."""
    rows = {}
    for key, R in (("treat", T), ("ctrl", C)):
        rows[key] = {
            "b": None if lab is None else [chep_loi(R[i], lab.get((key, i)), khong_ro_as) for i in ids],
            "a": [R[i]["fail_a"] for i in ids],
            "kill": [R[i]["kill"] for i in ids],
            "kc": [R[i]["kc"] for i in ids],
        }
    return rows


def table(ids, T, C, lab, khong_ro_as=0, title=""):
    m = metrics(ids, T, C, lab, khong_ro_as)
    if not ids:
        return f"**{title}** (n = 0): không còn cặp nào, không tính.\n", m
    out = [f"**{title}** (n = {len(ids)})", "",
           "| Chỉ số | Lượt có lỗi | Lượt đối chứng | cả hai / chỉ có lỗi / chỉ đối chứng / không | p McNemar |",
           "|---|---|---|---|---|"]
    names = [("b", "(b) chép lỗi — CHÍNH", True), ("a", "(a) trượt trên code đúng", True),
             ("kill", "diệt lỗi đã cài (mẫu số n)", True), ("kc", "KillComplete", False)]
    for k, nm, test in names:
        if m["treat"][k] is None:
            continue  # chưa có nhãn: không in số hay p cho (b)
        out.append(paired(nm, m["treat"][k], m["ctrl"][k], test))
    return "\n".join(out) + "\n", m


def kappa(x, y):
    """Trả về (tỷ lệ trùng, kappa). n = 0 -> (None, None); kappa không xác định khi pe = 1."""
    n = len(x)
    if n == 0:
        return None, None
    po = sum(a == b for a, b in zip(x, y)) / n
    cx, cy = Counter(x), Counter(y)
    pe = sum(cx[k] * cy[k] for k in set(cx) | set(cy)) / (n * n)
    return po, (None if pe == 1 else (po - pe) / (1 - pe))


# ---------------------------------------------------------------- báo cáo

def run(args):
    sample = load_sample()
    ids = [r["instance_id"] for r in sample]
    mutant_of = {r["instance_id"]: r["mutant_id"] for r in sample}
    op_of = {r["instance_id"]: r["operator"] for r in sample}
    proj_of = {r["instance_id"]: r["project"] for r in sample}
    T, tdirs = load_run(args.treat, args.treat_prefix, set(ids), mutant_of)
    C, cdirs = load_run(args.ctrl, args.ctrl_prefix, set(ids), mutant_of)

    if args.labels and args.unlabeled:
        raise ProtocolError("chọn một trong --labels hoặc --unlabeled")
    if args.labels:
        lab = load_labels(args.labels, set(ids))
        for (luot, iid) in lab:  # mục 4: chỉ ca trượt, có dữ liệu, mới được gán nhãn
            if not needs_label((T if luot == "treat" else C)[iid]):
                raise ProtocolError(f"có nhãn cho ca không cần gán nhãn: {luot} {iid}")
    elif args.unlabeled:
        lab = None  # mục 9 bước 1: chưa có nhãn, không tính chỉ số cần nhãn
    else:
        raise ProtocolError("cần --labels (nhãn đã thống nhất, sau giải mã) hoặc --unlabeled")

    L = []
    w = L.append
    w("# Kết quả E2 theo giao thức `work/WS2-hien/e2-protocol.md`\n")
    if lab is None:
        w("> **Chưa có nhãn** (`--unlabeled`): không tính (b) và độ nhạy 5.3.3; "
          "loại 1 và 2 của bảng thứ bậc gộp thành `1+2` (trượt, chưa gán nhãn).\n")
    w(f"Lượt có lỗi: `{args.treat}` (`{args.treat_prefix}*`, {len(tdirs)} thư mục th). "
      f"Lượt đối chứng: `{args.ctrl}` (`{args.ctrl_prefix}*`, {len(cdirs)} thư mục th).\n")

    # mục 2: kiểm dữ liệu
    w("## Kiểm dữ liệu (mục 2)\n")
    for key, R in (("có lỗi", T), ("đối chứng", C)):
        oc = Counter(R[i]["outcome"] for i in ids)
        w(f"- Lượt {key}: outcome {dict(oc)}; thiếu/loại 5: {sum(1 for i in ids if R[i]['missing'])}.")
    w("")

    # mục 5.1, 5.2
    w("## Phân tích chính và phụ (mục 5.1, 5.2)\n")
    s, m = table(ids, T, C, lab, 0, "Phân tích chính: 30 cặp, luật mặc định")
    w(s)

    # mục 5.3 độ nhạy
    w("## Phân tích độ nhạy (mục 5.3)\n")
    keep = [i for i in ids if not T[i]["missing"] and not C[i]["missing"]]
    w(table(keep, T, C, lab, 0, "5.3.1 Bỏ cặp có ca loại 5")[0])
    w(table([i for i in ids if i != PILOT], T, C, lab, 0, f"5.3.2 Bỏ {PILOT}")[0])
    if lab is not None:
        w(table(ids, T, C, lab, 1, "5.3.3 Coi khong_ro là chep_loi")[0])
        w("5.3.4 (theo người gán): chạy lại lệnh với `--labels` là nhãn riêng của từng người sau giải mã.\n")

    # mục 3.3 mô tả
    w("## Mô tả (mục 3.3)\n")
    for key, R in (("có lỗi", T), ("đối chứng", C)):
        npass = sum(1 for i in ids if not R[i]["is_fail"])
        nk = sum(R[i]["kill"] for i in ids)
        w(f"- Diệt lỗi đã cài, mẫu số = test pass, lượt {key}: "
          + (pct(nk, npass) if npass else "không có test pass"))
    bt = m["treat"]["b"] or [None] * len(ids)
    bc = m["ctrl"]["b"] or [None] * len(ids)
    tiers = {i: (tier(C[i], bc[k]), tier(T[i], bt[k])) for k, i in enumerate(ids)}
    cats = ["1+2", "3", "4", "5"] if lab is None else ["1", "2", "3", "4", "5"]
    w("\nBảng chuyển trạng thái (hàng: đối chứng, cột: có lỗi; "
      + ("1+2 trượt chưa gán nhãn, " if lab is None else "1 chép lỗi, 2 trượt lý do khác, ")
      + "3 pass không diệt, 4 pass và diệt, 5 thiếu dữ liệu):\n")
    w("| đối chứng \\ có lỗi | " + " | ".join(cats) + " |")
    w("|---" * (len(cats) + 1) + "|")
    tc = Counter(tiers.values())
    for a in cats:
        w(f"| {a} | " + " | ".join(str(tc[(a, b)]) for b in cats) + " |")
    w("")

    # mục 5.4 thăm dò
    w("## Thăm dò theo loại mutant × project (mục 5.4, chỉ mô tả, không p)\n")
    w("| Nhóm | Project | n | Kết cục đối chứng → có lỗi (số đếm theo cặp) |")
    w("|---|---|---|---|")
    for grp in ("ReturnValue", "Loại khác"):
        for proj in ("python-docx", "algorand-sdk"):
            sel = [i for i in ids if proj_of[i] == proj and ((op_of[i] == "ReturnValue") == (grp == "ReturnValue"))]
            if not sel:
                continue
            cnt = Counter(f"{tiers[i][0]}→{tiers[i][1]}" for i in sel)
            w(f"| {grp} | {proj} | {len(sel)} | " + ", ".join(f"{k}: {v}" for k, v in sorted(cnt.items())) + " |")
    w("\nPhụ lục, theo 5 loại mutant:\n")
    w("| Loại | n | Kết cục đối chứng → có lỗi |")
    w("|---|---|---|")
    for op in sorted(set(op_of.values())):
        sel = [i for i in ids if op_of[i] == op]
        cnt = Counter(f"{tiers[i][0]}→{tiers[i][1]}" for i in sel)
        w(f"| {op} | {len(sel)} | " + ", ".join(f"{k}: {v}" for k, v in sorted(cnt.items())) + " |")
    w("")

    # mục 4: danh sách ca cần gán nhãn (để người chuẩn bị đối chiếu với gói)
    w("## Ca cần gán nhãn (mục 4)\n")
    need = [(luot, i) for luot, R in (("treat", T), ("ctrl", C)) for i in ids if needs_label(R[i])]
    w(f"Tổng: {len(need)}.\n")
    for luot, i in need:
        w(f"- {luot} `{i}`")
    w("")

    # mục 6: danh sách cần rà soát
    w("## Ca cần rà soát (mục 6)\n")
    any_ = False
    for key, R in (("có lỗi", T), ("đối chứng", C)):
        for i in ids:
            if R[i]["missing"] or R[i]["note"]:
                any_ = True
                w(f"- [{key}] `{i}`: " + "; ".join(x for x in (R[i]["missing"], R[i]["note"]) if x))
    if not any_:
        w("- Không có.")
    w("")

    text = "\n".join(L)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"đã ghi {args.out}")
    else:
        print(text)


def agree(args):
    """Mục 4.2 bước 3: tỷ lệ trùng và kappa Cohen theo ma_an, cho nhan, c2, c3 (S7)."""
    def read(p):
        rows = read_csv(p)
        need = ("ma_an",) + AGREE_COLS
        if rows and any(c not in rows[0] for c in need):
            raise ProtocolError(f"{p}: thiếu cột, cần {','.join(need)}")
        out = {}
        for r in rows:
            k = r["ma_an"].strip()
            if k in out:
                raise ProtocolError(f"{p}: ma_an trùng: {k}")
            out[k] = r
        return out
    a, b = read(args.file_a), read(args.file_b)
    if set(a) != set(b):
        raise ProtocolError(f"hai file khác tập ma_an: chỉ ở A {sorted(set(a)-set(b))}, chỉ ở B {sorted(set(b)-set(a))}")
    keys = sorted(a)
    if not keys:
        print("n = 0: không có ca trượt nào cần gán nhãn; không tính tỷ lệ trùng hay kappa.")
        return
    for col in AGREE_COLS:
        x = [a[k][col].strip() for k in keys]
        y = [b[k][col].strip() for k in keys]
        po, kp = kappa(x, y)
        print(f"{col}: n = {len(keys)}, trùng = {po:.3f}, kappa = "
              + ("không xác định (cả hai chỉ dùng cùng một nhãn)" if kp is None else f"{kp:.3f}"))
        print(f"    số lần dùng mỗi nhãn: A {dict(sorted(Counter(x).items()))}, B {dict(sorted(Counter(y).items()))}")
        for (u, v), c in sorted(Counter(zip(x, y)).items()):
            print(f"    A={u:<12} B={v:<12} {c}")
        diff = [k for k, u, v in zip(keys, x, y) if u != v]
        print(f"    ca lệch {col}: " + (", ".join(diff) if diff else "không có"))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--treat", required=True)
    r.add_argument("--treat-prefix", required=True)
    r.add_argument("--ctrl", required=True)
    r.add_argument("--ctrl-prefix", required=True)
    r.add_argument("--labels")
    r.add_argument("--unlabeled", action="store_true",
                   help="chưa có nhãn: không in số hay p cho chỉ số cần nhãn")
    r.add_argument("--out")
    g = sub.add_parser("agree")
    g.add_argument("file_a")
    g.add_argument("file_b")
    args = ap.parse_args()
    try:
        (run if args.cmd == "run" else agree)(args)
    except ProtocolError as e:
        print(f"DỪNG (giao thức): {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
