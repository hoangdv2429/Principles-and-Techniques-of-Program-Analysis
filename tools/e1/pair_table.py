"""Bảng A so với B theo cặp instance cho các chunk đã đánh giá cả hai nhánh. In markdown."""
import json, glob, os
R = os.path.expanduser("~/.req2test/runs")
def rows(arm, c, p):
    f = f"{R}/E1-{arm}-{c}/{p}/th/instances.jsonl"
    return {json.loads(l)["instance_id"]: json.loads(l) for l in open(f)} if os.path.exists(f) else None
order = [l.strip() for l in open(os.path.expanduser("~/work/results/E1/inputs/chunks/ORDER")) if l.strip()]
out, allA, allB = [], [], []
for c in order:
    p = c.rsplit("-c", 1)[0]
    a, b = rows("A", c, p), rows("B", c, p)
    if not a or not b or not os.path.exists(os.path.expanduser(f"~/work/results/E1/eval-B-{c}.done")):
        continue
    ids = sorted(set(a) & set(b))
    allA += [a[i] for i in ids]; allB += [b[i] for i in ids]
    out.append(f"\n### {c} (n={len(ids)})\n\n| Instance | A: kết quả / KC / recall | B: kết quả / KC / recall |\n|---|---|---|")
    f = lambda r: f"{r['outcome']} / {'✓' if r.get('kill_complete') else '✗'} / {'–' if r.get('recall') is None else round(r['recall'],3)}"
    for i in ids:
        out.append(f"| {i.split('/')[-1]} | {f(a[i])} | {f(b[i])} |")
n = len(allA)
if n:
    pa = sum(bool(r.get("passed")) for r in allA); pb = sum(bool(r.get("passed")) for r in allB)
    ka = sum(bool(r.get("kill_complete")) for r in allA); kb = sum(bool(r.get("kill_complete")) for r in allB)
    b01 = sum(1 for x, y in zip(allA, allB) if not x.get("kill_complete") and y.get("kill_complete"))
    b10 = sum(1 for x, y in zip(allA, allB) if x.get("kill_complete") and not y.get("kill_complete"))
    print(f"**Tổng trên {n} cặp:** Pass@1 A {pa}/{n} – B {pb}/{n}; KillComplete@1 A {ka}/{n} – B {kb}/{n}; "
          f"cặp lệch KC: chỉ B đạt {b01}, chỉ A đạt {b10}. _Số sơ bộ, chưa đủ mẫu để kiểm định (McNemar cần toàn bộ E1)._")
print("\n".join(out))
