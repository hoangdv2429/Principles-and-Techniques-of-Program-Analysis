"""algorand-sdk, feature *_paths: test có gửi request thật (`.execute(`) không, và đạt hay trượt.

Chạy: python3 work/WS1-hoang/phan-tich-ca/paths_execute.py
"""
import collections
import re
from urllib.parse import urlsplit, parse_qsl
from common import runs, code, first_failure, short, fisher

LABELS = ["A1", "A2", "B1", "B2", "A+pilot", "A+1", "A+2"]
R = {lab: runs(lab) for lab in LABELS}
ids = sorted(i for i in set(R["A+1"]) | set(R["A+pilot"]) if "client_paths.feature" in i)
print(f"Instance: {len(ids)} (v2indexerclient_paths của pilot A+, v2algodclient_paths của A+ mẫu vừa)\n")
print("| Lượt | Gửi request: đạt / trượt | Không gửi: đạt / trượt |")
print("|---|---|---|")
grp = collections.Counter()
for lab in LABELS:
    c = collections.Counter()
    for i in ids:
        if i not in R[lab]:
            continue
        r = R[lab][i]
        ex = bool(re.search(r"\.execute\(", code(r)))
        c[(ex, r["passed"])] += 1
        g = "B" if lab.startswith("B") else ("A+" if lab.startswith("A+") else "A")
        grp[(g, ex, r["passed"])] += 1
    print(f"| {lab} | {c[(True, True)]} / {c[(True, False)]} | {c[(False, True)]} / {c[(False, False)]} |")

nc = lambda ex, ok: grp[("A", ex, ok)] + grp[("A+", ex, ok)]
a, b = nc(True, False), nc(True, True)
c_, d = nc(False, False), nc(False, True)
print(f"\nKhông thấy code (A, A+): gửi request thì trượt {a}/{a+b}; không gửi thì trượt {c_}/{c_+d}; Fisher p = {fisher(a, b, c_, d):.5f}")
ap = grp[("A+", True, True)] + grp[("A+", True, False)]
an = grp[("A+", False, True)] + grp[("A+", False, False)]
aa = grp[("A", True, True)] + grp[("A", True, False)]
ab = grp[("A", False, True)] + grp[("A", False, False)]
print(f"Tỷ lệ gửi request: A+ {ap}/{ap+an}, A {aa}/{aa+ab}; Fisher p = {fisher(ap, an, aa, ab):.3f}")
print(f"Thấy code (B): gửi request {grp[('B', True, True)] + grp[('B', True, False)]} lần, trượt {grp[('B', True, False)]}")


def why(err):
    """Lượt trượt không gửi request: so URL sai ở đâu."""
    if "header-only" in err:
        return "thừa tham số mặc định header-only=false"
    m = re.search(r'expected: "([^"]+)"\s+but was: "([^"]+)"', err)
    if m:
        a, b = (urlsplit(u) for u in m.groups())
        if a.path == b.path and sorted(parse_qsl(a.query)) == sorted(parse_qsl(b.query)):
            return "cùng tham số, khác thứ tự (so URL như chuỗi)"
    return "khác"


print("\nLượt trượt KHÔNG gửi request (A, A+):\n")
for lab in LABELS:
    if lab.startswith("B"):
        continue
    for i in ids:
        r = R[lab].get(i)
        if r and not r["passed"] and not re.search(r"\.execute\(", code(r)):
            print(f"- {lab} `{short(i)}`: {why(first_failure(r)[1])}")

def why_exec(err):
    """Lượt trượt có gửi request: URL thực gửi sai thế nào."""
    m = re.search(r'expected: "([^"]+)"\s+but was: "([^"]+)"', err) or re.search(r'\["([^"]+)"\]', err)
    if m:
        got = m.groups()[-1]
        path = urlsplit(got).path
        half = len(path) // 2
        if half and path[:half] == path[half:]:
            return "lặp đường dẫn"
        return "URL khác kịch bản"
    return "khác"


print("\nLượt trượt CÓ gửi request (A, A+):\n")
for lab in LABELS:
    if lab.startswith("B"):
        continue
    for i in ids:
        r = R[lab].get(i)
        if r and not r["passed"] and re.search(r"\.execute\(", code(r)):
            print(f"- {lab} `{short(i)}`: {why_exec(first_failure(r)[1])}")

print("\nTỷ lệ gửi request tách theo feature (pilot A+ chỉ có indexer, A+ mẫu vừa chỉ có algod):\n")
print("| Feature | A | A+ | Fisher p |")
print("|---|---|---|---|")
for feat in ("v2indexerclient_paths", "v2algodclient_paths"):
    c = collections.Counter()
    for lab in LABELS:
        if lab.startswith("B"):
            continue
        g = "A+" if lab.startswith("A+") else "A"
        for i in ids:
            r = R[lab].get(i)
            if r and feat in i:
                c[(g, bool(re.search(r"\.execute\(", code(r))))] += 1
    n = lambda g: c[(g, True)] + c[(g, False)]
    p = fisher(c[("A+", True)], c[("A+", False)], c[("A", True)], c[("A", False)])
    print(f"| {feat} | {c[('A', True)]}/{n('A')} | {c[('A+', True)]}/{n('A+')} | {p:.3f} |")
print("\nCác lượt không độc lập (cùng instance lặp qua nhiều lượt, nhiều nhánh): giá trị p ở đây lạc quan hơn thực tế.")


def then_checks_path(src):
    """Thân step "expect the path used to be": có so đường dẫn hay URL không (đối chiếu với findings của Việt)."""
    m = re.search(r'@Then\("expect the path used to be[^\n]*\n(.*?)\n    \}', src, re.S)
    if not m:
        return None
    return bool(re.search(r"(?i)path|url|uri", m.group(1)))


print("\nStep Then “expect the path used to be” có so đường dẫn hay URL không:\n")
print("| Lượt | So đường dẫn | Không so | Không tìm thấy step |")
print("|---|---|---|---|")
for lab in LABELS:
    c = collections.Counter()
    for i in ids:
        r = R[lab].get(i)
        if r:
            c[then_checks_path(code(r))] += 1
    print(f"| {lab} | {c[True]} | {c[False]} | {c[None]} |")
