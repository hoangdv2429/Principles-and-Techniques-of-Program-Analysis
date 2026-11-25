"""E1: vì sao test chạy đạt mà chưa KillComplete.

1. Mức "suýt đạt": recall và số mutant sống của các test đạt nhưng chưa KC.
2. python-docx: test mở tài liệu mẫu (Document(path)) so với tự dựng tài liệu trong bộ nhớ.
3. Mutant sống có nằm trên dòng test chạy qua không (coverage_lines trong exec.jsonl).
4. algorand-sdk: loại mutant sống.
Chạy: python3 work/WS1-hoang/phan-tich-ca/e1_dat_chua_kc.py   (khoảng 2–3 phút)
"""
import collections
import statistics as st
from common import runs, code, exec_record, mutants, manifest, opens_fixture

LABELS = ["A1", "A2", "B1", "B2"]
R = {lab: runs(lab) for lab in LABELS}

print("## 1. Test đạt nhưng chưa KC\n")
print("| Lượt | Số test | Recall trung vị | recall ≥ 0,9 | 0,5–0,9 | < 0,5 | Mutant sống, trung vị |")
print("|---|---|---|---|---|---|---|")
for lab in LABELS:
    pn = [r for r in R[lab].values() if r["passed"] and not r["kill_complete"]]
    rec = [r["recall"] for r in pn]
    surv = [r["n_scored"] - r["n_killed"] for r in pn]
    b = collections.Counter(">=0.9" if x >= 0.9 else ("0.5-0.9" if x >= 0.5 else "<0.5") for x in rec)
    print(f"| {lab} | {len(pn)} | {st.median(rec):.2f} | {b['>=0.9']} | {b['0.5-0.9']} | {b['<0.5']} | {st.median(surv)} |")
always = [i for i in R["A1"] if all(R[l][i]["passed"] and not R[l][i]["kill_complete"] for l in LABELS)]
print(f"\nInstance đạt nhưng chưa KC ở cả 4 lượt: {len(always)}\n")

print("## 1b. A so với B theo cặp, trong cùng một lượt\n")
print("| Cặp lượt | Cả hai đạt | KC của A / B trên cặp cùng đạt | Chỉ A KC / chỉ B KC | Chỉ B đạt (trong đó KC) | Chỉ A đạt |")
print("|---|---|---|---|---|---|")
for a, b in (("A1", "B1"), ("A2", "B2")):
    c = collections.Counter()
    for i, ra in R[a].items():
        rb = R[b][i]
        if ra["passed"] and rb["passed"]:
            c["both"] += 1
            c["kc_a"] += ra["kill_complete"]
            c["kc_b"] += rb["kill_complete"]
            c["only_a"] += ra["kill_complete"] and not rb["kill_complete"]
            c["only_b"] += rb["kill_complete"] and not ra["kill_complete"]
        elif rb["passed"]:
            c["b_pass"] += 1
            c["b_pass_kc"] += rb["kill_complete"]
        elif ra["passed"]:
            c["a_pass"] += 1
    print(f"| {a}–{b} | {c['both']} | {c['kc_a']} / {c['kc_b']} | {c['only_a']} / {c['only_b']} | {c['b_pass']} ({c['b_pass_kc']}) | {c['a_pass']} |")
print()

print("## 2. python-docx: mở tài liệu mẫu hay tự dựng tài liệu (test đã đạt)\n")
print("| Lượt | Mở tài liệu mẫu: KC / đạt | Tự dựng: KC / đạt |")
print("|---|---|---|")
tot = collections.Counter()
for lab in LABELS:
    c = collections.Counter()
    for iid, r in R[lab].items():
        if iid.startswith("python-docx") and r["passed"]:
            k = opens_fixture(code(r))
            c[(k, r["kill_complete"])] += 1
            tot[(k, r["kill_complete"])] += 1
    f_kc, f_n = c[(True, True)], c[(True, True)] + c[(True, False)]
    n_kc, n_n = c[(False, True)], c[(False, True)] + c[(False, False)]
    print(f"| {lab} | {f_kc}/{f_n} ({100*f_kc/f_n:.0f}%) | {n_kc}/{n_n} ({100*n_kc/n_n:.0f}%) |")
f_kc, f_n = tot[(True, True)], tot[(True, True)] + tot[(True, False)]
n_kc, n_n = tot[(False, True)], tot[(False, True)] + tot[(False, False)]
print(f"| Gộp | {f_kc}/{f_n} ({100*f_kc/f_n:.0f}%) | {n_kc}/{n_n} ({100*n_kc/n_n:.0f}%) |")

EXAMPLE = "python-docx/features/par-access-inner-content.feature:7"
print(f"\nVí dụ `{EXAMPLE.split('features/')[-1]}`:\n")
for lab in LABELS:
    r = R[lab][EXAMPLE]
    n_surv = r["n_scored"] - r["n_killed"]
    print(f"- {lab}: {'mở tài liệu mẫu' if opens_fixture(code(r)) else 'tự dựng tài liệu'}, "
          f"{'đạt KC' if r['kill_complete'] else ('đạt, chưa KC' if r['passed'] else 'trượt')}, {n_surv} mutant sống")

print("\n## 3. Mutant sống của test đạt chưa KC: test có chạy qua dòng của mutant không\n")
reach = collections.Counter()
ops = collections.Counter()
files = collections.defaultdict(collections.Counter)
for proj in ("python-docx", "algorand-sdk"):
    man = manifest(proj)
    for lab in LABELS:
        for iid, r in R[lab].items():
            if not iid.startswith(proj) or not r["passed"] or r["kill_complete"]:
                continue
            cov = {f: set(v) for f, v in (exec_record(r).get("coverage_lines") or {}).items()}
            grp = ("mở tài liệu mẫu" if opens_fixture(code(r)) else "tự dựng tài liệu") if proj == "python-docx" else "algorand-sdk"
            for m, o in mutants(r).items():
                if o != "passed":
                    continue
                x = man[m]
                hit = bool(cov.get(x["file"], set()) & set(range(x["start_line"], x["end_line"] + 1)))
                reach[(grp, hit)] += 1
                files[proj][x["file"]] += 1
                if proj == "algorand-sdk":
                    ops[(x["operator"], hit)] += 1
print("| Nhóm | Không chạy tới | Chạy tới mà không bị kiểm |")
print("|---|---|---|")
for grp in ("tự dựng tài liệu", "mở tài liệu mẫu", "algorand-sdk"):
    a, b = reach[(grp, False)], reach[(grp, True)]
    print(f"| {grp} | {a} ({100*a/(a+b):.0f}%) | {b} ({100*b/(a+b):.0f}%) |")
a = reach[("tự dựng tài liệu", False)] + reach[("mở tài liệu mẫu", False)]
b = reach[("tự dựng tài liệu", True)] + reach[("mở tài liệu mẫu", True)]
print(f"| python-docx, gộp hai nhóm | {a}/{a+b} ({100*a/(a+b):.1f}%) | {b} ({100*b/(a+b):.1f}%) |")
print("\nalgorand-sdk theo loại mutant (không chạy tới / chạy tới):\n")
for op in sorted({o for o, _ in ops}, key=lambda o: (-(ops[(o, False)] + ops[(o, True)]), o)):
    print(f"- {op}: {ops[(op, False)]} / {ops[(op, True)]}")
for proj in files:
    print(f"\nFile có nhiều mutant sống nhất ({proj}): " + ", ".join(f"`{f.split('/')[-1]}` {n}" for f, n in files[proj].most_common(6)))
