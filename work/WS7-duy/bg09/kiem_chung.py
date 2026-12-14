#!/usr/bin/env python3
"""BG-09: Duy kiểm chứng độc lập số chính (quy tắc 6 của AGENTS.md).

Tự tính từ dữ liệu gốc của máy chính, không dùng `pipeline.py analyze` hay
`ket_qua.md` của Việt. Phép tính theo `work/WS6-viet/xac_nhan/giao_thuc.md`
mục 5–6 (bản gộp main, BG-08):

- Chỉ số chính: hiệu tỷ lệ KC_ngoài (gates − control) trên các cặp cố định.
  KC_ngoài = pass trên code đúng VÀ diệt mọi mutant trong G_i \\ S_i.
  `failed` = diệt, `passed` = sống, outcome khác hoặc thiếu = chưa xác định.
  Test không pass trên code đúng thì KC_ngoài = 0.
- Kiểm định: hoán dấu chênh theo cụm file feature, hai phía. Tính chính xác
  nếu số cụm có tổng chênh khác 0 <= 20; nếu không, 100.000 lần,
  p = (hits+1)/(100000+1), seed 20261207.
- KTC 95%: bootstrap cụm feature trong từng project, 10.000 lần,
  seed 20261207, thứ hạng 250 và 9750.
- Phụ, chỉ mô tả: Pass, KC trên toàn bộ G_i, recall ngoài mẫu trong số test pass.

Loại trừ: hai ID v2algodclient_responses :55, :95 không sinh cả hai nhánh theo
quyết định Hoàng (PR #38 comment 7582074200) -> 38 cặp vận hành. Bảng phụ báo
thêm độ nhạy 40 cặp (hai ID tính KC = 0 ở cả hai nhánh, chênh 0).

Chạy (từ gốc repo, chỉ cần Python 3):
    python3 work/WS7-duy/bg09/kiem_chung.py [--runs DIR] [--out FILE.json]
"""
import argparse
import collections
import hashlib
import itertools
import json
import os
import random
import re
import sys

SEED = 20261207
N_PERM = 100_000
N_BOOT = 10_000
MAX_EXACT_CLUSTERS = 20
EXCLUDED = {
    "algorand-sdk/features/unit/v2algodclient_responses.feature:55",
    "algorand-sdk/features/unit/v2algodclient_responses.feature:95",
}
XN = "work/WS6-viet/xac_nhan"
RUNS = "work/WS1-hoang/bg09-may-chinh/runs"
RUN_RE = re.compile(r"^BG09-(?P<project>python-docx|algorand-sdk)-(?P<batch>b\d\d)-"
                    r"(?P<arm>control|gates)-final-(?P<date>\d{8})$")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def cluster_of(iid):
    return iid.rsplit(":", 1)[0]


def project_of(iid):
    return iid.split("/", 1)[0]


def load_frame():
    heldout = [l.strip() for l in open(f"{XN}/heldout.ids", encoding="utf-8") if l.strip()]
    pools = {r["instance_id"]: set(r["mutant_ids"]) for r in read_jsonl(f"{XN}/effective_pools.jsonl")}
    sample_doc = json.load(open(f"{XN}/mutant_sample.json", encoding="utf-8"))
    sample = {r["instance_id"]: set(r["mutant_ids"]) for r in sample_doc["rows"]}
    problems = []
    if len(heldout) != 40 or len(set(heldout)) != 40:
        problems.append(f"heldout.ids có {len(heldout)} dòng, cần 40 ID khác nhau")
    for iid in heldout:
        g, s = pools.get(iid), sample.get(iid)
        if g is None or s is None:
            problems.append(f"{iid}: thiếu G_i hoặc S_i")
            continue
        if len(s) != 10 or not s <= g or len(g - s) < 5:
            problems.append(f"{iid}: |S_i|={len(s)}, S_i⊆G_i={s <= g}, |G_i\\S_i|={len(g - s)}")
    if not EXCLUDED <= set(heldout):
        problems.append("ID loại trừ không nằm trong heldout.ids")
    return heldout, pools, sample, problems


def pick_runs(runs_dir):
    """Một thư mục final cho mỗi (project, batch, arm); nhiều bản thì lấy ngày mới nhất và ghi lại."""
    found = collections.defaultdict(list)
    for name in sorted(os.listdir(runs_dir)):
        m = RUN_RE.match(name)
        if m:
            found[(m["project"], m["batch"], m["arm"])].append((m["date"], name))
    chosen, notes = {}, []
    for key, lst in sorted(found.items()):
        lst.sort()
        chosen[key] = os.path.join(runs_dir, lst[-1][1])
        if len(lst) > 1:
            notes.append(f"{key}: {len(lst)} bản final, dùng {lst[-1][1]}")
    return chosen, notes


def score_runs(chosen, pools, sample, hashes):
    """Trả {arm: {iid: record}} và danh sách vấn đề."""
    per_arm = {"control": {}, "gates": {}}
    problems = []
    for (project, batch, arm), d in chosen.items():
        rec_path = os.path.join(d, "receipt_full.json")
        if os.path.exists(rec_path):
            rec = json.load(open(rec_path, encoding="utf-8"))
            chk = rec.get("inputs_sha256_checked", {})
            for k, local in (("pools", hashes["pools"]), ("sample", hashes["sample"])):
                exp = chk.get(k, {}).get("expected")
                if exp != local:
                    problems.append(f"{os.path.basename(d)}: hash {k} receipt {exp} != file {local}")
            if rec.get("rc") != 0:
                problems.append(f"{os.path.basename(d)}: rc={rec.get('rc')}")
        else:
            problems.append(f"{os.path.basename(d)}: không có receipt_full.json")
        inst = {r["instance_id"]: r for r in read_jsonl(os.path.join(d, "instances.jsonl"))}
        muts = collections.defaultdict(dict)
        for r in read_jsonl(os.path.join(d, "mutation.jsonl")):
            prev = muts[r["instance_id"]].get(r["mutant_id"])
            if prev is not None and prev != r["outcome"]:
                problems.append(f"{os.path.basename(d)}: {r['instance_id']} {r['mutant_id']} hai outcome")
            muts[r["instance_id"]][r["mutant_id"]] = r["outcome"]
        for iid, r in inst.items():
            if iid in per_arm[arm]:
                problems.append(f"{iid} {arm}: có ở hai lô")
            g, s = pools[iid], sample[iid]
            out = g - s
            passed = bool(r.get("passed"))
            rec = {"batch": batch, "run": os.path.basename(d), "outcome": r.get("outcome"),
                   "passed": passed, "unknown_out": 0, "unknown_full": 0}
            if passed:
                oc = muts.get(iid, {})
                killed = lambda ids: sum(oc.get(m) == "failed" for m in ids)
                unknown = lambda ids: sum(oc.get(m) not in ("failed", "passed") for m in ids)
                rec["unknown_out"], rec["unknown_full"] = unknown(out), unknown(g)
                rec["killed_out"], rec["n_out"] = killed(out), len(out)
                rec["kc_out"] = int(killed(out) == len(out))
                rec["kc_full"] = int(killed(g) == len(g))
                rec["recall_out"] = killed(out) / len(out)
                if rec["unknown_out"] or rec["unknown_full"]:
                    problems.append(f"{iid} {arm}: {rec['unknown_out']} mutant ngoài mẫu, "
                                    f"{rec['unknown_full']} trong G_i chưa xác định")
                    rec["kc_out"] = rec["kc_full"] = None
            else:
                rec["kc_out"] = rec["kc_full"] = 0
            per_arm[arm][iid] = rec
    return per_arm, problems


def perm_test(diffs, clusters):
    sums = collections.defaultdict(int)
    for iid, d in diffs.items():
        sums[clusters[iid]] += d
    nz = [v for v in sums.values() if v != 0]
    t_obs = abs(sum(nz))
    if len(nz) <= MAX_EXACT_CLUSTERS:
        total = hits = 0
        for signs in itertools.product((1, -1), repeat=len(nz)):
            total += 1
            hits += abs(sum(s * v for s, v in zip(signs, nz))) >= t_obs
        return {"method": "exact", "clusters_nonzero": len(nz), "clusters": len(sums),
                "p": hits / total, "hits": hits, "total": total}
    rng = random.Random(SEED)
    hits = 0
    for _ in range(N_PERM):
        hits += abs(sum(v if rng.random() < 0.5 else -v for v in nz)) >= t_obs
    return {"method": "monte_carlo", "clusters_nonzero": len(nz), "clusters": len(sums),
            "p": (hits + 1) / (N_PERM + 1), "hits": hits, "total": N_PERM}


def cluster_bootstrap(diffs, clusters):
    by_proj = collections.defaultdict(lambda: collections.defaultdict(list))
    for iid, d in diffs.items():
        by_proj[project_of(iid)][clusters[iid]].append(d)
    strata = [list(c.values()) for _, c in sorted(by_proj.items())]
    rng = random.Random(SEED)
    stats = []
    for _ in range(N_BOOT):
        s = n = 0
        for cl in strata:
            for _ in range(len(cl)):
                c = cl[rng.randrange(len(cl))]
                s += sum(c)
                n += len(c)
        stats.append(s / n)
    stats.sort()
    return stats[250 - 1], stats[9750 - 1]


def summarize(ids, per_arm):
    def rate(arm, key):
        vals = [per_arm[arm][i][key] for i in ids]
        return sum(vals), len(vals)
    row = {}
    for arm in ("control", "gates"):
        p, n = sum(per_arm[arm][i]["passed"] for i in ids), len(ids)
        ko, _ = rate(arm, "kc_out")
        kf, _ = rate(arm, "kc_full")
        rec = [per_arm[arm][i]["recall_out"] for i in ids if per_arm[arm][i]["passed"]]
        row[arm] = {"n": n, "pass": p, "kc_out": ko, "kc_full": kf,
                    "recall_out_mean_pass": (sum(rec) / len(rec)) if rec else None,
                    "recall_out_denom": len(rec)}
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default=RUNS)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    heldout, pools, sample, problems = load_frame()
    hashes = {"pools": sha256(f"{XN}/effective_pools.jsonl"),
              "sample": sha256(f"{XN}/mutant_sample.json"),
              "heldout": sha256(f"{XN}/heldout.ids")}
    chosen, notes = pick_runs(args.runs)
    per_arm, p2 = score_runs(chosen, pools, sample, hashes)
    problems += p2

    target = [i for i in heldout if i not in EXCLUDED]
    for i in EXCLUDED:
        for arm in per_arm:
            if i in per_arm[arm]:
                problems.append(f"{i} bị loại nhưng có kết quả nhánh {arm}")
    missing = {arm: [i for i in target if i not in per_arm[arm]] for arm in per_arm}
    extra = {arm: sorted(set(per_arm[arm]) - set(heldout)) for arm in per_arm}
    complete = [i for i in target
                if all(i in per_arm[a] and per_arm[a][i]["kc_out"] is not None for a in per_arm)]

    print(f"Khung: heldout {len(heldout)}, loại {len(EXCLUDED)}, mục tiêu {len(target)} cặp")
    print(f"Hash: pools {hashes['pools'][:12]} sample {hashes['sample'][:12]} heldout {hashes['heldout'][:12]}")
    print(f"Run final dùng: {len(chosen)}")
    for n in notes:
        print("  ghi chú:", n)
    for arm in per_arm:
        if missing[arm]:
            print(f"Thiếu nhánh {arm}: {len(missing[arm])} ID")
            for i in missing[arm]:
                print("   ", i)
        if extra[arm]:
            print(f"Thừa nhánh {arm} (ngoài heldout): {extra[arm]}")
    if problems:
        print("Vấn đề dữ liệu:")
        for p in problems:
            print("   ", p)

    result = {"hashes": hashes, "runs": {"|".join(k): v for k, v in chosen.items()},
              "missing": missing, "extra": extra, "problems": problems,
              "n_target": len(target), "n_complete": len(complete)}
    full = len(complete) == len(target) and not problems
    label = "CHÍNH THỨC" if full else "CHƯA ĐỦ, chỉ mô tả trên cặp đã có"
    print(f"\n== Số chính ({label}): {len(complete)}/{len(target)} cặp ==")
    if complete:
        clusters = {i: cluster_of(i) for i in complete}
        diffs = {i: per_arm["gates"][i]["kc_out"] - per_arm["control"][i]["kc_out"] for i in complete}
        s = summarize(complete, per_arm)
        n = len(complete)
        diff = sum(diffs.values()) / n
        perm = perm_test(diffs, clusters)
        lo, hi = cluster_bootstrap(diffs, clusters)
        for arm in ("control", "gates"):
            a = s[arm]
            rec = a["recall_out_mean_pass"]
            print(f"  {arm:8s} Pass {a['pass']}/{n}  KC_ngoài {a['kc_out']}/{n}  "
                  f"KC_toàn_G {a['kc_full']}/{n}  recall_ngoài(TB trên {a['recall_out_denom']} pass) "
                  f"{'NA' if rec is None else f'{rec:.4f}'}")
        cnt = collections.Counter(diffs.values())
        print(f"  Chênh theo cặp: +1={cnt[1]}  0={cnt[0]}  -1={cnt[-1]}")
        print(f"  Hiệu KC_ngoài (gates − control) = {diff:+.4f}  ({sum(diffs.values()):+d}/{n})")
        print(f"  Hoán dấu cụm feature ({perm['method']}, {perm['clusters_nonzero']}/{perm['clusters']} cụm khác 0): "
              f"p = {perm['p']:.6f}")
        print(f"  KTC 95% bootstrap cụm trong project: [{lo:+.4f}, {hi:+.4f}]")
        if not full:
            verdict = "không kết luận: dữ liệu chưa đủ (giao thức mục 6)"
        elif perm["p"] < 0.05:
            verdict = "có bằng chứng cải thiện KC_ngoài" if diff > 0 else "có bằng chứng giảm KC_ngoài"
        else:
            verdict = "chưa phát hiện khác biệt (báo CI, không nói tương đương)"
        print(f"  Kết luận theo luật viết trước: {verdict}")
        by_proj = {}
        for proj in sorted({project_of(i) for i in complete}):
            ids = [i for i in complete if project_of(i) == proj]
            by_proj[proj] = summarize(ids, per_arm)
            sp = by_proj[proj]
            print(f"  [{proj}] n={len(ids)}  KC_ngoài control {sp['control']['kc_out']} gates {sp['gates']['kc_out']}  "
                  f"Pass control {sp['control']['pass']} gates {sp['gates']['pass']}")
        result.update({"label": label, "summary": s, "by_project": by_proj, "diff": diff,
                       "diff_counts": dict(cnt), "perm": perm, "ci95": [lo, hi],
                       "verdict": verdict,
                       "per_instance": {i: {a: per_arm[a][i] for a in per_arm} for i in complete}})
        if full:
            n40 = len(heldout)
            print(f"  Độ nhạy 40 cặp (2 ID loại tính 0 ở cả hai nhánh): hiệu = {sum(diffs.values()) / n40:+.4f}")
            result["diff_40"] = sum(diffs.values()) / n40
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=1, sort_keys=True)
        print(f"\nGhi {args.out}")
    return 0 if full else 2


if __name__ == "__main__":
    sys.exit(main())
